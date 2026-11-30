#!/usr/bin/env python3
"""Pages arabes conservées (fort trafic Google en arabe) : liens, hreflang, sitemap, redirections.
Elles ne sont reliées à aucun menu ; seules les balises hreflang (invisibles) les signalent à Google."""
import glob, re

GARDEES = ["radiotherapie-prix-maroc-casablanca", "prix-chimiotherapie-casablanca-maroc",
           "ganglion-gonfle-cancer-casablanca", "radiotherapie-alimentation-casablanca",
           "radiotherapie-ou-se-faire-traiter-casablanca"]
SITE = "https://drbentahila-oncologue.ma"


def liens_pages_ar():
    for f in glob.glob("ar/*.html"):
        s = open(f, encoding="utf-8").read()

        def rep(m):
            q, slug = m.group(1), m.group(2)
            slug = slug.split("#")[0]
            if slug in GARDEES:
                return m.group(0)
            return f"href={q}/{slug}"
        s = re.sub(r'href=(["\']?)/ar/([a-z0-9-]*)', rep, s)
        s = re.sub(r'href=(["\']?)/(?=["\'\s>])', r'href=\1/', s)
        open(f, "w", encoding="utf-8").write(s)


def hreflang_fr():
    for slug in GARDEES:
        f = slug + ".html"
        s = open(f, encoding="utf-8").read()
        if 'hreflang="ar"' in s:
            continue
        tag = f'<link rel="alternate" hreflang="ar" href="{SITE}/ar/{slug}">'
        s = s.replace(f'<link rel="alternate" hreflang="x-default"', tag + '<link rel="alternate" hreflang="x-default"', 1)
        assert tag in s, f
        open(f, "w", encoding="utf-8").write(s)


def sitemap():
    s = open("sitemap.xml", encoding="utf-8").read()
    for slug in GARDEES:
        if f"{SITE}/ar/{slug}</loc>" in s:
            continue
        alt = (f'    <xhtml:link rel="alternate" hreflang="fr-MA" href="{SITE}/{slug}"/>\n'
               f'    <xhtml:link rel="alternate" hreflang="ar-MA" href="{SITE}/ar/{slug}"/>\n'
               f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{slug}"/>\n')
        # entrée FR : ajouter les alternates
        s = re.sub(r'(<url>\s*<loc>' + re.escape(f"{SITE}/{slug}") + r'</loc>.*?)(\s*</url>)',
                   lambda m: re.sub(r'\s*<xhtml:link[^>]*/>', '', m.group(1)) + "\n" + alt.rstrip("\n") + m.group(2),
                   s, count=1, flags=re.S)
        s = s.replace("</urlset>", f"  <url>\n    <loc>{SITE}/ar/{slug}</loc>\n    <changefreq>monthly</changefreq>\n"
                                   f"    <priority>0.6</priority>\n{alt}  </url>\n</urlset>")
    n = s.count("<loc>")
    s = re.sub(r"FR pages: \d+ \| Total URLs: \d+|FR pages: \d+ \| AR pages: \d+ \| Total URLs: \d+",
               f"FR pages: {n - len(GARDEES)} | AR pages: {len(GARDEES)} | Total URLs: {n}", s)
    open("sitemap.xml", "w", encoding="utf-8").write(s)


def redirections():
    r = open("_redirects", encoding="utf-8").read()
    if "# Pages arabes conservées" not in r:
        keep = "# Pages arabes conservées (servies telles quelles, avant la redirection générale /ar/*)\n"
        for slug in GARDEES:
            keep += f"/ar/{slug:<46} /ar/{slug}.html{' ' * max(1, 42 - len(slug))}200\n"
            keep += f"/ar/{slug + '.html':<46} /ar/{slug}{' ' * max(1, 47 - len(slug))}301!\n"
        r = r.replace("/ar                                               /", keep + "/ar                                               /", 1)
        open("_redirects", "w", encoding="utf-8").write(r)
    h = open(".htaccess", encoding="utf-8").read()
    if "Pages arabes conservées" not in h:
        cond = "RewriteCond %{REQUEST_URI} !^/ar/(" + "|".join(GARDEES) + r")(\.html)?$" + "\n"
        h = h.replace("RewriteRule ^ar/(.+?)(\\.html)?$ /$1 [R=301,L]",
                      "# Pages arabes conservées : pas de redirection\n" + cond +
                      "RewriteRule ^ar/(.+?)(\\.html)?$ /$1 [R=301,L]", 1)
        assert "Pages arabes conservées" in h
        open(".htaccess", "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    liens_pages_ar()
    hreflang_fr()
    sitemap()
    redirections()
