#!/usr/bin/env python3
"""Genere les mots-cles via l'outil FindKeywords de Brice.
API : https://findkeywords.onrender.com/api/generate-keywords-batch (flux SSE).
Lots de 100, comme l'interface. Ecrit au fil de l'eau pour ne rien perdre."""
import csv, json, os, sys, time, urllib.request

BASE = "https://findkeywords.onrender.com"
OUT  = "crm/sourcing/MOTSCLES.csv"
SRC  = [("crm/sourcing/ZELIQ-ENRICHI-A.csv", "A"), ("crm/sourcing/ZELIQ-ENRICHI-B.csv", "B")]

def charger():
    lignes, vus = [], set()
    for f, fam in SRC:
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            if not r["telephone"].strip():          # seuls les appelables
                continue
            cle = (r["domaine"] or r["societe"]).strip().lower()
            if not cle or cle in vus:
                continue
            vus.add(cle)
            lignes.append({"famille": fam, "contact_id": r["contact_id"],
                           "societe": r["societe"], "domaine": r["domaine"],
                           "titre": r["titre"], "linkedin": r["linkedin_url"]})
    return lignes

def appeler(lot):
    payload = {"prospects": [{
        "name": x["societe"], "website": ("https://" + x["domaine"]) if x["domaine"] else "",
        "linkedin": "", "personalLinkedin": x["linkedin"],
        "jobFunction": x["titre"], "domain": x["domaine"], "location": "France"} for x in lot]}
    req = urllib.request.Request(BASE + "/api/generate-keywords-batch",
        data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    res = {}
    with urllib.request.urlopen(req, timeout=900) as rep:
        for brute in rep:
            brute = brute.decode("utf-8", "replace").strip()
            if not brute.startswith("data:"):
                continue
            try: msg = json.loads(brute[5:].strip())
            except Exception: continue
            if "result" in msg:
                r = msg["result"]; res[r["index"]] = (r.get("keywords", ""), r.get("source", ""))
            elif msg.get("chunk"):
                for r in msg["results"]: res[r["index"]] = (r.get("keywords", ""), r.get("source", ""))
            elif msg.get("done"):
                print("   stats:", json.dumps(msg.get("stats", {})), flush=True)
    return res

def main():
    lignes = charger()
    print("%d societes distinctes a traiter" % len(lignes), flush=True)
    deja = set()
    if os.path.exists(OUT):
        deja = {r["domaine"] for r in csv.DictReader(open(OUT, encoding="utf-8-sig"))}
        print("  %d deja faites, reprise" % len(deja), flush=True)
    reste = [x for x in lignes if x["domaine"] not in deja]
    neuf = not os.path.exists(OUT)
    fh = open(OUT, "a", newline="", encoding="utf-8-sig")
    w = csv.DictWriter(fh, fieldnames=["famille","contact_id","societe","domaine","mots_cles","source"])
    if neuf: w.writeheader()
    ok = vide = 0
    for i in range(0, len(reste), 100):
        lot = reste[i:i+100]
        print("lot %d : %d societes" % (i//100 + 1, len(lot)), flush=True)
        try:
            res = appeler(lot)
        except Exception as e:
            print("   ECHEC du lot : %s" % e, flush=True); time.sleep(20); continue
        for j, x in enumerate(lot):
            mc, src = res.get(j, ("", ""))
            if mc.strip(): ok += 1
            else: vide += 1
            w.writerow({"famille": x["famille"], "contact_id": x["contact_id"],
                        "societe": x["societe"], "domaine": x["domaine"],
                        "mots_cles": mc, "source": src})
        fh.flush()
        print("   cumul : %d avec mots-cles, %d sans" % (ok, vide), flush=True)
    fh.close()
    print("TERMINE : %d avec mots-cles, %d sans" % (ok, vide), flush=True)

main()
