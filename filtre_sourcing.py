import csv,re,unicodedata,os,sys,collections
def nk(s): return unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode()
def norm_dom(d):
    d=(d or '').strip().lower()
    d=re.sub(r'^https?://','',d); d=re.sub(r'^www\.','',d); d=d.split('/')[0]
    return d

CRM={norm_dom(r['domain_normalise']) for r in csv.DictReader(open('crm/dedup/CRM-DOMAINES.csv',encoding='utf-8-sig'))}
# §8 : clients NON proteges par la sequence. Filet de securite en dur, independant du CRM.
PROTEGES={'framesdealer.com','energyway.fr','eventtia.com','ideta.io','kairntech.com',
          'publidata.io','skyted.io','spinalcom.com','ubigreen.com'}
# domaines mutualises : un hebergeur n'identifie pas une societe, le dedup y est aveugle
HEBERG={'wixsite.com','google.com','linkedin.com','wordpress.com','squarespace.com','sites.google.com',
        'blogspot.com','linktr.ee','odoo.com','notion.site','netlify.app','vercel.app','lovable.app',
        'github.com','x.com','webflow.io','reply.com','calendly.com','hubspot.com','microsoft.com',
        'jobteaser.com','eventbrite.fr','billetweb.fr','leadconnectorhq.com','10web.cloud','eu.com',
        'datadoghq.com','koesio.com','expireddomains.com','maniacpanda.com','orange.com','taap.it'}

# §2.1 concurrents — avec les faux positifs déjà tranchés
CONC=re.compile(r'(?<![a-z])(agence|\bagency\b|marketing|communication|publicite|\bseo\b|seo-|-seo|referencement|growth|webdesign|community manag|content marketing|netlinking|\bsea\b|google ads|adwords|social ads|lead ?gen|influenceur|influencer|\bbrand strategy\b|web ?agency|digital agency)')
CONC_OK=re.compile(r'(agence immobilier|agencement|agence d.emploi|agence interim|agence de voyage|georeferencement|referencement fournisseur)')
# concurrents nommement identifies : le nom seul ne les trahit pas (§2.1)
# Concurrents SEO/web averes dont le nom seul ne dit rien. Liste en dur, a
# completer : seule la lecture du site les attrape de facon fiable.
CONC_NOM={'empirik','semjuice','omniarank','webloom','acseo','agence norry',
          'abaseo','rankwell','linkfluencer.io','linkfluencer','digidop','web&design',
          'vitrinemedia','kardham digital','apptamin','useo','copycat group','hello pomelo'}
# noms ambigus : web/digital/media/studio — a arbitrer sur le site, pas a exclure seul
# Signales comme agences par le sourcing mais sans certitude : on alerte, on n'ecarte pas.
ARBITRER={'target web','edilead','oka media','kaizzen','la fabrique du net',
          'netdev - les kings du web','i-media','matchbox paris','virtual creation',
          'wagmi studio','junr.studio','beaucoup.studio','elias.studio','cosmic shelter','locomotive'}
AMBIG=re.compile(r'(?<![a-z])(web|digital|brand|media|studio|creative|acquisition|netlinking|social media)')
# §2.2 hors cible : organismes, assos, junior-entreprises, public, ESN, réseautage
ORG=re.compile(r'(?<![a-z])(association|\basso\b|federation|syndicat|\bcci\b|chambre de commerce|ordre des|club\b|cercle\b|forum\b|cluster|comite\b|fondation|foundation|fonds de garantie|mission locale|prefecture|metropole|collectivite|communaute de communes|direction des|ministere|autorite de|agence locale|agence regionale|agence bretonne|agence rhone-alpes|\balec\b|alec[0-9]|conservatoire|parc naturel|\bcpie\b|\bcaue\b|\bepcc\b|usines municipales|territoire d.energie|observatory|observatoire|junior|incubateur|french tech|reseau entreprendre|medef|cpme|\bcjd\b|centre des jeunes dirigeants|reseau ingenieur|pole de competitivite|\bpole \b|cooperative de transition)')
# Noms d'ecole sans ambiguite : aucune vraie societe ne s'appelle comme ca.
ECOLE_FORT=re.compile(r'(?<![a-z])(edhec|\bhec\b|essec|escp|neoma|skema|audencia|emlyon|eslsca|ieseg|sciences po|ensae|epita|efrei|isep|estp|epmi|polytechnique|ensam|arts et metiers|\bessca\b|\bedc\b|kedge|grenoble em|\binseec\b)')
# Mots courants qui sont AUSSI des noms d'ecole : exigent un marqueur etudiant.
ECOLE_FAIBLE=re.compile(r'(?<![a-z])(telecom|centrale|dauphine|campus|vinci|mines|\bece\b|\bpsb\b|\btbs\b|\butt\b|\biae\b|\besc\b)')
ETUDIANT=re.compile(r'(?<![a-z])(junior|\betude|\bprojet|\bclub\b|association|\basso\b|\bbde\b|\bbds\b|student|union|alumni|ventures|forum|gala|joute|incubateur)')


# §2.2 : les ESN sont hors cible. Marqueurs sur le nom, le slug et le domaine.
ESN=re.compile(r"(?<![a-z])(\besn\b|esn-|-esn|regie informatique|portage salarial|"
               r"staffing|it staffing|placement de consultants|freelancing)")
ESN_NOM={'ceoris','easylink','skill partner','talent alliance hub','talhent',
 'mobile tech people','hr-itconsulting','xhr','timework-it','it mates','trend-it',
 'storm group','third level france','synergates group','abak partners','swood partners',"well'd"}
# Groupes et operateurs manifestement hors du calibre PME. §2.9 : on signale, on n'ecarte pas.
GROS=re.compile(r"(?<![a-z])(orange |sfr\b|bouygues|\bfree\b|\bsncf\b|\bedf\b|\boppo\b|honor |"
                r"alcatel|netgem|telehouse|axians|vinci |eutelsat|chapsvision|thomson|crosscall|"
                r"wireless logic|\bkddi\b|apave)")
# §5 : faux noms de personne reperes dans la data. Ces fiches ne rendront rien.
FAUXNOM={'satoshi nakamoto','france telecom','ano nyme','think different','sassy two',
 'jules dupond','adesoft llc','orange fab','easylink france','vmark france','adines france',
 'tele surveillance','e-sat sas','media graphland','toolip telecom','pierrick telecoms'}

# §2.8 elargi : coaching, bien-etre, trading, closing, preparation mentale.
# Mesure sur la famille B : ~40 fiches sur 649. C'est le bruit que Brice
# refuse explicitement — « les coachs de vie, c'est souvent de la merde ».
COACH=re.compile(r"(?<![a-z])(coaching|\bcoach\b|\bcoachs\b|preparation mentale|mental formation|"
                 r"developpement personnel|\bpnl\b|sophro|hypnose|kinesio|naturopath|\byoga\b|"
                 r"massage|minceur|bien-?etre|matrescence|trading academy|\bclosing\b|\bsetting\b|"
                 r"mastermind|neurobusiness|infopreneur|personal brand|liberte digitale)")
# §2.2 elargi : composantes universitaires et enseignement public.
PUBLIC2=re.compile(r"(?<![a-z])(\bcomue\b|\biut\b|\biae\b|\bufr\b|\bstaps\b|groupe scolaire|"
                   r"campus des metiers|\bcpge\b|\bcnam\b|education nationale|\bchu\b|\bcesu\b)")
# Edtech : editeurs de logiciels pour la formation. Pas du bruit — ils relevent
# de la famille A. Reperes au sourcing du 01/12, liste a completer.
EDTECH={'didask','edflex','beedeez','sparted','unow','compani','theia','skillsday','decimale solution',
 'xperteam digital learning','weup learning','learnylib group','adlearnmedia innovation','alphorm',
 'mentorshow','school online university','testwe','evaluo','globalexam','icpf','lalilo','schoolmouv',
 'nomad education','digischool group','maskott','edumedia sciences','kajou','plume','edumiam','studyo',
 'pyxiscience','masteur','cartesia education','vipi.education','mathflow ai','autrice','blent.ai',
 'certif-ia',"adopt'ia",'brain','speedernet','simango','uptale - immersive learning','metiers360',
 'stratx simulations','7-shapes','fasterclass','bahy - solutions ecoles & formateurs','olecio','synakene',
 'flowbow','jubiliz','reenbow','editinfo','digital skills factory','goya360','edhen','hihilulu',
 'lingua attack','invivox','sante academie','pollen','comete','gloria','english academy','openenglish',
 'youenglish','be | beyond education','excellence (yc w25)','aimigo (ex gymglish)'}

# enseignement public : hors cible (§2.2 secteur public)
PUBLIC=re.compile(r'(?<![a-z])(lycee|college\b|eplefpa|\bgreta\b|rectorat|academie de|education nationale|universite\b|\bcfa \b|ecole publique)')
# §2.7 finance à écarter
FIN=re.compile(r'(?<![a-z])(banque|\bbank\b|capital\b|private equity|venture|club deal|family office|\bm&a\b|fusion-acquisition|corporate finance|investment|asset manag|gestion de fonds|avocat|\blaw\b|cabinet d.avocats)')
# §2.8 indépendants / bien-être
INDEP=re.compile(r'(?<![a-z])(freelance|independant|auto-entrepreneur|praticien|therapeute|naturopathe|sophrologue|coach de vie|coach sportif|formateur independant|hypnose|sophrologie|naturopathie)')

def soc_of(r): return nk(r['societe'])
def empreinte(r):
    # Le nom de societe ment : webloom -> slug « webloom-seo-sea », blackswan
    # technology -> domaine « agence-blackswan.com ». Chercher dans les trois.
    return nk(r['societe'])+' '+nk(r.get('societe_linkedin',''))+' '+nk(r.get('domaine',''))
def motif(r):
    soc=nk(r['societe']); tit=nk(r['titre']); fam=r['famille']
    if ORG.search(soc): return 'organisme / association / junior-entreprise (§2.2)'
    dom=norm_dom(r['domaine'])
    if re.search(r'(?<![a-z])junior',soc) or '.asso.' in dom or 'student' in dom:
        return 'junior-entreprise ou asso etudiante (§2.2)'
    if ECOLE_FORT.search(soc): return 'structure liee a une ecole (§2.2)'
    if ECOLE_FAIBLE.search(soc) and ETUDIANT.search(soc): return 'junior-entreprise ou asso etudiante (§2.2)'
    if PUBLIC.search(soc) or PUBLIC2.search(soc): return 'enseignement public (§2.2)'
    if COACH.search(soc) or COACH.search(nk(r['titre'])): return 'coaching / bien-etre / closing (§2.8)'
    if soc.strip() in CONC_NOM: return 'concurrent SEO identifie (§2.1)'
    if nk(r['societe']).strip() in EDTECH:
        r['famille']='A'; r['_alerte']='edtech reaffecte de B vers A'
    pn=nk(r['prenom']+' '+r['nom']).strip()
    if pn in FAUXNOM: return 'faux nom de personne (§5)'
    emp=empreinte(r)
    if ESN.search(emp) or nk(r['societe']).strip() in ESN_NOM: return 'ESN / regie / staffing (§2.2)'
    if CONC.search(emp) and not CONC_OK.search(emp): return 'concurrent (§2.1)'
    if fam=='B' and FIN.search(soc): return 'finance ecartee (§2.7)'
    if INDEP.search(tit) or INDEP.search(soc): return 'independant / bien-etre (§2.8)'
    pn=nk(r['prenom']+' '+r['nom']).strip()
    if pn and soc and (pn==soc or (nk(r['nom']) and nk(r['nom'])==soc)): return 'societe au nom de la personne (§2.8)'
    return None

rows=[]
# Nomenclature arretee le 01/12 : A tech · B formation · C finance · D energie-BTP.
# Les fichiers bruts portent l'ancien etiquetage, on remappe a la lecture.
SOURCES=[('crm/sourcing/ZELIQ-BRUT-A-TECH.csv','A'),
         ('crm/sourcing/ZELIQ-BRUT-A2-TECH-CLEVEL.csv','A'),
         ('crm/sourcing/ZELIQ-BRUT-A3-TELECOM.csv','A'),
         ('crm/sourcing/ZELIQ-BRUT-B-FORMATION.csv','B'),
         ('crm/sourcing/ZELIQ-BRUT-B-FINANCE.csv','C'),
         ('crm/sourcing/ZELIQ-BRUT-C-ENERGIE.csv','D'),
         ('crm/sourcing/ZELIQ-BRUT-D-SECURITE.csv','E')]
for f,fam in SOURCES:
    if not os.path.exists(f): continue
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        r['famille']=fam; rows.append(r)
print('lignes brutes          %4d'%len(rows))

stat=collections.Counter(); garde=[]; ecarte=[]
vus=set()
for r in rows:
    d=norm_dom(r['domaine'])
    if not d: r['_motif']='domaine manquant'; stat['domaine manquant']+=1; ecarte.append(r); continue
    if d in PROTEGES: r['_motif']='CLIENT protege §8 — ne jamais prospecter'; stat['CLIENT §8']+=1; ecarte.append(r); continue
    if d in HEBERG: r['_motif']='domaine mutualise, dedup aveugle'; stat['domaine mutualise']+=1; ecarte.append(r); continue
    if r['famille']=='E':
        r['_motif']='famille securite abandonnee (428 contacts, trop peu)'; stat['securite abandonnee']+=1; ecarte.append(r); continue
    if d in vus: r['_motif']='doublon interne'; stat['doublon interne']+=1; ecarte.append(r); continue
    vus.add(d)
    if d in CRM: r['_motif']='deja dans le CRM'; stat['deja dans le CRM']+=1; ecarte.append(r); continue
    m=motif(r)
    if m: r['_motif']=m; stat[m]+=1; ecarte.append(r); continue
    r['_motif']=''
    al=[]
    if nk(r['pays'])!='fr': al.append('personne hors France (%s)'%r['pays'])
    if AMBIG.search(empreinte(r)): al.append('evoque une agence web ou un studio : verifier le site (§2.1)')
    if nk(r['societe']).strip() in ARBITRER: al.append('signale comme agence par le sourcing : a trancher (§2.1)')
    if GROS.search(empreinte(r)): al.append('groupe ou operateur hors calibre PME : priorite basse (§2.9)')
    r['_alerte']=' ; '.join(al)
    garde.append(r)

print()
for k,v in stat.most_common(): print('  ecarte : %-45s %4d'%(k,v))
print()
print('NETS A PROSPECTER      %4d'%len(garde))
for fam in ['A','B','C','D']:
    print('  dont famille %s       %4d'%(fam,sum(1 for r in garde if r['famille']==fam)))
print('  a verifier (alerte)  %4d'%sum(1 for r in garde if r.get('_alerte')))
print()
lv=collections.Counter(r['job_title_levels'] for r in garde)
print('niveaux :', ', '.join('%s %d'%(k or '(vide)',v) for k,v in lv.most_common()))

COLS=['famille','_alerte','prenom','nom','titre','job_title_levels','societe','domaine','ville','pays','industrie','nb_employes','linkedin_url','societe_linkedin','external_id']
os.makedirs('crm/sourcing',exist_ok=True)
for fam in ['A','B','C','D']:
    g=[r for r in garde if r['famille']==fam]
    fn='crm/sourcing/NET-%s-%d.csv'%(fam,len(g))
    with open(fn,'w',newline='',encoding='utf-8-sig') as fh:
        w=csv.DictWriter(fh,fieldnames=COLS,extrasaction='ignore'); w.writeheader(); w.writerows(g)
    print(fn)
with open('crm/sourcing/ECARTES-%d.csv'%len(ecarte),'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.DictWriter(fh,fieldnames=['_motif']+COLS,extrasaction='ignore'); w.writeheader(); w.writerows(ecarte)
print('crm/sourcing/ECARTES-%d.csv'%len(ecarte))
