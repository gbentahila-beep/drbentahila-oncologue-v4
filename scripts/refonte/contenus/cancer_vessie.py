from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de la vessie"
CONTENT = page_a(
    fichier="cancer-vessie-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Dans la majorité des cas, la tumeur reste superficielle et la vessie est "
        "conservée. Les formes plus profondes demandent un traitement plus important.",
        "<strong>Le signe d'alerte</strong> : du sang dans les urines, même sans douleur et même une seule fois.",
        "<strong>Quels traitements ?</strong> Le retrait de la tumeur par les voies naturelles, parfois suivi de "
        "traitements injectés dans la vessie ; pour les formes profondes, chirurgie ou radiothérapie associée à une "
        "chimiothérapie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (comptes-rendus de "
        "cystoscopie et de résection, scanner) à Casablanca.",
    ],
    comprendre=(
        "<p>La vessie est le réservoir qui recueille l'urine. Son cancer naît le plus souvent de la muqueuse qui "
        "tapisse son intérieur. Le tabac en est la principale cause.</p>"
        "<h3>Superficiel ou profond : la question clé</h3>"
        "<ul>"
        "<li><strong>La tumeur superficielle</strong> (la plus fréquente) ne touche pas le muscle de la vessie. La "
        "vessie est conservée ; le risque principal est la récidive, d'où une surveillance régulière.</li>"
        "<li><strong>La tumeur profonde</strong> a atteint le muscle. Elle demande un traitement plus important.</li>"
        "</ul>"
        "<p>C'est l'analyse de la tumeur retirée par les voies naturelles qui permet de faire la différence.</p>"
    ),
    examens=[
        ["Cystoscopie", "Regarder l'intérieur de la vessie avec une petite caméra, en consultation"],
        ["Résection par les voies naturelles", "Retirer la tumeur et l'analyser : superficielle ou profonde"],
        ["Uro-scanner", "Examiner les reins et les uretères, qui peuvent aussi être touchés"],
        ["Scanner du thorax et de l'abdomen", "Vérifier l'absence d'atteinte ailleurs, pour les formes profondes"],
    ],
    traitements=(
        "<h3>Quand la tumeur est superficielle</h3>"
        "<p>La tumeur est retirée par les voies naturelles, sans cicatrice. Selon le risque de récidive, des "
        "<strong>traitements sont ensuite injectés directement dans la vessie</strong> par une petite sonde, en "
        "consultation (immunothérapie locale ou chimiothérapie locale). Une surveillance par cystoscopie est faite "
        "régulièrement.</p>"
        "<h3>Quand la tumeur est profonde</h3>"
        "<p>Deux options existent :</p>"
        "<ul>"
        "<li><strong>la chirurgie</strong>, qui retire la vessie, souvent après une <a href=\"chimiotherapie-casablanca\">"
        "chimiothérapie</a>. L'urine est ensuite évacuée par une poche ou par une nouvelle vessie fabriquée avec un "
        "morceau d'intestin ;</li>"
        "<li><strong>la conservation de la vessie</strong> : retrait le plus complet possible de la tumeur, puis "
        "<a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> associée à une chimiothérapie. Elle convient à "
        "certains patients, après une évaluation attentive.</li>"
        "</ul>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>La chimiothérapie, l'<a href=\"immunotherapie-casablanca\">immunothérapie</a> et des traitements plus "
        "récents permettent de contrôler la maladie. La radiothérapie peut soulager un saignement ou une douleur.</p>"
    ),
    quotidien=[
        ("Vais-je devoir porter une poche ?",
         "Pas forcément. Pour les tumeurs superficielles, la vessie est conservée. Pour les tumeurs profondes, une "
         "nouvelle vessie peut parfois être reconstruite, ou la vessie conservée grâce à la radiothérapie."),
        ("Les traitements dans la vessie sont-ils douloureux ?",
         "Ils se font en consultation, par une fine sonde. Des brûlures en urinant ou des envies fréquentes sont "
         "possibles pendant un ou deux jours."),
        ("Pourquoi autant de cystoscopies ?",
         "Parce que ce cancer a tendance à récidiver dans la vessie. Une surveillance régulière permet de traiter "
         "rapidement une récidive, souvent simplement."),
        ("Faut-il arrêter de fumer ?",
         "Oui : le tabac est la première cause de ce cancer, et l'arrêt réduit le risque de récidive."),
    ],
    faq=[
        ("Quel est le premier signe du cancer de la vessie ?",
         "Du sang dans les urines, souvent sans douleur et parfois une seule fois. Il doit toujours faire consulter."),
        ("Faut-il retirer la vessie ?",
         "Non dans la grande majorité des cas : les tumeurs superficielles se traitent en conservant la vessie. Pour les "
         "tumeurs profondes, la chirurgie ou la conservation par radiothérapie sont discutées."),
        ("Qu'est-ce que les instillations dans la vessie ?",
         "Ce sont des traitements injectés directement dans la vessie par une sonde, en consultation, pour réduire le "
         "risque de récidive après le retrait d'une tumeur superficielle."),
        ("La radiothérapie peut-elle remplacer l'opération ?",
         "Pour certains patients, oui : associée à une chimiothérapie, elle permet de conserver la vessie, avec une "
         "surveillance régulière."),
        ("Quels sont les facteurs de risque ?",
         "Surtout le tabac, mais aussi certaines expositions professionnelles à des produits chimiques."),
        FAQ_ALD(NOM),
    ],
    coordination="votre urologue et les autres médecins qui vous suivent",
    apporter="comptes-rendus de cystoscopie, de résection et d'analyse, uro-scanner sur CD ou clé USB, derniers "
             "bilans sanguins",
    description="Cancer de la vessie à Casablanca : sang dans les urines, examens, traitements avec ou sans conservation "
                "de la vessie. Prise en charge AMO, CNSS, CNOPS.",
)
