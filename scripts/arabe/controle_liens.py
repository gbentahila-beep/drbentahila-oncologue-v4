#!/usr/bin/env python3
"""Vérification complète des redirections et des liens (FR + AR), en simulant les règles Netlify de _redirects.

Contrôles :
  1. chaque lien interne (href) de chaque page aboutit à une page servie en 200, SANS passer par une redirection ;
  2. chaque ancre (#id) visée existe dans la page cible ;
  3. une page arabe ne renvoie pas vers une page française (et inversement), sauf le sélecteur de langue ;
  4. canonical, hreflang (fr / ar / x-default) et URL du sitemap : servis en 200 directement, cohérents entre FR et AR ;
  5. toutes les pages publiées sont dans le sitemap, et le sitemap ne contient que des pages publiées ;
  6. les règles de _redirects : aucune cible cassée, aucune chaîne de redirections, adresses arabes inconnues → 404 arabe.

Usage : python3 scripts/arabe/controle_liens.py
"""
import collections
import glob
import os
import re
import sys
from urllib.parse import unquote, urljoin

DOM = "https://drbentahila-oncologue.ma"
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# ---------------------------------------------------------------- règles Netlify
REGLES = []
for ligne in open("_redirects", encoding="utf-8"):
    ligne = ligne.split("#")[0].strip() if not ligne.lstrip().startswith("#") else ""
    if not ligne:
        continue
    src, dst, statut = ligne.split()[:3]
    if src.startswith("http"):
        continue  # domaines (www, legacy) : hors simulation
    force = statut.endswith("!")
    REGLES.append((src, dst, int(statut.rstrip("!")), force))


def fichier(chemin):
    """Fichier servi pour un chemin, avec les « pretty URLs » de Netlify (x → x.html, dossier → index.html)."""
    p = unquote(chemin).lstrip("/")
    for cand in (p, p + ".html", os.path.join(p, "index.html")):
        if cand and os.path.isfile(cand):
            return cand
    if p == "":
        return "index.html"
    return None


def correspond(src, chemin):
    if "*" in src:
        avant, apres = src.split("*", 1)
        if chemin.startswith(avant) and chemin.endswith(apres) and len(chemin) >= len(avant) + len(apres):
            return True, chemin[len(avant):len(chemin) - len(apres)]
        return False, ""
    return chemin == src or unquote(chemin) == unquote(src), ""


def resoudre(chemin, saut=0):
    """→ (statut final, fichier servi ou None, liste des redirections)."""
    if saut > 6:
        return "BOUCLE", None, []
    existe = fichier(chemin)
    for src, dst, statut, force in REGLES:
        ok, splat = correspond(src, chemin)
        if not ok:
            continue
        if not force and existe:
            break  # le fichier existe : règle non forcée ignorée (shadowing)
        cible = dst.replace(":splat", splat)
        if statut in (301, 302):
            st, f, red = resoudre(cible, saut + 1)
            return st, f, [f"{chemin} → {cible}"] + red
        if statut == 200:
            return 200, fichier(cible), []
        if statut == 404:
            return 404, fichier(cible), []
    return (200, existe, []) if existe else (404, None, [])


# ---------------------------------------------------------------- pages
PAGES_FR = sorted(f for f in glob.glob("*.html") if f != "404.html" and not f.startswith(("google", "openai-business-profile-")))  # fichiers de vérification exclus
PAGES_AR = sorted(f for f in glob.glob("ar/*.html") if f != "ar/404.html")


def url_de(f):
    if f == "index.html":
        return "/"
    if f == "ar/index.html":
        return "/ar/"
    return "/" + f[:-5]


ID = {}
for f in PAGES_FR + PAGES_AR + ["404.html", "ar/404.html"]:
    s = open(f, encoding="utf-8").read()
    ID[f] = set(re.findall(r'\sid=["\']?([^"\'\s>]+)', s))

prob = collections.defaultdict(set)


def signale(type_, detail, page):
    prob[(type_, detail)].add(page)


def est_ar(chemin):
    return chemin == "/ar" or chemin.startswith("/ar/")


for f in PAGES_FR + PAGES_AR + ["404.html", "ar/404.html"]:
    s = open(f, encoding="utf-8").read()
    base = DOM + url_de(f)
    page_ar = f.startswith("ar/")
    # sélecteur de langue : liens hreflang/lang vers l'autre version
    for m in re.finditer(r'<a\b[^>]*>', s):
        balise = m.group(0)
        h = re.search(r'href=(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', balise)
        if not h:
            continue
        href = next(x for x in h.groups() if x is not None)
        if not href or href.startswith(("tel:", "mailto:", "javascript:", "data:", "sms:", "whatsapp:")):
            continue
        absolu = urljoin(base, href)
        if not absolu.startswith(DOM):
            continue
        chemin, _, ancre = absolu[len(DOM):].partition("#")
        chemin = chemin.split("?")[0] or "/"
        if chemin.startswith(("/css/", "/js/", "/fonts/", "/assets/", "/images/", "/img/")) or re.search(
                r"\.(pdf|png|jpe?g|webp|svg|ico|xml|txt|css|js)$", chemin):
            if not os.path.isfile(unquote(chemin).lstrip("/")):
                signale("FICHIER ABSENT", chemin, f)
            continue
        st, cible, red = resoudre(chemin)
        if st != 200 or not cible:
            signale(f"LIEN EN {st}", href, f)
            continue
        if red:
            signale("LIEN REDIRIGÉ", f"{href} ({' ; '.join(red)})", f)
        if ancre and ancre not in ID.get(cible, set()):
            signale("ANCRE ABSENTE", f"{href}", f)
        selecteur = "hreflang" in balise or 'lang="' in balise or "lang-switch" in balise or "langue" in balise
        if selecteur and f not in ("404.html", "ar/404.html"):
            autre = (f[3:] if page_ar else "ar/" + f)
            if cible != autre:
                signale("SÉLECTEUR DE LANGUE", f"{href} → {cible} (attendu {autre})", f)
        if not selecteur and cible not in ("404.html", "ar/404.html"):
            if page_ar and not est_ar(chemin):
                signale("PAGE AR → PAGE FR", href, f)
            if not page_ar and est_ar(chemin):
                signale("PAGE FR → PAGE AR", href, f)

    if f in ("404.html", "ar/404.html"):
        continue
    # canonical et hreflang
    can = re.findall(r'<link rel="canonical" href="([^"]+)"', s)
    attendu = DOM + url_de(f)
    if can != [attendu]:
        signale("CANONICAL", f"{can} ≠ {attendu}", f)
    hl = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', s))
    fr = "/" if f in ("index.html", "ar/index.html") else url_de(f).replace("/ar/", "/")
    ar = "/ar/" if f in ("index.html", "ar/index.html") else "/ar" + fr
    att = {"fr": DOM + fr, "ar": DOM + ar, "x-default": DOM + fr}
    if hl != att:
        signale("HREFLANG", f"{hl}", f)
    for u in att.values():
        st, cible, red = resoudre(u[len(DOM):])
        if st != 200 or red:
            signale("HREFLANG NON SERVI EN 200", u, f)
    # og:url
    og = re.findall(r'<meta property="og:url" content="([^"]+)"', s)
    if og and og != [attendu]:
        signale("OG:URL", f"{og}", f)

# ---------------------------------------------------------------- sitemap
sm = open("sitemap.xml", encoding="utf-8").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
for u in locs:
    st, cible, red = resoudre(u[len(DOM):])
    if st != 200 or red:
        signale("SITEMAP NON SERVI EN 200", u, "sitemap.xml")
attendus = {DOM + url_de(f) for f in PAGES_FR + PAGES_AR}
for u in sorted(attendus - set(locs)):
    signale("ABSENT DU SITEMAP", u, "sitemap.xml")
for u in sorted(set(locs) - attendus):
    signale("SITEMAP : PAGE INCONNUE", u, "sitemap.xml")
for u, n in collections.Counter(locs).items():
    if n > 1:
        signale("SITEMAP : DOUBLON", u, "sitemap.xml")

# ---------------------------------------------------------------- règles de _redirects
for src, dst, statut, force in REGLES:
    if statut in (301, 302) and "*" not in src:
        st, cible, red = resoudre(dst)
        if st != 200:
            signale("REDIRECTION VERS UNE PAGE EN ERREUR", f"{src} → {dst} ({st})", "_redirects")
        elif red:
            signale("CHAÎNE DE REDIRECTIONS", f"{src} → {dst} → … ({' ; '.join(red)})", "_redirects")
# chaque page publiée : servie en 200 sans redirection, et sa variante .html redirigée en un seul saut
for f in PAGES_FR + PAGES_AR:
    u = url_de(f)
    st, cible, red = resoudre(u)
    if st != 200 or cible != f or red:
        signale("PAGE MAL SERVIE", f"{u} → {st} {cible} {red}", f)
    if u not in ("/", "/ar/"):
        st, cible, red = resoudre(u + ".html")
        if st != 200 or cible != f or len(red) != 1:
            signale("VARIANTE .html", f"{u}.html → {st} {cible} {red}", f)
# adresses inconnues
for essai, attendu in (("/ar/page-inexistante", "ar/404.html"), ("/page-inexistante", "404.html"),
                       ("/ar/page-inexistante.html", "ar/404.html"), ("/ar", None)):
    st, cible, red = resoudre(essai)
    if attendu and (st != 404 or cible != attendu):
        signale("ADRESSE INCONNUE", f"{essai} → {st} {cible} {red}", "_redirects")
    if attendu is None and (st != 200 or cible != "ar/index.html"):
        signale("ADRESSE /ar", f"{essai} → {st} {cible} {red}", "_redirects")

for (t, d), fs in sorted(prob.items()):
    print(f"{t} : {d}  ←  {len(fs)} page(s), ex. {sorted(fs)[:3]}")
print(f"Pages FR : {len(PAGES_FR)} · pages AR : {len(PAGES_AR)} · URL du sitemap : {len(locs)} · "
      f"règles : {len(REGLES)}")
print("Problèmes de liens/redirections :", len(prob))
sys.exit(1 if prob else 0)
