from _modele_a import page_b

CONTENT = page_b(
    fichier="curietherapie-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour quels cancers"), ("deroulement", "Déroulement"),
              ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Une radiothérapie « de contact » : la source de rayons est placée à "
        "l'intérieur du corps, au contact ou dans la tumeur.",
        "<strong>Pourquoi ?</strong> Elle délivre une dose élevée sur la tumeur en épargnant très bien les organes "
        "voisins.",
        "<strong>Pour quels cancers ?</strong> Surtout le col de l'utérus, l'endomètre, la prostate, et parfois le "
        "sein, le vagin ou certains cancers de la bouche.",
        "<strong>Comment ça se passe ?</strong> Quelques séances, parfois sous anesthésie, souvent sans "
        "hospitalisation.",
        "<strong>Est-ce pris en charge ?</strong> Oui, comme la radiothérapie, dans le cadre de l'ALD.",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne la curiethérapie", "blocs": [("html",
            "<p>Au lieu d'envoyer les rayons depuis une machine à distance, la curiethérapie place une petite source "
            "radioactive au plus près de la tumeur, grâce à un applicateur (un cylindre ou une petite sonde) ou à de "
            "fines aiguilles. Comme la dose diminue très vite avec la distance, la tumeur reçoit une dose élevée tandis "
            "que les organes voisins sont protégés.</p>"
            "<h3>Deux façons de faire</h3>"
            "<ul>"
            "<li><strong>À haut débit</strong> (la plus fréquente) : la source est introduite quelques minutes puis "
            "retirée. Vous n'êtes pas radioactif après la séance.</li>"
            "<li><strong>Par grains permanents</strong> (pour certains cancers de la prostate) : de minuscules grains "
            "sont laissés en place et perdent progressivement leur activité.</li>"
            "</ul>")]},
        {"id": "pourquoi", "titre": "Pour quels cancers ?", "blocs": [
            ("table", (["Cancer", "Place de la curiethérapie"], [
                ["<a href=\"cancer-col-uterus-casablanca\">Col de l'utérus</a>",
                 "Essentielle en fin de traitement, après la radiothérapie et la chimiothérapie"],
                ["<a href=\"cancer-endometre-casablanca\">Endomètre</a>",
                 "Après la chirurgie, pour réduire le risque de récidive au fond du vagin"],
                ["<a href=\"cancer-prostate-casablanca\">Prostate</a>", "Seule ou associée à la radiothérapie externe"],
                ["Sein, vagin, bouche, peau", "Dans certaines situations"],
            ])),
        ]},
        {"id": "deroulement", "titre": "Le déroulement", "blocs": [("html",
            "<ol>"
            "<li><strong>La pose de l'applicateur</strong> : selon le cancer, en consultation ou sous anesthésie.</li>"
            "<li><strong>L'imagerie de planification</strong> : un scanner ou une IRM avec l'applicateur en place, pour "
            "calculer la dose au millimètre.</li>"
            "<li><strong>L'irradiation</strong> : quelques minutes, dans une salle protégée ; l'équipe vous surveille "
            "en permanence.</li>"
            "<li><strong>Le retrait</strong> de l'applicateur, puis le retour à domicile le plus souvent.</li>"
            "</ol>"
            "<p>Selon le cancer, ces séances sont répétées quelques fois, sur une à quelques semaines.</p>")]},
        {"id": "effets", "titre": "Les effets secondaires", "blocs": [("html",
            "<p>Ils sont le plus souvent limités et dépendent de la zone : irritation locale, envies fréquentes d'uriner "
            "ou gêne au niveau du rectum, passagères. Pour les cancers gynécologiques, une sécheresse ou un "
            "rétrécissement du vagin peuvent apparaître : des soins locaux et des exercices simples (dilatateurs) "
            "permettent de les prévenir et de préserver la vie intime.</p>")]},
    ],
    cta={"titre": "Une curiethérapie vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila vous explique son déroulement en consultation à Casablanca."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose "
                  "l'indication de la curiethérapie, réalise la planification et coordonne ce traitement avec la "
                  "radiothérapie externe et les autres traitements de votre cancer.",
    faq=[
        ("Qu'est-ce que la curiethérapie ?",
         "Une radiothérapie interne : la source de rayons est placée au contact ou à l'intérieur de la tumeur, pour la "
         "traiter avec précision en protégeant les organes voisins."),
        ("Est-ce douloureux ?",
         "La pose de l'applicateur peut être inconfortable ; elle se fait si besoin sous anesthésie. L'irradiation "
         "elle-même est indolore."),
        ("Suis-je radioactif après la séance ?",
         "Non, avec la technique à haut débit : la source est retirée à la fin de la séance. Avec les grains permanents "
         "de la prostate, quelques précautions simples sont expliquées."),
        ("Combien de séances ?",
         "Selon le cancer, de quelques séances à une dizaine environ, sur une à quelques semaines."),
        ("Faut-il être hospitalisé ?",
         "Le plus souvent non. Une courte hospitalisation est parfois nécessaire quand une anesthésie est réalisée."),
        ("Est-elle prise en charge ?",
         "Oui, comme la radiothérapie, dans le cadre de l'ALD et après accord préalable."),
    ],
    description="Curiethérapie à Casablanca : radiothérapie interne pour le col de l'utérus, l'endomètre, la prostate. "
                "Déroulement et effets. Dr Rita Bentahila.",
)
