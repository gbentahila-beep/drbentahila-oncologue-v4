"""Contrôles d'une page après modification des données structurées.

Usage : python3 scripts/seo/verifier_page.py page.html [reference_git]
Compare avec la version du commit de référence (HEAD par défaut) : le texte visible doit être identique.
"""
import json
import re
import subprocess
import sys

from bs4 import BeautifulSoup

sys.path.insert(0, "scripts/design")
from outils_pages import texte  # noqa: E402

SITE = "https://drbentahila-oncologue.ma"


def visible(h):
    s = BeautifulSoup(h, "lxml")
    for t in s(["script", "style", "head"]):
        t.decompose()
    return re.sub(r"\s+", " ", s.get_text(" ")).strip()


def faq_visible(s):
    secs = [x for x in s.find_all("section") if x.find("h2") and x.find("h2").get("id") == "faq"]
    if not secs:
        secs = [x for x in s.find_all("section") if x.find("h2") and "vos questions" in x.find("h2").get_text().lower()]
    if not secs and s.find("h2", id="consultation"):  # page FAQ : toutes les questions de la page
        return [(texte("".join(map(str, d.summary.contents))), texte("".join(map(str, d.find(class_="acc-body").contents))))
                for d in s.select("main details.acc-it")]
    for sec in secs:
        return [(texte("".join(map(str, d.summary.contents))), texte("".join(map(str, d.find(class_="acc-body").contents))))
                for d in sec.select("details.acc-it")]
    return []


def proche(a, b):
    """Question identique ; réponse identique, au libellé de lien final près."""
    return a[0] == b[0] and (a[1] == b[1] or (a[1].startswith(b[1]) and len(a[1]) - len(b[1]) < 60))


def verifier(f, ref="HEAD"):
    h = open(f, encoding="utf-8").read()
    ancien = subprocess.run(["git", "show", f"{ref}:{f}"], capture_output=True, text=True).stdout
    s = BeautifulSoup(h, "lxml")
    err = []
    scripts = s.find_all("script", type="application/ld+json")
    if len(scripts) != 1:
        err.append(f"{len(scripts)} blocs JSON-LD")
    d = json.loads(scripts[0].string)
    g = d["@graph"]
    brut = scripts[0].string
    c = s.find("link", rel="canonical")["href"]
    if re.search(r'oncologue\.ma/[^"#]*\.html', brut):
        err.append("URL .html dans le JSON-LD")
    for mot in ("reviewCount", "aggregateRating", "priceRange", "paymentAccepted", "openingHours", "currenciesAccepted"):
        if mot in brut:
            err.append(f"{mot} présent")
    # Horaires (p58) : seulement le 9 h – 17 h du médecin, affiché sur les pages de la fiche complète.
    if "openingHours" in brut:
        err.remove("openingHours présent")
        txt_page = s.get_text(" ").replace("\xa0", " ")
        if '"opens":"09:00","closes":"17:00"' not in brut or not ("9 h" in txt_page or "9 صباحًا" in txt_page):
            err.append("horaires des données structurées absents de la page")
    og = s.find("meta", attrs={"property": "og:url"})
    if og and og["content"] != c:
        err.append(f"og:url {og['content']} != canonical {c}")
    page = next((n for n in g if n.get("@id") == c + "#webpage"), None)
    if not page:
        err.append("nœud page absent")
    else:
        if page.get("url") != c:
            err.append("url page != canonical")
        if page.get("description") != s.find("meta", attrs={"name": "description"})["content"]:
            err.append("description != meta description")
        if page.get("name") != texte(str(s.find("h1"))):
            err.append("name != H1")
    ids = [n["@id"] for n in g if "@id" in n]
    if len(ids) != len(set(ids)):
        err.append("@id en double")
    # FAQ
    fv = faq_visible(s)
    fj = [n for n in g if n.get("@type") == "FAQPage"] + [n for n in g if n.get("@type") == "FAQPage" and False]
    fj = fj[0]["mainEntity"] if fj else (page.get("mainEntity") if page and page.get("@type") == "FAQPage" else [])
    fj = [(texte(q["name"]), texte(q["acceptedAnswer"]["text"])) for q in (fj or [])]
    if fv or fj:
        if len(fv) != len(fj) or not all(proche(a, b) for a, b in zip(fv, fj)):
            err.append(f"FAQ visible ({len(fv)}) != FAQ JSON-LD ({len(fj)})")
    # Fil d'Ariane
    nav = s.find("nav", class_="breadcrumb")
    bl = next((n for n in g if n.get("@type") == "BreadcrumbList"), None)
    if nav:
        noms = [texte(str(a)) for a in nav.find_all("a")] + [texte(str(nav)).split("›")[-1].strip()]
        if not bl or [i["name"] for i in bl["itemListElement"]] != noms:
            err.append("fil d'Ariane JSON-LD != visible")
        if nav.find("a", href="index"):
            err.append('lien "index" restant')
    # Texte visible inchangé
    if ancien and visible(ancien) != visible(h):
        err.append("TEXTE VISIBLE MODIFIÉ")
    print(("OK   " if not err else "ERR  ") + f + ("" if not err else " : " + " ; ".join(err)))
    return not err


if __name__ == "__main__":
    ok = all([verifier(f, sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].endswith(".html") else "HEAD")
              for f in sys.argv[1:] if f.endswith(".html")])
    sys.exit(0 if ok else 1)
