from _modele_a import page_a, FAQ_ALD

NOM = "l'ostéosarcome"
CONTENT = page_a(
    fichier="osteosarcome-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Le cancer de l'os le plus fréquent, qui touche surtout l'adolescent et "
        "le jeune adulte, souvent autour du genou.",
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais les traitements actuels permettent de guérir de "
        "nombreux patients, surtout quand la maladie est localisée.",
        "<strong>Quels traitements ?</strong> Une chimiothérapie avant et après la chirurgie, dans un centre "
        "spécialisé. La radiothérapie a une place limitée.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (radiographie, IRM, biopsie).",
    ],
    comprendre=(
        "<p>L'ostéosarcome naît des cellules qui fabriquent l'os. Il se développe le plus souvent au bout des os longs, "
        "près du genou (bas du fémur, haut du tibia) ou de l'épaule.</p>"
        "<h3>Les signes</h3>"
        "<p>Une <strong>douleur osseuse persistante</strong>, souvent la nuit, parfois un gonflement. Chez un jeune, "
        "une douleur osseuse qui ne passe pas en quelques semaines doit faire faire une radiographie.</p>"
        "<h3>Une prise en charge spécialisée</h3>"
        "<p>C'est un cancer rare : la biopsie, la chimiothérapie et la chirurgie doivent être réalisées par une équipe "
        "habituée aux sarcomes des os. Les enfants sont suivis dans des centres pédiatriques spécialisés ; le Dr Bentahila reçoit les adultes.</p>"
    ),
    examens=[
        ["Radiographie et IRM de l'os", "Voir la tumeur et son étendue"],
        ["Biopsie, planifiée avec le chirurgien", "Confirmer le diagnostic"],
        ["Scanner du thorax", "Rechercher une atteinte des poumons"],
        ["Scintigraphie osseuse ou TEP-scanner", "Vérifier l'absence d'atteinte d'autres os"],
    ],
    traitements=(
        "<h3>La chimiothérapie avant l'opération</h3>"
        "<p>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> intensive est donnée pendant plusieurs semaines "
        "à l'hôpital, pour réduire la tumeur et traiter d'éventuelles cellules cancéreuses invisibles.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle retire la tumeur en un seul bloc. Dans la grande majorité des cas, le membre est conservé grâce à une "
        "prothèse ou une greffe osseuse.</p>"
        "<h3>La chimiothérapie après l'opération</h3>"
        "<p>Elle complète le traitement. Son adaptation tient compte de la réponse de la tumeur à la première "
        "chimiothérapie, mesurée sur la pièce opérée.</p>"
        "<h3>La radiothérapie</h3>"
        "<p>L'ostéosarcome est peu sensible aux rayons : la <a href=\"radiotherapie-externe-casablanca\">radiothérapie"
        "</a> est réservée aux tumeurs inopérables, aux marges insuffisantes ou au soulagement de la douleur.</p>"
    ),
    quotidien=[
        ("Pourrai-je garder ma jambe ou mon bras ?",
         "Dans la grande majorité des cas, oui. La chirurgie moderne conserve le membre, avec une reconstruction."),
        ("Et la scolarité ou les études ?",
         "Le traitement dure plusieurs mois. Un accompagnement scolaire ou universitaire est organisé pour limiter "
         "l'interruption."),
        ("Pourrai-je avoir des enfants plus tard ?",
         "La chimiothérapie peut réduire la fertilité. Une conservation de sperme ou d'ovocytes est proposée avant le "
         "traitement."),
        ("Le suivi est-il long ?",
         "Oui : des examens réguliers des poumons et de la zone opérée sont faits pendant plusieurs années."),
    ],
    faq=[
        ("L'ostéosarcome se guérit-il ?",
         "Oui, chez de nombreux patients, surtout quand la maladie est localisée au moment du diagnostic."),
        ("Quels sont les premiers signes ?",
         "Une douleur osseuse persistante, souvent la nuit, parfois un gonflement, surtout près du genou ou de l'épaule."),
        ("Pourquoi une chimiothérapie avant l'opération ?",
         "Pour réduire la tumeur, traiter d'éventuelles cellules cancéreuses invisibles et faciliter une chirurgie qui "
         "conserve le membre."),
        ("La radiothérapie est-elle utile ?",
         "Rarement : l'ostéosarcome est peu sensible aux rayons. Elle est réservée à des situations particulières."),
        ("Combien de temps dure le traitement ?",
         "En général de 9 à 12 mois au total, chimiothérapie et chirurgie comprises."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien orthopédiste, l'oncologue du centre spécialisé et les autres médecins qui vous "
                 "suivent",
    apporter="radiographies, IRM et scanner (avec les images sur CD ou clé USB), comptes-rendus de biopsie",
    description="Ostéosarcome à Casablanca : cancer de l'os de l'adolescent et du jeune adulte. Chimiothérapie, "
                "chirurgie, suivi. Prise en charge AMO, CNSS, CNOPS.",
)
