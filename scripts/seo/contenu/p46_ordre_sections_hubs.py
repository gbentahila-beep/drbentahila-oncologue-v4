"""Remet dans un ordre logique les sections des pages carrefour (FR + AR) :
définition, puis signes, examens, traitements et suivi.
Les sections listées sont replacées, dans cet ordre, juste après « localisations ».
Idempotent : python3 scripts/seo/contenu/p46_ordre_sections_hubs.py"""
import re
import sys

ORDRE = {
    "metastases-casablanca": ["comprendre", "signes", "traitements"],
    "sarcome-casablanca": ["comprendre", "signes"],
    "traitements-medicaux-cancer-casablanca": ["choix", "associations", "deroulement", "surveiller"],
    "tumeurs-cerebrales-casablanca": ["comprendre", "signes", "diagnostic", "traitements"],
    "cancers-urologiques-casablanca": ["signes", "facteurs-risque", "diagnostic", "traitements", "suivi"],
}


def section(s, ident):
    m = re.search(rf'<section class="blk"><h2 id="{ident}">.*?</section>', s, re.S)
    if not m:
        sys.exit(f"section {ident} absente")
    return m


def reordonner(chemin, ids):
    s = open(chemin, encoding="utf-8").read()
    blocs = [section(s, i).group(0) for i in ids]
    for b in blocs:
        s = s.replace(b, "", 1)
    fin = re.search(r'<h2 id="localisations">.*?</section>', s, re.S).end()
    nouveau = s[:fin] + "".join(blocs) + s[fin:]
    if nouveau == open(chemin, encoding="utf-8").read():
        return "déjà en ordre"
    open(chemin, "w", encoding="utf-8").write(nouveau)
    return "réordonnée"


if __name__ == "__main__":
    for slug, ids in ORDRE.items():
        for chemin in (f"{slug}.html", f"ar/{slug}.html"):
            print(chemin, ":", reordonner(chemin, ids))
