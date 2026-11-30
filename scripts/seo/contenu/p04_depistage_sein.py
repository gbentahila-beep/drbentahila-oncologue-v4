"""Étape 5 — page « Dépistage du cancer du sein » (gain rapide).
Recommandations marocaines en premier (programme national : examen clinique gratuit tous les 2 ans de 40 à 69 ans
dans les centres de santé, puis centres de détection précoce) — source vérifiée sur PubMed :
Basu P. et al., Int J Cancer 2018, doi:10.1002/ijc.31749 (évaluation CIRC / ministère de la Santé).
Nouvelle rubrique « Où faire le dépistage au Maroc ? » (recherches : « dépistage cancer du sein maroc »,
« où faire le dépistage », « مراكز الكشف عن سرطان الثدي بالمغرب », « mammographie casablanca »)."""
import json
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "depistage-cancer-sein-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Dépistage du cancer du sein : âge, mammographie | Dr Bentahila"
NOUVEAU_TITRE = "Dépistage du cancer du sein au Maroc : où, à quel âge ?"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Dépistage du cancer du sein au Maroc : à quel âge et avec quels examens ?"
NOUVEAU_H1 = "Dépistage du cancer du sein au Maroc : où, à quel âge et avec quels examens ?"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Dépistage du cancer du sein au Maroc : examen gratuit dès 40 ans en centre de santé, mammographie, "
                   "où le faire, résultats ACR expliqués. Dr Rita Bentahila.")

s = remplacer(s,
    "<strong>Le dépistage du cancer du sein repose surtout sur la mammographie, recommandée tous les 2 ans à partir de 50 ans</strong> "
    "chez les femmes sans risque particulier. Il commence plus tôt en cas d'antécédents familiaux.",
    "<strong>Au Maroc, toute femme de 40 à 69 ans peut faire examiner ses seins gratuitement tous les 2 ans dans un centre de santé</strong>, "
    "dans le cadre du programme national. La mammographie complète cet examen, en particulier à partir de 50 ans, "
    "et plus tôt en cas d'antécédents familiaux.")

s = remplacer(s,
    '<td data-label="Dépistage conseillé">Examen des seins par votre médecin régulièrement ; mammographie tous les 2 ans de 50 à 74 ans</td>',
    '<td data-label="Dépistage conseillé">Examen clinique des seins tous les 2 ans de 40 à 69 ans (gratuit en centre de santé) ; '
    'mammographie tous les 2 ans de 50 à 74 ans, comme le recommandent la plupart des sociétés savantes</td>')
s = remplacer(s,
    "<p>Au Maroc, le programme national de détection précoce propose aussi un examen clinique des seins dans les centres de santé. "
    "Votre médecin adapte le rythme à votre situation.</p>",
    "<p>Votre médecin adapte le rythme à votre situation : antécédents, densité des seins, examens précédents.</p>")

OU = ('<section class="blk"><h2 id="ou">Où faire le dépistage au Maroc ?</h2>'
      "<h3>Dans le cadre du programme national (gratuit)</h3><ol>"
      "<li><strong>Au centre de santé de votre quartier</strong> : de 40 à 69 ans, un médecin, une infirmière ou une sage-femme formés "
      "examinent vos seins, tous les 2 ans. L'examen et les explorations qui suivent sont gratuits.</li>"
      "<li><strong>Si l'examen montre une anomalie</strong>, vous êtes orientée vers un centre de détection précoce du cancer "
      "(il en existe dans toutes les régions) : un médecin vous réexamine et demande si besoin une mammographie, une échographie "
      "ou une biopsie.</li></ol>"
      "<p>Chaque année en octobre, la campagne nationale « Octobre rose » rappelle ce dépistage : c'est un bon moment pour s'y rendre.</p>"
      "<h3>En dehors du programme</h3>"
      "<p>Votre médecin traitant ou votre gynécologue peut vous prescrire une mammographie, à faire dans un centre de radiologie, "
      "à Casablanca comme ailleurs. Elle est prise en charge selon votre couverture (CNSS-AMO, CNOPS, mutuelle).</p>"
      "<p><strong>Un symptôme n'attend pas le dépistage :</strong> une boule, un écoulement ou un changement de la peau du sein "
      "doivent faire consulter rapidement.</p></section>")
s = remplacer(s, '<section class="blk"><h2 id="symptome">', OU + '<section class="blk"><h2 id="symptome">')
s = remplacer(s, '<a href="#symptome">Et si vous avez un symptôme ?</a>',
              '<a href="#ou">Où faire le dépistage au Maroc ?</a><a href="#symptome">Et si vous avez un symptôme ?</a>')

SOURCE = ("<li><strong>Basu P. et al., <em>International Journal of Cancer</em>, 2018</strong> — Breast Cancer Screening Program in Morocco: "
          "status of implementation, organization and performance (évaluation du programme national par le CIRC et le ministère de la Santé). "
          '<a href="https://doi.org/10.1002/ijc.31749" rel="noopener" target="_blank">doi:10.1002/ijc.31749</a></li>')
s = remplacer(s, "<li><strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.</li>",
              "<li><strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.</li>" + SOURCE)

s = faq(s, "faq", [
    ("À partir de quel âge se faire dépister ?",
     "Au Maroc, le programme national propose un examen clinique des seins gratuit tous les 2 ans de 40 à 69 ans. "
     "La mammographie est recommandée tous les 2 ans à partir de 50 ans sans risque particulier, plus tôt en cas d'antécédents familiaux."),
    ("Où faire le dépistage gratuitement au Maroc ?",
     "Dans le centre de santé de votre quartier, de 40 à 69 ans. En cas d'anomalie, vous êtes orientée vers un centre de détection précoce du cancer "
     "pour une mammographie, une échographie ou une biopsie, également gratuites dans le cadre du programme."),
    ("La mammographie fait-elle mal ?",
     "Elle peut être inconfortable quelques secondes, le temps de la compression, mais elle est rapide."),
    ("L'autopalpation suffit-elle ?",
     "Non. Elle aide à repérer un changement, mais ne remplace pas la mammographie, qui voit des lésions trop petites pour être senties."),
    ("Que veut dire ACR 3 ?",
     "Une image très probablement bénigne, simplement contrôlée quelques mois plus tard."),
    ("Une biopsie veut-elle dire cancer ?",
     "Non. Elle sert à savoir ; beaucoup de biopsies montrent une lésion bénigne."),
    ("Les rayons de la mammographie sont-ils dangereux ?",
     "La dose est très faible. Le bénéfice du dépistage est largement supérieur au risque."),
])

# Données structurées : ajouter la nouvelle source aux références (citation).
m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
d = json.loads(m.group(2))
page = d["@graph"][0]
assert page["@id"].endswith("#webpage")
page.setdefault("citation", []).append({"@type": "ScholarlyArticle",
    "name": "Breast Cancer Screening Program in Morocco: status of implementation, organization and performance",
    "url": "https://doi.org/10.1002/ijc.31749"})
s = s[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]

ecrire(F, s)
print("ok", F)
