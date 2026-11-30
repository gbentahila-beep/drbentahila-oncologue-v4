from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du foie"
CONTENT = page_a(
    fichier="cancer-foie-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, qui se traite d'autant mieux qu'il est découvert tôt.",
        "<strong>Quels traitements ?</strong> Chirurgie, destruction locale de la tumeur, radiothérapie de haute "
        "précision ou greffe pour les formes limitées ; traitements médicaux pour les formes étendues.",
        "<strong>Pourquoi chaque patient est différent ?</strong> Le choix dépend de la taille et du nombre de "
        "tumeurs, mais aussi de l'état du reste du foie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner ou IRM du foie, "
        "bilan sanguin) à Casablanca.",
    ],
    comprendre=(
        "<p>Le cancer qui naît dans le foie (cancer « primitif ») est différent des métastases au foie, qui viennent "
        "d'un autre cancer. Cette page concerne le cancer primitif du foie.</p>"
        "<h3>Un cancer souvent lié à une maladie du foie</h3>"
        "<p>Le plus fréquent se développe sur un foie déjà abîmé : hépatite B ou C chronique, cirrhose liée à l'alcool, "
        "ou surcharge du foie en graisse. Les personnes ayant une maladie chronique du foie doivent donc avoir une "
        "échographie de surveillance régulière.</p>"
        "<h3>Deux éléments guident le traitement</h3>"
        "<ul>"
        "<li><strong>La tumeur</strong> : sa taille, le nombre de nodules, leur position.</li>"
        "<li><strong>Le reste du foie</strong> : s'il fonctionne bien, plus de traitements sont possibles. Le foie a "
        "une capacité unique à se régénérer après une opération, à condition d'être en assez bon état.</li>"
        "</ul>"
    ),
    examens=[
        ["Échographie du foie", "Repérer une lésion, surveiller un foie malade"],
        ["Scanner ou IRM du foie", "Caractériser la lésion, souvent suffisant pour poser le diagnostic"],
        ["Prise de sang (alpha-fœtoprotéine, bilan du foie)", "Aider au diagnostic et évaluer le fonctionnement du foie"],
        ["Biopsie", "Pas toujours nécessaire ; utile en cas de doute"],
    ],
    traitements=(
        "<h3>Quand la tumeur est limitée</h3>"
        "<ul>"
        "<li><strong>La chirurgie</strong> retire la partie du foie atteinte, si le reste du foie le permet.</li>"
        "<li><strong>La destruction locale</strong> de la tumeur par la chaleur (radiofréquence, micro-ondes), à "
        "travers la peau, pour les petites tumeurs.</li>"
        "<li><strong>La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a></strong> "
        ": des rayons très précis en quelques séances, quand la chirurgie n'est pas possible.</li>"
        "<li><strong>La greffe du foie</strong>, dans des situations bien sélectionnées : elle traite à la fois le "
        "cancer et la maladie du foie.</li>"
        "</ul>"
        "<h3>Quand il y a plusieurs tumeurs dans le foie</h3>"
        "<p>Des traitements injectés directement dans les artères du foie, par un radiologue, permettent de traiter "
        "les tumeurs de l'intérieur. La radiothérapie peut aussi être utilisée.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>Le traitement associe le plus souvent une <a href=\"immunotherapie-casablanca\">immunothérapie</a> et une "
        "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>, pour contrôler la maladie le plus longtemps "
        "possible.</p>"
    ),
    quotidien=[
        ("Le foie peut-il repousser après l'opération ?",
         "Oui, le foie a une capacité unique de régénération, à condition que la partie restante soit en assez bon "
         "état. C'est pourquoi le fonctionnement du foie est évalué avant toute décision."),
        ("La radiothérapie du foie est-elle douloureuse ?",
         "Non. Les séances sont courtes et indolores. Une fatigue passagère ou des nausées sont possibles."),
        ("Que puis-je faire pour mon foie ?",
         "Arrêter complètement l'alcool, traiter une hépatite B ou C, et suivre une alimentation équilibrée. Ces "
         "mesures améliorent aussi la tolérance des traitements."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui, en adaptant le rythme. La fatigue dépend du traitement et de l'état du foie."),
    ],
    faq=[
        ("Quels sont les signes du cancer du foie ?",
         "Il est souvent silencieux au début. Plus tard peuvent apparaître une douleur sous les côtes à droite, une "
         "perte de poids, une fatigue, une jaunisse ou un ventre gonflé. D'où l'intérêt d'une surveillance en cas de "
         "maladie du foie."),
        ("Faut-il toujours une biopsie ?",
         "Non. Chez une personne atteinte de cirrhose, l'aspect au scanner ou à l'IRM suffit souvent à poser le "
         "diagnostic. La biopsie est réalisée en cas de doute."),
        ("Qu'est-ce que la radiothérapie stéréotaxique du foie ?",
         "C'est une radiothérapie très précise, en quelques séances, qui traite la tumeur en épargnant le foie sain. "
         "Elle est utile quand la chirurgie n'est pas possible."),
        ("Une greffe est-elle possible ?",
         "Oui, dans certains cas bien sélectionnés, selon la taille et le nombre de tumeurs. L'évaluation se fait dans "
         "un centre de transplantation."),
        ("Le cancer du foie est-il lié à l'hépatite ?",
         "Souvent, oui. L'hépatite B ou C chronique, comme la cirrhose liée à l'alcool, augmente le risque. La "
         "vaccination contre l'hépatite B et le traitement des hépatites le réduisent."),
        FAQ_ALD(NOM),
    ],
    coordination="votre hépatologue, votre chirurgien et votre radiologue",
    apporter="comptes-rendus de scanner ou d'IRM du foie (et les images sur CD ou clé USB), derniers bilans sanguins, "
             "compte-rendu de biopsie si elle a été faite",
    description="Cancer du foie à Casablanca : causes, examens et traitements (chirurgie, traitements locaux, "
                "radiothérapie stéréotaxique). Prise en charge AMO, CNSS, CNOPS.",
)
