#!/usr/bin/env python3
"""Version arabe du site : menu, pied de page et bouton de langue FR ⇄ عربي.

Usage : python3 scripts/arabe/langue.py

À relancer après chaque nouvelle page arabe (l'ajouter d'abord à PAGES_AR).

- Le menu et le pied de page arabes sont générés à partir de ceux d'une page
  française (identiques partout) : un lien mène vers /ar/<page> si elle existe
  en arabe, sinon vers la page française.
- Le bouton de langue n'apparaît que sur les pages qui existent dans les deux
  langues (ordinateur : à côté de WhatsApp ; mobile : en haut du menu burger).
"""
import glob
import html
import json
import re
import sys
from urllib.parse import quote

# Pages traduites (même nom que la page française, sous /ar/). "index" = accueil.
PAGES_AR = [
    "index",
    "radiotherapie-prix-maroc-casablanca",
    "prix-chimiotherapie-casablanca-maroc",
    "ganglion-gonfle-cancer-casablanca",
    "radiotherapie-alimentation-casablanca",
    "a-propos-casablanca",
    "contact",
    "cancers-casablanca",
    "traitements-cancer-casablanca",
    "radiotherapie-cancer-casablanca",
    "articles-cancer-casablanca",
    "traitements-medicaux-cancer-casablanca",
    "second-avis-cancer-maroc",
    "chimiotherapie-casablanca",
    "immunotherapie-casablanca",
    "therapies-ciblees-casablanca",
    "hormonotherapie-casablanca",
    "radiotherapie-externe-casablanca",
    "radiotherapie-stereotaxique-sbrt-casablanca",
    "radiotherapie-igrt-casablanca",
    "curietherapie-casablanca",
    "curietherapie-gynecologique-casablanca",
    "curietherapie-prostate-casablanca",
    "radiotherapie-deroulement-seance-casablanca",
    "effets-secondaires-radiotherapie-casablanca",
    "fatigue-radiotherapie-conseils-casablanca",
    "travailler-pendant-radiotherapie-casablanca",
    "apres-radiotherapie-casablanca",
    "ramadan-traitement-cancer-casablanca",
    "lymphoedeme-bras-cancer-sein-casablanca",
    "dose-radiotherapie-gray-seances",
    "radiotherapie-apres-chirurgie-casablanca",
    "radiotherapie-palliative-casablanca",
    "radiotherapie-vs-chimiotherapie-casablanca",
    "chimiotherapie-adjuvante-neoadjuvante-palliative",
    "cancer-sein-casablanca",
    "cancer-prostate-casablanca",
    "cancer-poumon-casablanca",
    "cancer-col-uterus-casablanca",
    "cancers-gynecologiques-casablanca",
    "cancers-orl-casablanca",
    "cancers-urologiques-casablanca",
    "cancer-colon-casablanca",
    "cancers-digestifs-casablanca",
    "cancer-rectum-casablanca",
    "cancer-endometre-casablanca",
    "cancer-ovaire-casablanca",
    "cancer-estomac-casablanca",
    "cancer-oesophage-casablanca",
    "cancer-foie-casablanca",
    "cancer-pancreas-casablanca",
    "cancer-vulve-casablanca",
    "cancer-vagin-casablanca",
    "cancer-vessie-casablanca",
    "cancer-rein-casablanca",
    "cancer-testicule-casablanca",
    "cancer-larynx-casablanca",
    "cancer-thyroide-casablanca",
    "cancer-cavite-buccale-casablanca",
    "cancer-oropharynx-casablanca",
    "cancer-nasopharynx-casablanca",
    "cancer-poumon-nsclc-casablanca",
    "cancer-poumon-sclc-casablanca",
    "tumeurs-cerebrales-casablanca",
    "glioblastome-casablanca",
    "gliomes-bas-grade-casablanca",
    "adenome-hypophyse-casablanca",
    "meningiome-casablanca",
    "schwannome-casablanca",
    "craniopharyngiome-casablanca",
    "metastases-cerebrales-casablanca",
    "metastases-casablanca",
    "oligometastases-casablanca",
    "metastases-osseuses-casablanca",
    "metastases-vertebrales-casablanca",
    "metastases-pulmonaires-casablanca",
    "sarcome-casablanca",
    "osteosarcome-casablanca",
    "chondrosarcome-casablanca",
    "liposarcome-casablanca",
    "sarcome-ewing-casablanca",
    "sarcome-uterin-casablanca",
    "cancer-prostate-symptomes-casablanca",
    "symptomes-cancer-poumon-casablanca",
    "symptomes-cancer-sein-casablanca",
    "toux-persistante-cancer-casablanca",
    "douleur-thoracique-oncologue-casablanca",
    "essoufflement-fatigue-cancer-casablanca",
    "perte-poids-cancer-casablanca",
    "quand-consulter-oncologue-casablanca",
    "depistage-cancer-sein-casablanca",
    "prevention-cancer-casablanca",
    "cancers-plus-frequents-maroc",
    "effets-secondaires-chimiotherapie-casablanca",
    "travailler-pendant-chimiotherapie-casablanca",
    "faq-casablanca",
    "traitement-cancer-maroc",
    "patients-africains-cancer-maroc",
    "patients-internationaux",
    "traitement-cancer-sein-maroc-patientes-afrique",
    "cancer-prostate-radiotherapie-maroc-afrique",
    "cancers-gynecologiques-traitement-maroc-afrique",
    "cancers-digestifs-traitement-maroc-afrique",
    "marocains-du-monde-cancer-casablanca",
    "mentions-legales",
    "politique-confidentialite",
    "politique-cookies",
    "radiotherapie-ou-se-faire-traiter-casablanca",
]
MODELE_FR = "radiotherapie-prix-maroc-casablanca.html"
# Mention médicale du pied de page (YMYL), sur toutes les pages
AVERT_FR = ("Les informations de ce site sont fournies à titre informatif et ne remplacent pas une consultation "
            "médicale. Seul un médecin peut établir un diagnostic ou prescrire un traitement adapté à votre situation.")
AVERT_AR = ("المعلومات الواردة في هذا الموقع مقدَّمة لأغراض إعلامية، ولا تغني عن استشارة طبية. ولا يمكن إلا للطبيب "
            "تشخيص المرض أو وصف العلاج الملائم لحالتك.")


def avertissement_fr():
    """Pose la mention médicale avant le bas de pied de page de chaque page française (idempotent)."""
    bloc = f"<p class=ft-avert>{AVERT_FR}</p>"
    for f in glob.glob("*.html"):
        s = open(f, encoding="utf-8").read()
        if "<div class=ft-bottom>" not in s or bloc in s:
            continue
        s = re.sub(r"<p class=ft-avert>.*?</p>", "", s)
        s = s.replace("<div class=ft-bottom>", bloc + "<div class=ft-bottom>", 1)
        open(f, "w", encoding="utf-8").write(s)
CSS_V = "18"

WA_FR = ("https://wa.me/212782426808?text=" + quote("Bonjour Dr Bentahila, je souhaite prendre rendez-vous.\n"
                                                    "السلام عليكم دكتورة بنتهيلة، أود حجز موعد.", safe=""))
WA_AR = ("https://wa.me/212782426808?text=" + quote("السلام عليكم دكتورة بنتهيلة، أود حجز موعد.\n"
                                                    "Bonjour Dr Bentahila, je souhaite prendre rendez-vous.", safe=""))

NOM_AR = "د. غيثة بنتهيلة"

# Textes du menu et du pied de page (arabe standard). Ordre : du plus long au plus court
# n'est pas nécessaire, chaque texte est remplacé entre balises (>texte<) ou dans un attribut.
TEXTES = {
    # en-tête
    "Dr\xa0Rita Bentahila": NOM_AR,
    "Oncologue-Radiothérapeute": "طبيبة اختصاصية في الأورام والعلاج بالأشعة",
    "Cancers": "السرطانات",
    "Les + fréquents": "الأكثر شيوعًا",
    "Cancer du sein": "سرطان الثدي",
    "Cancer de la prostate": "سرطان البروستاتا",
    "Cancer du poumon": "سرطان الرئة",
    "Cancer du côlon": "سرطان القولون",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Glioblastome": "الورم الأرومي الدبقي",
    "Par localisation": "حسب الموضع",
    "Cancers gynécologiques": "السرطانات النسائية",
    "Cancers ORL & thyroïde": "سرطانات الأنف والأذن والحنجرة والغدة الدرقية",
    "Cancers ORL": "سرطانات الأنف والأذن والحنجرة",
    "Cancers digestifs": "السرطانات الهضمية",
    "Tumeurs cérébrales": "أورام الدماغ",
    "Cancers urologiques": "السرطانات البولية",
    "Métastases": "النقائل",
    "Sarcome": "الساركوما",
    "Voir tous les cancers": "جميع السرطانات",
    "→ Voir tous les cancers": "← جميع السرطانات",
    "Traitements": "العلاجات",
    "Traitements médicaux": "العلاجات الدوائية",
    "Chimiothérapie": "العلاج الكيميائي",
    "Immunothérapie": "العلاج المناعي",
    "Thérapies ciblées": "العلاجات الموجّهة",
    "Hormonothérapie": "العلاج الهرموني",
    "Radiothérapie": "العلاج بالأشعة",
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
    "Radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "Radiothérapie guidée par l'image": "العلاج بالأشعة الموجَّه بالصور",
    "Curiethérapie": "العلاج الإشعاعي الموضعي",
    "Voir tous les traitements": "جميع العلاجات",
    "→ Voir tous les traitements": "← جميع العلاجات",
    "Informations Patients": "معلومات للمرضى",
    "Guides patients": "أدلة المرضى",
    "Guide patient": "دليل المرضى",
    "Patients internationaux": "المرضى الدوليون",
    "Dr\xa0Bentahila": "د. بنتهيلة",
    "Le Dr\xa0Bentahila": NOM_AR,
    "Parcours & expertise": "المسار والخبرة",
    "FAQ": "أسئلة شائعة",
    "Contact & accès": "الاتصال والعنوان",
    "Contact &amp; accès": "الاتصال والعنوان",
    "Demander un second avis": "طلب رأي طبي ثانٍ",
    "Appeler": "اتصال",
    "WhatsApp": "واتساب",
    "MENU": "القائمة",
    "Cancers traités": "السرطانات التي نعالجها",
    "Actions rapides mobile": "إجراءات سريعة",
    "Appeler le +212 7 82 42 68 08": "اتصال بالرقم ‎+212 7 82 42 68 08",
    "Ouvrir le menu": "فتح القائمة",
    "Menu mobile": "القائمة",
    "Fermer": "إغلاق",
    # pied de page
    "Oncologue-Radiothérapeute · Docteur en Médecine": "طبيبة اختصاصية في الأورام والعلاج بالأشعة · دكتوراه في الطب",
    "Navigation": "التصفح",
    "Accueil": "الرئيسية",
    "Articles": "المقالات",
    "Contact": "اتصل بنا",
    "Accès rapide": "روابط سريعة",
    "Second avis cancer Maroc": "رأي طبي ثانٍ في السرطان بالمغرب",
    "Métastases osseuses": "النقائل العظمية",
    "Lun–Ven · Sur rendez-vous": "من الاثنين إلى الجمعة · بموعد مسبق",
    "Lieux de consultation": "أماكن الاستشارة",
    AVERT_FR: AVERT_AR,
    "Hôpital Universitaire International Cheikh Khalifa, Casablanca": "المستشفى الجامعي الدولي الشيخ خليفة، الدار البيضاء",
    "Hôpital Général de Casablanca, Sidi Bernoussi": "المستشفى العام بالدار البيضاء، سيدي البرنوصي",
    "© 2026 Dr\xa0Rita Bentahila — Tous droits réservés": f"© 2026 {NOM_AR} — جميع الحقوق محفوظة",
    "Sitemap": "خريطة الموقع",
    "Mentions légales": "الإشعار القانوني",
    "Confidentialité": "الخصوصية",
    "Cookies": "ملفات تعريف الارتباط",
    "Avis Google Dr Bentahila": "تقييمات Google للدكتورة بنتهيلة",
}
# Textes laissés tels quels (noms propres, adresses, réseaux sociaux)
GARDES = {"Facebook", "Instagram", "YouTube", "secretariat.drbentahila@gmail.com"}

SLUGS_FR = {f[:-5] for f in glob.glob("*.html")}


def lien(cible):
    """Lien d'une page arabe vers une page du site."""
    if cible in ("/", ""):
        return "/ar/" if "index" in PAGES_AR else "/"
    base, _, ancre = cible.partition("#")
    if base in PAGES_AR:
        return f"/ar/{base}" + (f"#{ancre}" if ancre else "")
    if base in SLUGS_FR or base in ("sitemap.xml",):
        return "/" + cible
    return cible


def traduire(fr):
    s = fr.replace(WA_FR, WA_AR)
    # liens internes
    s = re.sub(r'href=("?)((?:[a-z0-9-]+(?:\.xml)?)(?:#[\w-]+)?|/)\1(?=[\s>])',
               lambda m: f'href={m.group(1)}{lien(m.group(2))}{m.group(1)}', s)
    s = s.replace("src=assets/", "src=/assets/")
    # textes entre balises et attributs
    def txt(m):
        t = m.group(1)
        brut = t.strip()
        if brut in TEXTES:
            return ">" + t.replace(brut, TEXTES[brut]) + "<"
        return m.group(0)
    s = re.sub(r">([^<>]+)<", txt, s)

    def attr(m):
        nom, q, v = m.group(1), m.group(2), m.group(3)
        if v in TEXTES:
            v = TEXTES[v]
            q = '"'
        return f'{nom}={q}{v}{q}'
    s = re.sub(r'(aria-label|title)=("?)((?<=")[^"]*|[^\s>"]+)\2', attr, s)
    # numéro de téléphone lisible de gauche à droite
    s = re.sub(r">(\+212[\s\xa0\d]+)<", r"><span dir=ltr>\1</span><", s)
    s = s.replace("<aside class=mob-drawer id=frDr", "<aside class=mob-drawer id=arDr dir=rtl")
    return s


def reste_francais(s):
    """Textes visibles encore en français (contrôle)."""
    out = []
    for t in re.findall(r">([^<>]+)<", s):
        t = t.strip()
        if t and re.search(r"[A-Za-zÀ-ÿ]{3,}", t) and t not in GARDES and not re.search(r"[؀-ۿ]", t):
            out.append(t)
    return out


def bouton_nav(cible, langue):
    """Pastille FR | عربي (ordinateur). langue = langue de la page courante."""
    if langue == "fr":
        href = "/ar/" if cible == "index" else f"/ar/{cible}"
        return (f'<li class=nav-lang><a class=lang-sw dir=ltr href={href} hreflang=ar '
                f'aria-label="النسخة العربية — Version arabe"><span class=on lang=fr>FR</span>'
                f'<span lang=ar>عربي</span></a></li>')
    href = "/" if cible == "index" else f"/{cible}"
    return (f'<li class=nav-lang><a class=lang-sw dir=ltr href={href} hreflang=fr lang=fr '
            f'aria-label="Version française — النسخة الفرنسية"><span>FR</span>'
            f'<span class=on lang=ar>عربي</span></a></li>')


def bouton_tiroir(cible, langue):
    """Sélecteur Français | العربية en haut du menu burger (mobile)."""
    href_fr = "/" if cible == "index" else f"/{cible}"
    href_ar = "/ar/" if cible == "index" else f"/ar/{cible}"
    fr = ('<span class=on lang=fr aria-current=true>Français</span>' if langue == "fr"
          else f'<a href={href_fr} hreflang=fr lang=fr>Français</a>')
    ar = ('<span class=on lang=ar aria-current=true>العربية</span>' if langue == "ar"
          else f'<a href={href_ar} hreflang=ar lang=ar>العربية</a>')
    return f'<div class=md-lang-sw dir=ltr role=group aria-label="Langue — اللغة">{fr}{ar}</div>'


def poser_boutons(s, cible, langue):
    s = re.sub(r"<li class=nav-lang>.*?</li>", "", s)
    s = re.sub(r"<div class=md-lang-sw.*?</div>", "", s)
    # ancien lien « FR » / « Français » des pages arabes
    s = re.sub(r'<li><a aria-label="FR, version française"[^>]*>FR</a></li>', "", s)
    s = re.sub(r'<li><a href=[^ >]+ class=md-lang [^>]*>Français</a></li>', "", s)
    # ordinateur : juste après le bouton WhatsApp du menu
    m = re.search(r'(<li><a href="https://wa\.me/[^"]*"[^>]*class=nav-cta-wa.*?</a></li>)', s, re.S)
    assert m, "bouton WhatsApp du menu introuvable"
    s = s[:m.end()] + bouton_nav(cible, langue) + s[m.end():]
    # mobile : en haut du menu burger
    k = s.find("<div class=mob-drawer-body>")
    assert k > 0, "menu burger introuvable"
    k += len("<div class=mob-drawer-body>")
    s = s[:k] + bouton_tiroir(cible, langue) + s[k:]
    return s


# ---------------------------------------------------------------------------
# Référencement : liens internes des pages arabes, hreflang, sitemap, redirections
# ---------------------------------------------------------------------------
SITE = "https://drbentahila-oncologue.ma"
DEBUT_BLOC = "# Pages arabes publiées (servies telles quelles, avant la redirection générale /ar/*)\n"


def url_ar(slug):
    return f"{SITE}/ar/" if slug == "index" else f"{SITE}/ar/{slug}"


def url_fr(slug):
    return f"{SITE}/" if slug == "index" else f"{SITE}/{slug}"


def liens_corps_ar():
    """Dans les pages arabes : /page → /ar/page si elle existe en arabe, et l'inverse."""
    for slug in PAGES_AR:
        p = "ar/index.html" if slug == "index" else f"ar/{slug}.html"
        s = open(p, encoding="utf-8").read()

        def rep(m):
            q, cible = m.group(1), m.group(2)
            base, _, ancre = cible.partition("#")
            base = base.removeprefix("ar/").removesuffix(".html")
            if base in ("", "index"):
                base = "index"
            ancre = f"#{ancre}" if ancre else ""
            if base in PAGES_AR:
                return f"href={q}" + ("/ar/" if base == "index" else f"/ar/{base}") + ancre
            if base == "index":
                return f"href={q}/" + ancre
            if base in SLUGS_FR:
                return f"href={q}/{base}" + ancre
            return m.group(0)
        # contenu seulement (le menu, le bouton de langue et le pied de page sont générés à part)
        a, b = s.index("<main"), s.index("<footer")
        corps = re.sub(r'href=(["\']?)/((?:ar/)?[a-z0-9-]*(?:\.html)?(?:#[\w-]+)?)(?=["\'\s>])', rep, s[a:b])
        s = s[:a] + corps + s[b:]
        # fil d'Ariane des données structurées
        for b in PAGES_AR:
            if b != "index":
                s = s.replace(f'"item":"{SITE}/{b}"', f'"item":"{SITE}/ar/{b}"')
        if "index" in PAGES_AR:
            s = s.replace(f'"item":"{SITE}/"', f'"item":"{SITE}/ar/"').replace(f'"item":"{SITE}/#hero"', f'"item":"{SITE}/ar/"')
        # boutons flottants (appel, WhatsApp)
        s = s.replace('aria-label="Appeler le +212 7 82 42 68 08"', 'aria-label="اتصال بالرقم \u200e+212 7 82 42 68 08"')
        s = s.replace('aria-label="Contacter le Dr Bentahila sur WhatsApp"', 'aria-label="تواصل مع د. بنتهيلة عبر واتساب"')
        open(p, "w", encoding="utf-8").write(s)


def hreflang():
    """Balises hreflang fr / ar / x-default sur les deux versions de chaque page."""
    for slug in PAGES_AR:
        f = "index.html" if slug == "index" else f"{slug}.html"
        bloc = (f'<link rel="alternate" hreflang="fr" href="{url_fr(slug)}">'
                f'<link rel="alternate" hreflang="ar" href="{url_ar(slug)}">'
                f'<link rel="alternate" hreflang="x-default" href="{url_fr(slug)}">')
        for p in (f, f"ar/{f}"):
            s = open(p, encoding="utf-8").read()
            s2 = re.sub(r'<link rel="?alternate"? hreflang="?[\w-]+"? href="?[^">]+"?>', "", s)
            k = s2.find('<link rel="canonical"')
            assert k > 0, f"canonical absent : {p}"
            k = s2.find(">", k) + 1
            s2 = s2[:k] + bloc + s2[k:]
            if s2 != s:
                open(p, "w", encoding="utf-8").write(s2)


def sitemap():
    s = open("sitemap.xml", encoding="utf-8").read()
    for slug in PAGES_AR:
        alt = (f'    <xhtml:link rel="alternate" hreflang="fr" href="{url_fr(slug)}"/>\n'
               f'    <xhtml:link rel="alternate" hreflang="ar" href="{url_ar(slug)}"/>\n'
               f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_fr(slug)}"/>\n')
        for loc in (url_fr(slug), url_ar(slug)):
            balise = f"<loc>{loc}</loc>"
            if balise not in s:
                assert loc == url_ar(slug), f"page FR absente du sitemap : {loc}"
                p = "ar/index.html" if slug == "index" else f"ar/{slug}.html"
                date = re.search(r'"dateModified":"([\d-]+)"', open(p, encoding="utf-8").read())
                date = date.group(1) if date else "2026-12-05"
                s = s.replace("</urlset>", f"  <url>\n    {balise}\n    <lastmod>{date}</lastmod>\n"
                                           f"    <changefreq>{'weekly' if slug == 'index' else 'monthly'}</changefreq>\n"
                                           f"    <priority>{'0.9' if slug == 'index' else '0.6'}</priority>\n"
                                           f"{alt}  </url>\n</urlset>")
                continue
            i = s.index(balise)
            j = s.index("</url>", i)
            entree = re.sub(r"\s*<xhtml:link[^>]*/>", "", s[i:j]).rstrip() + "\n" + alt + "  "
            s = s[:i] + entree + s[j:]
    n = s.count("<loc>")
    nar = s.count(f"<loc>{SITE}/ar/")
    s = re.sub(r"FR pages: \d+ \| AR pages: \d+ \| Total URLs: \d+",
               f"FR pages: {n - nar} | AR pages: {nar} | Total URLs: {n}", s)
    open("sitemap.xml", "w", encoding="utf-8").write(s)


def redirections():
    r = open("_redirects", encoding="utf-8").read()
    # 1. bloc des pages arabes publiées (avant la redirection générale /ar/* → page FR)
    bloc = DEBUT_BLOC
    a = r.index("# Pages arabes ")
    # fin du bloc : première règle de l'accueil arabe (« /ar/ … 200 », ou l'ancienne « /ar … 301! »)
    b = re.search(r"^/ar/? +/", r, flags=re.M).start()
    # anciennes adresses /ar-<page>.html déjà redirigées ailleurs dans le fichier (hors de ce bloc)
    deja = set(re.findall(r"^(/ar-\S+\.html)\s", r[:a] + r[b:], flags=re.M))
    for slug in PAGES_AR:
        if slug == "index":
            continue
        bloc += f"/ar/{slug:<46} /ar/{slug}.html{' ' * max(1, 42 - len(slug))}200\n"
        bloc += f"/ar/{slug + '.html':<46} /ar/{slug}{' ' * max(1, 47 - len(slug))}301!\n"
        # Netlify ne gère pas « /ar-*.html » (joker suivi d'un suffixe) : sans cette ligne,
        # /ar-<page>.html passait par /ar/<page>.html avant /ar/<page> (deux redirections).
        if f"/ar-{slug}.html" not in deja:
            bloc += f"/ar-{slug + '.html':<45} /ar/{slug}{' ' * max(1, 47 - len(slug))}301!\n"
    r = r[:a] + bloc + r[b:]
    # 2. accueil arabe
    if "index" in PAGES_AR:
        r = re.sub(r"^/ar +/ +301!\n/ar/ +/ +301!\n/ar/index\.html +/ +301!\n",
                   "/ar/                                               /ar/index.html                                   200\n"
                   "/ar/index.html                                     /ar/                                             301!\n",
                   r, flags=re.M)
    # Netlify ignore la barre finale pour comparer les règles : « /ar → /ar/ » s'appliquerait aussi à /ar/
    # et bouclerait à l'infini. /ar est servi par la règle /ar/ ci-dessous ; le canonical reste /ar/.
    r = re.sub(r"^/ar +/ar/ +301!\n", "", r, flags=re.M)
    # 3. anciennes adresses arabes (/ar-…) : vers la page arabe dès qu'elle existe
    def cible(m):
        src, dst, code = m.group(1), m.group(2), m.group(3)
        base = dst.strip("/").removeprefix("ar/") or "index"
        if base in PAGES_AR:
            dst = "/ar/" if base == "index" else f"/ar/{base}"
        return src.ljust(49) + " " + dst.ljust(48) + " " + code
    r = re.sub(r"^(/ar-[^\s]+)\s+(/[^\s]*)\s+(301!?)$", cible, r, flags=re.M)
    # 4. pages françaises : une seule URL, sans .html (la règle /*.html ne fonctionne pas sur Netlify)
    debut, fin = "# Pages françaises : adresse sans .html servie, .html redirigée\n", "# Fin des pages françaises\n"
    bloc = debut
    for f in sorted(glob.glob("*.html")):
        slug = f[:-5]
        if slug in ("index", "404") or slug.startswith(("google", "openai-business-profile-")):
            continue
        bloc += f"/{slug:<49} /{slug}.html{' ' * max(1, 42 - len(slug))}200\n"
        bloc += f"/{slug + '.html':<49} /{slug}{' ' * max(1, 47 - len(slug))}301!\n"
    bloc += fin
    if debut in r:
        r = r[:r.index(debut)] + bloc + r[r.index(fin) + len(fin):]
    else:
        k = r.index("# Règle globale : strip .html")
        k = r.rindex("# ----", 0, k)
        r = r[:k] + bloc + "\n" + r[k:]
    open("_redirects", "w", encoding="utf-8").write(r)


def citations_ar():
    """Données structurées : noms des sources (citation) repris de la liste visible en arabe."""
    for slug in PAGES_AR:
        p = "ar/index.html" if slug == "index" else f"ar/{slug}.html"
        s = open(p, encoding="utf-8").read()
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
        i = s.find('id="sources"')
        if not m or i < 0:
            continue
        sec = s[i:s.find("</section>", i)]
        noms = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip().rstrip(".").strip()
                for x in re.findall(r"<li>\s*<strong>(.*?)</strong>", sec, re.S)]
        d = json.loads(m.group(2))
        change = False
        for n in d.get("@graph", []):
            cit = n.get("citation")
            if isinstance(cit, list) and len(cit) == len(noms):
                for c, nom in zip(cit, noms):
                    if isinstance(c, dict) and c.get("name") != nom:
                        c["name"] = nom
                        change = True
        if change:
            s = s[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]
            open(p, "w", encoding="utf-8").write(s)


def _dims(chemin):
    """(largeur, hauteur) d'une image JPEG, PNG ou WebP."""
    import struct
    try:
        d = open(chemin, "rb").read()
    except OSError:
        return None
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", d[16:24])
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP" and d[12:16] == b"VP8X":
        return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    if d[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(d):
            if d[i] != 0xFF:
                i += 1
                continue
            if d[i + 1] in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", d[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    return None


def _meta(head, prop, valeur, apres="og:locale"):
    """Pose (ou remplace) <meta property=prop>, juste après la balise `apres`."""
    v = valeur if re.fullmatch(r"[\w:/.\-]+", valeur) else f'"{html.escape(valeur, quote=True)}"'
    balise = f'<meta content={v} property={prop}>'
    motif = r'<meta content=(?:"[^"]*"|[^\s>]+) property="?%s"?>' % re.escape(prop)
    if re.search(motif, head):
        return re.sub(motif, lambda m: balise, head, count=1)
    m = re.search(r'<meta content=(?:"[^"]*"|[^\s>]+) property="?%s"?>' % re.escape(apres), head)
    k = m.end() if m else head.find("</head>")
    return head[:k] + balise + head[k:]


def balises():
    """Balises de partage (Open Graph, Twitter) et dimensions des images, sur les deux versions de chaque page :
    og:locale / og:locale:alternate, og:image:alt (texte de l'image ou H1), et en arabe og:title, og:description,
    twitter:title, twitter:description alignés sur le titre et la description de la page.
    Images sans width/height : dimensions réelles du fichier (évite les décalages de mise en page, CLS)."""
    for slug in PAGES_AR:
        f = "index.html" if slug == "index" else f"{slug}.html"
        for p, ar in ((f, False), (f"ar/{f}", True)):
            s = open(p, encoding="utf-8").read()
            k = s.find("</head>")
            head, corps = s[:k], s[k:]
            head = _meta(head, "og:locale", "ar_MA" if ar else "fr_MA", apres="og:type")
            head = _meta(head, "og:locale:alternate", "fr_MA" if ar else "ar_MA")
            if ar:
                titre = html.unescape(re.search(r"<title>([^<]*)</title>", head).group(1))
                m = re.search(r'<meta content=(?:"([^"]*)"|([^\s>]+)) name="?description"?>', head)
                desc = html.unescape(m.group(1) or m.group(2))
                for prop in ("og:title", "og:description"):
                    head = _meta(head, prop, titre if prop == "og:title" else desc, apres="og:url")
                for nom in ("twitter:title", "twitter:description"):
                    val = titre if nom == "twitter:title" else desc
                    balise = f'<meta content="{html.escape(val, quote=True)}" name={nom}>'
                    head = re.sub(r'<meta content=(?:"[^"]*"|[^\s>]+) name="?%s"?>' % nom, lambda x: balise, head,
                                  count=1)
            img = re.search(r'<meta content="?([^"\s>]+)"? property="?og:image"?>', head)
            alt_actuel = re.search(r'<meta content=(?:"([^"]*)"|([^\s>]+)) property=og:image:alt>', head)
            alt_a_refaire = not alt_actuel or (ar and not re.search(r"[\u0600-\u06FF]", alt_actuel.group(0)))
            if img and alt_a_refaire:
                base = img.group(1).rsplit("/", 1)[-1].rsplit(".", 1)[0]
                alt = None
                for im in re.findall(r"<img\b[^>]*>", corps):
                    src = re.search(r'src="?([^"\s>]+)', im)
                    a = re.search(r'alt="([^"]+)"', im)
                    if src and a and src.group(1).rsplit("/", 1)[-1].rsplit(".", 1)[0] == base:
                        alt = html.unescape(a.group(1))
                        break
                if not alt:
                    h1 = re.search(r"<h1\b[^>]*>(.*?)</h1>", corps, re.S)
                    alt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h1.group(1)))).strip()
                head = _meta(head, "og:image:alt", alt, apres="og:image:height")

            def dimensionner(m):
                im = m.group(0)
                if re.search(r"\swidth=", im) and re.search(r"\sheight=", im):
                    return im
                src = re.search(r'src="?([^"\s>]+)', im)
                if not src or src.group(1).startswith(("http", "data:")):
                    return im
                d = _dims(html.unescape(src.group(1)).lstrip("/").split("?")[0])
                if not d:
                    return im
                fin = "/>" if im.endswith("/>") else ">"
                return im[:-len(fin)].rstrip() + f' width="{d[0]}" height="{d[1]}"' + fin
            corps = re.sub(r"<img\b[^>]*>", dimensionner, corps)
            n = head + corps
            if n != s:
                open(p, "w", encoding="utf-8").write(n)


def seo():
    citations_ar()
    liens_corps_ar()
    hreflang()
    balises()
    sitemap()
    redirections()


def main():
    avertissement_fr()
    modele = open(MODELE_FR, encoding="utf-8").read()
    i = modele.find("<body")
    i = modele.find(">", i) + 1
    entete_fr = modele[i:modele.find("<main", i)]
    entete_fr = re.sub(r"<li class=nav-lang>.*?</li>", "", entete_fr)
    entete_fr = re.sub(r"<div class=md-lang-sw.*?</div>", "", entete_fr)
    pied_fr = modele[modele.find("<footer"):modele.find("</footer>") + len("</footer>")]
    entete_ar = traduire(entete_fr)
    pied_ar = traduire(pied_fr)
    reste = reste_francais(entete_ar + pied_ar)
    if reste:
        sys.exit("Textes non traduits : " + repr(reste))

    for slug in PAGES_AR:
        f_ar = "index.html" if slug == "index" else f"{slug}.html"
        # page arabe : nouvel en-tête et pied de page
        p = f"ar/{f_ar}"
        s = open(p, encoding="utf-8").read()
        i = s.find(">", s.find("<body")) + 1
        j = s.find("<main", i)
        s = s[:i] + poser_boutons(entete_ar, slug, "ar") + s[j:]
        a, b = s.find("<footer"), s.find("</footer>") + len("</footer>")
        s = s[:a] + pied_ar + s[b:]
        s = re.sub(r"ds\.css\?v=\d+", f"ds.css?v={CSS_V}", s)
        open(p, "w", encoding="utf-8").write(s)
        # page française : bouton de langue
        s = open(f_ar, encoding="utf-8").read()
        s = poser_boutons(s, slug, "fr")
        open(f_ar, "w", encoding="utf-8").write(s)

    # version de la feuille de style sur toutes les pages
    for f in glob.glob("*.html") + glob.glob("ar/*.html"):
        s = open(f, encoding="utf-8").read()
        n = re.sub(r"ds\.css\?v=\d+", f"ds.css?v={CSS_V}", s)
        if n != s:
            open(f, "w", encoding="utf-8").write(n)
    seo()
    print(f"{len(PAGES_AR)} pages arabes à jour (menus, boutons, liens, hreflang, sitemap, redirections)")


if __name__ == "__main__":
    main()
