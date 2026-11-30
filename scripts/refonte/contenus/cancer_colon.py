from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du côlon"
CONTENT = page_a(
    fichier="cancer-colon-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Découvert tôt, il se guérit dans la grande majorité des cas. Même à un stade "
        "avancé, il peut souvent être contrôlé longtemps.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal, parfois complétée par une "
        "chimiothérapie. D'autres traitements médicaux sont utilisés aux stades avancés.",
        "<strong>Vais-je avoir une poche ?</strong> Pour le côlon, c'est rare et le plus souvent temporaire.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (coloscopie, biopsies, "
        "scanner) à Casablanca.",
    ],
    comprendre=(
        "<p>Le côlon est la plus grande partie du gros intestin. Le cancer du côlon se développe le plus souvent "
        "lentement, à partir d'un polype (une petite excroissance bénigne) qui se transforme au fil des années. "
        "C'est pourquoi le dépistage, qui permet de retirer les polypes avant qu'ils ne deviennent cancéreux, est si "
        "utile.</p>"
        "<h3>Le stade</h3>"
        "<p>Le stade décrit l'étendue de la maladie : limitée à la paroi du côlon, étendue aux ganglions voisins, ou à "
        "d'autres organes (le foie ou les poumons le plus souvent). Il est précisé par l'analyse de ce qui a été "
        "retiré pendant l'opération.</p>"
        "<h3>Le profil de la tumeur</h3>"
        "<p>Des analyses de la tumeur permettent de connaître son profil. Elles sont surtout utiles aux stades avancés, "
        "pour choisir entre plusieurs traitements médicaux : certaines tumeurs répondent particulièrement bien à "
        "l'immunothérapie, d'autres à une thérapie ciblée.</p>"
    ),
    examens=[
        ["Coloscopie et biopsies", "Voir la tumeur, la prélever et confirmer le cancer"],
        ["Scanner du thorax, de l'abdomen et du bassin", "Vérifier l'étendue de la maladie, notamment au foie et aux poumons"],
        ["IRM du foie ou TEP-scanner", "Préciser une anomalie vue au scanner, selon la situation"],
        ["Prise de sang (marqueur ACE)", "Servir de référence pour la surveillance"],
        ["Analyses de la tumeur", "Connaître son profil avant un traitement des stades avancés"],
    ],
    traitements=(
        "<h3>Quand le cancer est localisé</h3>"
        "<p>La <strong>chirurgie</strong> retire la partie du côlon atteinte et les ganglions voisins, le plus souvent "
        "par cœlioscopie (petites incisions). Les deux extrémités de l'intestin sont ensuite raccordées.</p>"
        "<p>Si les ganglions sont touchés, ou en cas de risque particulier, une <a href=\"chimiotherapie-casablanca\">"
        "chimiothérapie</a> est proposée après l'opération, pendant 3 à 6 mois, pour réduire le risque de récidive. "
        "La radiothérapie n'est habituellement pas utilisée pour le cancer du côlon (contrairement au "
        "<a href=\"cancer-rectum-casablanca\">cancer du rectum</a>).</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>L'objectif est de contrôler la maladie le plus longtemps possible avec une bonne qualité de vie. Le "
        "traitement repose sur la chimiothérapie, associée selon le profil de la tumeur à une "
        "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> ou remplacée par une "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a>.</p>"
        "<p>Quand il n'y a que quelques <a href=\"metastases-casablanca\">métastases</a>, au foie ou aux poumons, elles "
        "peuvent parfois être retirées par chirurgie ou traitées par <a href=\"radiotherapie-stereotaxique-sbrt-"
        "casablanca\">radiothérapie stéréotaxique</a>, avec l'objectif d'un contrôle durable.</p>"
    ),
    quotidien=[
        ("Vais-je avoir une poche (stomie) ?",
         "Pour le cancer du côlon, une poche définitive est rare. Une poche temporaire est parfois posée pour protéger "
         "la cicatrice de l'intestin, puis retirée quelques semaines plus tard."),
        ("Vais-je perdre mes cheveux ?",
         "La chimiothérapie donnée après l'opération fait rarement tomber tous les cheveux ; ils peuvent s'éclaircir. "
         "Certaines chimiothérapies utilisées aux stades avancés provoquent une chute plus marquée, temporaire."),
        ("Que pourrai-je manger après l'opération ?",
         "L'alimentation redevient le plus souvent normale après quelques semaines. Le transit peut être modifié au "
         "début ; des conseils diététiques vous aident."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui après la convalescence, en adaptant le rythme pendant la chimiothérapie."),
        ("Ce cancer est-il héréditaire ?",
         "Le plus souvent non. Une petite partie est liée à une prédisposition familiale : une consultation de "
         "génétique est proposée en cas de cancer jeune ou de plusieurs cas dans la famille."),
    ],
    faq=[
        ("Le cancer du côlon est-il toujours grave ?",
         "Non. Découvert tôt, il se guérit dans la grande majorité des cas grâce à la chirurgie. Même à un stade "
         "avancé, il peut souvent être contrôlé pendant longtemps."),
        ("Quels sont les signes du cancer du côlon ?",
         "Du sang dans les selles, un changement durable du transit, des douleurs du ventre, une fatigue ou une perte "
         "de poids inexpliquées. Ces signes ont souvent une autre cause, mais justifient de consulter."),
        ("Faut-il toujours une chimiothérapie après l'opération ?",
         "Non. Elle est proposée surtout quand les ganglions sont touchés ou en cas de risque particulier de "
         "récidive. Pour les formes débutantes, une surveillance suffit souvent."),
        ("Existe-t-il un dépistage ?",
         "Oui. À partir de 50 ans, un test de recherche de sang dans les selles est recommandé ; une coloscopie est "
         "proposée s'il est positif ou en cas d'antécédents familiaux."),
        ("Peut-on guérir quand il y a des métastases ?",
         "Parfois oui, quand les métastases sont peu nombreuses et peuvent être retirées ou traitées localement. Dans "
         "les autres cas, l'objectif est de contrôler la maladie le plus longtemps possible."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gastro-entérologue, votre chirurgien digestif et les autres médecins qui vous suivent",
    description="Cancer du côlon à Casablanca : signes, examens, chirurgie, chimiothérapie et autres traitements. "
                "Prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
    apporter="comptes-rendus de coloscopie, de biopsie et d'opération si elle a eu lieu, scanner sur CD ou clé USB, "
             "derniers bilans sanguins",
)
