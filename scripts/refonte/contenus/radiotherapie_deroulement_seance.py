# Modèle C — article.
CONTENT = {
    "fichier": "radiotherapie-deroulement-seance-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Déroulement d'une séance de radiothérapie",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une séance de radiothérapie dure en général 15 à 30 minutes, dont quelques "
        "minutes seulement de traitement.</strong> Vous êtes allongé, immobile, et vous ne sentez rien. Vous rentrez "
        "chez vous juste après, sans hospitalisation. Avant la première séance, une consultation et un scanner de "
        "préparation sont nécessaires.</p>"
    ),
    "sections": [
        {
            "id": "etapes",
            "titre": "Les étapes, de la consultation à la dernière séance",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>La consultation</strong> : le médecin étudie votre dossier, vous explique le but du "
                 "traitement, sa durée et ses effets possibles, et répond à vos questions.</li>"
                 "<li><strong>Le scanner de préparation</strong> : il est réalisé dans la position du traitement, "
                 "parfois avec un masque ou un coussin moulé sur mesure pour vous aider à rester immobile. De petits "
                 "repères sont placés sur la peau. Comptez 30 à 60 minutes.</li>"
                 "<li><strong>La préparation du plan</strong> : pendant quelques jours, le médecin définit la zone à "
                 "traiter et les organes à protéger, et le physicien calcule le traitement. C'est aussi le temps "
                 "d'obtenir l'accord de prise en charge.</li>"
                 "<li><strong>Les séances</strong> : en général chaque jour de la semaine, pendant quelques jours à "
                 "quelques semaines selon le cancer.</li>"
                 "<li><strong>Le suivi</strong> : une consultation régulière pendant le traitement, puis des "
                 "consultations de contrôle après.</li>"
                 "</ol>"),
            ],
        },
        {
            "id": "seance",
            "titre": "Une séance, concrètement",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>Vous êtes accueilli, puis installé sur la table de traitement, dans la même position qu'au "
                 "scanner.</li>"
                 "<li>Une image de contrôle vérifie votre position au millimètre avant chaque séance.</li>"
                 "<li>L'appareil tourne autour de vous. Vous êtes seul dans la salle, mais l'équipe vous voit et vous "
                 "entend en permanence par caméra et interphone.</li>"
                 "<li>Vous ne sentez rien : pas de douleur, pas de chaleur. Vous respirez normalement.</li>"
                 "<li>Vous repartez juste après et pouvez reprendre vos activités.</li>"
                 "</ul>"
                 "<p>Vous n'êtes pas radioactif après une séance de radiothérapie externe : vous pouvez être en contact "
                 "avec vos proches, y compris les enfants et les femmes enceintes.</p>"),
            ],
        },
        {
            "id": "preparation",
            "titre": "Les consignes selon la zone traitée",
            "blocs": [
                ("table", (["Zone traitée", "Consigne habituelle"], [
                    ["<a href=\"cancer-prostate-casablanca\">Prostate</a>, bassin", "Vessie pleine (boire de l'eau "
                     "avant la séance) et rectum vide, pour éloigner ces organes des rayons"],
                    ["<a href=\"cancer-sein-casablanca\">Sein</a>", "Pas de déodorant, parfum ou crème sur la zone juste "
                     "avant la séance"],
                    ["<a href=\"cancers-orl-casablanca\">Tête et cou</a>", "Bilan des dents avant de commencer, bonne "
                     "hygiène de la bouche"],
                    ["Ventre", "Parfois venir à jeun quelques heures avant"],
                ])),
                ("html", "<p>Les consignes exactes vous sont données lors du scanner de préparation.</p>"),
            ],
        },
        {
            "id": "quotidien",
            "titre": "Pendant les semaines de traitement",
            "blocs": [
                ("acc", [
                    {"q": "Puis-je continuer à travailler ?",
                     "a": "Souvent oui, avec des aménagements si la fatigue s'installe. Voir "
                          "<a href=\"travailler-pendant-radiotherapie-casablanca\">travailler pendant la "
                          "radiothérapie</a>."},
                    {"q": "Puis-je conduire ?",
                     "a": "Oui, en général, si vous vous en sentez capable."},
                    {"q": "Que manger ?",
                     "a": "Une alimentation normale et équilibrée, adaptée si la zone traitée touche la bouche ou "
                          "l'intestin. Voir <a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant la "
                          "radiothérapie</a>."},
                    {"q": "Et le soleil ?",
                     "a": "Protégez la zone traitée du soleil (vêtements, crème solaire) pendant le traitement et "
                          "plusieurs mois après."},
                    {"q": "Quels effets secondaires ?",
                     "a": "Surtout de la fatigue et une rougeur de la peau, qui apparaissent progressivement. Voir "
                          "<a href=\"effets-secondaires-radiotherapie-casablanca\">les effets secondaires de la "
                          "radiothérapie</a>."},
                ]),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit "
                 "en consultation, définit la zone à traiter et les organes à protéger, valide le plan de traitement "
                 "avec le physicien et vous suit pendant toute la durée des séances.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Vous allez commencer une radiothérapie ?",
                         "texte": "Le Dr Rita Bentahila vous explique chaque étape en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Comment se déroule une séance de radiothérapie : consultation, scanner de préparation, séances "
                   "indolores, consignes et suivi. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur le déroulement de la radiothérapie",
    "faq": [
        ("Combien de temps dure une séance ?",
         "En général 15 à 30 minutes au total, dont quelques minutes seulement de traitement."),
        ("Est-ce douloureux ?",
         "Non. Vous ne sentez rien pendant la séance."),
        ("Faut-il être hospitalisé ?",
         "Non. Vous rentrez chez vous juste après chaque séance."),
        ("Combien de séances faut-il ?",
         "Cela dépend du cancer : de quelques séances à plusieurs semaines de traitement, en général en semaine."),
        ("Pourquoi faut-il attendre entre le scanner et la première séance ?",
         "Pour préparer un plan de traitement précis et obtenir l'accord de prise en charge. Cela prend en général "
         "quelques jours."),
        ("Suis-je radioactif après la séance ?",
         "Non. Après une radiothérapie externe, vous pouvez être en contact avec vos proches sans précaution "
         "particulière."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Comprendre la radiothérapie.",
        "<strong>SFRO</strong> — Société Française de Radiothérapie Oncologique, informations pour les patients.",
        "<strong>ESTRO</strong> — European Society for Radiotherapy and Oncology.",
    ],
}
