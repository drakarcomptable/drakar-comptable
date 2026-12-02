#!/usr/bin/env python3
"""Parse this run's HubSpot CONTACT page dumps into CRM-EMAILS.csv + CRM-DOMAINES-EMAIL.csv."""
import csv, json, os, glob, collections, sys

TR = "/root/.claude/projects/-home-user-drakar-comptable/6187abd5-20bd-5a4c-ae8d-07b8161ba29f/tool-results"
MARKER = "/tmp/claude-0/-home-user-drakar-comptable/6187abd5-20bd-5a4c-ae8d-07b8161ba29f/scratchpad/RUN_MARKER"
OUT = "/home/user/drakar-comptable/crm/dedup"

FREE = {
    "gmail.com","hotmail.fr","hotmail.com","outlook.fr","outlook.com","yahoo.fr","yahoo.com",
    "wanadoo.fr","orange.fr","free.fr","laposte.net","sfr.fr","live.fr","icloud.com","me.com",
    "aol.com","protonmail.com","gmx.fr","bbox.fr","numericable.fr",
}
# fabricated addresses from the LinkedIn import (cf. CLAUDE.md §5)
FAKE = {"fake-linkedin.com", "fake-linkedin.fr"}

cutoff = os.path.getmtime(MARKER)
files = sorted(f for f in glob.glob(os.path.join(TR, "mcp-HubSpot-query_crm_data-*.txt"))
               if os.path.getmtime(f) >= cutoff)
print(f"files from this run: {len(files)}")

rows = 0
best = {}          # email -> (hs_object_id, prenom, nom, createdate)
no_email = 0
for path in files:
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    for item in payload.get("results", []):
        rows += 1
        p = json.loads(item["content"])["properties"]
        email = (p.get("email") or "").strip().lower()
        if not email:
            no_email += 1
            continue
        created = (p.get("createdate_iso") or "")[:10] or p.get("createdate") or ""
        rec = (p.get("hs_object_id") or "", p.get("firstname") or "",
               p.get("lastname") or "", created)
        # keep the oldest record (smallest createdate) for a repeated email
        if email not in best or (created and created < best[email][3]):
            best[email] = rec

print(f"rows parsed: {rows}  (rows without usable email: {no_email})")
print(f"distinct emails: {len(best)}")

with open(os.path.join(OUT, "CRM-EMAILS.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["email", "hs_object_id", "prenom", "nom", "createdate"])
    for email in sorted(best):
        oid, fn, ln, cd = best[email]
        w.writerow([email, oid, fn, ln, cd])

counts = collections.Counter()
dropped_free = 0
dropped_fake = 0
bad = 0
for email in best:
    if email.count("@") != 1:
        bad += 1
        continue
    dom = email.rsplit("@", 1)[1].strip().strip(".")
    if not dom or "." not in dom:
        bad += 1
        continue
    if dom in FAKE:
        dropped_fake += 1
        continue
    if dom in FREE:
        dropped_free += 1
        continue
    counts[dom] += 1

with open(os.path.join(OUT, "CRM-DOMAINES-EMAIL.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["domaine", "nb_contacts"])
    for dom, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        w.writerow([dom, n])

print(f"dropped as free-provider: {dropped_free}")
print(f"dropped as fake-linkedin: {dropped_fake}")
print(f"dropped total: {dropped_free + dropped_fake}")
print(f"malformed emails skipped for domain file: {bad}")
print(f"distinct company domains: {len(counts)}")
print("top 10:")
for dom, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:10]:
    print(f"  {dom}  {n}")
print("podcastics.com present:", counts.get("podcastics.com", 0))
