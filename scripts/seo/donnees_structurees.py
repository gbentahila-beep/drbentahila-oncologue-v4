"""Normalise les données structurées (JSON-LD) d'UNE page, et affiche un rapport à relire.

Usage : python3 scripts/seo/donnees_structurees.py page.html [--ecrire]
Sans --ecrire : n'écrit rien, affiche seulement le nouveau JSON-LD et les contrôles.

Principes :
- un seul bloc JSON-LD par page (@graph), URL canoniques (sans .html) ;
- page (MedicalWebPage, CollectionPage, ProfilePage, ContactPage, WebPage) + fil d'Ariane
  identique au fil d'Ariane visible + sujet de la page + FAQ (inchangée, identique à la FAQ visible) ;
- auteur et relecteur = la même personne (#person), décrite de façon identique sur toutes les pages ;
- la fiche complète (Physician, hôpitaux avec adresses) seulement sur l'accueil, le parcours et le contact ;
- rien qui ne soit visible sur la page (pas de note d'avis, pas de prix ni de règlement) ;
  les horaires de consultation (lundi au vendredi, 9 h – 17 h) sont affichés sur les pages de la fiche complète.
"""
import json
import re
import sys

from bs4 import BeautifulSoup

sys.path.insert(0, "scripts/design")
from outils_pages import texte  # noqa: E402

SITE = "https://drbentahila-oncologue.ma"
CTX = "https://schema.org"

CHEIKH = {
    "@type": "Hospital",
    "@id": SITE + "/#hopital-cheikh-khalifa",
    "name": "Hôpital Universitaire International Cheikh Khalifa Ibn Zaid",
    "address": {"@type": "PostalAddress",
                "streetAddress": "Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani",
                "addressLocality": "Casablanca", "addressRegion": "Casablanca-Settat", "addressCountry": "MA"},
}
GENERAL = {
    "@type": "Hospital",
    "@id": SITE + "/#hopital-general",
    "name": "Hôpital Général de Casablanca",
    "address": {"@type": "PostalAddress",
                "streetAddress": "Boulevard du Maghreb Arabe, Sidi Bernoussi",
                "addressLocality": "Casablanca", "addressRegion": "Casablanca-Settat", "addressCountry": "MA"},
    "hasMap": "https://maps.app.goo.gl/Lnyy2DgucrrvQGXc9",
}
# Fiche Google Business Profile du Dr Bentahila
FICHE_GOOGLE = "https://maps.app.goo.gl/LGBbvrUUi8fF3rHH6"
SAME_AS = [
    "https://orcid.org/0000-0003-3787-5962",
    "https://scholar.google.com/citations?user=GbdafR4AAAAJ",
    "https://www.facebook.com/people/Dr-Bentahila-Rita-Oncologue-Radiothérapeute/61575437323312/",
    "https://www.instagram.com/dr.ritabentahila.oncologie/",
    "https://youtube.com/@drritabentahila",
    FICHE_GOOGLE,
]
PERSONNE = {
    "@type": "Person",
    "@id": SITE + "/#person",
    "name": "Dr Rita Bentahila",
    "alternateName": ["Dr Ghita Bentahila", "د. غيثة بنتهيلة"],
    "honorificPrefix": "Dr",
    "jobTitle": "Oncologue radiothérapeute",
    "url": SITE + "/a-propos-casablanca",
    "image": SITE + "/dr-rita-bentahila.jpg",
    "affiliation": [{"@id": CHEIKH["@id"]}, {"@id": GENERAL["@id"]}],
    "sameAs": SAME_AS,
}
# Version complète (accueil, parcours, contact) : uniquement des éléments du parcours visible.
PERSONNE_COMPLETE = dict(PERSONNE, **{
    "description": ("Oncologue radiothérapeute à Casablanca (Hôpital Universitaire International Cheikh Khalifa "
                    "Ibn Zaid et Hôpital Général de Casablanca). Docteur en médecine et DES d'oncologie-radiothérapie "
                    "de Sorbonne Université ; internat à Gustave Roussy, à l'Institut Curie, à l'HEGP, à Saint-Louis, "
                    "à la Pitié-Salpêtrière et au CHUV (Lausanne) ; médecin à l'Institut Bergonié (Bordeaux)."),
    "knowsLanguage": ["fr", "ar", "en"],
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Sorbonne Université"},
                 {"@type": "CollegeOrUniversity", "name": "Université de Tours"}],
    "hasCredential": [
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
         "name": "Docteur en médecine", "dateCreated": "2022"},
        {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
         "name": "Diplôme d'études spécialisées (DES) d'oncologie-radiothérapie", "dateCreated": "2023",
         "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Sorbonne Université"}},
    ],
    "memberOf": [
        {"@type": "Organization", "name": "SFjRO — Société Française des jeunes Radiothérapeutes Oncologues"},
        {"@type": "Organization", "name": "AERIO — Association d'Enseignement et de Recherche des Internes en Oncologie"},
        {"@type": "Organization", "name": "ESTRO — European Society for Radiotherapy and Oncology"},
        {"@type": "Organization", "name": "SSRO — Société Suisse de Radio-Oncologie"},
    ],
    "knowsAbout": ["Radiothérapie", "Curiethérapie", "Radiothérapie stéréotaxique", "Cancer de la prostate",
                   "Cancers gynécologiques", "Cancer du sein", "Tumeurs cérébrales", "Métastases",
                   "Traitements médicaux du cancer"],
})
MEDECIN = {
    "@type": "Physician",
    "@id": SITE + "/#physician",
    "name": "Dr Rita Bentahila — Oncologue radiothérapeute à Casablanca",
    "url": SITE + "/",
    "image": SITE + "/dr-rita-bentahila.jpg",
    "logo": SITE + "/assets/logo/og-logo.png",
    "telephone": "+212782426808",
    "email": "secretariat.drbentahila@gmail.com",
    "medicalSpecialty": "https://schema.org/Oncologic",
    "founder": {"@id": PERSONNE["@id"]},
    "address": {"@type": "PostalAddress", "addressLocality": "Casablanca",
                "addressRegion": "Casablanca-Settat", "addressCountry": "MA"},
    "hospitalAffiliation": [{"@id": CHEIKH["@id"]}, {"@id": GENERAL["@id"]}],
    "areaServed": {"@type": "City", "name": "Casablanca"},
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                  "opens": "09:00", "closes": "17:00"},
    "availableService": [
        {"@type": "MedicalProcedure", "name": "Consultation d'oncologie et de radiothérapie"},
        {"@type": "MedicalProcedure", "name": "Deuxième avis en cancérologie"},
        {"@type": "MedicalProcedure", "name": "Radiothérapie externe"},
        {"@type": "MedicalProcedure", "name": "Curiethérapie"},
        {"@type": "MedicalProcedure", "name": "Radiothérapie stéréotaxique"},
    ],
    "hasMap": FICHE_GOOGLE,
    "sameAs": SAME_AS,
}
PAGES_LEGALES = {"mentions-legales.html", "politique-confidentialite.html", "politique-cookies.html"}
PAGES_FICHE_COMPLETE = {"index.html", "a-propos-casablanca.html", "contact.html"}
# Nœuds anciens jamais conservés (doublons ou contenu non visible).
TYPES_ECARTES = {"Physician", "Person", "MedicalClinic", "MedicalBusiness", "Organization", "Hospital",
                 "BreadcrumbList", "MedicalScholarlyArticle", "ItemList", "WebSite"}
TYPES_PAGE = {"MedicalWebPage", "CollectionPage", "ProfilePage", "ContactPage", "WebPage", "AboutPage", "FAQPage"}


def canon(u):
    """URL du site -> URL canonique (sans .html, accueil = /)."""
    if not isinstance(u, str) or not u.startswith(SITE):
        return u
    base, _, frag = u.partition("#")
    if base.endswith("/index.html") or base.endswith("/index"):
        base = base.rsplit("/", 1)[0] + "/"
    elif base.endswith(".html"):
        base = base[:-5]
    return base + ("#" + frag if frag else "")


def nettoyer(x, racine=True):
    """Retire les propriétés anciennes invalides ou vides de sens (contexte imbriqué, étude fictive...)."""
    if isinstance(x, dict):
        y = {}
        for k, v in x.items():
            if (k == "@context" and not racine) or k in ("study", "relevantSpecialty"):
                continue
            if k == "code" and isinstance(v, dict) and "code" in v:
                v = {"@type": "MedicalCode", "codingSystem": v.get("codingSystem"), "codeValue": v["code"]}
            y[k] = nettoyer(v, False)
        return y
    if isinstance(x, list):
        return [nettoyer(v, False) for v in x]
    return x


def canon_partout(x):
    if isinstance(x, dict):
        return {k: canon_partout(v) for k, v in x.items()}
    if isinstance(x, list):
        return [canon_partout(v) for v in x]
    return canon(x)


def noeuds(d):
    if isinstance(d, list):
        out = []
        for x in d:
            out += noeuds(x)
        return out
    if isinstance(d, dict) and "@graph" in d:
        return list(d["@graph"])
    return [d]


def type_de(n):
    t = n.get("@type")
    return t[0] if isinstance(t, list) else t


def construire(f, h):
    s = BeautifulSoup(h, "lxml")
    c = s.find("link", rel="canonical")["href"]
    lang = s.html.get("lang", "fr")
    in_lang = "ar-MA" if lang.startswith("ar") else "fr-MA"
    h1 = texte(str(s.find("h1")))
    desc = s.find("meta", attrs={"name": "description"})["content"]
    og = s.find("meta", attrs={"property": "og:image"})
    image = og["content"] if og else None

    blocs = [json.loads(m.group(1)) for m in re.finditer(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', h, re.S)]
    tous = [n for b in blocs for n in noeuds(b)]

    # Page : on part du nœud page le plus récent (celui du @graph), sinon le premier trouvé.
    pages = [n for n in tous if type_de(n) in TYPES_PAGE - {"FAQPage"}]
    dates = {}
    for n in pages:
        for k in ("datePublished", "dateModified", "lastReviewed"):
            if n.get(k) and k not in dates:
                dates[k] = n[k]
    graph_pages = [n for b in blocs if isinstance(b, dict) and "@graph" in b for n in b["@graph"]
                   if type_de(n) in TYPES_PAGE - {"FAQPage"}]
    base = (graph_pages or pages or [{"@type": "WebPage"}])[0]

    type_page = "WebPage" if f in PAGES_LEGALES else type_de(base)
    page = {"@type": type_page, "@id": c + "#webpage", "url": c, "name": h1, "description": desc,
            "inLanguage": in_lang, "isPartOf": {"@id": SITE + "/#website"}}
    if image:
        page["primaryImageOfPage"] = {"@type": "ImageObject", "url": image}
    for k in ("datePublished", "dateModified", "lastReviewed"):
        if k in dates:
            page[k] = dates[k]
    if "dateModified" not in page and "lastReviewed" in page:
        page["dateModified"] = page["lastReviewed"]
    page["author"] = {"@id": PERSONNE["@id"]}
    if page["@type"] in ("MedicalWebPage", "CollectionPage"):
        page["reviewedBy"] = {"@id": PERSONNE["@id"]}
        page["audience"] = {"@type": "MedicalAudience", "audienceType": "Patient"}
    if f == "index.html":
        page["about"] = {"@id": MEDECIN["@id"]}
    if page["@type"] in ("ProfilePage", "ContactPage"):
        page["mainEntity"] = {"@id": PERSONNE["@id"] if page["@type"] == "ProfilePage" else MEDECIN["@id"]}

    # Sujet de la page : nœuds médicaux du @graph récent (condition, traitement…), sans les doublons anciens.
    sujets = []
    vus = set()
    graphes = [b for b in blocs if isinstance(b, dict) and "@graph" in b]
    source_sujets = [n for b in graphes for n in b["@graph"]] if graphes else tous
    for n in source_sujets:
        t = type_de(n)
        if t in TYPES_ECARTES or t in TYPES_PAGE:
            continue
        cle = n.get("@id") or json.dumps(n, sort_keys=True)
        if cle in vus:
            continue
        vus.add(cle)
        sujets.append(n)
    if sujets:
        page["about"] = [{"@id": n["@id"]} if "@id" in n else n for n in sujets]
        sujets = [n for n in sujets if "@id" in n]
        if len(page["about"]) == 1:
            page["about"] = page["about"][0]

    # Sources visibles -> citation.
    src = s.find("h2", id="sources")
    if src:
        cit = []
        for li in src.find_parent("section").find_all("li"):
            st = li.find("strong")
            nom = texte(str(st if st else li)).rstrip(".")
            ref = li.find("span", class_="src-ref")  # référence vérifiable (p50_sources_verifiables)
            a = (ref or li).find("a", href=True)
            cw = {"@type": "CreativeWork", "name": nom}
            if a and a["href"].startswith("http"):
                cw["url"] = a["href"]
            if ref and ref.get("data-an"):
                cw["datePublished"] = ref["data-an"]
            cit.append(cw)
        if cit:
            page["citation"] = cit

    # Fil d'Ariane = fil visible.
    noeuds_sortie = [page]
    nav = s.find("nav", class_="breadcrumb")
    if nav:
        items = []
        for a in nav.find_all("a", href=True):
            href = a["href"]
            href = "/" if href in ("index", "/index", "index.html") else href
            url = SITE + (href if href.startswith("/") else ("/ar/" if f.startswith("ar/") else "/") + href)
            items.append((texte(str(a)), canon(url)))
        dernier = texte(str(nav)).split("›")[-1].strip()
        items.append((dernier, c))
        bl = {"@type": "BreadcrumbList", "@id": c + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
        page["breadcrumb"] = {"@id": bl["@id"]}
        noeuds_sortie.append(bl)

    noeuds_sortie += sujets

    # Identifiants des sujets propres à la page (évite deux définitions différentes d'un même @id).
    renomme = {}
    for n in sujets:
        i = canon(n["@id"])
        if i.startswith(SITE + "/#"):
            renomme[n["@id"]] = c + "#" + i.split("#", 1)[1]
        elif i.startswith(SITE) and "#" in i and not i.startswith(c + "#"):
            renomme[n["@id"]] = c + "#" + i.split("#", 1)[1]

    def remap(x):
        if isinstance(x, dict):
            return {k: (renomme.get(v, v) if k == "@id" else remap(v)) for k, v in x.items()}
        if isinstance(x, list):
            return [remap(v) for v in x]
        return x
    noeuds_sortie = [remap(n) for n in noeuds_sortie]

    # FAQ : une seule, contenu inchangé ; supprimée si aucune FAQ visible.
    faqs = [n for n in tous if type_de(n) == "FAQPage"]
    if faqs and s.select("details.acc-it"):
        fq = {"@type": "FAQPage", "@id": c + "#faq", "inLanguage": in_lang, "mainEntity": faqs[-1]["mainEntity"]}
        if page["@type"] == "FAQPage":
            page.update({"mainEntity": fq["mainEntity"]})
        else:
            noeuds_sortie.append(fq)

    # Identité.
    if f in PAGES_FICHE_COMPLETE:
        noeuds_sortie += [PERSONNE_COMPLETE, MEDECIN, CHEIKH, GENERAL]
    else:
        noeuds_sortie += [PERSONNE,
                          {"@type": "Hospital", "@id": CHEIKH["@id"], "name": CHEIKH["name"]},
                          {"@type": "Hospital", "@id": GENERAL["@id"], "name": GENERAL["name"]}]
    if f == "index.html":
        noeuds_sortie.insert(0, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
                                 "name": "Dr Rita Bentahila — Oncologue radiothérapeute à Casablanca",
                                 "inLanguage": ["fr-MA", "ar-MA"], "publisher": {"@id": PERSONNE["@id"]}})

    graphe = nettoyer(canon_partout({"@context": CTX, "@graph": noeuds_sortie}))
    return graphe, blocs, s


def appliquer(f, ecrire=False):
    h = open(f, encoding="utf-8").read()
    graphe, blocs, s = construire(f, h)
    nouveau = '<script type="application/ld+json">' + json.dumps(graphe, ensure_ascii=False, separators=(",", ":")) + "</script>"
    morceaux = list(re.finditer(r'<script[^>]*ld\+json[^>]*>.*?</script>', h, re.S))
    sortie = h[:morceaux[0].start()] + nouveau
    pos = morceaux[0].end()
    for m in morceaux[1:]:
        sortie += h[pos:m.start()]
        pos = m.end()
    sortie += h[pos:]
    # og:url canonique et lien d'accueil du fil d'Ariane.
    sortie = re.sub(r'(<meta content=)(https://drbentahila-oncologue\.ma/[^ >]*)( property=og:url>)',
                    lambda m: m.group(1) + canon(m.group(2)) + m.group(3), sortie)
    sortie = sortie.replace('<nav class="breadcrumb"><a href="index">', '<nav class="breadcrumb"><a href="/">')

    # Rapport.
    print(f"=== {f}")
    print(f"  blocs JSON-LD : {len(blocs)} -> 1 ; nœuds : {sum(len(noeuds(b)) for b in blocs)} -> {len(graphe['@graph'])}")
    print("  nœuds :", ", ".join(f"{type_de(n)}{'(' + n['@id'].replace(SITE, '') + ')' if '@id' in n else ''}" for n in graphe["@graph"]))
    restes = re.findall(r'oncologue\.ma/[^"#]*\.html', nouveau)
    print("  URL .html restantes :", restes or "aucune")
    if ecrire:
        assert sortie.count("application/ld+json") == 1
        open(f, "w", encoding="utf-8").write(sortie)
    return graphe, sortie


if __name__ == "__main__":
    g, _ = appliquer(sys.argv[1], "--ecrire" in sys.argv)
    if "--json" in sys.argv:
        print(json.dumps(g, ensure_ascii=False, indent=1))
