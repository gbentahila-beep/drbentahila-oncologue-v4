"""Outils communs pour construire une page arabe à partir de la page française.

Chaque page a son script (scripts/arabe/<page>_ar.py) qui fournit :
  - la liste des textes (français, arabe) à remplacer dans le contenu ;
  - le titre, la description et les noms des données structurées.
Le menu, le pied de page, le bouton de langue, les liens, hreflang, sitemap et
redirections sont posés ensuite par langue.py.
Si un texte français a changé depuis la traduction, le script s'arrête en le signalant.
"""
import html
import json
from sujets_medicaux import traduire_sujet
import re
import sys

SITE = "https://drbentahila-oncologue.ma"
NOM = "د. غيثة بنتهيلة"
TEL = "<span dir=ltr>+212 7 82 42 68 08</span>"
ARIA_TEL = 'aria-label="اتصال بالرقم ‎+212 7 82 42 68 08"'
WA_FR = ("https://wa.me/212782426808?text=Bonjour%20Dr%20Bentahila%2C%20je%20souhaite%20prendre%20rendez-vous."
         "%0A%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%20%D8%AF%D9%83%D8%AA%D9%88"
         "%D8%B1%D8%A9%20%D8%A8%D9%86%D8%AA%D9%87%D9%8A%D9%84%D8%A9%D8%8C%20%D8%A3%D9%88%D8%AF%20%D8%AD%D8%AC"
         "%D8%B2%20%D9%85%D9%88%D8%B9%D8%AF.")
WA_AR = ("https://wa.me/212782426808?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85"
         "%20%D8%AF%D9%83%D8%AA%D9%88%D8%B1%D8%A9%20%D8%A8%D9%86%D8%AA%D9%87%D9%8A%D9%84%D8%A9%D8%8C%20%D8%A3"
         "%D9%88%D8%AF%20%D8%AD%D8%AC%D8%B2%20%D9%85%D9%88%D8%B9%D8%AF.%0ABonjour%20Dr%20Bentahila%2C%20je%20"
         "souhaite%20prendre%20rendez-vous.")
MOIS = {"11": "نونبر", "12": "دجنبر", "01": "يناير", "02": "فبراير", "03": "مارس", "04": "أبريل", "05": "ماي",
        "06": "يونيو", "07": "يوليوز", "08": "غشت", "09": "شتنبر", "10": "أكتوبر"}


def remplacer(s, avant, apres):
    if avant not in s:
        sys.exit(f"Texte introuvable ou modifié dans la page française : {avant[:100]}")
    return s.replace(avant, apres)


def textes(c, D):
    """Remplace des textes entiers entre deux balises (>texte<), espaces autour conservés.

    Pratique pour les cartes et libellés répétés ; chaque texte doit exister au moins une fois.
    """
    for avant, apres in D.items():
        motif = re.compile(r">(\s*)" + re.escape(avant) + r"(\s*)<")
        if not motif.search(c):
            sys.exit(f"Texte introuvable ou modifié dans la page française : {avant[:100]}")
        c = motif.sub(lambda m: f">{m.group(1)}{apres}{m.group(2)}<", c)
    return c


def texte(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def communs(c):
    """Remplacements valables sur toutes les pages (boutons, avis, numéros)."""
    c = c.replace(WA_FR, WA_AR)
    c = c.replace('aria-label="Appeler le +212 7 82 42 68 08"', ARIA_TEL)
    c = re.sub(r"(</svg>)?Appeler</a>", lambda m: (m.group(1) or "") + "اتصال</a>", c)
    c = re.sub(r"(</svg>)?WhatsApp</a>", lambda m: (m.group(1) or "") + "واتساب</a>", c)
    c = c.replace('aria-label="5 étoiles sur 5"', 'aria-label="5 نجوم من 5"')
    c = re.sub(r"(<span class=ini aria-hidden=true>\w</span>)Avis Google", r"\1تقييم على Google", c)
    c = re.sub(r"<blockquote>(?=[^<]*[A-Za-z])", "<blockquote dir=ltr lang=fr>", c)
    c = c.replace("rel=noopener target=_blank>Donner mon avis sur Google</a>",
                  "rel=noopener target=_blank>أضف تقييمك على Google</a>")
    c = c.replace("rel=noopener target=_blank>Voir tous les avis sur Google</a>",
                  "rel=noopener target=_blank>جميع التقييمات على Google</a>")
    c = re.sub(r">\+212 7 82 42 68 08<", f">{TEL}<", c)
    return c


def avis_arabe_en_premier(c):
    avis = re.findall(r"<figure class=avis>.*?</figure>", c, re.S)
    ar = [x for x in avis if "lang=ar" in x]
    if ar and avis[0] != ar[0]:
        k = c.index(avis[0])
        c = c.replace(ar[0], "", 1)
        c = c[:k] + ar[0] + c[k:]
    return c


def chemins_absolus(c):
    c = re.sub(r'href=("?)(?!/|https?:|tel:|mailto:|#)([a-z0-9][\w.-]*(?:\?[\w=&]*)?(?:#[\w-]+)?)',
               lambda m: f"href={m.group(1)}/{m.group(2)}", c)
    c = re.sub(r'(src|srcset)=("?)(?!/|https?:)([\w-]+\.(?:jpg|webp|avif|png|svg))', r"\1=\2/\3", c)
    c = re.sub(r'srcset="([^"]+)"',
               lambda m: 'srcset="' + re.sub(r"(^|, )(?!/)([\w-]+\.\w+)", r"\1/\2", m.group(1)) + '"', c)
    return c


def controle(c, permis=()):
    """Liste les textes visibles encore en français (hors avis Google)."""
    avis = " ".join(re.findall(r"<blockquote dir=ltr lang=fr>(.*?)</blockquote>", c, re.S))
    reste = []
    c = re.sub(r"<bdi>[^<]*</bdi>|<em dir=ltr>[^<]*</em>", "", c)  # latin voulu (sigles, titres de revues)
    for t in re.findall(r">([^<>]+)<", re.sub(r"<(script|style)\b.*?</\1>", "", c, flags=re.S)):
        t = t.strip()
        if (t and re.search(r"[A-Za-zÀ-ÿ]{4,}", t) and not re.search(r"[؀-ۿ]", t)
                and t not in avis and t not in permis):
            reste.append(t[:70])
    if reste:
        sys.exit("Textes encore en français : " + repr(reste))


def entete(head, slug, titre, description, date, image_alt=None, noeuds=None):
    """En-tête du document : langue, balises meta, canonical, données structurées."""
    url = f"{SITE}/ar/{slug}"
    head = head.replace("<html lang=fr>", "<html dir=rtl lang=ar>", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>{titre}</title>", head, flags=re.S)
    head = re.sub(r'<meta content="[^"]*" name=keywords>', "", head)
    for nom in ("description", "og:description", "twitter:description"):
        head = re.sub(rf'<meta content=("[^"]*"|[^ >]+) (name|property)={nom}>',
                      lambda m: f'<meta content="{description}" {m.group(2)}={nom}>', head)
    for nom in ("og:title", "twitter:title"):
        head = re.sub(rf'<meta content=("[^"]*"|[^ >]+) (name|property)={nom}>',
                      lambda m: f'<meta content="{titre}" {m.group(2)}={nom}>', head)
    head = re.sub(r"<meta content=fr_MA property=og:locale>(<meta content=ar_MA property=og:locale:alternate>)?",
                  "<meta content=ar_MA property=og:locale><meta content=fr_MA property=og:locale:alternate>", head)
    head = re.sub(r'<meta content="[^"]*" property=og:site_name>',
                  f'<meta content="{NOM} — طبيبة الأورام والعلاج بالأشعة بالدار البيضاء" property=og:site_name>', head)
    if image_alt:
        head = re.sub(r'<meta content="[^"]*" property=og:image:alt>',
                      f'<meta content="{image_alt}" property=og:image:alt>', head)
    head = re.sub(rf'<meta content="?{re.escape(SITE)}/{slug}"? property=og:url>',
                  f"<meta content={url} property=og:url>", head)
    head = head.replace(f'<link rel="canonical" href="{SITE}/{slug}">', f'<link rel="canonical" href="{url}">')
    head = re.sub(r'(href|src)=(?!["/]|https?:)([\w./-]+)', r"\1=/\2", head)
    # polices latines non préchargées en arabe (le texte est en Cairo ; audit SEO technique, déc. 2026)
    head = re.sub(r"<link rel=preload href=/fonts/(?:PlusJakartaSans|Inter2)-[\w-]+\.woff2 as=font type=font/woff2 crossorigin>", "", head)
    if "Cairo-arabic" not in head:
        head = head.replace("<link href=/css/ds.css", '<link rel=preload href=/fonts/Cairo-arabic-695c59aa.woff2 '
                            'as=font type=font/woff2 crossorigin><link href=/css/ds.css')
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
    d = json.loads(m.group(2))
    g = []
    for n in d["@graph"]:
        i = str(n.get("@id", ""))
        if i.startswith(f"{SITE}/{slug}#"):
            n = dict(n, **{"@id": i.replace(f"{SITE}/{slug}#", f"{url}#")})
            if "url" in n:
                n["url"] = url
            if "inLanguage" in n:
                n["inLanguage"] = "ar-MA"
            for k in list(n):
                if isinstance(n.get(k), dict) and str(n[k].get("@id", "")).startswith(f"{SITE}/{slug}#"):
                    n[k] = {"@id": n[k]["@id"].replace(f"{SITE}/{slug}#", f"{url}#")}
            if i.endswith("#webpage"):
                n["name"] = titre
                n["description"] = description
                n["dateModified"] = date
                if "about" in n:
                    n["about"] = traduire_sujet(n["about"])
                if "lastReviewed" in n:
                    n["lastReviewed"] = date
        if noeuds and n.get("@type") in noeuds:
            n = noeuds[n["@type"]](n)
        g.append(n)
    d["@graph"] = g
    return head[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + head[m.end(2):]


def fil_ariane(noms):
    """Données structurées du fil d'Ariane : remplace les noms dans l'ordre."""
    def f(n):
        for item, nom in zip(n["itemListElement"], noms):
            item["name"] = nom
        return n
    return f


def nombres_ltr(c):
    """Garde de gauche à droite les nombres à milliers groupés (10 410), que le sens arabe inverserait (410 10)."""
    morceaux = re.split(r"(<[^>]+>)", c)
    for k in range(0, len(morceaux), 2):
        morceaux[k] = re.sub(r"(?<![\d.,])(\d{1,3}(?:[ \xa0]\d{3})+)(?!\d)",
                             lambda m: "<span dir=ltr>" + m.group(1).replace(" ", "\xa0") + "</span>", morceaux[k])
    return "".join(morceaux)


def faq_jsonld(c, url):
    if 'id="faq"' in c:  # seulement la section FAQ (pas les autres accordéons de la page)
        c = c[c.index('id="faq"'):]
    items = re.findall(r'<summary>((?:(?!</summary>).)*)</summary>\s*<div class="?(?:acc-body|ct-faq-a)"?>(.*?)</div></details>',
                       c, re.S)
    return {"@type": "FAQPage", "@id": f"{url}#faq", "inLanguage": "ar-MA",
            "mainEntity": [{"@type": "Question", "name": texte(q),
                            "acceptedAnswer": {"@type": "Answer", "text": texte(r)}} for q, r in items]}


def mois(date):
    a, m, _ = date.split("-")
    return f"{MOIS[m]} {a}"


def page(slug, T, D, titre, description, date, fil, permis=(), optionnels=None, fragments_opt=(), noeuds=None):
    """Page au gabarit standard (<main>…</main>) : textes T (fragments) puis D (textes entiers).

    optionnels : libellés communs à plusieurs pages, remplacés seulement s'ils sont présents.
    fragments_opt : fragments (français, arabe) communs, remplacés seulement s'ils sont présents.
    noeuds : fonctions supplémentaires par type de donnée structurée (voir entete).
    """
    fr = open(f"{slug}.html", encoding="utf-8").read()
    i, j = fr.index("<main"), fr.index("</main>") + len("</main>")
    c = fr[i:j].replace("&nbsp;", " ").replace("\xa0", " ").replace("\u202f", " ")
    # Références ajoutées sous les sources (p50_sources_verifiables) : remises après traduction
    c = re.sub(r' <span class="src-ref"[^>]*>.*?</span>(?=</li>)', "", c)
    for avant, apres in T:
        c = remplacer(c, avant, apres)
    for avant, apres in fragments_opt:
        c = c.replace(avant, apres)
    c = textes(c, D)
    if optionnels:
        c = textes(c, {k: v for k, v in optionnels.items() if re.search(r">\s*" + re.escape(k) + r"\s*<", c)})
    c = communs(c)
    c = avis_arabe_en_premier(c)
    c = chemins_absolus(c)
    controle(c, permis)
    c = nombres_ltr(c)
    url = f"{SITE}/ar/{slug}"
    noeuds = dict(noeuds or {}, BreadcrumbList=fil_ariane(fil))
    if "FAQPage" in fr[:i]:
        noeuds["FAQPage"] = lambda n: faq_jsonld(c, url)
    head = entete(fr[:fr.index("<body")], slug, titre, description, date, noeuds=noeuds)
    fin = communs(fr[j:]).replace('aria-label="Contacter le Dr Bentahila sur WhatsApp"',
                                  'aria-label="تواصل مع د. بنتهيلة عبر واتساب"')
    open(f"ar/{slug}.html", "w", encoding="utf-8").write(head + fr[fr.index("<body"):i] + c + fin)
    print(f"ar/{slug}.html écrit")
