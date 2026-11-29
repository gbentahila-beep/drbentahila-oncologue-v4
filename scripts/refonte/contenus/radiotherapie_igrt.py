from _modele_a import page_b

CONTENT = page_b(
    fichier="radiotherapie-igrt-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "À quoi ça sert"), ("deroulement", "Déroulement"),
              ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> L'IGRT (radiothérapie guidée par l'image) consiste à vérifier par une "
        "image, avant chaque séance, que la tumeur est exactement à l'endroit prévu.",
        "<strong>À quoi ça sert ?</strong> À traiter avec une précision de l'ordre du millimètre, et donc à mieux "
        "protéger les organes voisins.",
        "<strong>Est-ce contraignant ?</strong> Non : l'image ne prend que quelques instants, sans douleur.",
        "<strong>Est-ce pris en charge ?</strong> Oui, elle fait partie de la radiothérapie et est couverte avec elle.",
        "<strong>Par où commencer ?</strong> Une consultation pour savoir si elle est utile dans votre situation.",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne l'IGRT", "blocs": [("html",
            "<p>Les organes bougent légèrement d'un jour à l'autre : la vessie se remplit plus ou moins, l'intestin se "
            "déplace, la respiration fait bouger le thorax. L'IGRT corrige ces variations.</p>"
            "<p>Juste avant la séance, la machine de traitement réalise une image (radiographie ou scanner de faible "
            "dose). Elle est comparée au scanner de préparation, et la position de la table est ajustée au millimètre "
            "si nécessaire. Le traitement est ensuite délivré.</p>")]},
        {"id": "pourquoi", "titre": "À quoi sert l'IGRT ?", "blocs": [
            ("table", (["Avantage", "Pour vous"], [
                ["Une précision au millimètre", "La dose va exactement là où elle doit aller"],
                ["Des marges plus petites", "Moins de tissus sains irradiés autour de la tumeur"],
                ["Moins d'effets secondaires", "Notamment pour la vessie, le rectum, les poumons ou le cœur"],
                ["Des traitements plus courts possibles", "Elle rend possibles les techniques très précises comme la stéréotaxie"],
            ])),
            ("html", "<p>Elle est particulièrement utile pour la <a href=\"cancer-prostate-casablanca\">prostate</a>, "
                     "le <a href=\"cancer-poumon-casablanca\">poumon</a>, les cancers ORL et la "
                     "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a>.</p>"),
        ]},
        {"id": "deroulement", "titre": "Comment se passe une séance avec IGRT", "blocs": [("html",
            "<ol>"
            "<li>Vous êtes installé dans la position de traitement, avec votre masque ou coussin sur mesure.</li>"
            "<li>Une image de contrôle est réalisée en quelques instants.</li>"
            "<li>L'équipe compare cette image au plan de traitement et ajuste la position si besoin.</li>"
            "<li>La séance de radiothérapie est délivrée.</li>"
            "</ol>"
            "<p>Pour certaines localisations, il peut vous être demandé d'avoir la vessie pleine ou le rectum vide, pour "
            "que les organes soient toujours à la même place.</p>")]},
    ],
    cta={"titre": "Une radiothérapie vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila vous explique la technique la plus adaptée à votre situation."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle choisit la "
                  "technique de radiothérapie adaptée à votre cancer, dont le guidage par l'image, et valide les "
                  "images de contrôle avec l'équipe.",
    faq=[
        ("Qu'est-ce que l'IGRT ?",
         "Une radiothérapie guidée par l'image : avant chaque séance, une image vérifie la position de la tumeur pour "
         "traiter avec une précision millimétrique."),
        ("Les images de contrôle sont-elles dangereuses ?",
         "Non. Elles utilisent une très faible dose, négligeable par rapport au traitement, et apportent un vrai "
         "bénéfice de précision."),
        ("L'IGRT allonge-t-elle la séance ?",
         "De quelques minutes seulement."),
        ("Est-elle utilisée pour tous les cancers ?",
         "Elle est très utilisée aujourd'hui, en particulier quand la tumeur est proche d'organes sensibles ou peut "
         "bouger."),
        ("Est-elle prise en charge ?",
         "Oui, elle fait partie intégrante de la radiothérapie et est couverte avec elle."),
    ],
    description="IGRT à Casablanca : radiothérapie guidée par l'image pour une précision millimétrique et moins "
                "d'effets secondaires. Dr Rita Bentahila, oncologue-radiothérapeute.",
)
