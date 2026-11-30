"""Nouvelle page : les cancers les plus fréquents au Maroc.
SEULE source des chiffres : fiche « Morocco » du CIRC, GLOBOCAN 2024 (Global Cancer Observatory, Cancer Today,
estimations 2024, version 1.0, septembre 2026), fournie par l'utilisateur. Aucun chiffre ne vient d'ailleurs ;
les pourcentages sont ceux imprimés sur la fiche (aucun recalcul)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402


def tableau(entetes, lignes):
    th = "".join(f"<th>{e}</th>" for e in entetes)
    tr = "".join("<tr>" + "".join(f'<td data-label="{entetes[k]}">{c}</td>' for k, c in enumerate(l)) + "</tr>" for l in lignes)
    return f'<div class="tbl-wrap"><table class="empile"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def lien(nom, href):
    return f'<a href="{href}">{nom}</a>'


SOURCE = "Source : CIRC (OMS), GLOBOCAN 2024 — estimations pour le Maroc."

CLASSEMENT = tableau(
    ["Rang", "Cancer", "Nouveaux cas", "Part des cas", "Décès"],
    [["1", lien("Sein", "cancer-sein-casablanca"), "10 410", "21,7 %", "3 918"],
     ["2", lien("Poumon", "cancer-poumon-casablanca"), "6 101", "12,7 %", "5 763"],
     ["3", lien("Côlon", "cancer-colon-casablanca") + " et " + lien("rectum", "cancer-rectum-casablanca"), "4 040", "8,4 %", "2 068"],
     ["4", lien("Prostate", "cancer-prostate-casablanca"), "3 533", "7,4 %", "1 348"],
     ["5", lien("Thyroïde", "cancer-thyroide-casablanca"), "3 209", "6,7 %", "455"],
     ["6", lien("Col de l'utérus", "cancer-col-uterus-casablanca"), "2 228", "4,6 %", "1 009"],
     ["7", "Lymphome non hodgkinien", "1 602", "3,3 %", "663"],
     ["8", lien("Vessie", "cancer-vessie-casablanca"), "1 559", "3,3 %", "860"],
     ["9", lien("Estomac", "cancer-estomac-casablanca"), "1 440", "3,0 %", "1 151"],
     ["10", lien("Pancréas", "cancer-pancreas-casablanca"), "1 119", "2,3 %", "1 084"]])

HOMMES = tableau(
    ["Rang", "Cancer", "Nouveaux cas", "Part chez l'homme"],
    [["1", "Poumon", "5 326", "25,1 %"], ["2", "Prostate", "3 533", "16,6 %"], ["3", "Côlon-rectum", "2 025", "9,5 %"],
     ["4", "Vessie", "1 342", "6,3 %"], ["5", "Lymphome non hodgkinien", "849", "4,0 %"]])

FEMMES = tableau(
    ["Rang", "Cancer", "Nouveaux cas", "Part chez la femme"],
    [["1", "Sein", "10 410", "39,0 %"], ["2", "Thyroïde", "2 704", "10,1 %"], ["3", "Col de l'utérus", "2 228", "8,3 %"],
     ["4", "Côlon-rectum", "2 015", "7,5 %"], ["5", "Ovaire", "1 029", "3,9 %"]])

DECES = tableau(
    ["Rang", "Cancer", "Décès", "Part des décès"],
    [["1", "Poumon", "5 763", "21,8 %"], ["2", "Sein", "3 918", "14,8 %"], ["3", "Côlon-rectum", "2 068", "7,8 %"],
     ["4", "Prostate", "1 348", "5,1 %"], ["5", "Estomac", "1 151", "4,4 %"]])

P = {
    "slug": "cancers-plus-frequents-maroc",
    "date": "2026-11-30",
    "titre": "Cancers les plus fréquents au Maroc : chiffres 2024",
    "description": "Cancers les plus fréquents et les plus mortels au Maroc selon le CIRC (GLOBOCAN 2024) : sein, poumon, "
                   "côlon-rectum, prostate. Chiffres et prévention.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Cancers les plus fréquents au Maroc",
    "surtitre": "Chiffres du cancer",
    "h1": "Les cancers les plus fréquents au Maroc : les chiffres 2024",
    "chapo": "<strong>Au Maroc, le cancer du sein est le plus fréquent et le cancer du poumon le plus mortel.</strong> Selon les "
             "estimations 2024 du Centre international de recherche sur le cancer (CIRC, OMS), 47 944 nouveaux cas de cancer et "
             "26 459 décès sont survenus dans l'année. Voici ce que disent ces chiffres, et ce qu'ils changent pour vous.",
    "image": {"base": "cancers-plus-frequents-maroc", "avif": True,
              "alt": "Graphique : les 5 cancers les plus fréquents au Maroc en 2024 (sein, poumon, côlon-rectum, prostate, thyroïde), source CIRC GLOBOCAN 2024"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>47 944 nouveaux cas</strong> de cancer estimés au Maroc en 2024, et <strong>26 459 décès</strong>.</li>"
            "<li><strong>Le plus fréquent</strong> : le cancer du sein, avec 10 410 cas, soit 21,7 % de tous les cancers.</li>"
            "<li><strong>Le plus mortel</strong> : le cancer du poumon, avec 5 763 décès, soit 21,8 % des décès par cancer.</li>"
            "<li><strong>Chez l'homme</strong> : poumon, prostate, côlon-rectum. <strong>Chez la femme</strong> : sein, thyroïde, "
            "col de l'utérus.</li>"
            "<li><strong>Avant 75 ans</strong>, le risque d'avoir un cancer est estimé à 12,0 %, soit environ une personne sur huit.</li>"
            "</ul></div>"},
        {"id": "classement", "court": "Le classement des 10 cancers", "titre": "Les 10 cancers les plus fréquents au Maroc",
         "html":
            "<p>Hommes et femmes confondus, cinq cancers représentent plus de la moitié des nouveaux cas : le sein, le poumon, "
            "le côlon-rectum, la prostate et la thyroïde.</p>" + CLASSEMENT +
            f"<p><small>{SOURCE} Les pourcentages se rapportent aux 47 944 nouveaux cas de l'année.</small></p>"},
        {"id": "hommes-femmes", "court": "Chez l'homme et chez la femme", "titre": "Chez l'homme et chez la femme", "html":
            "<p>Les femmes sont plus nombreuses à avoir un cancer (26 689 nouveaux cas, contre 21 255 chez les hommes), surtout à cause "
            "des cancers du sein et de la thyroïde. Les hommes en meurent pourtant davantage : 14 001 décès, contre 12 458 chez "
            "les femmes.</p>"
            "<h3>Chez l'homme</h3>" + HOMMES +
            "<p>Le cancer du poumon représente à lui seul un quart des cancers masculins. La prostate vient ensuite : "
            '<a href="cancer-prostate-symptomes-casablanca">ses signes</a> sont discrets au début, d\'où l\'intérêt d\'en parler à '
            "son médecin à partir de 50 ans.</p>"
            "<h3>Chez la femme</h3>" + FEMMES +
            "<p>Près de quatre cancers sur dix chez la femme sont des cancers du sein. Le cancer du col de l'utérus, troisième, "
            "est l'un des rares cancers que l'on peut prévenir par la vaccination et le dépistage.</p>"
            f"<p><small>{SOURCE}</small></p>"},
        {"id": "mortalite", "court": "Les cancers les plus mortels", "titre": "Quel est le cancer le plus mortel au Maroc ?", "html":
            "<p>C'est le <strong>cancer du poumon</strong> : 5 763 décès estimés en 2024, pour 6 101 nouveaux cas. Il est souvent "
            "découvert tard, quand les signes apparaissent. Chez l'homme, les cancers les plus mortels sont le poumon, la prostate et "
            "le côlon-rectum ; chez la femme, le sein, le côlon-rectum et le col de l'utérus.</p>" + DECES +
            f"<p><small>{SOURCE} Les pourcentages se rapportent aux 26 459 décès par cancer de l'année.</small></p>"},
        {"id": "prevention", "court": "Ce que vous pouvez faire", "titre": "Ce que vous pouvez faire", "html":
            "<p>Plusieurs de ces cancers peuvent être évités ou découverts tôt, quand ils se soignent le mieux :</p><ul>"
            "<li><strong>Arrêter de fumer</strong> : le tabac est la première cause du cancer du poumon, et favorise aussi les "
            'cancers de la vessie, de la gorge et de la bouche. Voir <a href="prevention-cancer-casablanca">la prévention</a>.</li>'
            '<li><strong>Le sein</strong> : un <a href="depistage-cancer-sein-casablanca">dépistage</a> est proposé aux femmes de 40 '
            "à 69 ans dans le cadre du programme national. Une boule, une rétraction du mamelon ou un écoulement doivent faire "
            'consulter sans attendre (<a href="symptomes-cancer-sein-casablanca">les signes</a>).</li>'
            "<li><strong>Le col de l'utérus</strong> : la vaccination contre le HPV des jeunes filles et le dépistage par frottis ou "
            "test HPV.</li>"
            "<li><strong>Le côlon-rectum</strong> : du sang dans les selles ou un changement durable du transit, surtout après 50 ans, "
            "doivent faire consulter.</li>"
            '<li><strong>Le poumon</strong> : une <a href="toux-persistante-cancer-casablanca">toux qui dure plus de trois semaines</a>, '
            'surtout chez un fumeur, mérite un avis médical (<a href="symptomes-cancer-poumon-casablanca">les signes</a>).</li></ul>'
            '<div class="cta-medical"><div><div>Un symptôme vous inquiète ou un examen est anormal ?</div><div>Parlez-en d\'abord à '
            "votre médecin. Si un cancer est confirmé, le Dr Rita Bentahila vous reçoit en consultation à Casablanca.</div></div>"
            '<a href="contact">Prendre rendez-vous →</a></div>'},
        {"id": "lire", "court": "Comment lire ces chiffres", "titre": "Comment lire ces chiffres ?", "html":
            "<ul><li><strong>Ce sont des estimations.</strong> Le Maroc ne dispose pas d'un registre couvrant tout le pays : le CIRC "
            "applique à la population marocaine de 2024 les taux observés dans les registres régionaux des cancers. Les nombres "
            "donnent des ordres de grandeur, pas un décompte exact.</li>"
            "<li><strong>Nombre de cas et risque ne sont pas la même chose.</strong> Un cancer fréquent n'est pas forcément le plus "
            "grave : 3 209 cancers de la thyroïde sont estimés pour 455 décès, alors que le poumon compte presque autant de décès "
            "que de cas.</li>"
            "<li><strong>Un classement ne dit rien de votre situation.</strong> Le pronostic dépend du type de cancer, de son stade "
            "et du traitement. Seul votre médecin peut l'évaluer.</li>"
            "<li><strong>Plus de 113 000 personnes</strong> (113 159) vivent au Maroc avec un cancer diagnostiqué dans les cinq "
            "dernières années.</li></ul>"
            "<p><small>Le total de 47 944 cas inclut les cancers de la peau autres que le mélanome ; sans eux, il est de 47 550.</small></p>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prend en charge la plupart des "
        "cancers de ce classement : sein, poumon, côlon-rectum, prostate, col de l'utérus, vessie, estomac, par "
        '<a href="radiotherapie-cancer-casablanca">radiothérapie</a>, <a href="curietherapie-casablanca">curiethérapie</a> et '
        '<a href="traitements-medicaux-cancer-casablanca">traitements médicaux</a>, en lien avec les chirurgiens et vos autres médecins.</p><ul>'
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>Prise en charge :</strong> pour la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée à "
        "votre caisse (CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle privée) avant de commencer. La reconnaissance en affection de longue "
        "durée (ALD) réduit fortement la part restant à votre charge.</li>"
        "<li><strong>Un traitement vous a été proposé ?</strong> Un <a href=\"second-avis-cancer-maroc\">deuxième avis</a> est possible "
        "en consultation.</li></ul>",
    "faq": [
        ("Quel est le cancer le plus fréquent au Maroc ?",
         "Le cancer du sein : 10 410 nouveaux cas estimés en 2024, soit 21,7 % de tous les cancers, selon le CIRC (GLOBOCAN 2024). "
         "Viennent ensuite le poumon, le côlon-rectum, la prostate et la thyroïde."),
        ("Quel est le cancer le plus mortel au Maroc ?",
         "Le cancer du poumon : 5 763 décès estimés en 2024, soit 21,8 % des décès par cancer. Il est suivi par les cancers du sein "
         "et du côlon-rectum."),
        ("Quel est le cancer le plus fréquent chez l'homme au Maroc ?",
         "Le cancer du poumon, avec 5 326 nouveaux cas estimés en 2024 (25,1 % des cancers de l'homme), devant la prostate et le "
         "côlon-rectum."),
        ("Quel est le cancer le plus fréquent chez la femme au Maroc ?",
         "Le cancer du sein, avec 10 410 nouveaux cas estimés en 2024 (39,0 % des cancers de la femme), devant la thyroïde et le "
         "col de l'utérus."),
        ("Combien de nouveaux cas de cancer chaque année au Maroc ?",
         "Le CIRC estime à 47 944 le nombre de nouveaux cas en 2024, et à 26 459 le nombre de décès par cancer."),
        ("D'où viennent ces chiffres ?",
         "Des estimations GLOBOCAN 2024 du Centre international de recherche sur le cancer (CIRC), l'agence de l'OMS spécialisée "
         "dans le cancer. Pour le Maroc, elles s'appuient sur les registres régionaux des cancers."),
    ],
    "lexique": [
        ("Incidence", "nombre de nouveaux cas de cancer diagnostiqués pendant une année"),
        ("Mortalité", "nombre de décès dus au cancer pendant une année"),
        ("Prévalence à 5 ans", "nombre de personnes vivantes chez qui un cancer a été diagnostiqué au cours des cinq dernières années"),
        ("Taux standardisé", "taux calculé comme si la population avait la même répartition par âge partout, pour comparer des pays"),
        ("CIRC", "Centre international de recherche sur le cancer, agence de l'OMS basée à Lyon"),
        ("GLOBOCAN", "estimations mondiales du CIRC sur le nombre de cancers et de décès, pays par pays"),
    ],
    "sources": [
        ("Ervik M, Laversanne M, Lam F, Colombet M, Ferlay J, Filho AM, Bray F (2026). Global Cancer Observatory : Cancer Today "
         "(estimations 2024, version 1.0), fiche Maroc. Centre international de recherche sur le cancer, Lyon",
         "tous les chiffres de cette page en sont issus, sans arrondi ni recalcul."),
        ("Sung H, Filho AM, Laversanne M et al. (2026). Global cancer statistics 2024 : GLOBOCAN estimates of incidence and mortality "
         "worldwide for 34 cancers in 186 countries. CA Cancer J Clin. doi:10.3322/caac.70090",
         "situe le Maroc parmi les autres pays."),
        ("Filho AM, Laversanne M, Ferlay J et al. (2025). The GLOBOCAN 2022 cancer estimates : data sources, methods, and a snapshot "
         "of the cancer burden worldwide. Int J Cancer 156(7):1336-46. doi:10.1002/ijc.35278",
         "explique comment les estimations sont construites, et leurs limites."),
    ],
    "sujet": {"@type": "MedicalCondition", "name": "Cancer", "alternateName": "Tumeur maligne",
              "epidemiology": "Au Maroc, 47 944 nouveaux cas et 26 459 décès par cancer estimés en 2024 (CIRC, GLOBOCAN 2024). "
                              "Cancers les plus fréquents : sein, poumon, côlon-rectum, prostate, thyroïde. "
                              "Cancer le plus mortel : poumon."},
    "precedent": ("Dépistage du cancer du sein", "depistage-cancer-sein-casablanca"),
    "suivant": ("Consultation d'oncologie", "quand-consulter-oncologue-casablanca"),
    "liees": [("Catégorie", "Cancers pris en charge", "cancers-casablanca"),
              ("Localisation", "Cancer du sein", "cancer-sein-casablanca"),
              ("Localisation", "Cancer du poumon", "cancer-poumon-casablanca"),
              ("Localisation", "Cancer de la prostate", "cancer-prostate-casablanca"),
              ("Localisation", "Cancer du col de l'utérus", "cancer-col-uterus-casablanca"),
              ("Article", "Prévention du cancer", "prevention-cancer-casablanca")],
}

if __name__ == "__main__":
    import re
    ecrire_page("curietherapie-casablanca.html", P)
    # Typographie du texte visible : espaces insécables dans les nombres (« 10 410 ») et avant « % », pour éviter les
    # coupures de ligne sur mobile. Les données structurées gardent des espaces normales (texte normalisé).
    f = P["slug"] + ".html"
    h = open(f, encoding="utf-8").read()
    i, j = h.find("<main"), h.find("</main>")
    m = re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00a0", h[i:j])
    m = re.sub(r"(?<=\d) %", "\u00a0%", m)
    m = m.replace("Maroc : les chiffres 2024</h1>", "Maroc\u00a0: les chiffres 2024</h1>")
    # L'image est un graphique : elle ne doit pas être recadrée par le cadre 4/3 (2/1 sur mobile) de l'en-tête.
    a = 'class="pg-img" decoding="async"'
    assert m.count(a) == 1
    m = m.replace(a, 'class="pg-img" height="800" width="1200" style="aspect-ratio:3/2;object-fit:contain" decoding="async"')
    open(f, "w", encoding="utf-8").write(h[:i] + m + h[j:])
