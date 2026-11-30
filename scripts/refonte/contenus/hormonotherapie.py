from _modele_a import page_b

CONTENT = page_b(
    fichier="hormonotherapie-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour quels cancers"), ("deroulement", "Déroulement"),
              ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Un traitement qui empêche les hormones de stimuler certains cancers.",
        "<strong>Pour quels cancers ?</strong> Surtout le cancer du sein hormonosensible et le cancer de la prostate.",
        "<strong>Comment ça se passe ?</strong> Le plus souvent en comprimés à la maison, parfois en injections, "
        "pendant plusieurs mois ou plusieurs années.",
        "<strong>Les effets secondaires ?</strong> Ils ressemblent souvent à ceux de la ménopause (bouffées de chaleur, "
        "douleurs articulaires…) et peuvent être soulagés.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD).",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne l'hormonothérapie", "blocs": [("html",
            "<p>Certains cancers ont besoin d'hormones pour se développer : les hormones féminines (œstrogènes) pour "
            "beaucoup de cancers du sein, et les hormones masculines (testostérone) pour le cancer de la prostate. "
            "L'hormonothérapie bloque la production de ces hormones ou leur action sur les cellules cancéreuses.</p>"
            "<p>Ce n'est pas une chimiothérapie : elle ne fait pas tomber les cheveux et se prend le plus souvent à la "
            "maison. Elle est souvent prescrite sur une longue durée, car son efficacité se construit dans le temps.</p>")]},
        {"id": "pourquoi", "titre": "Pour quels cancers ?", "blocs": [
            ("table", (["Cancer", "Place de l'hormonothérapie"], [
                ["<a href=\"cancer-sein-casablanca\">Sein</a> hormonosensible",
                 "Après les autres traitements, pendant 5 à 10 ans, pour réduire le risque de récidive"],
                ["<a href=\"cancer-prostate-casablanca\">Prostate</a>",
                 "Associée à la radiothérapie pendant quelques mois à quelques années ; traitement de base aux stades "
                 "avancés"],
                ["<a href=\"cancer-endometre-casablanca\">Endomètre</a>, certains sarcomes de l'utérus",
                 "Dans certaines situations"],
            ])),
            ("html", "<p>C'est l'analyse de la tumeur (récepteurs hormonaux) qui indique si une hormonothérapie peut être "
                     "efficace.</p>"),
        ]},
        {"id": "deroulement", "titre": "Le déroulement", "blocs": [("html",
            "<ul>"
            "<li><strong>Les comprimés</strong> se prennent chaque jour, à heure fixe, à la maison.</li>"
            "<li><strong>Les injections</strong> sont faites tous les un à six mois, selon le produit.</li>"
            "<li><strong>Le suivi</strong> comprend des consultations régulières, et selon le traitement une prise de "
            "sang, une surveillance des os ou un examen gynécologique.</li>"
            "</ul>"
            "<p>Il est important de ne pas arrêter le traitement sans en parler à votre médecin, même si vous vous sentez "
            "bien : son efficacité dépend de sa régularité et de sa durée.</p>")]},
        {"id": "effets", "titre": "Les effets secondaires et comment les gérer", "blocs": [
            ("table", (["Effet possible", "Ce qui aide"], [
                ["Bouffées de chaleur", "Vêtements légers, éviter les boissons chaudes et l'alcool ; traitements possibles"],
                ["Douleurs des articulations", "Activité physique régulière, antalgiques simples"],
                ["Fatigue", "Activité physique douce, sommeil régulier"],
                ["Prise de poids", "Alimentation équilibrée, activité physique"],
                ["Fragilité des os", "Surveillance, calcium, vitamine D, traitement si besoin"],
                ["Baisse du désir sexuel", "En parler : des solutions existent"],
            ])),
            ("html", "<p>Ces effets sont variables d'une personne à l'autre et diminuent souvent avec le temps. Signalez-"
                     "les : un changement de traitement est parfois possible.</p>"),
        ]},
    ],
    cta={"titre": "Une hormonothérapie vous a été prescrite ?",
         "texte": "Le Dr Rita Bentahila peut faire le point avec vous sur le traitement et ses effets."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et "
                  "suit l'hormonothérapie, notamment lorsqu'elle est associée à la radiothérapie, et vous aide à gérer "
                  "ses effets sur la durée.",
    faq=[
        ("L'hormonothérapie fait-elle tomber les cheveux ?",
         "Non. Ce n'est pas une chimiothérapie. Un léger affinement des cheveux est parfois possible."),
        ("Combien de temps dure le traitement ?",
         "Pour le cancer du sein, en général 5 à 10 ans. Pour le cancer de la prostate, de quelques mois à quelques "
         "années selon la situation."),
        ("Puis-je arrêter si les effets sont trop gênants ?",
         "N'arrêtez pas seul. Parlez-en à votre médecin : il existe des solutions pour soulager les effets, ou un autre "
         "traitement peut être proposé."),
        ("L'hormonothérapie fait-elle grossir ?",
         "Une prise de poids est possible. Une alimentation équilibrée et une activité physique régulière aident à la "
         "limiter."),
        ("Peut-on avoir des enfants pendant le traitement ?",
         "Une grossesse est déconseillée pendant l'hormonothérapie du cancer du sein. Si vous avez un projet, parlez-en "
         "avec votre médecin."),
        ("Est-elle prise en charge ?",
         "Oui, dans le cadre de l'ALD. Certains traitements récents peuvent demander une démarche complémentaire."),
    ],
    description="Hormonothérapie à Casablanca : comment elle agit sur les cancers du sein et de la prostate, durée, "
                "effets secondaires et conseils. Dr Rita Bentahila.",
)
