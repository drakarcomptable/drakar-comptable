#!/usr/bin/env python3
"""Fusionne les mots-cles FindKeywords avec les coordonnees Zeliq,
repasse les regles du §2 sur les MOTS-CLES (ce que le nom ne permet pas),
et produit les deux listes pretes a importer dans HubSpot."""
import csv, re, sys, unicodedata
def nk(s): return unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode()

ENR = sys.argv[1]
COORD = {}
for f, fam in [('crm/sourcing/ZELIQ-ENRICHI-A.csv','A'), ('crm/sourcing/ZELIQ-ENRICHI-B.csv','B')]:
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        COORD[r['contact_id']] = dict(r, famille=fam)

# --- regles appliquees aux MOTS-CLES ---
# §2.1 concurrent
CONC = re.compile(r"(?<![a-z])(agence|\bagency\b|marketing digital|strategie marketing|communication digitale|"
                  r"strategie de communication|publicite|\bseo\b|referencement naturel|referencement web|"
                  r"referencement local|growth hacking|growth marketing|webdesign|web design|"
                  r"community manag|content marketing|netlinking|\bsea\b|google ads|adwords|"
                  r"creation de site|refonte de site|identite de marque|branding)")
CONC_OK = re.compile(r"(agence immobilier|agencement|agence d.emploi|agence interim|agence de voyage|"
                     r"georeferencement|referencement fournisseur|agence locale de l.energie)")
# §2.2 hors cible
ORG = re.compile(r"(?<![a-z])(syndicat|federation professionnelle|representation des adherents|"
                 r"club d.affaires|reseau d.affaires|reseautage|marches publics|commande publique|"
                 r"collectivites territoriales|junior-entreprise|association etudiante|vie associative etudiante)")
# §2.7 finance a ecarter
FIN = re.compile(r"(?<![a-z])(banque d.affaires|fusion-?acquisition|\bm&a\b|cession d.entreprise|"
                 r"capital-?investissement|private equity|venture capital|capital-?risque|\blbo\b|"
                 r"club deal|family office|levee de fonds pour|conseil en operations)")
# §2.8 coaching / bien-etre
COACH = re.compile(r"(?<![a-z])(coach de vie|coaching de vie|coach personnel|coaching personnel|coach mental|"
                   r"preparation mentale|developpement personnel|\bpnl\b|sophrologie|naturopathie|hypnose|"
                   r"\byoga\b|pilates|massage|bien-?etre personnel|reiki|meditation)")
# ESN
ESN = re.compile(r"(?<![a-z])(regie informatique|portage salarial|mise a disposition de consultants|"
                 r"delegation de personnel|placement de consultants)")
# Editeurs de logiciels dont le SUJET declenche une regle : le terme decrit la
# clientele, pas l'entreprise. Piege documente au §2.2 et §2.7.
GARDER_EDITEUR = {'pe cube','iformap - institut de formation aux marches publics','octopusmind'}
# Ecoles qui ENSEIGNENT le marketing ou la communication : elles ne vendent pas
# de prestation SEO. A trancher par Brice, mises de cote en attendant.
ARBITRER_ECOLE = {'ades bootcamp','escm - ecole superieure de commerce et de management',
                  'le quatre by iscom','educademy','strategie escape'}
BLOQUE = {'oteria.fr','framesdealer.com','energyway.fr','eventtia.com','ideta.io','kairntech.com',
          'publidata.io','skyted.io','spinalcom.com','ubigreen.com'}
# §2.2 confirmees par l'analyse du 01/12
EXCLUS_NOM = {'double master droit - finance','pepite provence','master droit de l action administrative',
              'bnem - bureau national des etudiants en ecole de management'}

def motif(mc, soc, dom):
    if dom in BLOQUE: return 'client ou ancien client (§8)'
    n = nk(soc).strip()
    if n in GARDER_EDITEUR: return None
    if n in ARBITRER_ECOLE: return 'A ARBITRER : ecole qui enseigne le marketing (§2.1)'
    if nk(soc).strip() in EXCLUS_NOM: return 'structure universitaire ou etudiante (§2.2)'
    if CONC.search(mc) and not CONC_OK.search(mc): return 'CONCURRENT revele par les mots-cles (§2.1)'
    if ORG.search(mc): return 'organisme, reseautage ou secteur public (§2.2)'
    if FIN.search(mc): return 'finance ecartee (§2.7)'
    if COACH.search(mc): return 'coaching ou bien-etre (§2.8)'
    if ESN.search(mc): return 'ESN ou regie (§2.2)'
    return None

garde, ecarte = [], []
for r in csv.DictReader(open(ENR, encoding='utf-8-sig')):
    rid = r['Record ID']; c = COORD.get(rid)
    if not c: ecarte.append((r, 'contact introuvable dans l export Zeliq')); continue
    mc = (r.get('mots-clés') or '').strip()
    m = motif(nk(mc), r.get('Société',''), (r.get('domaine (entreprise)') or '').lower())
    ligne = {'Famille': c['famille'], 'Prénom': c['prenom'], 'Nom': c['nom'],
             'Fonction': c['titre'], 'Société': c['societe'],
             'Site web': ('https://'+c['domaine']) if c['domaine'] else '',
             'Domaine': c['domaine'], 'Téléphone': c['telephone'],
             'Téléphone 2': c['telephone2'], 'E-mail': c['email'], 'E-mail 2': c['email2'],
             'Notes sur l\'inscription': mc, 'URL LinkedIn': c['linkedin_url'],
             'Pays': c['pays'], 'ID Zeliq': rid}
    if m: ecarte.append((ligne, m))
    else: garde.append(ligne)

import collections
st = collections.Counter(m for _, m in ecarte)
print('%d gardes, %d ecartes' % (len(garde), len(ecarte)))
for k, v in st.most_common(): print('   %-48s %3d' % (k, v))
print()
for fam, nom in [('A','A-TECH'), ('B','B-FORMATION')]:
    g = [x for x in garde if x['Famille'] == fam]
    fn = 'crm/sourcing/LISTE-%s-%d.csv' % (nom, len(g))
    with open(fn, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=list(garde[0].keys())); w.writeheader(); w.writerows(g)
    print(fn)
fn = 'crm/sourcing/LISTES-ECARTES-%d.csv' % len(ecarte)
with open(fn, 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=['Motif'] + list(garde[0].keys()), extrasaction='ignore')
    w.writeheader()
    for l, m in ecarte:
        if isinstance(l, dict) and 'Famille' in l: w.writerow({**l, 'Motif': m})
print(fn)
