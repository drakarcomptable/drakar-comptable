#!/usr/bin/env python3
"""Parse HubSpot MCP query_crm_data saved tool-result files into a deduplicated
list of company domains, for dedup against a future data purchase.

Reads every mcp-HubSpot-query_crm_data-*.txt file in the tool-results directory
whose filename timestamp is >= MIN_TS (i.e. produced by the COMPANY/domain pass
of this chantier, not by older unrelated queries), extracts hs_object_id /
domain / name, normalises the domain, and writes crm/dedup/CRM-DOMAINES.csv.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, OrderedDict

TOOL_RESULTS = ("/root/.claude/projects/-home-user-drakar-comptable/"
                "6187abd5-20bd-5a4c-ae8d-07b8161ba29f/tool-results")
OUT = "/home/user/drakar-comptable/crm/dedup/CRM-DOMAINES.csv"
MIN_TS = 1796102000000  # exclut les fichiers d'anciennes requetes (1793*, 1795*)

TS_RE = re.compile(r"query_crm_data-(\d+)")


def pages():
    out = []
    for path in glob.glob(os.path.join(TOOL_RESULTS, "mcp-HubSpot-query_crm_data-*.txt")):
        m = TS_RE.search(os.path.basename(path))
        if m and int(m.group(1)) >= MIN_TS:
            out.append(path)
    return sorted(out, key=lambda p: int(TS_RE.search(os.path.basename(p)).group(1)))


def records(path):
    with open(path, encoding="utf-8") as fh:
        blob = json.load(fh)
    for item in blob.get("results", []):
        content = item.get("content")
        if not content:
            continue
        try:
            props = json.loads(content).get("properties", {})
        except json.JSONDecodeError:
            continue
        if props.get("domain"):
            yield props


def normalise(domain):
    d = domain.strip().lower()
    d = re.sub(r"^[a-z][a-z0-9+.-]*://", "", d)   # http:// https:// etc.
    d = d.split("/", 1)[0]                        # chemin + slash final
    d = d.split("?", 1)[0].split("#", 1)[0]
    if d.startswith("www."):
        d = d[4:]
    return d.strip().strip(".")


def main():
    files = pages()
    first = OrderedDict()   # domaine normalise -> (hs_object_id, name)
    counts = Counter()
    seen_ids = set()        # dedup au niveau de la FICHE: les pages se chevauchent
    lines = 0
    per_page = []
    for path in files:
        n = 0
        for props in records(path):
            n += 1
            oid = props.get("hs_object_id", "")
            if oid in seen_ids:
                continue      # meme fiche vue sur une page qui se chevauche
            seen_ids.add(oid)
            dom = normalise(props["domain"])
            if not dom:
                continue
            counts[dom] += 1
            if dom not in first:
                first[dom] = (oid, props.get("name", "") or "")
        lines += n
        per_page.append((os.path.basename(path), n))
    rows = len(seen_ids)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["domain_normalise", "hs_object_id", "name"])
        for dom, (oid, name) in first.items():
            w.writerow([dom, oid, name])

    dupes = [(d, c) for d, c in counts.items() if c > 1]
    collapsed = sum(c - 1 for _, c in dupes)

    print("pages: %d" % len(files))
    print("lignes lues (pages comprises les chevauchements): %d" % lines)
    print("fiches societe distinctes parsees: %d" % rows)
    print("domaines normalises distincts: %d" % len(first))
    print("doublons fusionnes: %d (sur %d domaines apparaissant >1 fois)"
          % (collapsed, len(dupes)))
    print("csv: %s" % OUT)
    print("--- top 10 doublons:")
    for d, c in sorted(dupes, key=lambda x: (-x[1], x[0]))[:10]:
        print("  %-45s %d" % (d, c))
    print("--- pages avec != 500 lignes:")
    for name, n in per_page:
        if n != 500:
            print("  %s -> %d" % (name, n))
    if "--maxid" in sys.argv:
        nums = [int(i) for i in seen_ids if i.isdigit()]
        print("MAX_ID=%d  (ids distincts: %d)" % (max(nums), len(nums)))


if __name__ == "__main__":
    main()
