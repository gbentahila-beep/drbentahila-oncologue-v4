from _modele_a import page_a, FAQ_ALD

NOM = "le sarcome d'Ewing"
CONTENT = page_a(
    fichier="sarcome-ewing-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Un cancer rare de l'os ou des tissus mous, qui touche surtout l'enfant, "
        "l'adolescent et le jeune adulte.",
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais les traitements actuels permettent de guérir de "
        "nombreux patients, surtout quand la maladie est localisée.",
        "<strong>Quels traitements ?</strong> Une chimiothérapie intensive, puis un traitement local par chirurgie "
        "et/ou radiothérapie, puis la suite de la chimiothérapie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (IRM, biopsie, bilan).",
    ],
    comprendre=(
        "<p>Le sarcome d'Ewing touche le plus souvent le bassin, le fémur, le tibia, la colonne ou la paroi du thorax. "
        "Il se manifeste par une douleur osseuse persistante, un gonflement, parfois de la fièvre ou une fatigue.</p>"
        "<h3>Une maladie très sensible aux traitements</h3>"
        "<p>Contrairement à d'autres cancers de l'os, le sarcome d'Ewing est sensible à la fois à la chimiothérapie et "
        "à la radiothérapie, ce qui permet de combiner ces traitements.</p>"
        "<h3>Une prise en charge spécialisée</h3>"
        "<p>C'est un cancer rare, traité dans un centre habitué aux sarcomes, avec une équipe qui associe chirurgien, "
        "oncologue et radiothérapeute. Les enfants sont suivis dans des centres pédiatriques spécialisés ; le Dr Bentahila reçoit les adultes.</p>"
    ),
    examens=[
        ["IRM de la zone atteinte", "Voir la tumeur et son étendue"],
        ["Biopsie, planifiée avec le chirurgien", "Confirmer le diagnostic"],
        ["Scanner du thorax et TEP-scanner", "Rechercher une atteinte des poumons ou d'autres os"],
        ["Examen de la moelle osseuse", "Vérifier qu'elle n'est pas atteinte"],
    ],
    traitements=(
        "<h3>La chimiothérapie de départ</h3>"
        "<p>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> intensive est donnée pendant plusieurs mois, à "
        "l'hôpital, pour réduire la tumeur et traiter d'éventuelles cellules cancéreuses invisibles.</p>"
        "<h3>Le traitement local</h3>"
        "<p>Ensuite, la tumeur est traitée par <strong>chirurgie</strong> quand elle peut être retirée complètement, en "
        "conservant le membre chaque fois que possible, et/ou par <a href=\"radiotherapie-externe-casablanca\">"
        "radiothérapie</a>. La radiothérapie est particulièrement utile quand la chirurgie n'est pas possible (bassin, "
        "colonne) ou quand la marge est insuffisante.</p>"
        "<h3>La suite du traitement</h3>"
        "<p>La chimiothérapie est poursuivie après le traitement local. En cas d'atteinte des poumons, une radiothérapie "
        "des poumons peut être ajoutée.</p>"
    ),
    quotidien=[
        ("Combien de temps dure le traitement ?",
         "Souvent près d'un an au total. Un accompagnement scolaire ou professionnel est organisé pendant cette période."),
        ("Pourrai-je avoir des enfants plus tard ?",
         "La chimiothérapie et la radiothérapie du bassin peuvent réduire la fertilité. Une conservation de sperme ou "
         "d'ovocytes est proposée avant le traitement."),
        ("Vais-je perdre mes cheveux ?",
         "Oui, avec la chimiothérapie utilisée, de façon temporaire. Ils repoussent après le traitement."),
        ("Le suivi est-il long ?",
         "Oui : des examens réguliers sont faits pendant de nombreuses années, pour surveiller la maladie et les effets "
         "tardifs des traitements."),
    ],
    faq=[
        ("Le sarcome d'Ewing se guérit-il ?",
         "Oui, chez de nombreux patients, surtout quand la maladie est localisée au moment du diagnostic."),
        ("Quels sont les premiers signes ?",
         "Une douleur osseuse persistante, un gonflement, parfois de la fièvre ou une fatigue. Chez un jeune, une douleur "
         "osseuse qui dure doit faire faire une radiographie."),
        ("Chirurgie ou radiothérapie ?",
         "Les deux traitent la tumeur. La chirurgie est préférée quand elle peut tout retirer ; la radiothérapie quand "
         "l'opération est impossible ou incomplète. Elles peuvent être associées."),
        ("Pourquoi commencer par la chimiothérapie ?",
         "Pour réduire la tumeur, traiter d'éventuelles cellules cancéreuses invisibles et faciliter le traitement "
         "local."),
        ("Où se faire traiter ?",
         "Dans un centre habitué aux sarcomes, qui réunit chirurgien, oncologue et radiothérapeute."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien, l'oncologue du centre spécialisé et les autres médecins qui vous suivent",
    apporter="IRM, scanner et TEP-scanner (avec les images sur CD ou clé USB), comptes-rendus de biopsie",
    description="Sarcome d'Ewing à Casablanca : cancer de l'os du jeune. Chimiothérapie, chirurgie et radiothérapie. "
                "Prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
)
