#!/usr/bin/env python3
"""Reconstruit le corps d'une page selon les modèles de la refonte (A, B, C).

Usage : python3 scripts/refonte/build_page.py scripts/refonte/contenus/cancer_sein.py

Le fichier de contenu définit un dict CONTENT (voir contenus/cancer_sein.py).
Ce qui est conservé de la page existante : <head>, en-tête, H1, image, carte
du médecin, widget d'avis Google, lexique, sources, navigation précédent/suivant,
pages liées, pied de page. Ce qui est remplacé : le corps éditorial, le sommaire,
et la FAQ des données structurées (FAQPage), pour qu'elle corresponde au texte visible.
"""
import html
import importlib.util
import json
import re
import sys

STD_CTA = (
    '<div class="cta-medical" style="background:linear-gradient(135deg,#002b5c 0%,#0080cc 100%);'
    'color:#fff;padding:1.4rem 1.6rem;border-radius:10px;margin:1.6rem 0;display:flex;flex-wrap:wrap;'
    'align-items:center;justify-content:space-between;gap:1rem;"><div style="flex:1;min-width:220px;">'
    '<div style="font-weight:700;font-size:1.05rem;margin-bottom:.3rem;">{titre}</div>'
    '<div style="font-size:.92rem;opacity:.92;">{texte}</div></div>'
    '<a href="contact" style="background:#fff;color:#002b5c;font-weight:700;padding:.7rem 1.3rem;'
    'border-radius:6px;text-decoration:none;white-space:nowrap;">{bouton}</a></div>'
)
LIBELLES = {
    "fr": {"bouton": "Prendre rendez-vous →", "faq": "Questions fréquentes", "sources": "Sources",
           "voir_sources": "Voir les sources scientifiques", "contact": "contact"},
    "ar": {"bouton": "احجز موعدًا ←", "faq": "أسئلة شائعة", "sources": "المراجع",
           "voir_sources": "عرض المراجع العلمية", "contact": "/contact"},
}


def load(path):
    import os
    d = os.path.dirname(os.path.abspath(path))
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location("contenu", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CONTENT


def grab(s, start_pat, end_pat, required=True):
    """Extrait s[start:end] entre deux motifs (début inclus, fin exclue)."""
    m = re.search(start_pat, s, re.S)
    if not m:
        if required:
            raise SystemExit(f"motif introuvable : {start_pat}")
        return ""
    e = re.search(end_pat, s[m.end():], re.S)
    end = m.end() + e.start() if e else len(s)
    return s[m.start():end]


def balanced_div(s, start):
    """Renvoie l'index de fin du <div> (ou <aside>/<section>) ouvert à `start`."""
    tag = re.match(r"<(\w+)", s[start:]).group(1)
    depth = 0
    for m in re.compile(r"<(/?)%s\b[^>]*>" % tag).finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise SystemExit("balise non fermée")


def block(s, start_pat):
    m = re.search(start_pat, s)
    if not m:
        return ""
    return s[m.start():balanced_div(s, m.start())]


def faq_html(items):
    out = ['<div class=faq-mini><div class="acc-list">']
    for i, (q, a) in enumerate(items):
        op = " open" if i == 0 else ""
        out.append(f'<details class="acc-it"{op}><summary>{q}</summary><div class="acc-body">{a}</div></details>')
    out.append("</div></div>")
    return "".join(out)


def acc_html(items):
    out = ['<div class="acc-list">']
    items = [(it["q"], it["a"]) if isinstance(it, dict) else it for it in items]
    for i, (q, a) in enumerate(items):
        op = " open" if i == 0 else ""
        out.append(f'<details class="acc-it"{op}><summary>{q}</summary><div class="acc-body">{a}</div></details>')
    out.append("</div>")
    return "".join(out)


def table_html(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div style="overflow-x:auto;"><table style="font-size:.92rem;"><thead><tr>{th}</tr></thead>'
            f"<tbody>{tr}</tbody></table></div>")


def strip_tags(t):
    t = re.sub(r"<[^>]+>", "", t)
    return html.unescape(t).replace(" ", " ")


def replace_faq_jsonld(s, faq, page_url):
    entities = [{"@type": "Question", "name": strip_tags(q),
                 "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faq]
    done = False

    def fix(obj):
        nonlocal done
        if isinstance(obj, dict):
            if obj.get("@type") == "FAQPage":
                obj["mainEntity"] = entities
                done = True
            for v in obj.values():
                fix(v)
        elif isinstance(obj, list):
            for v in obj:
                fix(v)

    def repl(m):
        data = json.loads(m.group(2))
        fix(data)
        return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m.group(3)

    s = re.sub(r"(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)", repl, s, flags=re.S)
    if not done:  # pas de FAQPage existante : on en ajoute une
        data = {"@context": "https://schema.org", "@type": "FAQPage", "@id": page_url + "#faq",
                "mainEntity": entities}
        s = s.replace("</head>", '<script type="application/ld+json">' +
                      json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script></head>", 1)
    return s


def build(c):
    f = c["fichier"]
    L = LIBELLES[c.get("langue", "fr")]
    s = open(f, encoding="utf-8").read()

    if c.get("retirer_grille_haut"):  # ancienne grille de cartes placée au-dessus du corps (doublon de la nouvelle)
        j = s.index("<div class=pg-body>")
        s = re.sub(r'<section aria-label="[^"]*" class=subtype-section>.*?</section>', "", s[:j], flags=re.S) + s[j:]
    body_start = s.index("<div class=pg-body>")
    # fin du corps éditorial = début du bloc sources (conservé)
    m_src = re.search(c.get("fin", r'<h2 id="sources"'), s)
    if not m_src:
        raise SystemExit("section sources introuvable")
    tail = s[m_src.start():]

    # composants réutilisés
    card = block(s, r'<aside class="oncologue-card"')
    reviews = block(s, r'<div class="gr-widget"')
    reviews_js = grab(s, r'<script data-widget="google-reviews">', r"(?<=</script>)", required=False)
    lexique = grab(s, r'<section id="lexique"', r"(?<=</section>)", required=False)

    parts = ['<div class=pg-body><div style="margin:1.2rem 0 1rem 0;">']
    if "reponse" in c:  # modèle C : réponse directe en 2-3 phrases
        parts.append('<div class="cp-intro" style="font-size:1rem;">' + c["reponse"] + "</div>")
    else:
        parts.append(f'<h2 id="essentiel" style="margin-top:0;">{c["essentiel_titre"]}</h2>')
        parts.append('<div class="cp-intro"><ul style="margin:0;padding-left:1.1rem;">' +
                     "".join(f"<li>{x}</li>" for x in c["essentiel"]) + "</ul></div>")
    for sec in c["sections"]:
        parts.append(f'<h2 id="{sec["id"]}">{sec["titre"]}</h2>')
        for kind, val in sec["blocs"]:
            if kind == "html":
                parts.append(val)
            elif kind == "table":
                parts.append(table_html(*val))
            elif kind == "acc":
                parts.append(acc_html(val))
            elif kind == "cta":
                parts.append(STD_CTA.format(bouton=L["bouton"], **val).replace('href="contact"', f'href="{L["contact"]}"'))
            elif kind == "medecin":
                parts.append('<div class="oncologue-block">' + val + card + "</div>")
            elif kind == "avis":
                parts.append(reviews + reviews_js)
            else:
                raise SystemExit(f"bloc inconnu : {kind}")
    if c.get("faq_groupes"):  # page FAQ : questions regroupées par rubrique ; le balisage FAQPage les reprend toutes
        c["faq"] = [qa for _, _, qs in c["faq_groupes"] for qa in qs]
        for gid, gtitre, qs in c["faq_groupes"]:
            parts.append(f'<h2 id="{gid}">{gtitre}</h2>')
            parts.append(faq_html(qs))
    else:
        parts.append(f'<h2 id="faq">{c.get("faq_titre", L["faq"])}</h2>')
        parts.append(faq_html(c["faq"]))
    if lexique:
        # ne garder que les définitions des termes présents dans le nouveau texte
        texte = html.unescape(re.sub(r"<[^>]+>", " ", "".join(parts))).lower()
        texte = re.sub(r"[«»\u00a0]", " ", re.sub(r"\s+", " ", texte))

        def garder(m):
            terme = html.unescape(m.group(1)).lower().split(" (")[0].strip()
            return m.group(0) if terme and terme in texte else ""
        lexique = re.sub(r"<dt[^>]*><dfn>(.*?)</dfn></dt><dd[^>]*>.*?</dd>", garder, lexique, flags=re.S)
        if re.search(r"<dfn>", lexique):
            parts.append(lexique)
    if c.get("sources"):
        parts.append(f'<h2 id="sources">{L["sources"]}</h2><details class="acc-block"><summary>{L["voir_sources"]}'
                     '</summary><div class="acc-block-body"><ul>' +
                     "".join(f"<li>{x}</li>" for x in c["sources"]) + "</ul></div></details>")
    new_body = "".join(parts)

    # Conserver l'équilibre des <div> d'origine : certaines pages ferment le
    # conteneur du corps dans la partie conservée (sources / pied de page).
    def net(t):
        return len(re.findall(r"<div\b", t)) - t.count("</div>")
    old_net = net(s[body_start:m_src.start()])
    extra = net(new_body) - old_net
    if extra < 0:
        raise SystemExit(f"équilibre des balises impossible à conserver ({extra})")
    new_body += "</div>" * extra

    s = s[:body_start] + new_body + tail

    # sommaire
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in c["sommaire"])
    s = re.sub(r'(<span class="pg-toc-label">Sur cette page</span>).*?(</div></nav>)',
               lambda m: m.group(1) + toc + m.group(2), s, count=1, flags=re.S)

    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s).group(1)
    s = replace_faq_jsonld(s, c["faq"], canon)

    if c.get("description"):
        d = c["description"].replace('"', "&quot;")
        assert len(c["description"]) <= 160, "description trop longue"
        s = re.sub(r'<meta content="[^"]*" name=description>', f'<meta content="{d}" name=description>', s, count=1)
        s = re.sub(r'<meta name="?description"? content="[^"]*">', f'<meta name="description" content="{d}">', s, count=1)
        if not re.search(r'<meta[^>]*name="?description"?[ >]', s):
            s = s.replace("<title>", f'<meta content="{d}" name=description><title>', 1)
        s = re.sub(r'<meta content="[^"]*" (property=og:description|name=twitter:description)>',
                   lambda m: f'<meta content="{d}" {m.group(1)}>', s)
        # description des données structurées de la page (MedicalWebPage / Article)
        def sync(m):
            data = json.loads(m.group(2))

            def w(o):
                if isinstance(o, dict):
                    if o.get("@type") in ("MedicalWebPage", "WebPage", "Article", "BlogPosting", "MedicalScholarlyArticle", "CollectionPage") and "description" in o:
                        o["description"] = c["description"]
                    for v in o.values():
                        w(v)
                elif isinstance(o, list):
                    for v in o:
                        w(v)
            w(data)
            return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m.group(3)
        s = re.sub(r"(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)", sync, s, flags=re.S)
    if c.get("titre_page"):
        t = c["titre_page"]
        ancien = re.search(r"<title>(.*?)</title>", s).group(1)
        s = s.replace('"name":' + json.dumps(ancien, ensure_ascii=False), '"name":' + json.dumps(t, ensure_ascii=False))
        s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1)
        s = re.sub(r'<meta content="[^"]*" (property=og:title|name=twitter:title)>',
                   lambda m: f'<meta content="{t}" {m.group(1)}>', s)
    # nom de page générique hérité du gabarit (« … : conseils pratiques pour bien la gérer ») -> titre réel
    titre = re.search(r"<title>(.*?)</title>", s).group(1)
    s = re.sub(r'"name":"[^"]*conseils pratiques pour bien la gérer[^"]*"',
               lambda m: '"name":' + json.dumps(titre, ensure_ascii=False), s)
    s = re.sub(r'<meta content="[^"]*conseils pratiques pour les patients[^"]*" (property=og:title|name=twitter:title)>',
               lambda m: f'<meta content="{titre}" {m.group(1)}>', s)
    if c.get("headline"):  # titre de l'article dans les données structurées
        s = re.sub(r'"headline":"[^"]*"', '"headline":' + json.dumps(c["headline"], ensure_ascii=False), s)
    if c.get("fil"):  # dernier élément visible du fil d'Ariane + texte alternatif de l'image d'en-tête
        s = re.sub(r"(<a href=articles-cancer-casablanca>Articles</a> › )[^<]*(</nav>)",
                   lambda m: m.group(1) + c["fil"] + m.group(2), s)
        s = re.sub(r'<img alt="[^"]*" class=pg-i', f'<img alt="{c["fil"]}" class=pg-i', s)
    if c.get("valide_le"):  # page relue et validée par la Dr Bentahila : (mois en lettres, date ISO)
        mois, iso = c["valide_le"]
        s = re.sub(r"Mis à jour en [a-zéû]+ 20\d\d", f"Mis à jour en {mois}", s)
        s = re.sub(r'"(dateModified|lastReviewed)":"[0-9-]+"', lambda m: f'"{m.group(1)}":"{iso}"', s)
    for old, new in c.get("remplacements", []):
        if old not in s:
            if new in s:  # déjà appliqué lors d'une reconstruction précédente
                continue
            raise SystemExit(f"remplacement introuvable : {old[:60]}")
        s = s.replace(old, new)

    open(f, "w", encoding="utf-8").write(s)
    words = len(strip_tags(re.sub(r"<script.*?</script>", "", new_body, flags=re.S)).split())
    print(f"{f} : corps reconstruit, ~{words} mots, {len(c['faq'])} questions FAQ")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        build(load(p))
    import subprocess
    import os
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "verifier_liens.py")])
