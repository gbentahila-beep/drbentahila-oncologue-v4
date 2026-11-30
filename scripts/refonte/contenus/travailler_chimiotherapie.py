# Modèle C — article.
CONTENT = {
    "fichier": "travailler-pendant-chimiotherapie-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Travailler pendant la chimiothérapie",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Oui, beaucoup de patients continuent à travailler pendant une "
        "chimiothérapie</strong>, surtout dans un emploi de bureau ou en télétravail, en adaptant leur emploi du temps "
        "au rythme des cures. Cela dépend du traitement, de la fatigue et du type de travail. Si ce n'est pas possible, "
        "un arrêt de travail peut être prescrit.</p>"
    ),
    "sections": [
        {
            "id": "facteurs",
            "titre": "Ce qui compte pour décider",
            "blocs": [
                ("table", (["Facteur", "Ce que cela change"], [
                    ["Le traitement", "Certains protocoles sont bien tolérés, d'autres plus fatigants"],
                    ["Le rythme des cures", "Cures chaque semaine ou toutes les 2 à 3 semaines : la fatigue ne se "
                     "répartit pas de la même façon"],
                    ["Le type de travail", "Un poste de bureau est souvent compatible ; un travail physique lourd l'est "
                     "rarement"],
                    ["Le contact avec le public ou les enfants", "Prudence quand les globules blancs sont bas, à cause "
                     "du risque d'infection"],
                    ["Votre état général", "Âge, autres maladies, trajets"],
                ])),
            ],
        },
        {
            "id": "rythme",
            "titre": "Organiser son travail autour des cures",
            "blocs": [
                ("html",
                 "<p>Avec des cures espacées, la forme varie souvent au cours du cycle : les jours qui suivent la cure "
                 "sont les plus difficiles, puis l'énergie revient avant la cure suivante. Chaque personne a son propre "
                 "rythme, que vous apprendrez à connaître après une ou deux cures.</p>"
                 "<ul>"
                 "<li>Si possible, faites la cure en fin de semaine pour récupérer pendant le week-end.</li>"
                 "<li>Prévoyez du télétravail ou une charge réduite les jours qui suivent la cure.</li>"
                 "<li>Gardez les tâches importantes pour les jours où vous êtes en forme.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "amenagements",
            "titre": "Les aménagements possibles",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>horaires plus souples ou temps partiel ;</li>"
                 "<li>télétravail certains jours ;</li>"
                 "<li>moins de déplacements et de réunions exigeantes ;</li>"
                 "<li>éviter les charges lourdes et les lieux très fréquentés quand les globules sont bas ;</li>"
                 "<li>des pauses et un accès facile à l'eau et aux toilettes.</li>"
                 "</ul>"
                 "<p>Vous n'êtes pas obligé de détailler votre maladie à votre employeur. Votre médecin peut établir un "
                 "certificat ou un arrêt de travail si nécessaire.</p>"),
            ],
        },
        {
            "id": "alerte",
            "titre": "Quand quitter le travail et appeler ?",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Contactez rapidement le secrétariat ou rendez-vous aux urgences en cas de '
                 ':</strong><ul style="margin:.5rem 0 0;">'
                 "<li>fièvre à 38 °C ou plus, ou frissons ;</li>"
                 "<li>essoufflement ou douleur dans la poitrine ;</li>"
                 "<li>saignement inhabituel ;</li>"
                 "<li>vomissements ou diarrhée importants.</li>"
                 "</ul></div>"
                 "<p>La chimiothérapie n'est pas contagieuse : vous pouvez côtoyer vos collègues et vos proches "
                 "normalement. Pour en savoir plus : <a href=\"effets-secondaires-chimiotherapie-casablanca\">les effets "
                 "secondaires de la chimiothérapie</a>.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous aide à "
                 "évaluer ce qui est possible pour votre travail selon votre traitement, adapte si besoin le calendrier "
                 "des cures et établit les certificats nécessaires.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Vous vous demandez si vous pouvez continuer à travailler ?",
                         "texte": "Parlez-en au Dr Rita Bentahila en consultation."}),
            ],
        },
    ],
    "description": "Travailler pendant la chimiothérapie : est-ce possible, organiser son travail autour des cures, "
                   "aménagements et signes d'alerte. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur le travail pendant la chimiothérapie",
    "faq": [
        ("Peut-on travailler pendant une chimiothérapie ?",
         "Souvent oui, surtout dans un emploi de bureau ou en télétravail, en adaptant l'emploi du temps au rythme des "
         "cures."),
        ("Quels sont les jours les plus difficiles ?",
         "En général les quelques jours qui suivent la cure. L'énergie revient ensuite avant la cure suivante."),
        ("La chimiothérapie est-elle contagieuse ?",
         "Non. Vous pouvez côtoyer vos collègues, vos enfants et vos proches normalement."),
        ("Dois-je informer mon employeur ?",
         "Vous n'êtes pas obligé de détailler votre maladie. Un certificat médical suffit pour demander un aménagement "
         "ou un arrêt."),
        ("Que faire si j'ai de la fièvre au travail ?",
         "Une fièvre à 38 °C ou plus pendant une chimiothérapie doit faire appeler rapidement le secrétariat ou aller "
         "aux urgences."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Cancer et travail.",
        "<strong>ESMO</strong> — Guides pour les patients : vivre pendant les traitements.",
    ],
}
