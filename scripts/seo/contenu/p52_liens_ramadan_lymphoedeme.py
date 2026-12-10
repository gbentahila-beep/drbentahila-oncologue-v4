"""Maillage des 2 guides de décembre 2026 (Ramadan et traitement, lymphœdème du bras), FR + AR.

Chaque nouvelle page ne recevait que 2 liens (hub « Guides patients » et page voisine). Ce script remplace, dans le
bloc « pages liées » de 8 pages de même sujet, une carte par une carte vers l'un des deux guides (4 + 4).
Le nombre de cartes ne change pas, et la carte retirée pointe vers une page déjà citée au moins 2 fois dans le
contenu de la page : aucune page ne perd de lien. Une seule carte remplacée par page. Aucun texte n'est modifié.
Les titres arabes des cartes sont dans scripts/arabe/communs_pages.py (GABARIT), pour la régénération.

Usage : python3 scripts/seo/contenu/p52_liens_ramadan_lymphoedeme.py [--dry]
"""
import re
import sys

DRY = "--dry" in sys.argv

RAMADAN = "ramadan-traitement-cancer-casablanca"
LYMPH = "lymphoedeme-bras-cancer-sein-casablanca"
# cible : (étiquette FR, titre FR, étiquette AR, titre AR)
CIBLES = {
    RAMADAN: ("Article", "Ramadan et traitement du cancer", "مقال", "رمضان وعلاج السرطان"),
    LYMPH: ("Article", "Lymphœdème du bras", "مقال", "الوذمة اللمفية في الذراع"),
}
# page : (carte retirée, nouvelle carte)
PLAN = {
    # Ramadan : pages des traitements par médicaments et de la vie quotidienne pendant la chimio
    "chimiotherapie-casablanca": ("immunotherapie-casablanca", RAMADAN),
    "effets-secondaires-chimiotherapie-casablanca": ("immunotherapie-casablanca", RAMADAN),
    "hormonotherapie-casablanca": ("traitements-cancer-casablanca", RAMADAN),
    "travailler-pendant-chimiotherapie-casablanca": ("articles-cancer-casablanca", RAMADAN),
    # Lymphœdème : cancer du sein, radiothérapie après chirurgie, suites et effets de la radiothérapie
    "cancer-sein-casablanca": ("hormonotherapie-casablanca", LYMPH),
    "radiotherapie-apres-chirurgie-casablanca": ("radiotherapie-deroulement-seance-casablanca", LYMPH),
    "apres-radiotherapie-casablanca": ("fatigue-radiotherapie-conseils-casablanca", LYMPH),
    "effets-secondaires-radiotherapie-casablanca": ("fatigue-radiotherapie-conseils-casablanca", LYMPH),
}


def carte(href):
    return re.compile(r'<a class="rel-card" href="' + re.escape(href) + r'"><span class="rel-card-label">[^<]*</span>'
                      r'<span class="rel-card-title">[^<]*</span></a>')


def appliquer(f, ancien, cible, ar):
    s = open(f, encoding="utf-8").read()
    pre = "/ar/" if ar else ""
    i = s.find('<div class="related-grid">')
    j = s.find("</div>", i)
    zone = s[i:j]
    if pre + cible in zone:
        return "déjà fait"
    main = s[s.find("<main"):s.find("</main>")]
    # la carte retirée doit rester citée ailleurs dans la page
    assert len(re.findall(r'href="?' + re.escape(pre + ancien) + r'["\s>#]', main)) >= 2, (f, ancien)
    assert pre + cible not in main, (f, cible)
    motif = carte(pre + ancien)
    assert len(motif.findall(zone)) == 1, (f, ancien)
    lf, tf, la, ta = CIBLES[cible]
    neuf = (f'<a class="rel-card" href="{pre + cible}"><span class="rel-card-label">{la if ar else lf}</span>'
            f'<span class="rel-card-title">{ta if ar else tf}</span></a>')
    s = s[:i] + motif.sub(lambda m: neuf, zone) + s[j:]
    if not DRY:
        open(f, "w", encoding="utf-8").write(s)
    return f"{ancien} → {cible}"


for p, (ancien, cible) in PLAN.items():
    print(f"{p:46s} FR {appliquer(p + '.html', ancien, cible, False)} | AR {appliquer('ar/' + p + '.html', ancien, cible, True)}")
