from _modele_a import page_a, ALD_BENIN, FAQ_BENIN

CONTENT = page_a(
    fichier="schwannome-casablanca.html",
    nom="le schwannome",
    essentiel=[
        "<strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne qui grossit lentement, à partir de la gaine "
        "d'un nerf.",
        "<strong>Le plus fréquent</strong> touche le nerf de l'audition et de l'équilibre (schwannome vestibulaire, "
        "ou « neurinome de l'acoustique »).",
        "<strong>Quels traitements ?</strong> Simple surveillance pour les petites tumeurs ; radiothérapie "
        "stéréotaxique ou chirurgie si elle grossit ou gêne.",
        "<strong>L'objectif</strong> : préserver l'audition et la mobilité du visage.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos IRM et votre audiogramme à Casablanca.",
    ],
    comprendre=(
        "<p>Les schwannomes naissent des cellules qui entourent et protègent les nerfs. Ils peuvent toucher différents "
        "nerfs, mais le plus fréquent concerne le nerf de l'audition et de l'équilibre, à l'intérieur du crâne, près "
        "de l'oreille.</p>"
        "<h3>Les signes</h3>"
        "<p>Une <strong>baisse d'audition d'une seule oreille</strong>, souvent progressive, des sifflements "
        "(acouphènes), des vertiges ou un déséquilibre. Plus rarement, quand la tumeur est volumineuse, une gêne du "
        "visage ou des maux de tête.</p>"
        "<h3>Une forme particulière</h3>"
        "<p>Quand des schwannomes touchent les deux oreilles, une maladie génétique rare doit être recherchée.</p>"
    ),
    examens=[
        ["IRM centrée sur les oreilles", "Voir la tumeur et mesurer sa taille"],
        ["Audiogramme", "Mesurer l'audition de chaque oreille"],
        ["Examen de l'équilibre et du visage", "Évaluer les nerfs voisins"],
        ["IRM de contrôle", "Surveiller la croissance de la tumeur"],
    ],
    examens_note="Ces examens servent aussi de référence pour le suivi.",
    traitements=(
        "<h3>La surveillance</h3>"
        "<p>Pour un petit schwannome qui gêne peu, une IRM et un audiogramme réguliers suffisent souvent. Beaucoup de "
        "schwannomes grossissent très peu ou pas du tout.</p>"
        "<h3>La radiothérapie stéréotaxique</h3>"
        "<p>Pour les tumeurs petites à moyennes qui grossissent, la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a> stoppe la croissance dans la grande majorité des cas. Elle se fait en une ou "
        "quelques séances, sans hospitalisation, et préserve au mieux le nerf du visage.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est proposée pour les tumeurs volumineuses qui appuient sur le cerveau, ou chez certains patients "
        "jeunes. Elle est réalisée par un neurochirurgien ou un ORL spécialisé.</p>"
    ),
    quotidien=[
        ("Vais-je devenir sourd de cette oreille ?",
         "L'audition est souvent déjà diminuée au moment du diagnostic. L'objectif du traitement est de préserver "
         "l'audition restante le plus longtemps possible."),
        ("Mon visage risque-t-il d'être paralysé ?",
         "Le nerf du visage passe tout près de la tumeur. Les techniques modernes de chirurgie et de radiothérapie "
         "permettent de le préserver dans la grande majorité des cas."),
        ("La radiothérapie stéréotaxique est-elle douloureuse ?",
         "Non. Elle est indolore, sans incision et sans hospitalisation."),
        ("Les vertiges vont-ils disparaître ?",
         "Ils s'améliorent souvent avec le temps, grâce à une rééducation de l'équilibre si nécessaire."),
    ],
    faq=[
        ("Le schwannome est-il un cancer ?",
         "Non. C'est une tumeur bénigne qui grossit lentement. L'enjeu est de préserver les nerfs voisins."),
        ("Quels sont les signes d'un schwannome de l'oreille ?",
         "Une baisse d'audition d'une seule oreille, des sifflements, des vertiges ou un déséquilibre."),
        ("Faut-il toujours le traiter ?",
         "Non. Un petit schwannome qui ne grossit pas est simplement surveillé par IRM et audiogramme."),
        ("Radiothérapie ou chirurgie ?",
         "La radiothérapie stéréotaxique est souvent préférée pour les tumeurs petites à moyennes ; la chirurgie pour "
         "les tumeurs volumineuses. Le choix se fait avec vous, selon votre audition et votre âge."),
        ("Combien de séances de radiothérapie ?",
         "Une ou quelques séances seulement, selon la taille de la tumeur."),
        FAQ_BENIN,
    ],
    coordination="votre ORL, votre neurochirurgien et les autres médecins qui vous suivent",
    ald=ALD_BENIN,
    apporter="IRM (avec les images sur CD ou clé USB), audiogrammes, compte-rendu d'opération si elle a eu lieu",
    cta_titre="On vous a découvert un schwannome ?",
    description="Schwannome (neurinome de l'acoustique) à Casablanca : tumeur bénigne. Surveillance, radiothérapie "
                "stéréotaxique ou chirurgie. Préserver l'audition.",
)
