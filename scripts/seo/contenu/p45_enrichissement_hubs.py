"""Enrichissement des pages carrefour (audit SEO technique, décembre 2026), FR + AR.

Insère les sections de scripts/refonte/contenus/_enrichissement_hubs.py avant « Le rôle du Dr Bentahila »
dans les pages publiées (cancer du poumon, cancers digestifs, métastases, sarcomes, traitements ; puis traitements médicaux,
tumeurs cérébrales, cancers ORL et urologiques), puis met à jour
la date visible, dateModified / lastReviewed et le sitemap. Les fichiers de contenu FR et les scripts arabes
reprennent la même source : une régénération conserve ces sections.

Idempotent. Usage : python3 scripts/seo/contenu/p45_enrichissement_hubs.py
"""
import re
import subprocess
import sys

sys.path.insert(0, "scripts/refonte/contenus")
from _enrichissement_hubs import ENRICHI, section_html  # noqa: E402

DATE = "2026-12-10"
ANCRE = '<section class="blk"><h2 id="role">'
pages = []
for fichier, sections in ENRICHI.items():
    for ar in (False, True):
        f = ("ar/" if ar else "") + fichier
        s = open(f, encoding="utf-8").read()
        assert s.count(ANCRE) == 1, f
        if f'<h2 id="{sections[-1]["id"]}">{sections[-1]["titre_ar" if ar else "titre"]}</h2>' in s:
            continue  # déjà enrichie : seules les nouvelles pages sont traitées et datées
        bloc = "".join(section_html(x, ar) for x in sections)
        if ar:  # liens des pages arabes : /ar/slug
            bloc = re.sub(r'href="(?!/|https?:|#)', 'href="/ar/', bloc)
        s = s.replace(ANCRE, bloc + ANCRE)
        if not ar:
            s = s.replace("Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
        open(f, "w", encoding="utf-8").write(s)
        pages.append(f)
        print("enrichie", f)
if pages:
    subprocess.run([sys.executable, "scripts/seo/sitemap_dates.py", "dater", DATE] + pages, check=True)
