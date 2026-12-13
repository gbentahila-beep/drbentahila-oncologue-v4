#!/usr/bin/env python3
"""Audit de toutes les pages arabes : en-tête, hreflang, données structurées, fil d'Ariane,
FAQ, traduction visible, attributs, liens, sitemap, redirections, bouton de langue.

Usage : python3 scripts/arabe/audit.py   (code de sortie 1 s'il reste des problèmes)
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from langue import PAGES_AR  # noqa: E402

SITE = "https://drbentahila-oncologue.ma"
AR = re.compile(r"[؀-ۿ]")
FR_MOT = re.compile(r"[A-Za-zÀ-ÿ]{4,}")
# Mots latins admis dans un texte sans arabe (sigles, marques, noms propres)
SIGLES = {"IMRT", "VMAT", "IGRT", "SBRT", "CNSS", "CNOPS", "ESTRO", "ESMO", "NCCN", "Google", "WhatsApp", "PSA", "HDR",
          "LDR", "SABR", "Image-Guided Radiation Therapy", "TG-104", "TG-179", "PORTEC-2", "The Lancet", "RECORAD",
          # noms propres : réseaux sociaux, e-mail, nom de langue, assureurs, revues, sociétés savantes
          "Facebook", "Instagram", "YouTube", "secretariat.drbentahila@gmail.com", "exemple@gmail.com", "Français",
          "Wafa Assurance", "Sanlam", "OMFAM", "MUPRAS", "MODEP", "MGPAP", "MAMDA-MCMA", "CMIM", "AtlantaSanad",
          "Allianz Maroc", "AXA Assurance Maroc", "SSRO", "SFjRO", "AERIO", "NICE", "ESPEN", "Neuro-Oncology",
          "Cancer Medicine", "Frontiers in Oncology, 2022", "French Journal of Urology, 2024",
          "European Urology Oncology, 2024", "Cancers (Basel), 2022", "American Journal of Clinical Oncology, 2024",
          "— Suspected cancer: recognition and referral.",
          # traductions voulues du mot « الولسيس » (recherches « بالفرنسية », « بالانجليزي »), page ganglion
          "ganglions lymphatiques", "adénopathie", "lymph nodes", "swollen lymph nodes"}
probs = {}
# Écarts voulus : la page ganglion arabe a 2 questions de plus (recherches en darija sur « الولسيس »)
FAQ_EN_PLUS = {"ganglion-gonfle-cancer-casablanca": 2,
               "radiotherapie-ou-se-faire-traiter-casablanca": 2}  # recherches locales en arabe (p57)


def pb(slug, msg):
    probs.setdefault(slug, []).append(msg)


def latin_seul(t):
    t = html.unescape(t).strip()
    return bool(t and FR_MOT.search(t) and not AR.search(t))


def jsonld(c):
    out = []
    for b in re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', c, re.S):
        try:
            d = json.loads(b)
        except ValueError as e:
            out.append({"__erreur__": str(e)})
            continue
        out += d.get("@graph", [d])
    return out


def chaines(o, chemin=""):
    if isinstance(o, str):
        yield chemin, o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("@id", "@type", "@context", "url", "item", "image", "logo", "sameAs", "contentUrl", "telephone",
                         "email", "inLanguage", "audienceType", "priceCurrency", "dateModified", "datePublished",
                         "lastReviewed", "alternateName"):
                yield from chaines(v, f"{chemin}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from chaines(v, f"{chemin}[{i}]")


def visibles(c):
    c = re.sub(r"<(script|style)\b.*?</\1>", "", c, flags=re.S)
    c = re.sub(r"<blockquote dir=ltr lang=fr>.*?</blockquote>", "", c, flags=re.S)  # avis Google d'origine
    c = re.sub(r"<bdi>[^<]*</bdi>|<em dir=ltr>[^<]*</em>", "", c)
    c = re.sub(r'<a class=lang-sw[^>]*>.*?</a>', "", c, flags=re.S)  # bouton « FR »
    return [html.unescape(t).strip() for t in re.findall(r">([^<>]+)<", c)]


redirs = open("_redirects", encoding="utf-8").read()
sitemap = open("sitemap.xml", encoding="utf-8").read()
slugs_fr = {f[:-5] for f in os.listdir(".") if f.endswith(".html")}

for slug in PAGES_AR:
    p = "ar/index.html" if slug == "index" else f"ar/{slug}.html"
    fr_p = "index.html" if slug == "index" else f"{slug}.html"
    url = f"{SITE}/ar/" if slug == "index" else f"{SITE}/ar/{slug}"
    url_fr = f"{SITE}/" if slug == "index" else f"{SITE}/{slug}"
    if not os.path.exists(p):
        pb(slug, "fichier arabe absent")
        continue
    c = open(p, encoding="utf-8").read()
    fr = open(fr_p, encoding="utf-8").read()
    head = c[:c.index("<body")]

    # 1. En-tête
    if "<html dir=rtl lang=ar>" not in c[:200]:
        pb(slug, "balise <html> sans dir=rtl lang=ar")
    titre = re.search(r"<title>(.*?)</title>", head, re.S).group(1)
    if not AR.search(titre):
        pb(slug, f"titre non arabe : {titre}")
    for nom in ("description", "og:title", "og:description", "twitter:title", "twitter:description"):
        m = re.search(rf'<meta content=("[^"]*"|[^ >]+) (?:name|property)={re.escape(nom)}>', head)
        if not m:
            pb(slug, f"meta {nom} absente")
        elif not AR.search(m.group(1)):
            pb(slug, f"meta {nom} non arabe : {m.group(1)[:60]}")
    m = re.search(r'<meta content="?([^" >]+)"? property=og:image:alt>', head)
    m = re.search(r'<meta content=("[^"]*"|[^ >]+) property=og:image:alt>', head)
    if m and not AR.search(m.group(1)):
        pb(slug, f"og:image:alt non arabe : {m.group(1)[:60]}")
    if not re.search(rf"<meta content={re.escape(url)} property=og:url>", head):
        pb(slug, "og:url ne pointe pas vers la page arabe")
    if "<meta content=ar_MA property=og:locale>" not in head:
        pb(slug, "og:locale différent de ar_MA")
    if f'<link rel="canonical" href="{url}">' not in head:
        pb(slug, "canonical absente ou fausse")

    # 2. hreflang (des deux côtés)
    for lang, u in (("fr", url_fr), ("ar", url), ("x-default", url_fr)):
        if f'hreflang="{lang}" href="{u}"' not in head:
            pb(slug, f"hreflang {lang} absent ou faux")
    if f'hreflang="ar" href="{url}"' not in fr[:fr.index("<body")]:
        pb(slug, "page française sans hreflang ar")

    # 3. Bouton de langue
    if not re.search(rf'<a class=lang-sw dir=ltr href={re.escape(url_fr[len(SITE):])} hreflang=fr', c):
        pb(slug, "bouton FR absent ou mauvaise cible")
    cible_ar = url[len(SITE):]
    if not re.search(rf'href={re.escape(cible_ar)}[ >][^>]*hreflang=ar', fr):
        pb(slug, "bouton عربي absent de la page française ou mauvaise cible")

    # 4. Données structurées
    noeuds = jsonld(c)
    for n in noeuds:
        if "__erreur__" in n:
            pb(slug, f"JSON-LD invalide : {n['__erreur__']}")
    brut = json.dumps(noeuds, ensure_ascii=False)
    if slug != "index" and f"{SITE}/{slug}#" in brut:
        pb(slug, "JSON-LD : @id français restant")
    for n in noeuds:
        i = str(n.get("@id", ""))
        propre = i.startswith(url) or (slug == "index" and i.startswith(f"{SITE}/ar/"))
        if not propre:
            continue  # nœuds communs du site (médecin, hôpitaux, site web)
        if "inLanguage" in n and n["inLanguage"] != "ar-MA":
            pb(slug, f"JSON-LD {n.get('@type')} inLanguage={n['inLanguage']}")
        if n.get("url") and n["url"] != url and "#" not in n["url"]:
            pb(slug, f"JSON-LD {n.get('@type')} url={n['url']}")
        for chemin, v in chaines(n):
            if latin_seul(v) and v.strip() not in SIGLES and not v.startswith("https://"):
                pb(slug, f"JSON-LD {n.get('@type')}{chemin} en français : {v[:70]}")
    webpage = [n for n in noeuds if str(n.get("@id", "")).endswith("#webpage")]
    if webpage and not AR.search(webpage[0].get("name", "")):
        pb(slug, "JSON-LD webpage.name non arabe")

    # 5. Fil d'Ariane visible ↔ données structurées
    bc = [n for n in noeuds if n.get("@type") == "BreadcrumbList"]
    nav = re.search(r'<nav class="?breadcrumb"?[^>]*>(.*?)</nav>', c, re.S)
    if slug != "index":
        if not bc:
            pb(slug, "BreadcrumbList absente")
        if not nav and re.search(r'<nav class="?breadcrumb', fr):
            pb(slug, "fil d'Ariane visible absent")
    if bc and nav:
        items = bc[0]["itemListElement"]
        noms = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
                for x in re.split(r"\s*›\s*", nav.group(1))]
        liens = re.findall(r'href="?([^" >]+)', nav.group(1))
        if [i["name"] for i in items] != noms:
            pb(slug, f"fil d'Ariane : visible {noms} ≠ données {[i['name'] for i in items]}")
        for it, lien in zip(items, liens):
            if it.get("item") != SITE + lien:
                pb(slug, f"fil d'Ariane : lien visible {lien} ≠ item {it.get('item')}")
        if items[-1].get("item") not in (url, None):
            pb(slug, f"fil d'Ariane : dernier item {items[-1].get('item')}")
        for it in items:
            if not AR.search(it["name"]):
                pb(slug, f"fil d'Ariane : nom non arabe {it['name']}")
            u = it.get("item", "")
            b = u[len(SITE) + 1:]
            if u and not b.startswith("ar/") and (b or "index") in PAGES_AR:
                pb(slug, f"fil d'Ariane : {u} devrait pointer vers /ar/")

    # 6. FAQ : données ↔ page
    faq = [n for n in noeuds if n.get("@type") == "FAQPage"]
    faq_fr = [n for n in jsonld(fr) if n.get("@type") == "FAQPage"]
    if faq_fr and not faq:
        pb(slug, "FAQPage absente (présente en français)")
    if faq:
        q = faq[0]["mainEntity"]
        if faq_fr and len(q) != len(faq_fr[0]["mainEntity"]) + FAQ_EN_PLUS.get(slug, 0):
            pb(slug, f"FAQ : {len(q)} questions en arabe, {len(faq_fr[0]['mainEntity'])} en français")
        visibles_q = {html.unescape(re.sub(r"<[^>]+>", "", s)).strip() for s in re.findall(r"<summary[^>]*>(.*?)</summary>", c, re.S)}
        for x in q:
            if x["name"].strip() not in visibles_q:
                pb(slug, f"FAQ : question absente de la page : {x['name'][:50]}")

    # 7. Texte visible et attributs
    corps = c[c.index("<body"):]
    reste = [t for t in visibles(corps) if latin_seul(t) and t not in SIGLES and not re.fullmatch(r"[\d\s+().,/:–-]+", t)]
    for t in sorted(set(reste)):
        pb(slug, f"texte visible en français : {t[:70]}")
    for a, v in re.findall(r'\b(aria-label|title|alt|placeholder|data-label)=("[^"]*"|[^ >]+)', corps):
        v = v.strip('"')
        if latin_seul(v) and v not in SIGLES and not v.startswith("+212") and v not in ("prev", "next"):
            pb(slug, f"attribut {a} en français : {v[:60]}")

    # 8. Nom du médecin, numéro, bidi
    if re.search(r"(?<![\u0600-\u06FF])ريتا(?![\u0600-\u06FF])", c):  # « موريتانيا » contient « ريتا »
        pb(slug, "« ريتا » trouvé (le nom arabe est غيثة)")
    if re.search(r"و[A-Za-z]", re.sub(r"<[^>]+>", " ", corps)):
        for m in re.finditer(r"\S*و[A-Za-z]\S*", re.sub(r"<[^>]+>", " ", corps)):
            pb(slug, f"bidi : latin collé à « و » : {m.group(0)[:40]}")
    for m in re.finditer(r">([^<]*\+212[^<]*)<", corps):
        a = corps[corps.rfind("<a", 0, m.start()):m.start() + 1]  # lien englobant (tel:)
        if "dir=ltr" not in corps[m.start() - 15:m.start()] and "dir=ltr" not in a[:80] and "\u200e" not in m.group(1):
            pb(slug, f"numéro sans dir=ltr : {m.group(1)[:30]}")

    # 9. Liens internes du contenu
    main = c[c.index("<main"):c.index("</main>")] if "<main" in c else ""
    for h in re.findall(r'href="?(/[a-z0-9][a-z0-9-]*)(?:#[\w-]+)?["\s>]', main):
        b = h[1:]
        if b in PAGES_AR and b != "ar":
            pb(slug, f"lien vers la version française alors que /ar/{b} existe")
        elif not b.startswith("ar") and b not in slugs_fr:
            pb(slug, f"lien interne inconnu : {h}")
    if re.search(r'(?:href|src|srcset)="?(?!/|https?:|tel:|mailto:|#|data:)[a-z0-9]', main):
        pb(slug, "chemin relatif dans le contenu")

    # 10. Sitemap et redirections
    if f"<loc>{url}</loc>" not in sitemap:
        pb(slug, "absente du sitemap")
    else:
        bloc = sitemap.split(f"<loc>{url}</loc>")[1].split("</url>")[0]
        for lang, u in (("fr", url_fr), ("ar", url), ("x-default", url_fr)):
            if f'hreflang="{lang}" href="{u}"' not in bloc:
                pb(slug, f"sitemap : alternate {lang} absent")
    if slug != "index":
        if not re.search(rf"^/ar/{slug}\s+/ar/{slug}\.html\s+200$", redirs, re.M):
            pb(slug, "redirection 200 /ar/slug absente")
        if not re.search(rf"^/ar/{slug}\.html\s+/ar/{slug}\s+301!$", redirs, re.M):
            pb(slug, "redirection 301! .html absente")
    for m in re.finditer(rf"^(/ar-\S+)\s+/{slug}\s+301", redirs, re.M):
        pb(slug, f"ancienne URL arabe {m.group(1)} redirige vers la page française")

for slug, l in probs.items():
    print(f"== {slug} ({len(l)})")
    for x in l:
        print("  -", x)
print(f"\n{len(PAGES_AR)} pages auditées, {sum(map(len, probs.values()))} problème(s) sur {len(probs)} page(s)")
sys.exit(1 if probs else 0)
