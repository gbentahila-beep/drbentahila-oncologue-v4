"""Fabrique une nouvelle page de contenu à partir du gabarit d'une page existante (même en-tête, menu, pied de page).

Seuls changent : les balises <head> propres à la page, le bloc JSON-LD et le contenu de <main>.
La description du contenu (titres, blocs, FAQ, sources…) est donnée par un dictionnaire (voir scripts/seo/contenu/n*.py).
"""
import json
import re
import sys

sys.path.insert(0, "scripts/design")
sys.path.insert(0, "scripts/seo")
from outils_pages import texte  # noqa: E402
from donnees_structurees import PERSONNE, CHEIKH, GENERAL, SITE  # noqa: E402

FLECHE_G = ('<svg fill="none" height="14" stroke="currentColor" stroke-width="2.5" viewbox="0 0 24 24" width="14">'
            '<polyline points="15 18 9 12 15 6"></polyline></svg>')
FLECHE_D = ('<svg fill="none" height="14" stroke="currentColor" stroke-width="2.5" viewbox="0 0 24 24" width="14">'
            '<polyline points="9 18 15 12 9 6"></polyline></svg>')


def _attr(v):
    assert '"' not in v, v
    return v


def construire(gabarit, p):
    h = open(gabarit, encoding="utf-8").read()
    url = SITE + "/" + p["slug"]
    ancien_url = re.search(r'<link rel="canonical" href="([^"]+)">', h).group(1)
    anciens = [re.search(r"<title>(.*?)</title>", h).group(1),
               re.search(r'<meta content="([^"]*)" name=description>', h).group(1),
               re.search(r'<h1 class="pg-h1">(.*?)</h1>', h).group(1)]

    # ---- <head>
    def meta(nom, attr, valeur):
        nonlocal h
        motif = r'<meta content=("[^"]*"|[^ >]+) ' + attr + "=" + re.escape(nom) + ">"
        assert len(re.findall(motif, h)) == 1, nom
        h = re.sub(motif, lambda m: f'<meta content="{_attr(valeur)}" {attr}={nom}>', h)

    assert len(p["description"]) <= 160, len(p["description"])
    assert len(p["titre"]) <= 62, len(p["titre"])
    h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{p['titre']}</title>", h, count=1)
    meta("description", "name", p["description"])
    meta("og:url", "property", url)
    meta("og:title", "property", p["titre"])
    meta("og:description", "property", p["description"])
    meta("twitter:title", "name", p["titre"])
    meta("twitter:description", "name", p["description"])
    image = SITE + "/" + p["image"]["base"] + ".jpg"
    meta("og:image", "property", image)
    from PIL import Image
    larg, haut = Image.open(p["image"]["base"] + ".jpg").size
    meta("og:image:width", "property", str(larg))
    meta("og:image:height", "property", str(haut))
    meta("twitter:image", "name", image)
    if re.search(r"property=og:image:alt>", h):
        meta("og:image:alt", "property", p["image"]["alt"])
    for avant, apres in [(f'href="{ancien_url}"', f'href="{url}"')]:
        assert h.count(avant) == 3, h.count(avant)  # canonical + hreflang fr + x-default
        h = h.replace(avant, apres)

    # ---- <main>
    toc = "".join(f'<a href="#{b["id"]}">{b["court"]}</a>' for b in p["blocs"])
    toc += '<a href="#prise-en-charge">Prise en charge</a><a href="#faq">FAQ</a><a href="#sources">Sources</a>'
    ariane = " › ".join([f'<a href="{href}">{nom}</a>' for nom, href in p["ariane"]] + [p["ariane_courant"]])
    img = p["image"]
    sources_img = ""
    if img.get("avif"):
        sources_img += f'<source srcset="{img["base"]}.avif" type="image/avif"/>'
    sources_img += f'<source srcset="{img["base"]}.webp" type="image/webp"/>'
    entete = (
        '<div class="pg-head"><div class="ds-wrap pg-head-in"><div class="pg-head-txt">'
        f'<nav class="breadcrumb">{ariane}</nav><span class="eyebrow">{p["surtitre"]}</span>'
        f'<h1 class="pg-h1">{p["h1"].replace(" :", "\u00a0:").replace(" ?", "\u00a0?")}</h1><p class="pg-lead">{p["chapo"]}</p>'
        '<div class="article-meta"><img alt="" class="am-av" height="44" src="dr-rita-bentahila-avatar-88.jpg" width="44"/>'
        '<span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute)<br/>Mis à jour en ' + p.get("mois", "novembre 2026") + '</span></div>'
    )
    m_btns = re.search(r'<div class="btns">.*?</div></div><figure class="pg-head-fig">', h, re.S)
    entete += m_btns.group(0)[: -len('</div><figure class="pg-head-fig">')] + "</div>"
    entete += (f'<figure class="pg-head-fig"><picture>{sources_img}<img alt="{_attr(img["alt"])}" class="pg-img" decoding="async" '
               f'fetchpriority="high" loading="eager" src="{img["base"]}.jpg"/></picture></figure></div></div>')
    # Encadré « appel » : titre + hôpitaux + boutons Appeler / WhatsApp / demande en ligne (bloc du gabarit)
    actions = re.search(r"<div class=cta-actions>.*?</p></div>", h, re.S).group(0)
    for b in p["blocs"]:
        if "cta" in b:
            b["html"] += ('<div class="cta-medical"><div><div>' + b["cta"] + "</div><div>Hôpital Universitaire International "
                          "Cheikh Khalifa &amp; Hôpital Général de Casablanca</div></div>" + actions + "</div>")
    m_aside_rdv = re.search(r'<div class="aside-rdv">.*?</div>', h, re.S).group(0)
    aside = ('<aside class="pg-aside"><details class="toc" id="toc"><summary>Sur cette page</summary>'
             f'<nav aria-label="Sur cette page">{toc}</nav></details>'
             "<script>if(matchMedia('(min-width:961px)').matches)document.getElementById('toc').open=true</script>"
             f"{m_aside_rdv}</aside>")
    blocs = ""
    for i, b in enumerate(p["blocs"]):
        cls = "blk blk-intro" if i == 0 else "blk"
        blocs += f'<section class="{cls}"><h2 id="{b["id"]}">{b["titre"]}</h2>{b["html"]}</section>'
    carte = re.search(r'<aside aria-label="Profil du médecin" class="oncologue-card">.*?</aside>', h, re.S).group(0)
    blocs += ('<section class="blk"><h2 id="prise-en-charge">Votre prise en charge avec le Dr Bentahila</h2>'
              f'<div class="oncologue-block"><div class="ob-txt">{p["prise_en_charge"]}</div>{carte}</div></section>')
    det = "".join('<details class="acc-it"' + (' open=""' if k == 0 else "") + f'><summary>{q}</summary><div class="acc-body">{r}</div></details>'
                  for k, (q, r) in enumerate(p["faq"]))
    lex = "".join(f"<dt><dfn>{t}</dfn></dt><dd>{d}</dd>" for t, d in p["lexique"])
    blocs += (f'<section class="blk"><h2 id="faq">Questions fréquentes</h2><div class="faq-mini"><div class="acc-list">{det}</div></div>'
              '<section aria-label="Lexique" id="lexique"><details class="acc-block"><summary>Lexique : les mots techniques expliqués</summary>'
              f'<div class="acc-block-body"><dl>{lex}</dl></div></details></section></section>')
    src = "".join(f"<li><strong>{t}.</strong> Ce qui change pour vous : {c}</li>" for t, c in p["sources"])
    blocs += ('<section class="blk blk-sources"><h2 id="sources">Sources scientifiques et ce qui change pour vous</h2>'
              f'<details class="acc-block"><summary>Voir les références scientifiques</summary><div class="acc-block-body"><ul>{src}</ul></div></details></section>')
    (pn_nom, pn_href), (sv_nom, sv_href) = p["precedent"], p["suivant"]
    blocs += (f'<div class="pnrow"><a class="pnb" href="{pn_href}">{FLECHE_G}<div><span class="pnl">Précédent</span>{pn_nom}</div></a>'
              f'<a class="pnb pnb-r" href="{sv_href}"><div><span class="pnl">Suivant</span>{sv_nom}</div>{FLECHE_D}</a></div>')
    liees = "".join(f'<a class="rel-card" href="{href}"><span class="rel-card-label">{lab}</span><span class="rel-card-title">{nom}</span></a>'
                    for lab, nom, href in p["liees"])
    main = (f'<main class="pg-wrap" id="contenu">{entete}<div class="ds-wrap pg-layout">{aside}<div class="pg-main">{blocs}</div></div>'
            '<div class="ds-wrap"><section aria-label="Articles connexes" class="related-articles" style="margin-bottom:0;padding-bottom:.5rem">'
            f'<h2 class="related-h">Approfondir — pages liées</h2><div class="related-grid">{liees}</div></section></div></main>')
    i, j = h.find("<main"), h.find("</main>") + len("</main>")
    h = h[:i] + main + h[j:]

    # ---- JSON-LD
    page = {"@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": texte(p["h1"]), "description": p["description"],
            "inLanguage": "fr-MA", "isPartOf": {"@id": SITE + "/#website"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": image},
            "datePublished": p["date"], "dateModified": p["date"], "lastReviewed": p["date"],
            "author": {"@id": PERSONNE["@id"]}, "reviewedBy": {"@id": PERSONNE["@id"]},
            "audience": {"@type": "MedicalAudience", "audienceType": "Patient"},
            "about": {"@id": url + "#sujet"},
            "citation": [{"@type": "CreativeWork", "name": texte(t)} for t, _ in p["sources"]],
            "breadcrumb": {"@id": url + "#breadcrumb"}}
    items = [(nom, SITE + ("/" if href == "/" else "/" + href)) for nom, href in p["ariane"]] + [(p["ariane_courant"], url)]
    ariane_ld = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": n, "item": u} for k, (n, u) in enumerate(items)]}
    sujet = dict(p["sujet"], **{"@id": url + "#sujet"})
    faq = {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": "fr-MA",
           "mainEntity": [{"@type": "Question", "name": texte(q), "acceptedAnswer": {"@type": "Answer", "text": texte(r)}} for q, r in p["faq"]]}
    graphe = {"@context": "https://schema.org", "@graph": [page, ariane_ld, sujet, faq, PERSONNE,
              {"@type": "Hospital", "@id": CHEIKH["@id"], "name": CHEIKH["name"]},
              {"@type": "Hospital", "@id": GENERAL["@id"], "name": GENERAL["name"]}]}
    jl = '<script type="application/ld+json">' + json.dumps(graphe, ensure_ascii=False, separators=(",", ":")) + "</script>"
    blocs_ld = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', h, re.S))
    assert len(blocs_ld) == 1
    h = h[:blocs_ld[0].start()] + jl + h[blocs_ld[0].end():]

    for a in anciens:
        assert a not in h, "reste de l'ancienne page : " + a
    return h


def ecrire_page(gabarit, p):
    h = construire(gabarit, p)
    open(p["slug"] + ".html", "w", encoding="utf-8").write(h)
    print("créée :", p["slug"] + ".html")
