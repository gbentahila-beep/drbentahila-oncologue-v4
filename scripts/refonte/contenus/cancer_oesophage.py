from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de l'œsophage"
CONTENT = page_a(
    fichier="cancer-oesophage-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, qui se soigne d'autant mieux qu'il est découvert tôt.",
        "<strong>Quels traitements ?</strong> Le plus souvent une radiothérapie associée à une chimiothérapie, suivie "
        "ou non d'une chirurgie selon la position de la tumeur et votre état de santé.",
        "<strong>Pourrai-je manger ?</strong> La nutrition est une priorité dès le début : des solutions existent pour "
        "garder un apport suffisant pendant le traitement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (endoscopie, biopsies, "
        "scanner) à Casablanca.",
    ],
    comprendre=(
        "<p>L'œsophage est le tube qui conduit les aliments de la bouche à l'estomac. Le premier signe du cancer de "
        "l'œsophage est souvent une <strong>gêne pour avaler</strong>, d'abord les aliments solides, puis parfois les "
        "liquides. Il est favorisé par le tabac, l'alcool et un reflux ancien.</p>"
        "<h3>La position de la tumeur compte</h3>"
        "<p>Selon que la tumeur se trouve dans la partie haute, moyenne ou basse de l'œsophage, le traitement n'est pas "
        "le même. Les tumeurs hautes sont plutôt traitées sans chirurgie ; les tumeurs basses sont plus souvent "
        "opérées après un premier traitement.</p>"
        "<h3>L'état nutritionnel</h3>"
        "<p>La difficulté à avaler entraîne souvent une perte de poids. Préserver la nutrition est essentiel pour bien "
        "supporter les traitements.</p>"
    ),
    examens=[
        ["Endoscopie et biopsies", "Voir la tumeur, la prélever et confirmer le cancer"],
        ["Scanner ou TEP-scanner", "Préciser l'étendue de la maladie"],
        ["Écho-endoscopie", "Mesurer la profondeur de la tumeur et l'atteinte des ganglions voisins"],
        ["Bilan nutritionnel", "Évaluer la perte de poids et adapter l'alimentation"],
    ],
    traitements=(
        "<h3>Les formes très débutantes</h3>"
        "<p>Une tumeur très superficielle peut parfois être retirée pendant une endoscopie, sans opération "
        "classique.</p>"
        "<h3>Les formes plus étendues</h3>"
        "<p>Le traitement associe le plus souvent une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> "
        "et une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> données en même temps, pendant quelques "
        "semaines.</p>"
        "<ul>"
        "<li>Pour les tumeurs de la partie haute, ce traitement est souvent <strong>suffisant seul</strong>, sans "
        "chirurgie.</li>"
        "<li>Pour les tumeurs de la partie moyenne ou basse, il est souvent suivi d'une <strong>chirurgie</strong> qui "
        "retire l'œsophage. Après l'opération, une <a href=\"immunotherapie-casablanca\">immunothérapie</a> peut être "
        "proposée dans certains cas.</li>"
        "</ul>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>Les traitements médicaux visent à contrôler la maladie. La radiothérapie ou la pose d'une prothèse peuvent "
        "soulager la gêne pour avaler.</p>"
    ),
    quotidien=[
        ("Pourrai-je continuer à manger ?",
         "Des solutions existent pour garder un apport suffisant : alimentation adaptée, compléments nutritionnels, "
         "et parfois une petite sonde d'alimentation temporaire. L'important est d'éviter de perdre du poids."),
        ("La radiothérapie fait-elle mal en avalant ?",
         "En cours de traitement, l'œsophage peut s'irriter et rendre la déglutition douloureuse. Des médicaments et une "
         "alimentation adaptée (mixée, tiède) soulagent cette gêne passagère."),
        ("Faut-il arrêter de fumer et de boire de l'alcool ?",
         "Oui. L'arrêt améliore la tolérance et l'efficacité des traitements. Un accompagnement peut vous être proposé."),
        ("Vais-je perdre mes cheveux ?",
         "Non avec la radiothérapie du thorax. La chimiothérapie utilisée avec la radiothérapie les fait rarement "
         "tomber."),
    ],
    faq=[
        ("Quels sont les signes du cancer de l'œsophage ?",
         "Une gêne ou une douleur pour avaler, une sensation de blocage des aliments, une perte de poids, parfois une "
         "toux ou une voix enrouée. Ces signes doivent faire consulter rapidement."),
        ("Faut-il toujours opérer ?",
         "Non. Pour les tumeurs de la partie haute de l'œsophage, la radiothérapie associée à la chimiothérapie est "
         "souvent le traitement complet, sans chirurgie."),
        ("Combien de temps dure la radiothérapie ?",
         "Généralement 5 à 6 semaines, avec des séances du lundi au vendredi, associées à une chimiothérapie."),
        ("Quelles sont les causes ?",
         "Surtout le tabac et l'alcool pour certaines formes, le reflux ancien et le surpoids pour d'autres."),
        ("Comment garder du poids pendant le traitement ?",
         "Par une alimentation enrichie et fractionnée, des compléments nutritionnels, et si besoin une sonde "
         "d'alimentation temporaire. Un suivi diététique est proposé dès le début."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gastro-entérologue, votre chirurgien et les autres médecins qui vous suivent",
    description="Cancer de l'œsophage à Casablanca : signes, examens, traitements (radiothérapie, chimiothérapie, "
                "chirurgie) et nutrition. Prise en charge AMO, CNSS, CNOPS.",
    apporter="comptes-rendus d'endoscopie et de biopsie, scanner ou TEP-scanner sur CD ou clé USB, derniers bilans "
             "sanguins",
)
