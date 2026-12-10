"""Régénère les listes de pages de llms.txt à partir du sitemap.

  python3 scripts/seo/llms_txt.py

Tout ce qui précède « ## Pages principales » (présentation, informations
pratiques, parcours) est rédigé à la main et conservé tel quel, de même que la
liste « Pages principales ». Les autres sections sont reconstruites : chaque page
du sitemap absente des pages principales y figure une fois, rangée selon son
fil d'Ariane, avec sa meta description. Les pages arabes forment une section à part.
"""
import html
import json
import re

SITE = "https://drbentahila-oncologue.ma"
MARQUE = "## Pages principales"

# Rubrique du fil d'Ariane (2e élément) → section de llms.txt
SECTIONS = [
    ("Cancers : guides par localisation", {
        "Cancers", "Cancers traités", "Cancer du poumon", "Cancers digestifs", "Cancers ORL",
        "Cancers gynécologiques", "Cancers urologiques", "Tumeurs cérébrales", "Sarcomes", "Métastases"}),
    ("Traitements", {"Traitements"}),
    ("Symptômes, effets secondaires et vie pendant les traitements", {"Articles"}),
    ("Patients venant d'autres villes ou d'autres pays", {"Patients internationaux"}),
    ("Autres pages", {"(racine)"}),
]

# Pages carrefour placées à la racine du fil d'Ariane, rangées avec leur famille
RUBRIQUE_FORCEE = {"traitements-cancer-casablanca": "Traitements"}


def lire(slug):
    chemin = "index.html" if slug == "" else ("ar/index.html" if slug == "ar/" else f"{slug}.html")
    return open(chemin, encoding="utf-8").read()


def infos(slug):
    s = lire(slug)
    desc = re.search(r'<meta content="([^"]*)" name=description', s)
    desc = html.unescape(desc.group(1)) if desc else ""
    m = re.search(r'"BreadcrumbList".*?"itemListElement":(\[.*?\])\}', s)
    items = json.loads(m.group(1)) if m else []
    if items:
        nom = items[-1]["name"]
        rubrique = items[1]["name"] if len(items) > 2 else "(racine)"
    else:
        nom = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1)
        nom = re.sub(r"<[^>]+>", "", nom).strip()
        rubrique = "(racine)"
    return nom, desc, rubrique


def ligne(slug, nom, desc):
    return f"- [{nom}]({SITE}/{slug})" + (f" : {desc}" if desc else "")


def main():
    texte = open("llms.txt", encoding="utf-8").read()
    debut = texte[:texte.index(MARQUE)]
    reste = texte[texte.index(MARQUE):]
    principales = re.match(rf"{MARQUE}\n\n((?:- .*\n)+)", reste).group(1)
    deja = set(re.findall(rf"\]\({re.escape(SITE)}/([^)]*)\)", principales))

    locs = re.findall(r"<loc>([^<]*)</loc>", open("sitemap.xml", encoding="utf-8").read())
    slugs = [u[len(SITE) + 1:] for u in locs]
    fr = [s for s in slugs if not s.startswith("ar/")]
    ar = [s for s in slugs if s.startswith("ar/")]

    par_section = {titre: [] for titre, _ in SECTIONS}
    for slug in fr:
        if slug in deja:
            continue
        nom, desc, rubrique = infos(slug)
        rubrique = RUBRIQUE_FORCEE.get(slug, rubrique)
        titre = next((t for t, rub in SECTIONS if rubrique in rub), "Autres pages")
        position = 0 if slug in RUBRIQUE_FORCEE else len(par_section[titre])
        par_section[titre].insert(position, ligne(slug, nom, desc))

    sortie = [debut, MARQUE, "\n\n", principales]
    for titre, _ in SECTIONS:
        if par_section[titre]:
            sortie += ["\n## ", titre, "\n\n", "\n".join(par_section[titre]), "\n"]
    sortie += ["\n## Pages en arabe\n\n",
               "Chaque page française existe aussi en arabe, à la même adresse précédée de /ar/.\n\n"]
    sortie += ["\n".join(ligne(s, *infos(s)[:2]) for s in ar), "\n"]
    open("llms.txt", "w", encoding="utf-8").write("".join(sortie))
    print(f"llms.txt : {len(fr)} pages FR, {len(ar)} pages AR")


if __name__ == "__main__":
    main()
