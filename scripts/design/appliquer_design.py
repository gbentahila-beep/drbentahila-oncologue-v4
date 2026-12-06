#!/usr/bin/env python3
"""Applique le nouveau design (css/ds.css) à une ou plusieurs pages HTML.

Usage : python3 scripts/design/appliquer_design.py page1.html [page2.html ...]

Ce que fait le script, page par page :
  1. En-tête HTML : retire les anciennes feuilles de style et les blocs <style>,
     ajoute ds.css, précharge les deux polices, remplace les favicons.
  2. Menu et pied de page : nouveau logo, styles en ligne retirés.
  3. Bandeau cookies et Google Analytics retirés (cookie-consent.js).
  4. Pages de contenu (div.pg-wrap) : en-tête en deux colonnes (titre, résumé,
     auteur, boutons | image), puis deux colonnes (sommaire repliable + bloc
     rendez-vous | contenu découpé en blocs blancs par titre h2).
     Encadrés, tableaux, fiche médecin et appel à l'action passent en classes.

Ce que le script ne change jamais : URL, <title>, méta description, H1, textes,
données structurées JSON-LD, liens internes. Un contrôle final le vérifie et
refuse d'écrire la page si l'un de ces éléments a changé.
"""
import re
import sys
from bs4 import BeautifulSoup, NavigableString, Tag

WA = ("https://wa.me/212782426808?text=Bonjour%20Dr%20Bentahila%2C%20je%20souhaite%20prendre%20rendez-vous.")
SVG_CAL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4.5" width="18" height="16" rx="3"/>'
           '<path d="M16 2.5v4M8 2.5v4M3 10h18"/></svg>')
SVG_WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97'
          '-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65'
          '-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24'
          '-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 '
          '4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.28-.2-.57'
          '-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 '
          '4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.89-9.88 9.89m8.41-18.3A11.82'
          ' 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45'
          'h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.17-3.48-8.41"/></svg>')

SVG_MENU = ('<svg viewBox="0 0 24 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
            'aria-hidden="true"><path d="M2 2h20M2 9h20M2 16h20"/></svg>')
FAVICONS = ('<link rel=icon href=favicon.ico?v=2 sizes=48x48>'
            '<link rel=icon href=assets/logo/logo.svg?v=2 type=image/svg+xml>'
            '<link rel=apple-touch-icon href=assets/logo/apple-touch-icon.png?v=2>'
            '<meta name=theme-color content="#0b2f57">')
POLICES = ('<link rel=preload href=fonts/PlusJakartaSans-latin-800.woff2 as=font type=font/woff2 crossorigin>'
           '<link rel=preload href=fonts/Inter2-latin-400.woff2 as=font type=font/woff2 crossorigin>')
FEUILLE = '<link href=css/ds.css?v=1 rel=stylesheet>'

SOURCEMENT = {"Cancers traités": "Cancers traités", "Traitements": "Traitements", "Articles": "Guide patient",
              "مقالات": "دليل المرضى"}


# --------------------------------------------------------------------------- contrôles
def empreinte(s):
    """Éléments qui ne doivent pas bouger : titre, description, canonical, H1, JSON-LD, textes, liens."""
    soup = BeautifulSoup(s, "html.parser")
    titre = soup.title.get_text() if soup.title else ""
    desc = soup.find("meta", attrs={"name": "description"})
    canon = soup.find("link", rel="canonical")
    h1 = soup.find("h1")
    jsons = sorted(t.get_text().strip() for t in soup.find_all("script", type="application/ld+json"))
    corps = soup.find("div", class_="pg-body") or soup.find("main") or soup.body
    textes_h2 = [h.get_text(" ", strip=True) for h in soup.find_all(["h2", "h3"])]
    liens = sorted(a.get("href") for a in soup.find_all("a") if a.get("href"))
    return {
        "titre": titre,
        "description": desc.get("content") if desc else None,
        "canonical": canon.get("href") if canon else None,
        "h1": h1.get_text(" ", strip=True) if h1 else None,
        "jsonld": jsons,
        "h2h3": textes_h2,
        "liens_internes": sorted(set(l for l in liens if not l.startswith(("http", "tel:", "mailto:", "#")))),
    }


def mots(s):
    """Texte visible du contenu principal, pour vérifier qu'aucun mot n'a disparu."""
    soup = BeautifulSoup(s, "html.parser")
    for t in soup(["script", "style", "svg", "noscript"]):
        t.decompose()
    zone = soup.find(class_="pg-main") or soup.find(class_="pg-body") or soup.body
    return re.sub(r"\s+", " ", zone.get_text(" ")).strip() if zone else ""


# --------------------------------------------------------------------------- en-tête HTML
def traiter_head(s):
    head_fin = s.index("</head>") if "</head>" in s else s.index("<body")
    head, reste = s[:head_fin], s[head_fin:]
    head = re.sub(r"<style\b.*?</style>", "", head, flags=re.S)
    head = re.sub(r'<link[^>]*css/site-[0-9a-f]+\.css[^>]*>', "", head)
    head = re.sub(r'<link[^>]*dr-bentahila-widgets\.css[^>]*>', "", head)
    head = re.sub(r'<link[^>]*rel=preload[^>]*as=font[^>]*>', "", head)
    head = re.sub(r'<link[^>]*as=font[^>]*rel=preload[^>]*>', "", head)
    head = re.sub(r'<link href=img00\.png rel=icon type=image/png>', "", head)
    head = re.sub(r'<link[^>]*rel=apple-touch-icon[^>]*>', "", head)
    if "css/ds.css" not in head:
        head += FAVICONS + POLICES + FEUILLE
    # les blocs <style> du body (anciens widgets) disparaissent aussi
    reste = re.sub(r"<style\b.*?</style>", "", reste, flags=re.S)
    reste = re.sub(r'<link[^>]*dr-bentahila-widgets\.css[^>]*>', "", reste)
    return head + reste


# --------------------------------------------------------------------------- menu, pied, scripts
def traiter_commun(s):
    s = s.replace("<script defer src=cookie-consent.js></script>", "")
    s = re.sub(r'<script[^>]*src="?/?cookie-consent\.js[^>]*></script>', "", s)
    # logo du menu
    s = re.sub(r'(<a class=nav-logo[^>]*>)\s*<picture>.*?</picture>',
               r'\1<img src=assets/logo/logo.svg?v=2 alt="" width=22 height=48>', s, count=1, flags=re.S)
    # logo du pied de page
    s = re.sub(r'<picture><source srcset=/?img00\.webp type=image/webp><img[^>]*class=ft-logo[^>]*></picture>',
               '<img class=ft-logo src=assets/logo/logo-blanc.svg?v=2 alt="" width=29 height=64 loading=lazy>', s)
    # flèches ▾ du menu remplacées par un chevron dessiné en CSS
    s = s.replace(" ▾</a>", '<span class=chev aria-hidden=true></span></a>')
    # liens « second avis » du menu : style en ligne -> classe
    s = re.sub(r'<a style="font-weight:700;color:var\(--sky\);border-top:1px solid var\(--border\);'
               r'margin-top:\.3rem;padding-top:\.5rem;" href=', "<a class=dd-plus href=", s)
    s = s.replace("<a href=traitements-cancer-casablanca style=font-weight:700;>",
                  "<a class=dd-tete href=traitements-cancer-casablanca>")
    # icône du menu (l'ancienne avait des attributs mal formés) et icône WhatsApp complète en barre mobile
    s = re.sub(r'(<button class=ham-btn[^>]*>)<svg.*?</svg>', r'\1' + SVG_MENU, s, count=1, flags=re.S)
    s = re.sub(r'(class=tm-wa rel=noopener target=_blank>)<svg.*?</svg>', lambda m: m.group(1) + SVG_WA, s,
               count=1, flags=re.S)
    return s


# --------------------------------------------------------------------------- pages de contenu
def frag(html):
    return BeautifulSoup(html, "html.parser")


def aplatir(noeud):
    """Déballe les div sans classe qui contiennent des h2 (anciens conteneurs de mise en page)."""
    for ch in list(noeud.children):
        if isinstance(ch, Tag) and ch.name == "div" and not ch.get("class") and ch.find("h2"):
            yield from aplatir(ch)
        else:
            yield ch


def classer_encadres(zone):
    for d in zone.find_all("div", style=True):
        st = d["style"].replace(" ", "").lower()
        if "background:#fff7e6" in st:
            d["class"] = ["callout", "callout-alerte"]
        elif "background:#fdecec" in st:
            d["class"] = ["callout", "callout-urgence"]
        elif re.search(r"background:#(f5f8fc|eef6fc|f0f7ff|e8f3fc)", st) and not d.get("class"):
            d["class"] = ["callout", "callout-info"]


def boutons(zone):
    """Liens stylés en ligne comme des boutons -> classes de boutons ; leur conteneur flex -> .btns."""
    for a in zone.find_all("a", style=True):
        if a.find_parent(class_="cta-medical"):
            continue
        st = a["style"].replace(" ", "").lower()
        if "background:#25d366" in st:
            a["class"] = ["btn", "btn-wa"]
        elif "background:var(--sky)" in st or "background:var(--navy)" in st:
            a["class"] = ["btn", "btn-p"]
        elif "background:#fff" in st and "border" in st:
            a["class"] = ["btn", "btn-o"]
        else:
            continue
        par = a.parent
        if par.name == "div" and "display:flex" in par.get("style", "").replace(" ", ""):
            par["class"] = ["btns"]


def grilles(zone):
    for d in zone.find_all("div", style=True):
        if "display:grid" in d["style"].replace(" ", "") and not d.get("class"):
            d["class"] = ["grille-auto"]


def ancres(zone):
    """Donne une ancre aux h2 qui n'en ont pas, pour le sommaire (le texte des titres ne change pas)."""
    import unicodedata
    pris = {h.get("id") for h in zone.find_all(id=True)}
    for h in zone.find_all("h2"):
        if h.get("id") or "related-h" in (h.get("class") or []):
            continue
        base = unicodedata.normalize("NFKD", h.get_text(" ", strip=True)).encode("ascii", "ignore").decode().lower()
        base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:40].strip("-") or "section"
        ident, k = base, 2
        while ident in pris:
            ident, k = f"{base}-{k}", k + 1
        pris.add(ident)
        h["id"] = ident


def tableaux(zone):
    for t in zone.find_all("table"):
        parent = t.parent
        if parent.name == "div" and not parent.get("class"):
            parent.attrs = {"class": ["tbl-wrap"]}
        else:
            w = zone.new_tag("div", attrs={"class": "tbl-wrap"})
            t.wrap(w)
        ths = [th.get_text(" ", strip=True) for th in t.select("thead th")]
        lignes = t.select("tbody tr") or t.find_all("tr")
        if ths and all(len(tr.find_all("td")) == len(ths) for tr in lignes):
            t["class"] = t.get("class", []) + ["empile"]
            for tr in lignes:
                for td, lab in zip(tr.find_all("td"), ths):
                    td["data-label"] = lab


def fiche_medecin(zone):
    for bloc in zone.find_all("div", class_="oncologue-block"):
        carte = bloc.find("aside", class_="oncologue-card")
        if carte:
            pic = carte.find("picture")
            if pic:
                pic.replace_with(frag(
                    '<picture><source srcset=dr-rita-bentahila-avatar.webp type=image/webp>'
                    '<img class=oc-photo src=dr-rita-bentahila-avatar.jpg alt="Dr Rita Bentahila, oncologue '
                    'radiothérapeute à Casablanca" width=72 height=72 loading=lazy decoding=async></picture>'))
            txt = zone.new_tag("div", attrs={"class": "ob-txt"})
            for ch in [c for c in list(bloc.children) if c is not carte]:
                txt.append(ch.extract())
            bloc.insert(0, txt)


def nettoyer_styles(zone):
    for t in zone.find_all(style=True):
        del t["style"]


def construire_contenu(s):
    i = s.find("<div class=pg-wrap")
    if i < 0:
        return s
    j = s.find("<footer", i)
    soup = BeautifulSoup(s[i:j], "html.parser")
    wrap = soup.find("div", class_="pg-wrap")

    bc = wrap.find("nav", class_="breadcrumb")
    badge = wrap.find(class_="pg-badge")
    h1 = wrap.find("h1")
    meta = wrap.find(class_="article-meta")
    toc = wrap.find("nav", class_="pg-toc")
    img = wrap.find("img", class_="pg-img")
    pic = img.parent if img is not None and img.parent.name == "picture" else img
    body = wrap.find("div", class_="pg-body")
    # sortis de l'arbre avant tout traitement : sur certaines pages ils sont restés dans pg-body
    pnrow = wrap.find("div", class_="pnrow")
    pnrow = pnrow.extract() if pnrow else None
    related = wrap.find("section", class_="related-articles")
    if related is None and wrap.find("h2", class_="related-h"):
        # pages liées sans leur <section> : on les regroupe
        h = wrap.find("h2", class_="related-h")
        grille = h.find_next_sibling("div", class_="related-grid")
        related = soup.new_tag("section", attrs={"class": "related-articles", "aria-label": "Articles liés"})
        h.insert_before(related)
        related.append(h.extract())
        if grille:
            related.append(grille.extract())
    related = related.extract() if related else None
    scripts = [sc.extract() for sc in wrap.find_all("script")]

    classer_encadres(body)
    boutons(body)
    grilles(body)
    ancres(body)
    tableaux(body)
    fiche_medecin(body)

    # ---- découpage du contenu en blocs, un par h2
    noeuds = [n for n in aplatir(body) if not (isinstance(n, NavigableString) and not n.strip())]
    noeuds = [n for n in noeuds if not (isinstance(n, Tag) and n.name == "script")]
    lead_html = None
    if noeuds and isinstance(noeuds[0], Tag) and "cp-intro" in (noeuds[0].get("class") or []):
        ps = noeuds[0].find_all(recursive=False)
        if len(ps) == 1 and ps[0].name == "p":
            lead_html = ps[0].decode_contents()
            noeuds.pop(0)
    blocs, courant = [], []
    for n in noeuds:
        if isinstance(n, Tag) and n.name == "h2":
            if courant:
                blocs.append(courant)
            courant = [n]
        else:
            courant.append(n)
    if courant:
        blocs.append(courant)

    sections = []
    for b in blocs:
        h2 = b[0] if isinstance(b[0], Tag) and b[0].name == "h2" else None
        cls = ["blk"]
        hid = h2.get("id") if h2 else None
        if hid == "essentiel":
            cls.append("blk-intro")
        elif hid == "sources":
            cls.append("blk-sources")
        elif h2 is None:
            cls.append("blk-reponse")
        sections.append((cls, "".join(str(x) for x in b)))

    # ---- sommaire : libellés existants si présents, sinon texte des h2
    libelles = {}
    if toc:
        for a in toc.find_all("a"):
            libelles[a["href"].lstrip("#")] = a.get_text(strip=True)
    liens = []
    for h in body.find_all("h2"):
        if h.get("id"):
            liens.append((h["id"], libelles.get(h["id"], h.get_text(" ", strip=True))))

    # ---- en-tête de page
    parent_fil = None
    if bc:
        a = bc.find_all("a")
        if len(a) >= 2:
            parent_fil = a[-1].get_text(strip=True)
    eyebrow = SOURCEMENT.get(parent_fil, parent_fil or (badge.get_text(strip=True) if badge else ""))
    if lead_html is None:
        d = re.search(r'<meta content="([^"]*)" name=description>', s)
        lead_html = d.group(1) if d else ""
        lead_html = re.sub(r"\s*(Dr Rita Bentahila, Casablanca|par le Dr Rita Bentahila|Dr Rita Bentahila)\.?$", "",
                           lead_html).rstrip(" ,.") + "."
    h1["class"] = ["pg-h1"]
    meta_txt = meta.get_text(" ", strip=True) if meta else ""
    parts = meta_txt.split(" — ")
    meta_html = ""
    if meta_txt:
        auteur = parts[0].replace("Dr Rita Bentahila", "<strong>Dr Rita Bentahila</strong>")
        date = parts[1] if len(parts) > 1 else ""
        meta_html = ('<div class=article-meta><img class=am-av src=dr-rita-bentahila-avatar.jpg alt="" width=44 '
                     f'height=44><span>{auteur}<br>{date}</span></div>')
    if img is not None:
        img["loading"] = "eager"
        img["fetchpriority"] = "high"
    tete = (
        '<div class=pg-head><div class="ds-wrap pg-head-in"><div class=pg-head-txt>'
        f'{bc}<span class=eyebrow>{eyebrow}</span>{h1}<p class=pg-lead>{lead_html}</p>{meta_html}'
        '<div class=btns>'
        f'<a class="btn btn-p" href=contact>{SVG_CAL}Prendre rendez-vous</a>'
        f'<a class="btn btn-wa" href="{WA}" rel=noopener target=_blank>{SVG_WA}WhatsApp</a>'
        '</div></div>'
        + (f'<figure class=pg-head-fig>{pic}</figure>' if pic is not None else "")
        + '</div></div>'
    )

    aside = ""
    if liens:
        nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in liens)
        aside = (
            '<aside class=pg-aside><details class=toc id=toc><summary>Sur cette page</summary>'
            f'<nav aria-label="Sur cette page">{nav}</nav></details>'
            "<script>if(matchMedia('(min-width:961px)').matches)document.getElementById('toc').open=true</script>"
            '<div class=aside-rdv><p>Un avis sur votre dossier ?</p>'
            '<small>Consultations à Casablanca : Hôpital Cheikh Khalifa et Hôpital Général de Casablanca.</small>'
            f'<a class="btn btn-p" href=contact>Prendre rendez-vous</a>'
            f'<a class="btn btn-wa" href="{WA}" rel=noopener target=_blank>WhatsApp</a></div></aside>'
        )
    corps = "".join(f'<section class="{" ".join(c)}">{h}</section>' for c, h in sections)
    principal = f'<div class=pg-main>{corps}{pnrow or ""}</div>'
    disposition = (f'<div class="ds-wrap pg-layout">{aside}{principal}</div>' if aside
                   else f'<div class="ds-wrap pg-layout pg-layout-seul">{principal}</div>')
    suite = ""
    if related:
        suite = f'<div class=ds-wrap>{related}</div>'
    # tout autre élément resté dans l'ancien conteneur est conservé tel quel, après le contenu
    connus = [x for x in (bc, badge, h1, meta, toc, pic, body) if x is not None]
    restes = [c for c in wrap.find_all(recursive=False) if c not in connus]
    restes_html = "".join(str(c) for c in restes)
    if restes_html.strip():
        suite = f'<div class=ds-wrap>{restes_html}</div>' + suite
    js = "".join(str(x) for x in scripts)
    nouveau = f'<main class=pg-wrap id=contenu>{tete}{disposition}{suite}{js}</main>'
    nouveau_soup = BeautifulSoup(nouveau, "html.parser")
    nettoyer_styles(nouveau_soup.find(class_="pg-layout"))
    if nouveau_soup.find(class_="related-articles"):
        nettoyer_styles(nouveau_soup.find(class_="related-articles"))
    return s[:i] + str(nouveau_soup) + s[j:]


SCRIPT_TOC = ("<script>(function(){var l=document.querySelectorAll('.toc nav a');if(!l.length||!('IntersectionObserver'"
              " in window))return;var m={};l.forEach(function(a){m[a.getAttribute('href').slice(1)]=a});var o=new "
              "IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){l.forEach(function(a){a."
              "classList.remove('actif')});var a=m[e.target.id];if(a)a.classList.add('actif')}})},{rootMargin:'-20% 0px"
              " -70% 0px'});Object.keys(m).forEach(function(k){var h=document.getElementById(k);if(h)o.observe(h)})})()"
              "</script>")


AR = [
    ('<summary>Sur cette page</summary>', '<summary>في هذه الصفحة</summary>'),
    ('aria-label="Sur cette page"', 'aria-label="في هذه الصفحة"'),
    ('<p>Un avis sur votre dossier ?</p>', '<p>هل تريد رأياً في ملفك الطبي؟</p>'),
    ('<small>Consultations à Casablanca : Hôpital Cheikh Khalifa et Hôpital Général de Casablanca.</small>',
     '<small>استشارات في الدار البيضاء: مستشفى الشيخ خليفة والمستشفى العام بالدار البيضاء.</small>'),
    ('Prendre rendez-vous</a>', 'حجز موعد</a>'),
    ('</svg>WhatsApp</a>', '</svg>واتساب</a>'),
    ('target="_blank">WhatsApp</a>', 'target="_blank">واتساب</a>'),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء"'),
    ('href="contact"', 'href="/contact"'),
    ('href=css/ds.css', 'href=/css/ds.css'), ('href=fonts/', 'href=/fonts/'), ('href=favicon.ico', 'href=/favicon.ico'),
    ('=assets/logo/', '=/assets/logo/'), ('="dr-rita-bentahila-avatar', '="/dr-rita-bentahila-avatar'),
    ('=dr-rita-bentahila-avatar', '=/dr-rita-bentahila-avatar'),
]


def localiser_ar(n):
    """Pages arabes : libellés ajoutés traduits, chemins absolus, styles en ligne du menu retirés."""
    wa_ar = re.search(r'href="?(https://wa\.me/[^" >]+)"? aria-label=واتساب class=tm-wa', n)
    for a, b in AR:
        n = n.replace(a, b)
    if wa_ar:
        n = n.replace(WA.replace("&", "&amp;"), wa_ar.group(1)).replace(WA, wa_ar.group(1))
    # styles en ligne (direction, row-reverse) du bandeau, du menu et du tiroir : le sens vient de <html dir=rtl>
    debut, fin = n.find("<div aria-label=\"إجراءات سريعة\""), n.find("<main")
    if 0 <= debut < fin:
        zone = re.sub(r' style=("[^"]*"|[^ >]+)', "", n[debut:fin])
        n = n[:debut] + zone + n[fin:]
    return n


def appliquer(chemin):
    s = open(chemin, encoding="utf-8").read()
    avant = empreinte(s)
    texte_avant = mots(s)
    n = traiter_head(s)
    n = traiter_commun(n)
    n = construire_contenu(n)
    if chemin.startswith("ar/"):
        n = localiser_ar(n)
    if ("class=toc" in n or "class=\"toc\"" in n) and SCRIPT_TOC not in n:
        n = n.replace("</body>", SCRIPT_TOC + "</body>")
    apres = empreinte(n)
    for k in avant:
        if k == "liens_internes":
            manquants = set(avant[k]) - set(apres[k])
            assert not manquants, f"{chemin} : liens perdus {manquants}"
        else:
            assert avant[k] == apres[k], f"{chemin} : '{k}' a changé"
    # tous les mots du contenu d'origine doivent rester présents dans la page
    texte_apres = re.sub(r"\s+", " ", BeautifulSoup(n, "html.parser").get_text(" "))
    perdus = [m for m in set(texte_avant.split()) - {"▾"} if m not in texte_apres]
    assert not perdus, f"{chemin} : mots perdus {perdus[:20]}"
    open(chemin, "w", encoding="utf-8").write(n)
    print("ok", chemin)


if __name__ == "__main__":
    echecs = []
    for p in sys.argv[1:]:
        try:
            appliquer(p)
        except AssertionError as err:
            echecs.append(str(err))
    for e in echecs:
        print("REFUS", e)
