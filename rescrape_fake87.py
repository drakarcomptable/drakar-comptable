#!/usr/bin/env python3
"""Les 87 contacts sans e-mail n'ont aucun moyen de verifier le domaine Zeliq.
On les repasse dans FindKeywords via l'URL LinkedIn de la societe, qui est une
source independante du domaine. Sortie : crm/sourcing/RESCRAPE-FAKE-87.csv"""
import csv, glob, json, os, re, unicodedata, urllib.request
BASE="https://findkeywords.onrender.com"; OUT="crm/sourcing/RESCRAPE-FAKE-87.csv"
def nk(s):
    s=unicodedata.normalize('NFKD',(s or '')).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
net={}
for f in glob.glob('crm/sourcing/NET-*.csv'):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        net.setdefault(nk(r['prenom'])+'|'+nk(r['nom']), r)
lignes=[]
for f,fam in [('crm/sourcing/LISTE-A-TECH-SAAS-502.csv','A'),('crm/sourcing/LISTE-B-FORMATION-221.csv','B')]:
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if not r['E-mail'].endswith('@fake-linkedin.com'): continue
        n=net.get(nk(r['Prénom'])+'|'+nk(r['Nom']),{})
        lignes.append({'famille':fam,'email':r['E-mail'],'societe':r['Société'],
            'domaine':r['Domaine'],'titre':r['Fonction'],
            'linkedin_societe':n.get('societe_linkedin',''),'linkedin_perso':r['URL LinkedIn'],
            'mc_avant':r["Notes sur l'inscription"]})
def appeler(lot):
    p={"prospects":[{"name":x['societe'],"website":"","linkedin":x['linkedin_societe'],
        "personalLinkedin":x['linkedin_perso'],"jobFunction":x['titre'],"domain":"",
        "location":"France"} for x in lot]}
    req=urllib.request.Request(BASE+"/api/generate-keywords-batch",
        data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
    res={}
    with urllib.request.urlopen(req,timeout=1800) as rep:
        for b in rep:
            b=b.decode('utf-8','replace').strip()
            if not b.startswith('data:'): continue
            try: m=json.loads(b[5:].strip())
            except Exception: continue
            if 'result' in m:
                r=m['result']; res[r['index']]=(r.get('keywords',''),r.get('source',''))
            elif m.get('chunk'):
                for r in m['results']: res[r['index']]=(r.get('keywords',''),r.get('source',''))
            elif m.get('done'): print('   stats:',json.dumps(m.get('stats',{})),flush=True)
    return res
print('%d contacts'%len(lignes),flush=True)
fh=open(OUT,'w',newline='',encoding='utf-8-sig')
w=csv.DictWriter(fh,fieldnames=['famille','email','societe','domaine','mc_avant','mots_cles','source'])
w.writeheader()
for i in range(0,len(lignes),45):
    lot=lignes[i:i+45]; print('lot %d (%d)'%(i//45+1,len(lot)),flush=True)
    try: res=appeler(lot)
    except Exception as ex: print('   ERREUR',ex,flush=True); continue
    for j,x in enumerate(lot):
        mc,src=res.get(j,('',''))
        w.writerow({**{k:x[k] for k in ['famille','email','societe','domaine','mc_avant']},'mots_cles':mc,'source':src})
    fh.flush()
fh.close(); print('fini',flush=True)
