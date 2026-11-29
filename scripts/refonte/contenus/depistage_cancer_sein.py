# Modèle C — article.
H1_ANCIEN = "<h1 class=pg-h1>Dépistage du cancer du sein au Maroc : guide complet"
H1_NOUVEAU = "<h1 class=pg-h1>Dépistage du cancer du sein au Maroc : à quel âge et avec quels examens ?"

CONTENT = {
    "fichier": "depistage-cancer-sein-casablanca.html",
    "fin": r"<div class=pnrow>",
    "headline": "Dépistage du cancer du sein au Maroc : à quel âge et avec quels examens ?",
    "fil": "Dépistage du cancer du sein",
    "remplacements": [(H1_ANCIEN, H1_NOUVEAU)],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Le dépistage du cancer du sein repose surtout sur la mammographie, recommandée "
        "tous les 2 ans à partir de 50 ans</strong> chez les femmes sans risque particulier. Il commence plus tôt en "
        "cas d'antécédents familiaux. Découvert tôt, le cancer du sein se guérit dans la grande majorité des cas, avec "
        "des traitements plus légers.</p>"
    ),
    "sections": [
        {
            "id": "age",
            "titre": "À quel âge et à quel rythme ?",
            "blocs": [
                ("table", (["Votre situation", "Dépistage conseillé"], [
                    ["Pas de facteur de risque particulier", "Examen des seins par votre médecin régulièrement ; "
                     "mammographie tous les 2 ans de 50 à 74 ans"],
                    ["Antécédent familial (mère, sœur) ou lésion à risque", "Mammographie plus tôt, souvent dès 40 ans, "
                     "parfois chaque année, avec échographie si besoin"],
                    ["Anomalie génétique connue (BRCA par exemple)", "Surveillance renforcée dès 30 ans, avec IRM, et "
                     "consultation de génétique"],
                ])),
                ("html",
                 "<p>Au Maroc, le programme national de détection précoce propose aussi un examen clinique des seins "
                 "dans les centres de santé. Votre médecin adapte le rythme à votre situation.</p>"),
            ],
        },
        {
            "id": "examens",
            "titre": "Les examens du dépistage",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>La mammographie</strong> : une radiographie des seins, l'examen de référence.</li>"
                 "<li><strong>L'échographie</strong> : souvent ajoutée quand les seins sont denses, ce qui est fréquent chez les "
                 "femmes jeunes, ou pour préciser une image.</li>"
                 "<li><strong>L'IRM</strong> : réservée aux femmes à haut risque ou à certaines images difficiles à "
                 "interpréter.</li>"
                 "<li><strong>L'examen par le médecin</strong> : palpation des seins et des aisselles.</li>"
                 "<li><strong>L'autopalpation</strong> : utile pour bien connaître vos seins et repérer un changement, "
                 "mais elle ne remplace pas la mammographie.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "mammographie",
            "titre": "Comment se passe une mammographie ?",
            "blocs": [
                ("html",
                 "<p>L'examen dure 10 à 15 minutes. Chaque sein est comprimé quelques secondes entre deux plaques : "
                 "c'est parfois inconfortable mais bref. Évitez déodorant, crème et talc le jour de l'examen. Une "
                 "échographie peut être faite dans la foulée.</p>"),
                ("table", (["Résultat (classification ACR)", "Ce que cela veut dire"], [
                    ["ACR 1 ou 2", "Normal ou anomalie bénigne : dépistage habituel"],
                    ["ACR 3", "Image très probablement bénigne : contrôle à quelques mois"],
                    ["ACR 0", "Examen à compléter (autres clichés, échographie)"],
                    ["ACR 4 ou 5", "Image suspecte : une biopsie est nécessaire pour savoir"],
                ])),
                ("html",
                 "<p>Une biopsie ne veut pas dire cancer : beaucoup reviennent bénignes.</p>"),
            ],
        },
        {
            "id": "symptome",
            "titre": "Et si vous avez un symptôme ?",
            "blocs": [
                ("html",
                 "<p>Si vous sentez une boule ou remarquez un changement, n'attendez pas la prochaine date de "
                 "dépistage : consultez. Les examens seront alors faits pour diagnostiquer, pas seulement pour dépister. "
                 "Voir <a href=\"symptomes-cancer-sein-casablanca\">les symptômes du cancer du sein</a>.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si une "
                 "mammographie ou une biopsie montre une anomalie, elle peut relire vos résultats, vous expliquer la "
                 "suite et, si un cancer est confirmé, assurer les traitements médicaux et la radiothérapie. Voir "
                 "<a href=\"cancer-sein-casablanca\">le cancer du sein</a>.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un résultat de mammographie vous inquiète ?",
                         "texte": "Le Dr Rita Bentahila peut le relire avec vous en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Dépistage du cancer du sein au Maroc : à quel âge, à quel rythme, mammographie, échographie, IRM "
                   "et résultats ACR expliqués. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur le dépistage du cancer du sein",
    "faq": [
        ("À partir de quel âge faire une mammographie ?",
         "Tous les 2 ans à partir de 50 ans sans risque particulier, plus tôt en cas d'antécédents familiaux."),
        ("La mammographie fait-elle mal ?",
         "Elle peut être inconfortable quelques secondes, le temps de la compression, mais elle est rapide."),
        ("L'autopalpation suffit-elle ?",
         "Non. Elle aide à repérer un changement, mais ne remplace pas la mammographie, qui voit des lésions trop "
         "petites pour être senties."),
        ("Que veut dire ACR 3 ?",
         "Une image très probablement bénigne, simplement contrôlée quelques mois plus tard."),
        ("Une biopsie veut-elle dire cancer ?",
         "Non. Elle sert à savoir ; beaucoup de biopsies montrent une lésion bénigne."),
        ("Les rayons de la mammographie sont-ils dangereux ?",
         "La dose est très faible. Le bénéfice du dépistage est largement supérieur au risque."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Dépistage du cancer du sein.",
        "<strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.",
        "<strong>ACR</strong> — American College of Radiology, classification BI-RADS.",
    ],
}
