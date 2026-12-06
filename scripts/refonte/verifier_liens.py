#!/usr/bin/env python3
"""Vérifie que tous les liens internes (menu compris) pointent vers une page existante."""
import collections, glob, os, re, sys
pages = {f[:-5] for f in glob.glob("*.html")} | {f[:-5] for f in glob.glob("ar/*.html")}
assets = set(os.listdir("."))
bad = collections.defaultdict(set)
for f in sorted(glob.glob("*.html") + glob.glob("ar/*.html")):
    s = open(f, encoding="utf-8").read()
    for h in re.findall(r'href=(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', s):
        h = next(x for x in h if x is not None and x != "") if any(h) else ""
        h = h.replace('\\"', "").strip('\\')
        if not h or h.startswith(("#", "tel:", "mailto:", "javascript:", "data:")):
            continue
        if h.startswith("http"):
            if "drbentahila-oncologue.ma" not in h:
                continue
            h = re.sub(r"https?://[^/]+", "", h)
        p = h.split("#")[0].split("?")[0].lstrip("/")
        if p.endswith("/"):
            p += "index"  # dossier : sa page index (ex. /ar/)
        if p in ("", "index"):
            continue
        slug = p[:-5] if p.endswith(".html") else p
        if slug in pages or p in assets or p.startswith(("css/", "js/", "fonts/", "assets/")):
            continue
        bad[h].add(f)
for h, fs in sorted(bad.items()):
    print(f"LIEN CASSÉ {h}  ←  {len(fs)} page(s), ex. {sorted(fs)[:3]}")
# doublons dans le menu
s = open("index.html", encoding="utf-8").read()
nav = re.search(r"<nav.*?</nav>", s, re.S).group(0)
c = collections.Counter(re.findall(r"href=([^\s>]+)", nav))
d = {k: v for k, v in c.items() if v > 1}
print("Doublons dans le menu (accueil) :", d or "aucun")
print("Liens cassés :", len(bad))
sys.exit(1 if bad else 0)
