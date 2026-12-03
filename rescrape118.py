#!/usr/bin/env python3
"""Re-scrape FindKeywords sur le domaine de l'e-mail pour les contacts dont le
domaine Zeliq differe. Ecrit crm/sourcing/RESCRAPE-118.csv au fil de l'eau."""
import csv, json, os, sys, urllib.request
BASE="https://findkeywords.onrender.com"
OUT="crm/sourcing/RESCRAPE-118.csv"
def charger():
    out=[]
    for f,fam in [('crm/sourcing/LISTE-A-TECH-SAAS-502.csv','A'),('crm/sourcing/LISTE-B-FORMATION-221.csv','B')]:
        for r in csv.DictReader(open(f,encoding='utf-8-sig')):
            e=(r['E-mail'] or '').strip().lower()
            if not e or e.endswith('@fake-linkedin.com'): continue
            de=e.split('@')[1]; dz=(r['Domaine'] or '').strip().lower()
            if de and dz and de!=dz:
                out.append({'famille':fam,'email':e,'societe':r['Société'],'ancien_domaine':dz,
                            'domaine':de,'titre':r['Fonction'],'linkedin':r['URL LinkedIn'],
                            'mc_avant':r["Notes sur l'inscription"]})
    return out
def appeler(lot):
    p={"prospects":[{"name":x['societe'],"website":"https://"+x['domaine'],"linkedin":"",
        "personalLinkedin":x['linkedin'],"jobFunction":x['titre'],"domain":x['domaine'],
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
def main():
    lignes=charger(); print('%d contacts a re-scraper'%len(lignes),flush=True)
    deja=set()
    if os.path.exists(OUT):
        deja={r['email'] for r in csv.DictReader(open(OUT,encoding='utf-8-sig'))}
        print('  %d deja faits'%len(deja),flush=True)
    reste=[x for x in lignes if x['email'] not in deja]
    neuf=not os.path.exists(OUT)
    fh=open(OUT,'a',newline='',encoding='utf-8-sig')
    w=csv.DictWriter(fh,fieldnames=['famille','email','societe','ancien_domaine','domaine','mc_avant','mots_cles','source'])
    if neuf: w.writeheader()
    for i in range(0,len(reste),60):
        lot=reste[i:i+60]; print('lot %d (%d)'%(i//60+1,len(lot)),flush=True)
        try: res=appeler(lot)
        except Exception as ex: print('   ERREUR',ex,flush=True); continue
        for j,x in enumerate(lot):
            mc,src=res.get(j,('',''))
            w.writerow({**{k:x[k] for k in ['famille','email','societe','ancien_domaine','domaine','mc_avant']},
                        'mots_cles':mc,'source':src})
        fh.flush()
    fh.close(); print('fini',flush=True)
main()
