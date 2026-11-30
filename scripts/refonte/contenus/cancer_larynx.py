from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du larynx"
CONTENT = page_a(
    fichier="cancer-larynx-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Découvert tôt, notamment grâce à une voix enrouée, il se guérit très bien en "
        "préservant la voix.",
        "<strong>Quels traitements ?</strong> La radiothérapie ou une chirurgie par les voies naturelles pour les "
        "formes débutantes ; radiothérapie et chimiothérapie associées, ou chirurgie, pour les formes plus étendues.",
        "<strong>Vais-je perdre ma voix ?</strong> Préserver la voix est un objectif central. Le retrait complet du "
        "larynx n'est nécessaire que dans certains cas.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (examen ORL, biopsie, "
        "scanner) à Casablanca.",
    ],
    comprendre=(
        "<p>Le larynx est l'organe de la voix, situé dans la gorge, au-dessus de la trachée. Il contient les cordes "
        "vocales et protège les voies respiratoires quand on avale.</p>"
        "<h3>Les causes</h3>"
        "<p>Le tabac et l'alcool sont de loin les principaux facteurs de risque.</p>"
        "<h3>Le signe qui doit alerter</h3>"
        "<p>Une <strong>voix enrouée qui dure plus de trois semaines</strong>, surtout chez un fumeur, doit faire "
        "consulter un ORL. Selon la partie du larynx touchée, d'autres signes peuvent apparaître : gêne pour avaler, "
        "sensation de corps étranger, douleur d'oreille, ganglion dans le cou, ou difficulté à respirer.</p>"
        "<p>Quand la tumeur touche les cordes vocales, elle est souvent découverte tôt, car la voix change rapidement.</p>"
    ),
    examens=[
        ["Examen ORL avec une petite caméra (laryngoscopie)", "Voir la tumeur et la mobilité des cordes vocales"],
        ["Endoscopie sous anesthésie et biopsie", "Mesurer précisément la tumeur et confirmer le cancer"],
        ["Scanner ou IRM du cou", "Voir l'étendue de la tumeur et l'atteinte des ganglions"],
        ["Scanner du thorax ou TEP-scanner", "Vérifier l'absence d'atteinte ailleurs"],
    ],
    traitements=(
        "<h3>Quand le cancer est débutant</h3>"
        "<p>Deux options d'efficacité comparable, qui préservent la voix :</p>"
        "<ul>"
        "<li>une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> seule, en séances quotidiennes pendant "
        "quelques semaines ;</li>"
        "<li>une chirurgie au laser par la bouche, sans cicatrice sur le cou.</li>"
        "</ul>"
        "<p>Le choix dépend de la position de la tumeur, de la qualité de voix attendue et de votre préférence.</p>"
        "<h3>Quand le cancer est plus étendu</h3>"
        "<p>Le traitement associe le plus souvent une radiothérapie et une <a href=\"chimiotherapie-casablanca\">"
        "chimiothérapie</a>, avec l'objectif de conserver le larynx. Quand la tumeur est très étendue ou en cas de "
        "récidive, une chirurgie qui retire le larynx peut être nécessaire, souvent suivie d'une radiothérapie.</p>"
        "<h3>Quand le cancer s'est étendu à distance</h3>"
        "<p>Les traitements médicaux, dont l'<a href=\"immunotherapie-casablanca\">immunothérapie</a>, visent à "
        "contrôler la maladie et à préserver la qualité de vie.</p>"
    ),
    quotidien=[
        ("Vais-je perdre ma voix ?",
         "Pour les formes débutantes, la voix est préservée, parfois légèrement modifiée. Pour les formes plus "
         "étendues, la radiothérapie associée à la chimiothérapie permet souvent de conserver le larynx."),
        ("Et si le larynx doit être retiré ?",
         "On respire alors par une ouverture à la base du cou. Des solutions permettent de retrouver une voix (prothèse "
         "vocale, rééducation). Un orthophoniste et une équipe spécialisée vous accompagnent."),
        ("La radiothérapie de la gorge est-elle difficile ?",
         "Elle peut provoquer en cours de traitement une irritation de la gorge, une gêne pour avaler et une sécheresse "
         "de la bouche. Ces effets sont traités et diminuent après la fin du traitement."),
        ("Faut-il arrêter de fumer ?",
         "Oui. L'arrêt du tabac et de l'alcool améliore l'efficacité du traitement et réduit le risque d'un nouveau "
         "cancer. Un accompagnement vous est proposé."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer du larynx ?",
         "Le plus fréquent est une voix enrouée qui dure plus de trois semaines. Une gêne pour avaler, une douleur "
         "d'oreille ou un ganglion dans le cou doivent aussi faire consulter un ORL."),
        ("Peut-on garder sa voix ?",
         "Oui, dans la grande majorité des formes débutantes. Pour les formes plus étendues, l'association radiothérapie "
         "et chimiothérapie permet souvent de conserver le larynx."),
        ("Radiothérapie ou laser pour une forme débutante ?",
         "Les deux ont une efficacité comparable. Le choix se fait selon la position de la tumeur, la qualité de voix "
         "attendue et votre préférence."),
        ("Combien de temps dure la radiothérapie ?",
         "De quelques semaines pour une forme débutante à environ 7 semaines quand elle est associée à une "
         "chimiothérapie."),
        ("Le cancer du larynx peut-il être évité ?",
         "En grande partie : il est surtout lié au tabac et à l'alcool. L'arrêt réduit fortement le risque."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien ORL, votre orthophoniste et les autres médecins qui vous suivent",
    description="Cancer du larynx à Casablanca : voix enrouée, examens, radiothérapie, chirurgie et préservation de la "
                "voix. Prise en charge AMO, CNSS, CNOPS.",
)
