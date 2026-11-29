#!/usr/bin/env python3
"""Reconstruit la page « Parcours et expertise » (a-propos-casablanca.html) avec le nouveau design.

Usage : python3 scripts/design/a_propos.py SOURCE.html a-propos-casablanca.html
Le <head>, les données structurées, le menu, le pied de page et les pages liées viennent de SOURCE.
Titre, description, canonical et H1 restent identiques (contrôlé).
"""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from appliquer_design import traiter_head, traiter_commun, SVG_CAL, SVG_WA, WA, SCRIPT_TOC  # noqa: E402
from accueil import AVIS, e  # noqa: E402

TEL = "+212694153190"


def bloc(id_, titre, contenu, cls="blk"):
    return f'<section class="{cls}"><h2 id="{id_}">{titre}</h2>{contenu}</section>'


def contenu():
    tete = f'''<div class="pg-head ap-hero"><div class="ds-wrap ap-hero-in"><div class=pg-head-txt>
<nav class=breadcrumb><a href=index>Accueil</a> › À propos</nav>
<span class=eyebrow>Parcours et expertise</span>
<h1 class=pg-h1>Dr Rita Bentahila <span class=ton>— Oncologue Radiothérapeute à Casablanca</span></h1>
<blockquote class=ap-citation><p>«&nbsp;Parce que chaque étape du traitement contre le cancer exige une précision scientifique absolue mais aussi une présence humaine de chaque instant, ma priorité est de vous offrir le temps, l'écoute et l'expertise que votre santé mérite.&nbsp;»</p><span class=cit-sign>— Dr Rita Bentahila</span></blockquote>
<div class=article-meta><img class=am-av src=dr-rita-bentahila-avatar.jpg alt="" width=44 height=44><span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute)<br>Mis à jour en novembre 2026</span></div>
<div class=btns><a class="btn btn-p" href=contact>{SVG_CAL}Prendre rendez-vous</a><a class="btn btn-wa" href="{WA}" rel=noopener target=_blank>{SVG_WA}WhatsApp</a></div>
</div>
<figure class=ap-photo><picture><source type=image/webp srcset="dr-rita-bentahila-portrait-480.webp 480w, dr-rita-bentahila-portrait.webp 960w" sizes="(min-width:961px) 460px, 90vw"><img alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca — Hôpital Universitaire International Cheikh Khalifa Ibn Zaid" class=pg-img src=dr-rita-bentahila-portrait.jpg width=960 height=1200 fetchpriority=high decoding=async></picture>
<figcaption><span>Dr Rita Bentahila</span><span>Casablanca</span></figcaption></figure>
</div></div>'''

    essentiel = '''<section class="blk blk-intro"><h2 id="essentiel">En bref</h2><ul>
<li><strong>Formation</strong>&nbsp;: Diplômée de la Sorbonne Université (Paris) · Institut Curie · Institut Gustave Roussy · Hôpital Européen Georges-Pompidou · Hôpital de la Pitié-Salpêtrière · Institut Bergonié (Bordeaux) · Centre Hospitalier de Lausanne (CHUV, Suisse).</li>
<li><strong>Consultations</strong>&nbsp;: Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani) et Hôpital Général de Casablanca (Sidi Bernoussi).</li>
<li><strong>Contact</strong>&nbsp;: <a href="tel:+212694153190">+212 6 94 15 31 90</a> · <a href="https://wa.me/212694153190" rel="noopener" target="_blank">WhatsApp</a></li>
</ul></section>'''

    parcours = bloc("parcours", "Parcours et formation", '''<ol class=frise>
<li><b>Sorbonne Université · Hôpitaux de Paris</b><span>Docteur en médecine de la <strong>Sorbonne Université</strong> (Paris) et ancienne interne des <strong>Hôpitaux de Paris</strong>.</span></li>
<li><b>Centres de référence parisiens</b><span>Formée en oncologie dans des centres de référence parisiens&nbsp;: l'<strong>Institut Curie</strong>, l'<strong>Institut Gustave Roussy</strong>, l'<strong>Hôpital Européen Georges-Pompidou</strong> et l'<strong>Hôpital de la Pitié-Salpêtrière</strong>.</span></li>
<li><b>Bordeaux et Lausanne</b><span>Ancienne médecin à l'<strong>Institut Bergonié</strong> (Centre de Lutte Contre le Cancer de Bordeaux) et ancienne médecin-assistante au <strong>Centre Hospitalier de Lausanne (CHUV, Suisse)</strong>.</span></li>
<li><b>Sociétés savantes</b><span>Membre active de l'<strong>ESTRO</strong> (European Society for Radiotherapy and Oncology) et de la <strong>SFRO</strong> (Société Française de Radiothérapie Oncologique).</span></li>
<li><b>Aujourd'hui à Casablanca</b><span>Hôpital Universitaire International Cheikh Khalifa Ibn Zaid et Hôpital Général de Casablanca.</span></li>
</ol>''')

    orient = [
        ("On vient de vous annoncer un cancer", "contact", "Prendre un premier rendez-vous"),
        ("Un traitement vous a été proposé et vous avez un doute", "second-avis-cancer-maroc", "Demander un second avis"),
        ("Vous devez commencer une radiothérapie", "radiotherapie-cancer-casablanca", "Comprendre la radiothérapie"),
        ("Une chimiothérapie ou une immunothérapie est prévue", "traitements-medicaux-cancer-casablanca",
         "Les traitements médicaux"),
        ("Vous venez d'un autre pays", "patients-internationaux", "Préparer votre venue à Casablanca"),
    ]
    lignes = "".join(f'<tr><td>{s}</td><td><a href={h}>{l} →</a></td></tr>' for s, h, l in orient)
    expertise = bloc("expertise", "Ce que je fais concrètement", f'''<p>Je prends en charge <strong>tous les stades de cancer</strong>, du diagnostic initial au suivi à long terme.</p><p>Mon expertise inclut la <strong>radiothérapie</strong> (externe, stéréotaxique, curiethérapie) ainsi que la prescription et le suivi des <strong>traitements médicaux</strong> (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie).</p>
<div class=ap-2photos>
<figure><picture><source type=image/webp srcset=dr-bentahila-curietherapie-bloc-720.webp><img src=dr-bentahila-curietherapie-bloc-720.jpg alt="Le Dr Rita Bentahila réalise une curiethérapie au bloc opératoire" width=720 height=538 loading=lazy decoding=async></picture><figcaption>Curiethérapie au bloc opératoire, guidée par l'échographie.</figcaption></figure>
<figure><picture><source srcset=dr-bentahila-dosimetrie.webp type=image/webp><img src=dr-bentahila-dosimetrie.jpg alt="Le Dr Rita Bentahila valide le plan de traitement d'une radiothérapie (dosimétrie)" width=893 height=1200 loading=lazy decoding=async></picture><figcaption>Validation d'un plan de radiothérapie avant la première séance.</figcaption></figure>
</div>
<h3>Votre situation, le bon point de départ</h3>
<table class=tableau-orient><thead><tr><th>Votre situation</th><th>Où commencer</th></tr></thead><tbody>{lignes}</tbody></table>''')

    philo = bloc("philosophie", "Ma philosophie", '''<p>Environ <strong>30 minutes</strong> sont dédiées à chaque consultation pour relire minutieusement votre dossier, examiner vos images, vous expliquer la situation et répondre à toutes vos questions. Par sécurité, aucune prescription n'est faite à distance.</p>''')

    pub = bloc("publications", "Recherche &amp; publications internationales", '''<p>Autrice de <strong>7 articles scientifiques</strong> publiés dans des revues internationales à comité de lecture, notamment <em>Cancers (Basel)</em>, <em>Cancer Medicine</em>, <em>Neuro-Oncology</em> et <em>European Urology Oncology</em>.</p><p><a class=btn-lien href="https://scholar.google.com/citations?user=GbdafR4AAAAJ" rel="noopener" target="_blank">Consulter mes publications sur Google Scholar</a></p>''')

    av = ""
    for ini, txt, lang in [AVIS[0], AVIS[1], AVIS[5], AVIS[2]]:
        attrs = ' dir=rtl lang=ar' if lang else ""
        av += (f'<figure class=avis><span class=etoiles aria-label="5 étoiles sur 5">★★★★★</span>'
               f'<blockquote{attrs}>{e(txt)}</blockquote><figcaption><span class=ini aria-hidden=true>{ini}</span>'
               f'Avis Google</figcaption></figure>')
    temoins = bloc("temoignages", "Ce qu'en disent les patients",
                   f'<div class=avis-tete><span class=avis-note>5,0</span><span><span class=etoiles>★★★★★</span><br>'
                   f'<small>Avis vérifiés Google</small></span></div><div class="avis-grid ap-avis">{av}</div>')

    infos = bloc("infos-pratiques", "Informations pratiques", f'''<ul><li><strong>Lieux</strong>&nbsp;: Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani) et Hôpital Général de Casablanca (Sidi Bernoussi).</li><li><strong>Prise en charge</strong>&nbsp;: cancers reconnus en <strong>ALD</strong>, avec accord préalable (<strong>AMO, CNSS, CNOPS</strong>) et mutuelles privées (AXA, RMA, Wafa Assurance, Saham…).</li><li><strong>Langues</strong>&nbsp;: consultations en français, arabe et anglais.</li></ul>
<div class=cta-medical><div><div>Prendre rendez-vous</div><div>Hôpital Universitaire International Cheikh Khalifa, Casablanca &amp; Hôpital Général de Casablanca, Sidi Bernoussi · Casablanca</div></div><a href=tel:{TEL}>+212 6 94 15 31 90</a></div>''')

    liens = [("essentiel", "En bref"), ("parcours", "Parcours et formation"), ("expertise", "Ce que je fais"),
             ("philosophie", "Ma philosophie"), ("publications", "Recherche et publications"),
             ("temoignages", "Avis patients"), ("infos-pratiques", "Informations pratiques")]
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in liens)
    aside = ('<aside class=pg-aside><details class=toc id=toc><summary>Sur cette page</summary>'
             f'<nav aria-label="Sur cette page">{nav}</nav></details>'
             "<script>if(matchMedia('(min-width:961px)').matches)document.getElementById('toc').open=true</script>"
             '<div class=aside-rdv><p>Prendre rendez-vous</p><small>Du lundi au vendredi, à Casablanca.</small>'
             f'<a class="btn btn-p" href=contact>Prendre rendez-vous</a>'
             f'<a class="btn btn-wa" href="{WA}" rel=noopener target=_blank>WhatsApp</a></div></aside>')
    principal = f'<div class=pg-main>{essentiel}{parcours}{expertise}{philo}{pub}{temoins}{infos}</div>'
    return tete + f'<div class="ds-wrap pg-layout">{aside}{principal}</div>'


def construire(src, dst):
    s = open(src, encoding="utf-8").read()
    i, j = s.index("<div class=pg-wrap"), s.index("<footer")
    rel = re.search(r'<section aria-label="Articles connexes" class=related-articles[^>]*>.*?</section>', s[i:j], re.S).group(0)
    rel = re.sub(r' style="[^"]*"', "", rel)
    rel = rel.replace('<a class=rel-card href=index><span class=rel-card-label>Accueil</span>'
                      '<span class=rel-card-title>Site principal</span></a>', "")
    nouveau = f'<main class="pg-wrap a-propos" id=contenu>{contenu()}<div class=ds-wrap>{rel}</div></main>'
    head_fin = s.index("</head>")
    n = traiter_head(s[:head_fin + 7]) + traiter_commun(s[head_fin + 7:i]) + nouveau + traiter_commun(s[j:])
    n = n.replace("</body>", SCRIPT_TOC + "</body>")
    for motif in [r"<title>.*?</title>", r'<meta content="[^"]*" name=description>', r'<link rel="canonical"[^>]*>']:
        assert re.search(motif, s).group(0) == re.search(motif, n).group(0), motif
    h1 = lambda x: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", x, re.S).group(1)))
    assert h1(s) == h1(n), (h1(s), h1(n))
    open(dst, "w", encoding="utf-8").write(n)
    print("ok", dst)


if __name__ == "__main__":
    construire(sys.argv[1], sys.argv[2])
