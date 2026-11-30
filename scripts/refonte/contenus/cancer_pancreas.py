from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du pancréas"
CONTENT = page_a(
    fichier="cancer-pancreas-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, souvent découvert tard. Quand il est opérable, "
        "l'association de la chirurgie et de la chimiothérapie donne les meilleures chances.",
        "<strong>Quels traitements ?</strong> La chirurgie quand elle est possible, presque toujours associée à une "
        "chimiothérapie ; parfois une radiothérapie.",
        "<strong>Et le confort ?</strong> Les soins de support (douleur, nutrition, jaunisse) sont une priorité dès le "
        "début et améliorent nettement la qualité de vie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier complet (scanner, IRM, "
        "biopsie, bilan sanguin) à Casablanca.",
    ],
    comprendre=(
        "<p>Le pancréas est une glande située derrière l'estomac. Il fabrique des enzymes qui servent à digérer et "
        "des hormones, dont l'insuline, qui régulent le sucre dans le sang.</p>"
        "<h3>Des signes souvent tardifs</h3>"
        "<p>Le cancer du pancréas se manifeste souvent par une perte de poids, des douleurs du haut du ventre qui "
        "irradient dans le dos, ou une <strong>jaunisse</strong> (peau et yeux jaunes) quand la tumeur bloque le canal "
        "de la bile. Un diabète apparu récemment peut aussi être un signe.</p>"
        "<h3>Deux types très différents</h3>"
        "<p>Le plus fréquent (adénocarcinome) est un cancer agressif. Plus rarement, il s'agit d'une tumeur "
        "neuroendocrine, qui évolue souvent plus lentement et se traite différemment.</p>"
        "<h3>Opérable ou non ?</h3>"
        "<p>C'est la question centrale. Elle dépend surtout du contact de la tumeur avec les gros vaisseaux voisins, "
        "évalué au scanner.</p>"
    ),
    examens=[
        ["Scanner de l'abdomen", "Voir la tumeur et ses rapports avec les vaisseaux : opérable ou non"],
        ["IRM", "Préciser l'aspect de la tumeur et des voies biliaires"],
        ["Écho-endoscopie et biopsie", "Prélever la tumeur pour confirmer le diagnostic"],
        ["Prise de sang (marqueur CA 19-9)", "Servir de référence pour suivre l'efficacité du traitement"],
    ],
    traitements=(
        "<h3>Quand la tumeur est opérable</h3>"
        "<p>La <strong>chirurgie</strong> retire la partie du pancréas atteinte. Pour une tumeur de la tête du "
        "pancréas, l'intervention est lourde et réalisée par un chirurgien spécialisé ; la récupération prend plusieurs "
        "mois. Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> est ensuite donnée pendant plusieurs mois "
        "pour réduire le risque de récidive.</p>"
        "<h3>Quand la tumeur touche les vaisseaux</h3>"
        "<p>Une chimiothérapie est donnée d'abord pour réduire la tumeur, parfois suivie d'une "
        "<a href=\"radiotherapie-externe-casablanca\">radiothérapie</a>. Si la tumeur diminue suffisamment, une "
        "chirurgie peut ensuite être proposée.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>La chimiothérapie vise à contrôler la maladie et à préserver la qualité de vie. Pour certains profils "
        "particuliers de la tumeur, une <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> peut s'y "
        "ajouter.</p>"
        "<h3>Les soins de support, dès le début</h3>"
        "<p>Pose d'une petite prothèse pour lever la jaunisse, traitement de la douleur (la radiothérapie peut aussi "
        "la soulager), enzymes à prendre aux repas pour mieux digérer, suivi nutritionnel : ces soins font partie du "
        "traitement.</p>"
    ),
    quotidien=[
        ("Pourrai-je manger normalement ?",
         "La digestion peut être plus difficile. Des enzymes en gélules, à prendre pendant les repas, aident à mieux "
         "digérer et à garder du poids. Un suivi diététique vous accompagne."),
        ("Vais-je devenir diabétique ?",
         "C'est possible, car le pancréas fabrique l'insuline. Votre glycémie est surveillée et un traitement est mis "
         "en place si besoin."),
        ("Vais-je avoir mal ?",
         "La douleur, quand elle existe, se traite efficacement : médicaments adaptés, et parfois radiothérapie ou geste "
         "sur les nerfs de la région. N'hésitez jamais à en parler."),
        ("Vais-je perdre mes cheveux ?",
         "Certaines chimiothérapies utilisées font tomber les cheveux, de façon temporaire ; d'autres beaucoup moins."),
    ],
    faq=[
        ("Quels sont les signes du cancer du pancréas ?",
         "Une perte de poids, des douleurs du haut du ventre qui irradient dans le dos, une jaunisse, des "
         "démangeaisons, ou un diabète apparu récemment. Ces signes doivent faire consulter rapidement."),
        ("Comment savoir si la tumeur est opérable ?",
         "Grâce au scanner, qui montre si la tumeur touche les gros vaisseaux voisins. Cette évaluation est faite avec "
         "le chirurgien."),
        ("Pourquoi une chimiothérapie après l'opération ?",
         "Parce qu'elle réduit nettement le risque que la maladie revienne. Elle dure en général plusieurs mois."),
        ("La radiothérapie a-t-elle une place ?",
         "Oui, dans certaines situations : pour réduire une tumeur qui touche les vaisseaux, ou pour soulager une "
         "douleur."),
        ("Qu'est-ce qu'une tumeur neuroendocrine du pancréas ?",
         "Une forme plus rare, qui évolue souvent plus lentement et dont le traitement est différent. Le compte-rendu "
         "de la biopsie précise de quel type il s'agit."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gastro-entérologue, votre chirurgien et les autres médecins qui vous suivent",
    apporter="comptes-rendus de scanner, d'IRM et de biopsie (avec les images sur CD ou clé USB), derniers bilans "
             "sanguins",
    description="Cancer du pancréas à Casablanca : signes, examens, chirurgie, chimiothérapie et soins de support. "
                "Prise en charge AMO, CNSS, CNOPS.",
)
