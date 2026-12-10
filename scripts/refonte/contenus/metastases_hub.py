# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="metastases-casablanca.html",
    titre_grille="Choisissez votre situation",
    intro="Une <strong>métastase</strong> est une tumeur qui s'est formée à distance du cancer d'origine, par exemple "
          "dans un os, le cerveau ou le poumon. Il existe aujourd'hui de nombreux traitements pour la contrôler et "
          "soulager les symptômes. Choisissez ci-dessous la situation qui vous concerne.",
    cartes=[
        ("oligometastases-casablanca", "Oligométastases",
         "Quand les métastases sont peu nombreuses : les traiter toutes peut permettre un contrôle durable."),
        ("metastases-cerebrales-casablanca", "Métastases cérébrales",
         "La radiothérapie de précision permet souvent de les traiter en protégeant le reste du cerveau."),
        ("metastases-osseuses-casablanca", "Métastases osseuses",
         "La radiothérapie soulage très efficacement la douleur, souvent en peu de séances."),
        ("metastases-vertebrales-casablanca", "Métastases de la colonne",
         "Elles demandent une attention particulière pour protéger la moelle épinière."),
        ("metastases-pulmonaires-casablanca", "Métastases pulmonaires",
         "Quand elles sont peu nombreuses, une radiothérapie stéréotaxique peut être proposée."),
    ],
    avant=[{"id": "traitements", "titre": "Comment traite-t-on les métastases ?", "blocs": [("html",
        "<ul>"
        "<li><strong>Les traitements médicaux</strong> (chimiothérapie, immunothérapie, thérapie ciblée, "
        "hormonothérapie) agissent dans tout le corps.</li>"
        "<li><strong>La radiothérapie</strong> traite une métastase précise, pour la contrôler ou soulager une "
        "douleur. La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> le fait en "
        "quelques séances très précises.</li>"
        "<li><strong>La chirurgie</strong> est parfois utile, par exemple pour stabiliser un os.</li>"
        "</ul>"
        "<p>Ces traitements sont souvent associés. L'objectif est de contrôler la maladie le plus longtemps possible "
        "en préservant votre qualité de vie.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les métastases, elle "
         "associe les traitements médicaux et la radiothérapie, dont la radiothérapie stéréotaxique, et accorde une "
         "place importante au soulagement des symptômes.",
    faq=[
        ("Une métastase veut-elle dire que l'on ne peut plus rien faire ?",
         "Non. De nombreux traitements permettent de contrôler la maladie, parfois pendant des années, et de soulager "
         "les symptômes."),
        ("Que sont les oligométastases ?",
         "Une situation où les métastases sont peu nombreuses. Les traiter toutes, par exemple par radiothérapie "
         "stéréotaxique, peut permettre un contrôle durable."),
        ("La radiothérapie soulage-t-elle la douleur des métastases osseuses ?",
         "Oui, très souvent, et en peu de séances."),
        ("Quels signes doivent faire consulter en urgence ?",
         "Une faiblesse ou un engourdissement des jambes, des troubles pour uriner, des maux de tête violents ou une "
         "confusion. Rendez-vous aux urgences sans attendre."),
        ("Ces traitements sont-ils pris en charge ?",
         "Oui, dans le cadre de l'affection de longue durée (ALD)."),
    ],
    description="Métastases à Casablanca : oligométastases, métastases cérébrales, osseuses, de la colonne, "
                "pulmonaires. Traitements et prise en charge, Dr Rita Bentahila.",
)


# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit SEO technique, décembre 2026)
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
