#!/usr/bin/env python3
"""Retire les avis Google (encadrés visibles + note/avis des données structurées) de toutes les pages,
sauf l'accueil et la page « Le Dr Bentahila »."""
import glob, json, re, sys
GARDER = {"index.html", "a-propos-casablanca.html"}


def bloc(s, start):
    tag = re.match(r"<(\w+)", s[start:]).group(1)
    d = 0
    for m in re.compile(r"<(/?)%s\b[^>]*>" % tag).finditer(s, start):
        d += -1 if m.group(1) else 1
        if d == 0:
            return m.end()
    raise SystemExit("bloc non fermé")


def retirer_bloc(s, motif):
    while True:
        m = re.search(motif, s)
        if not m:
            return s
        s = s[:m.start()] + s[bloc(s, m.start()):]


def nettoie_json(o):
    if isinstance(o, dict):
        return {k: nettoie_json(v) for k, v in o.items() if k not in ("aggregateRating", "review", "reviews")}
    if isinstance(o, list):
        return [nettoie_json(x) for x in o if not (isinstance(x, dict) and x.get("@type") in ("Review", "AggregateRating"))]
    return o


for f in sorted(glob.glob("*.html") + glob.glob("ar/*.html")):
    if f in GARDER:
        continue
    s = open(f, encoding="utf-8").read()
    o = s
    s = retirer_bloc(s, r'<div class="gr-widget"')
    s = re.sub(r'<script data-widget="google-reviews">.*?</script>', "", s, flags=re.S)
    s = re.sub(r'<h2 id="temoignages"[^>]*>.*?</h2>', "", s, flags=re.S)
    s = retirer_bloc(s, r"<div class=gbp-reviews-wrap>")
    s = re.sub(r'<a href="?#temoignages"?>[^<]*</a>', "", s)

    def rep(m):
        return m.group(1) + json.dumps(nettoie_json(json.loads(m.group(2))), ensure_ascii=False,
                                       separators=(",", ":")) + m.group(3)
    s = re.sub(r"(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)", rep, s, flags=re.S)
    if s != o:
        open(f, "w", encoding="utf-8").write(s)
        print("modifié", f)
