from _modele_a import page_a, ALD_BENIN, FAQ_BENIN

CONTENT = page_a(
    fichier="adenome-hypophyse-casablanca.html",
    nom="l'adénome de l'hypophyse",
    essentiel=[
        "<strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne d'une petite glande située à la base du "
        "cerveau. Le pronostic est généralement excellent.",
        "<strong>Quels problèmes peut-il causer ?</strong> Un excès ou un manque de certaines hormones, et parfois des "
        "troubles de la vision s'il appuie sur les nerfs optiques.",
        "<strong>Quels traitements ?</strong> Selon le type : simple surveillance, médicaments, chirurgie par le nez, "
        "et plus rarement radiothérapie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, selon "
        "votre couverture.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos IRM, bilans hormonaux et examen de la vision.",
    ],
    comprendre=(
        "<p>L'hypophyse est une petite glande située à la base du cerveau. Elle commande de nombreuses autres glandes "
        "(thyroïde, surrénales, ovaires ou testicules) et produit plusieurs hormones, dont l'hormone de croissance et "
        "la prolactine.</p>"
        "<h3>Deux grandes familles</h3>"
        "<ul>"
        "<li><strong>Les adénomes qui fabriquent trop d'hormones</strong> : ils provoquent des symptômes liés à cet "
        "excès (absence de règles et écoulement de lait, transformation du visage et des mains, prise de poids…).</li>"
        "<li><strong>Les adénomes « non sécrétants »</strong> : ils se manifestent surtout quand ils grossissent, par "
        "des troubles de la vision ou des maux de tête.</li>"
        "</ul>"
        "<p>Le type d'adénome détermine le traitement. Le suivi est assuré avec un endocrinologue.</p>"
    ),
    examens=[
        ["IRM de l'hypophyse", "Mesurer l'adénome et voir s'il touche les nerfs optiques"],
        ["Bilan hormonal (prise de sang)", "Savoir si l'adénome fabrique des hormones ou en fait manquer"],
        ["Examen de la vision (champ visuel)", "Vérifier que les nerfs optiques ne sont pas comprimés"],
    ],
    examens_note="Ces examens permettent de connaître le type d'adénome et de choisir le traitement.",
    traitements=(
        "<h3>La surveillance</h3>"
        "<p>Pour un petit adénome non sécrétant, découvert par hasard et sans symptôme, une surveillance par IRM et "
        "bilan hormonal peut suffire.</p>"
        "<h3>Les médicaments</h3>"
        "<p>Pour l'adénome qui fabrique trop de prolactine (le plus fréquent), un traitement en comprimés est le plus "
        "souvent suffisant : il fait baisser l'hormone et réduit la taille de la tumeur.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est le traitement principal des autres adénomes qui grossissent, gênent la vision ou fabriquent trop "
        "d'hormones. Elle se fait le plus souvent <strong>par le nez</strong>, sans cicatrice visible.</p>"
        "<h3>La radiothérapie</h3>"
        "<p>Elle est réservée aux adénomes qui persistent ou récidivent après la chirurgie. La "
        "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> permet de traiter "
        "l'adénome avec une grande précision, en protégeant les nerfs optiques.</p>"
    ),
    quotidien=[
        ("Faut-il toujours opérer ?",
         "Non. L'adénome à prolactine se traite le plus souvent par des comprimés, et un petit adénome sans symptôme peut "
         "être simplement surveillé."),
        ("L'opération laisse-t-elle une cicatrice ?",
         "Non, elle se fait le plus souvent par le nez. L'hospitalisation est courte."),
        ("Aurai-je un traitement hormonal à vie ?",
         "Parfois, si l'hypophyse ne produit plus assez de certaines hormones après le traitement. Ce traitement de "
         "remplacement est simple et suivi par votre endocrinologue."),
        ("La radiothérapie touche-t-elle la vision ?",
         "Les nerfs optiques sont protégés avec soin lors de la planification. La vision est surveillée régulièrement."),
    ],
    faq=[
        ("L'adénome de l'hypophyse est-il un cancer ?",
         "Non. C'est une tumeur bénigne. Le pronostic est généralement excellent avec un traitement adapté."),
        ("Quels sont les signes d'un adénome de l'hypophyse ?",
         "Selon le type : troubles des règles, écoulement de lait, troubles de la vision, maux de tête, ou signes liés à "
         "un excès d'hormone de croissance ou de cortisol."),
        ("Quand la radiothérapie est-elle proposée ?",
         "Quand l'adénome persiste ou récidive après la chirurgie, ou si la chirurgie n'est pas possible."),
        ("Combien de séances de radiothérapie stéréotaxique ?",
         "Peu de séances, parfois une seule, selon la taille de l'adénome et sa distance avec les nerfs optiques."),
        ("Qui suit l'adénome au long cours ?",
         "Un endocrinologue, en lien avec le neurochirurgien et, si besoin, l'oncologue-radiothérapeute."),
        FAQ_BENIN,
    ],
    coordination="votre endocrinologue, votre neurochirurgien et votre ophtalmologue",
    ald=ALD_BENIN,
    apporter="IRM de l'hypophyse (avec les images sur CD ou clé USB), bilans hormonaux, examen de la vision, "
             "compte-rendu d'opération si elle a eu lieu",
    cta_titre="On vous a découvert un adénome de l'hypophyse ?",
    description="Adénome de l'hypophyse à Casablanca : tumeur bénigne. Surveillance, médicaments, chirurgie par le nez "
                "ou radiothérapie stéréotaxique. Dr Rita Bentahila.",
)
