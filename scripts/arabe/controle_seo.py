#!/usr/bin/env python3
"""Contrôle SEO complet des pages FR et AR : balises Google, critères YMYL (santé), données structurées schema.org.

Balises Google : title / description (présence, longueur, unicité), robots, viewport, lang/dir, H1 unique,
  Open Graph et Twitter (cohérents avec title, description et canonical ; image existante, dimensions exactes),
  attributs alt et dimensions des images.
YMYL : auteur et relecteur médical (author, reviewedBy → la fiche du médecin), dates (publication, mise à jour,
  relecture) cohérentes avec la date visible et le sitemap, signature visible, références scientifiques,
  coordonnées, fiche médecin complète.
schema.org : JSON valide, @context, types connus, références @id résolues, url = canonical, inLanguage,
  fil d'Ariane (positions, URL servies), FAQ (questions/réponses non vides), images existantes,
  structure identique entre la page FR et sa version arabe.

Usage : python3 scripts/arabe/controle_seo.py [-v]
"""
import collections
import glob
import json
import os
import re
import struct
import sys
from html import unescape

DOM = "https://drbentahila-oncologue.ma"
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
VERBEUX = "-v" in sys.argv

PAGES_FR = sorted(f for f in glob.glob("*.html") if f != "404.html" and not f.startswith(("google", "openai-business-profile-")))  # fichiers de vérification exclus
PAGES_AR = sorted(f for f in glob.glob("ar/*.html") if f != "ar/404.html")
SITEMAP = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", open("sitemap.xml").read()))

TYPES_CONNUS = {
    "WebSite", "WebPage", "MedicalWebPage", "CollectionPage", "AboutPage", "ContactPage", "FAQPage", "ProfilePage",
    "BreadcrumbList", "ListItem", "Question", "Answer", "Person", "Physician", "Hospital", "MedicalClinic",
    "MedicalOrganization", "Organization", "PostalAddress", "GeoCoordinates", "OpeningHoursSpecification",
    "ImageObject", "MedicalCondition", "MedicalTherapy", "RadiationTherapy", "DrugClass", "Drug",
    "MedicalProcedure", "TherapeuticProcedure", "DiagnosticProcedure", "MedicalTest", "MedicalSignOrSymptom",
    "MedicalRiskFactor", "AnatomicalStructure", "AnatomicalSystem", "MedicalAudience", "Audience", "Article",
    "MedicalScholarlyArticle", "ScholarlyArticle", "CreativeWork", "Periodical", "MedicalGuideline",
    "MedicalSpecialty", "EducationalOccupationalCredential", "CollegeOrUniversity", "EducationalOrganization",
    "AggregateRating", "Review", "Rating", "ContactPoint", "Place", "City", "Country", "Language",
    "ItemList", "HowTo", "HowToStep", "DefinedTerm", "DefinedTermSet", "MonetaryAmount", "PriceSpecification",
    "Offer", "Service", "MedicalBusiness", "LocalBusiness", "SpeakableSpecification", "Thing", "MedicalEntity",
    "MedicalIndication", "DoseSchedule", "MedicalCode", "MedicalStudy", "Dataset", "Event", "Table",
    "Occupation", "MedicalContraindication", "PeopleAudience", "PatientAudience", "VirtualLocation",
    "MedicalCause", "SuperficialAnatomy", "MedicalSymptom", "PropertyValue", "MedicalDevice", "Substance", "HealthTopicContent", "WebPageElement",
}

prob = collections.defaultdict(set)
avert = collections.defaultdict(set)
AVERTISSEMENTS = ("TITLE TROP LONG", "DESCRIPTION : LONGUEUR", "YMYL : datePublished ABSENT")


def signale(type_, detail, page):
    if type_.startswith(AVERTISSEMENTS):
        avert[(type_, "")].add(page)
    else:
        prob[(type_, detail)].add(page)


def url_de(f):
    return DOM + {"index.html": "/", "ar/index.html": "/ar/"}.get(f, "/" + f[:-5])


def meta(s, cle):
    for m in re.finditer(r"<meta\b[^>]*>", s):
        b = m.group(0)
        if re.search(r'(?:name|property)=(?:"%s"|%s(?=[\s>]))' % (re.escape(cle), re.escape(cle)), b):
            c = re.search(r'content=(?:"([^"]*)"|([^\s>]+))', b)
            if c:
                return unescape(c.group(1) if c.group(1) is not None else c.group(2))
    return None


def dims_image(chemin):
    """(largeur, hauteur) d'un JPEG / PNG / WebP, sans dépendance."""
    try:
        d = open(chemin, "rb").read()
    except OSError:
        return None
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", d[16:24])
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        if d[12:16] == b"VP8X":
            return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
        if d[12:16] == b"VP8 ":
            return struct.unpack("<HH", d[26:30])[0] & 0x3FFF, struct.unpack("<HH", d[26:30])[1] & 0x3FFF
        return None
    if d[:2] == b"\xff\xd8":
        i = 2
        while i < len(d):
            if d[i] != 0xFF:
                i += 1
                continue
            m = d[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", d[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    return None


def fichier_url(u):
    if not u.startswith(DOM):
        return None
    return u[len(DOM):].split("?")[0].lstrip("/")


def noeuds(s):
    out = []
    for b in re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', s, re.S):
        try:
            d = json.loads(b)
        except json.JSONDecodeError as e:
            out.append(("ERREUR", str(e)))
            continue
        if isinstance(d, list):
            for x in d:
                out.extend(x.get("@graph", [x]))
        else:
            if d.get("@context") not in ("https://schema.org", "https://schema.org/", "http://schema.org"):
                out.append(("CONTEXTE", str(d.get("@context"))))
            out.extend(d.get("@graph", [d]))
    return out


def types(n):
    t = n.get("@type", [])
    return set(t if isinstance(t, list) else [t])


def parcourir(o, f):
    if isinstance(o, dict):
        f(o)
        for v in o.values():
            parcourir(v, f)
    elif isinstance(o, list):
        for v in o:
            parcourir(v, f)


def squelette(o, cle=""):
    """Structure d'un nœud (clés et types, sans textes) pour comparer FR et AR."""
    if isinstance(o, dict):
        return {k: squelette(v, k) for k, v in o.items() if k not in ("inLanguage",)}
    if isinstance(o, list):
        return [squelette(x, cle) for x in o] if cle in ("@type", "itemListElement", "mainEntity") else ["…"]
    return "…" if cle not in ("@type",) else o


titres, descriptions = collections.defaultdict(list), collections.defaultdict(list)
ids_site = set()
STRUCT = {}

for f in PAGES_FR + PAGES_AR:
    s = open(f, encoding="utf-8").read()
    for n in noeuds(s):
        if isinstance(n, dict) and "@id" in n:
            ids_site.add(n["@id"])

for f in PAGES_FR + PAGES_AR + ["404.html", "ar/404.html"]:
    s = open(f, encoding="utf-8").read()
    ar = f.startswith("ar/")
    head = s[:s.find("</head>")]
    can = url_de(f)
    erreur = f.endswith("404.html")

    # ------------------------------------------------------------ balises Google
    m = re.search(r"<title>([^<]*)</title>", head)
    titre = unescape(m.group(1)).strip() if m else ""
    desc = meta(head, "description") or ""
    robots = meta(head, "robots") or ""
    if erreur:
        if "noindex" not in robots:
            signale("404 INDEXABLE", robots, f)
        continue
    if not titre:
        signale("TITLE ABSENT", "", f)
    titres[titre].append(f)
    descriptions[desc].append(f)
    lim_t = 70 if ar else 65
    if len(titre) > lim_t:
        signale(f"TITLE TROP LONG (> {lim_t})", f"{len(titre)} car.", f)
    if len(titre) < 25:
        signale("TITLE TROP COURT", titre, f)
    if not 70 <= len(desc) <= 165:
        signale("DESCRIPTION : LONGUEUR", f"{len(desc)} car.", f)
    if "noindex" in robots or "nofollow" in robots or "index" not in robots:
        signale("ROBOTS", robots, f)
    if "width=device-width" not in (meta(head, "viewport") or ""):
        signale("VIEWPORT", "", f)
    if not re.search(r'<meta charset="?utf-8', head, re.I):
        signale("CHARSET", "", f)
    racine = re.search(r"<html\b[^>]*>", s).group(0)
    if ar and not (re.search(r'lang="?ar', racine) and re.search(r'dir="?rtl', racine)):
        signale("HTML LANG/DIR", racine, f)
    if not ar and not re.search(r'lang="?fr', racine):
        signale("HTML LANG", racine, f)
    if len(re.findall(r"<h1\b", s)) != 1:
        signale("H1 : NOMBRE", str(len(re.findall(r"<h1\b", s))), f)
    attendus = {
        "og:url": can, "og:title": titre, "og:description": desc, "twitter:title": titre,
        "twitter:description": desc, "og:locale": "ar_MA" if ar else "fr_MA",
        "og:locale:alternate": "fr_MA" if ar else "ar_MA", "twitter:card": "summary_large_image",
    }
    for cle, val in attendus.items():
        v = meta(head, cle)
        if not ar and cle in ("og:title", "og:description", "twitter:title", "twitter:description") and v:
            continue  # page FR : texte de partage propre admis
        if v != val:
            signale(f"{cle.upper()} ≠ attendu", f"{v!r}"[:80], f)
    if ar:
        for cle in ("og:title", "og:description", "twitter:title", "twitter:description", "description"):
            v = meta(head, cle) or ""
            if v and not re.search(r"[\u0600-\u06FF]", v):
                signale(f"{cle.upper()} NON ARABE", v[:60], f)
    if meta(head, "og:type") not in ("article", "website", "profile"):
        signale("OG:TYPE", str(meta(head, "og:type")), f)
    img = meta(head, "og:image")
    if not img:
        signale("OG:IMAGE ABSENTE", "", f)
    else:
        if meta(head, "twitter:image") != img:
            signale("TWITTER:IMAGE ≠ OG:IMAGE", "", f)
        p = fichier_url(img)
        if not p or not os.path.isfile(p):
            signale("OG:IMAGE : FICHIER ABSENT", img, f)
        else:
            d = dims_image(p)
            w, h = meta(head, "og:image:width"), meta(head, "og:image:height")
            if d and (str(d[0]), str(d[1])) != (w, h):
                signale("OG:IMAGE : DIMENSIONS", f"déclarées {w}×{h}, réelles {d[0]}×{d[1]} ({p})", f)
        if not meta(head, "og:image:alt"):
            signale("OG:IMAGE:ALT ABSENT", "", f)
        elif ar and not re.search(r"[\u0600-\u06FF]", meta(head, "og:image:alt")):
            signale("OG:IMAGE:ALT NON ARABE", meta(head, "og:image:alt")[:60], f)
    corps = s[s.find("<body"):]
    for im in re.findall(r"<img\b[^>]*>", corps):
        if not re.search(r'\salt=(?:"[^"]+"|[^\s">]+)', im) and 'aria-hidden' not in im and 'alt=""' not in im:
            signale("IMAGE SANS ALT", im[:90], f)
        if not re.search(r"\swidth=", im) or not re.search(r"\sheight=", im):
            signale("IMAGE SANS DIMENSIONS", re.search(r'src=("?[^"\s>]+)', im).group(1)[:60], f)
        src = re.search(r'src="?([^"\s>]+)', im).group(1)
        if src.startswith("/") and not os.path.isfile(src.lstrip("/").split("?")[0]):
            signale("IMAGE : FICHIER ABSENT", src, f)
    if ar and re.search(r"\salt=\"[^\"]*[A-Za-zÀ-ÿ]{4,}[^\"]*\"", corps):
        for a in re.findall(r'\salt="([^"]*)"', corps):
            if re.search(r"[À-ÿ]|\b(?:le|la|les|de|du|des|et|pour)\b", a) and not re.search(r"[؀-ۿ]", a):
                signale("ALT EN FRANÇAIS (page AR)", a[:60], f)

    # ------------------------------------------------------------ schema.org
    ns = noeuds(s)
    for n in ns:
        if isinstance(n, tuple):
            signale(f"JSON-LD {n[0]}", n[1], f)
    ns = [n for n in ns if isinstance(n, dict)]
    ids_page = {n["@id"] for n in ns if "@id" in n}
    for n in ns:
        def verifier(o):
            for t in types(o):
                if t and t not in TYPES_CONNUS:
                    signale("TYPE SCHEMA INCONNU", t, f)
            if set(o) == {"@id"} and o["@id"] not in ids_page and o["@id"] not in ids_site:
                signale("@id NON RÉSOLU", o["@id"], f)
            for k in ("url", "item", "image", "contentUrl", "logo"):
                v = o.get(k)
                for u in (v if isinstance(v, list) else [v]):
                    if isinstance(u, str) and u.startswith(DOM):
                        p = fichier_url(u)
                        cible = p if (p and "." in os.path.basename(p)) else None
                        if cible and not os.path.isfile(cible):
                            signale(f"SCHEMA {k} : FICHIER ABSENT", u, f)
                        elif not cible:
                            pg = {"": "index.html", "ar/": "ar/index.html"}.get(p, (p.split("#")[0] + ".html"))
                            if not os.path.isfile(pg):
                                signale(f"SCHEMA {k} : PAGE ABSENTE", u, f)
            for k in ("datePublished", "dateModified", "lastReviewed", "dateCreated"):
                if k in o and not re.fullmatch(r"\d{4}(-\d{2}-\d{2}(T[\d:+\-Z.]+)?)?", str(o[k])):
                    signale("DATE MAL FORMÉE", f"{k}={o[k]}", f)
        parcourir(n, verifier)

    page = [n for n in ns if types(n) & {"WebPage", "MedicalWebPage", "CollectionPage", "AboutPage", "ContactPage",
                                         "ProfilePage"}]
    if len(page) != 1:
        signale("NŒUD WEBPAGE : NOMBRE", str(len(page)), f)
    else:
        p = page[0]
        if p.get("url") != can:
            signale("SCHEMA URL ≠ CANONICAL", str(p.get("url")), f)
        if p.get("@id") != can + "#webpage":
            signale("SCHEMA @id WEBPAGE", str(p.get("@id")), f)
        if p.get("inLanguage") != ("ar-MA" if ar else "fr-MA"):
            signale("SCHEMA inLanguage", str(p.get("inLanguage")), f)
        nom_egal, desc_egale = p.get("name") == titre, (p.get("description") or "") == desc
        # YMYL
        auteur = p.get("author", {})
        if (auteur.get("@id") if isinstance(auteur, dict) else None) != DOM + "/#person":
            signale("YMYL : AUTHOR ≠ MÉDECIN", str(auteur)[:60], f)
        rel = p.get("reviewedBy", {})
        if "MedicalWebPage" in types(p) and (rel.get("@id") if isinstance(rel, dict) else None) != DOM + "/#person":
            signale("YMYL : reviewedBy ABSENT", "", f)
        for k in ("datePublished", "dateModified"):
            if k not in p:
                signale(f"YMYL : {k} ABSENT", "", f)
        if "MedicalWebPage" in types(p) and "lastReviewed" not in p:
            signale("YMYL : lastReviewed ABSENT", "", f)
        dm, dp = p.get("dateModified", ""), p.get("datePublished", "")
        if dp and dm and dp[:10] > dm[:10]:
            signale("YMYL : datePublished > dateModified", f"{dp} > {dm}", f)
        if p.get("lastReviewed") and dm and p["lastReviewed"][:10] != dm[:10]:
            signale("YMYL : lastReviewed ≠ dateModified", f"{p['lastReviewed']} / {dm}", f)
        if can in SITEMAP and dm and SITEMAP[can][:10] != dm[:10]:
            signale("SITEMAP lastmod ≠ dateModified", f"{SITEMAP[can]} / {dm}", f)
        if "breadcrumb" not in p and f not in ("index.html", "ar/index.html"):
            signale("SCHEMA : breadcrumb non relié", "", f)
        if "isPartOf" not in p:
            signale("SCHEMA : isPartOf ABSENT", "", f)
    # fil d'Ariane
    for b in (n for n in ns if "BreadcrumbList" in types(n)):
        el = b.get("itemListElement", [])
        if [e.get("position") for e in el] != list(range(1, len(el) + 1)):
            signale("BREADCRUMB : POSITIONS", "", f)
        if el and el[-1].get("item") != can:
            signale("BREADCRUMB : DERNIER ≠ PAGE", str(el[-1].get("item")), f)
        if el and el[0].get("item") != DOM + ("/ar/" if ar else "/"):
            signale("BREADCRUMB : ACCUEIL", str(el[0].get("item")), f)
        for e in el:
            if not e.get("name"):
                signale("BREADCRUMB : NOM VIDE", "", f)
            if ar and e.get("item", "").startswith(DOM) and not e["item"].startswith(DOM + "/ar/"):
                signale("BREADCRUMB AR → PAGE FR", e["item"], f)
    # FAQ
    for q in (n for n in ns if "FAQPage" in types(n)):
        for e in q.get("mainEntity", []):
            if "Question" not in types(e) or not e.get("name") or not (e.get("acceptedAnswer") or {}).get("text"):
                signale("FAQ : QUESTION INCOMPLÈTE", str(e.get("name"))[:50], f)
    # fiche médecin
    for pers in (n for n in ns if n.get("@id") == DOM + "/#person" and len(n) > 2):
        for k in ("name", "jobTitle", "image", "sameAs", "affiliation", "url"):
            if k not in pers:
                signale(f"YMYL : FICHE MÉDECIN SANS {k}", "", f)
        if ar and not re.search(r"[؀-ۿ]", str(pers.get("name", "")) + str(pers.get("alternateName", ""))):
            signale("FICHE MÉDECIN : PAS DE NOM ARABE", "", f)
    # YMYL visible
    if not erreur and f not in ("contact.html", "ar/contact.html", "mentions-legales.html", "ar/mentions-legales.html",
                                "politique-confidentialite.html", "ar/politique-confidentialite.html",
                                "politique-cookies.html", "ar/politique-cookies.html"):
        if "+212" not in corps and "tel:" not in corps:
            signale("YMYL : PAS DE COORDONNÉES", "", f)
    if "class=ft-avert" not in corps:
        signale("YMYL : MENTION MÉDICALE ABSENTE DU PIED DE PAGE", "", f)
    STRUCT[f] = {
        "types": sorted(t for n in ns for t in types(n)),
        "page": {k: squelette(v, k) for k, v in (page[0].items() if len(page) == 1 else [])},
        "citations": len(page[0].get("citation", [])) if len(page) == 1 and isinstance(page[0].get("citation"), list)
        else (1 if len(page) == 1 and page[0].get("citation") else 0),
        "faq": sum(len(n.get("mainEntity", [])) for n in ns if "FAQPage" in types(n)),
        "signature": bool(re.search(r"Rédigé par|Par le Dr|بقلم", corps)),
        "maj": bool(re.search(r"(Mis à jour|Dernière mise à jour|آخر تحديث)", corps)),
        "refs": bool(re.search(r"Références|المراجع|Sources|المصادر", corps)),
        "dm": page[0].get("dateModified", "") if len(page) == 1 else "",
        "nom_egal": nom_egal if len(page) == 1 else None,
        "desc_egale": desc_egale if len(page) == 1 else None,
    }

# ------------------------------------------------------------ unicité
for t, fs in titres.items():
    if len(fs) > 1:
        signale("TITLE EN DOUBLE", t[:70], ", ".join(fs))
for d, fs in descriptions.items():
    if len(fs) > 1 and d:
        signale("DESCRIPTION EN DOUBLE", d[:70], ", ".join(fs))

# ------------------------------------------------------------ FR ↔ AR
for fr in PAGES_FR:
    ar = "ar/" + fr
    if ar not in STRUCT or fr not in STRUCT:
        continue
    a, b = STRUCT[fr], STRUCT[ar]
    if a["types"] != b["types"]:
        manq = sorted((collections.Counter(a["types"]) - collections.Counter(b["types"])).elements())
        plus = sorted((collections.Counter(b["types"]) - collections.Counter(a["types"])).elements())
        signale("TYPES SCHEMA FR ≠ AR", f"manque en AR {manq} · en plus {plus}", ar)
    ka, kb = set(a["page"]), set(b["page"])
    if ka != kb:
        signale("PROPRIÉTÉS WEBPAGE FR ≠ AR", f"manque en AR {sorted(ka - kb)} · en plus {sorted(kb - ka)}", ar)
    if a["citations"] != b["citations"]:
        signale("CITATIONS FR ≠ AR", f"{a['citations']} / {b['citations']}", ar)
    if a["faq"] != b["faq"] and fr != "ganglion-gonfle-cancer-casablanca.html":
        signale("FAQ FR ≠ AR", f"{a['faq']} / {b['faq']}", ar)
    if a["nom_egal"] and not b["nom_egal"]:
        signale("SCHEMA name ≠ TITLE (en FR, égal)", "", ar)
    if a["desc_egale"] and not b["desc_egale"]:
        signale("SCHEMA description ≠ META (en FR, égale)", "", ar)
    for k, nom in (("signature", "SIGNATURE VISIBLE"), ("maj", "DATE VISIBLE"), ("refs", "RÉFÉRENCES VISIBLES")):
        if a[k] and not b[k]:
            signale(f"YMYL : {nom} EN FR, PAS EN AR", "", ar)
        if b[k] and not a[k]:
            signale(f"YMYL : {nom} EN AR, PAS EN FR", "", fr)

for (t, d), fs in sorted(prob.items()):
    ex = sorted(fs)
    print(f"{t} : {d}  ←  {len(fs)} page(s){', ex. ' + str(ex[:3]) if not VERBEUX else ': ' + str(ex)}")
for (t, d), fs in sorted(avert.items()):
    print(f"(avertissement) {t}  ←  {len(fs)} page(s)" + (": " + str(sorted(fs)) if VERBEUX else ""))
print(f"Pages contrôlées : {len(PAGES_FR)} FR + {len(PAGES_AR)} AR")
print("Problèmes SEO / YMYL / schema.org :", len(prob))
sys.exit(1 if prob else 0)
