"""Sitemap et dates de modification.

  python3 scripts/seo/sitemap_dates.py ajouter <slug> [apres_slug]   ajoute une page au sitemap (après une autre page)
  python3 scripts/seo/sitemap_dates.py dater <date> <page.html>...   date de modification dans le sitemap (lastmod)
                                                                      et dans les données structurées (dateModified, lastReviewed)
"""
import json
import re
import sys

SITE = "https://drbentahila-oncologue.ma"


def bloc_url(slug, date):
    u = f"{SITE}/{slug}"
    return (f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{date}</lastmod>\n    <changefreq>monthly</changefreq>\n"
            f"    <priority>0.8</priority>\n"
            f'    <xhtml:link rel="alternate" hreflang="fr" href="{u}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{u}"/>\n  </url>\n')


def ajouter(slug, apres, date):
    s = open("sitemap.xml", encoding="utf-8").read()
    assert f"<loc>{SITE}/{slug}</loc>" not in s, "déjà présente"
    ancre = f"<loc>{SITE}/{apres}</loc>"
    i = s.index(ancre)
    j = s.index("</url>\n", i) + len("</url>\n")
    s = s[:j] + bloc_url(slug, date) + s[j:]
    open("sitemap.xml", "w", encoding="utf-8").write(s)
    print("sitemap : ajoutée", slug)


def dater(date, pages):
    s = open("sitemap.xml", encoding="utf-8").read()
    for f in pages:
        slug = "" if f == "index.html" else f[:-5]
        loc = f"<loc>{SITE}/{slug}</loc>"
        assert s.count(loc) == 1, loc
        i = s.index(loc)
        s = s[:i] + re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{date}</lastmod>", s[i:], count=1)
        h = open(f, encoding="utf-8").read()
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
        d = json.loads(m.group(2))
        page = next(n for n in d["@graph"] if str(n.get("@id", "")).endswith("#webpage"))
        page["dateModified"] = date
        if "lastReviewed" in page:
            page["lastReviewed"] = date
        h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + h[m.end(2):]
        open(f, "w", encoding="utf-8").write(h)
        print("daté", date, f)
    open("sitemap.xml", "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    if sys.argv[1] == "ajouter":
        ajouter(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "2026-11-30")
    elif sys.argv[1] == "dater":
        dater(sys.argv[2], sys.argv[3:])
