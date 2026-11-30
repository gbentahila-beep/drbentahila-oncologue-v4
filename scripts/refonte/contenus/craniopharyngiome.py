from _modele_a import page_a, ALD_BENIN, FAQ_BENIN

CONTENT = page_a(
    fichier="craniopharyngiome-casablanca.html",
    nom="le craniopharyngiome",
    essentiel=[
        "<strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne, mais située dans une zone délicate, près "
        "des nerfs de la vision et de l'hypophyse.",
        "<strong>Qui est concerné ?</strong> Les enfants comme les adultes.",
        "<strong>Quels traitements ?</strong> La chirurgie, souvent suivie d'une radiothérapie de précision ; "
        "l'objectif est de contrôler la tumeur en protégeant la vision et les hormones.",
        "<strong>Est-ce pris en charge ?</strong> Oui, par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, selon "
        "votre couverture.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos IRM, bilans hormonaux et examen de la vision.",
    ],
    comprendre=(
        "<p>Le craniopharyngiome se développe à partir de restes de cellules présents depuis la naissance, près de "
        "l'hypophyse, à la base du cerveau. Il est bénin, mais sa position, au contact des nerfs de la vision, de "
        "l'hypophyse et de l'hypothalamus, rend son traitement délicat.</p>"
        "<h3>Les signes</h3>"
        "<ul>"
        "<li><strong>Troubles de la vision</strong> : baisse de la vue, perte d'une partie du champ visuel.</li>"
        "<li><strong>Troubles hormonaux</strong> : fatigue, soif intense, retard de croissance chez l'enfant, troubles "
        "des règles.</li>"
        "<li><strong>Maux de tête</strong>, parfois avec nausées.</li>"
        "</ul>"
    ),
    examens=[
        ["IRM du cerveau", "Voir la tumeur et ses rapports avec les nerfs optiques et l'hypophyse"],
        ["Examen de la vision", "Mesurer la vue et le champ visuel avant le traitement"],
        ["Bilan hormonal", "Rechercher un manque d'hormones à corriger"],
        ["Analyse de la tumeur", "Après une opération, confirmer le diagnostic"],
    ],
    examens_note="Ces examens servent aussi de référence pour le suivi après le traitement.",
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle vise à libérer les nerfs de la vision et à retirer la tumeur autant que possible, sans abîmer les "
        "structures voisines. Elle se fait par le nez ou par une ouverture du crâne, selon la position de la tumeur. "
        "Une ablation partielle est souvent préférée à une ablation complète trop risquée.</p>"
        "<h3>La radiothérapie</h3>"
        "<p>Après une ablation partielle, une <a href=\"radiotherapie-externe-casablanca\">radiothérapie de "
        "précision</a> permet de contrôler durablement ce qui reste de la tumeur, en protégeant au maximum les nerfs "
        "optiques et l'hypothalamus. Pour un petit reste bien délimité, une "
        "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> peut être utilisée.</p>"
        "<h3>Les hormones</h3>"
        "<p>Si l'hypophyse ne produit plus assez d'hormones, un traitement de remplacement est mis en place et suivi par "
        "un endocrinologue.</p>"
    ),
    quotidien=[
        ("Vais-je perdre la vue ?",
         "Protéger la vision est un objectif central. La chirurgie libère souvent les nerfs optiques, et la "
         "radiothérapie est planifiée pour les épargner. La vision est surveillée régulièrement."),
        ("Aurai-je un traitement hormonal à vie ?",
         "Souvent oui, car l'hypophyse est fréquemment touchée. Ce traitement de remplacement est simple et adapté par "
         "votre endocrinologue."),
        ("Et pour un enfant ?",
         "Les enfants sont pris en charge dans des centres pédiatriques spécialisés, qui tiennent compte de la croissance "
         "et de la scolarité. Le Dr Bentahila reçoit les adultes."),
        ("La tumeur peut-elle revenir ?",
         "C'est possible, surtout après une ablation partielle sans radiothérapie. C'est pourquoi une surveillance par "
         "IRM est faite pendant de nombreuses années."),
    ],
    faq=[
        ("Le craniopharyngiome est-il un cancer ?",
         "Non. C'est une tumeur bénigne, mais sa position près de la vision et des hormones rend son traitement délicat."),
        ("Quels sont les symptômes ?",
         "Des troubles de la vision, des maux de tête, une soif intense, une fatigue ou un retard de croissance chez "
         "l'enfant."),
        ("Pourquoi ne pas tout retirer pendant l'opération ?",
         "Parce qu'une ablation complète peut abîmer la vision ou l'hypothalamus. Une ablation partielle suivie d'une "
         "radiothérapie donne souvent d'aussi bons résultats, avec moins de séquelles."),
        ("Combien de temps dure la radiothérapie ?",
         "En général 5 à 6 semaines de séances quotidiennes ; parfois quelques séances seulement en stéréotaxie pour un "
         "petit reste de tumeur."),
        ("Comment se passe le suivi ?",
         "Par des IRM régulières, des examens de la vision et des bilans hormonaux, pendant de nombreuses années."),
        FAQ_BENIN,
    ],
    coordination="votre neurochirurgien, votre endocrinologue et votre ophtalmologue",
    ald=ALD_BENIN,
    apporter="IRM (avec les images sur CD ou clé USB), examen de la vision, bilans hormonaux, compte-rendu d'opération "
             "et d'analyse si elle a eu lieu",
    cta_titre="On vous a annoncé un craniopharyngiome ?",
    description="Craniopharyngiome à Casablanca : tumeur bénigne près de l'hypophyse. Chirurgie, radiothérapie de "
                "précision, protection de la vision et des hormones.",
)
