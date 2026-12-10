# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="cancer-poumon-casablanca.html",
    titre_grille="Choisissez votre type de cancer du poumon",
    titre_page="Cancer du poumon à Casablanca : types et traitements | Dr Bentahila",
    intro="Il existe deux grands types de <strong>cancer du poumon</strong>, qui ne se traitent pas de la même façon : "
          "le cancer « non à petites cellules », le plus fréquent, et le cancer « à petites cellules ». C'est la "
          "biopsie qui indique le type. Choisissez ci-dessous celui qui vous concerne pour accéder au guide patient "
          "dédié.",
    cartes=[
        ("cancer-poumon-nsclc-casablanca", "Cancer du poumon non à petites cellules",
         "Environ 85 % des cas. Les analyses de la tumeur guident souvent le choix du traitement."),
        ("cancer-poumon-sclc-casablanca", "Cancer du poumon à petites cellules",
         "Environ 15 % des cas, très lié au tabac. Il évolue plus vite et se traite rapidement."),
        ("symptomes-cancer-poumon-casablanca", "Les symptômes",
         "Toux qui dure, crachats de sang, essoufflement : quand consulter."),
    ],
    avant=[{"id": "traitements", "titre": "Les traitements en bref", "blocs": [("html",
        "<p>Selon le type et le stade, le traitement associe :</p>"
        "<ul>"
        "<li><strong>la chirurgie</strong>, pour les tumeurs découvertes tôt ;</li>"
        "<li><strong>la radiothérapie</strong>, dont la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a> pour les petites tumeurs qui ne peuvent pas être opérées ;</li>"
        "<li><strong>les traitements médicaux</strong> : <a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a>, <a href=\"therapies-ciblees-casablanca\">thérapies "
        "ciblées</a>.</li>"
        "</ul>"
        "<p>Arrêter de fumer, même au moment du diagnostic, améliore la tolérance et l'efficacité des traitements.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour le cancer du poumon, "
         "elle prescrit les traitements médicaux et réalise la radiothérapie, dont la radiothérapie stéréotaxique, en "
         "lien avec votre pneumologue et votre chirurgien thoracique.",
    cta={"titre": "Un scanner ou une biopsie du poumon vous inquiète ?",
         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous orienter."},
    faq=[
        ("Quels sont les deux types de cancer du poumon ?",
         "Le cancer non à petites cellules, le plus fréquent, et le cancer à petites cellules, plus rapide et très lié "
         "au tabac. Ils ne se traitent pas de la même façon."),
        ("Pourquoi analyser la tumeur ?",
         "Pour certains cancers non à petites cellules, l'analyse de la tumeur permet de proposer une thérapie ciblée "
         "ou une immunothérapie adaptée."),
        ("Le cancer du poumon touche-t-il les non-fumeurs ?",
         "Oui. Le tabac est la première cause, mais il touche aussi des personnes qui n'ont jamais fumé."),
        ("Faut-il arrêter de fumer après le diagnostic ?",
         "Oui. Cela améliore la tolérance et l'efficacité des traitements. Une aide est possible."),
        ("Le traitement est-il pris en charge ?",
         "Oui, dans le cadre de l'affection de longue durée (ALD). Certains traitements récents demandent une démarche "
         "auprès de l'ANAM."),
    ],
    description="Cancer du poumon à Casablanca : non à petites cellules et à petites cellules, symptômes, traitements. "
                "Guides patients, Dr Rita Bentahila.",
)


# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit SEO technique, décembre 2026)
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
