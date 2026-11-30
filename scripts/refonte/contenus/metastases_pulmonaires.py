from _modele_a import page_a
from metastases_osseuses import ALD_META, FAQ_META

CONTENT = page_a(
    fichier="metastases-pulmonaires-casablanca.html",
    nom="les métastases pulmonaires",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Des localisations dans les poumons d'un cancer qui a commencé ailleurs "
        "(sein, côlon, rein, sarcome, mélanome…). Ce n'est pas un nouveau cancer du poumon.",
        "<strong>Est-ce forcément grave ?</strong> Non. Tout dépend du nombre de lésions et du cancer d'origine ; de "
        "nombreux patients vivent longtemps avec une maladie contrôlée.",
        "<strong>Quels traitements ?</strong> La radiothérapie stéréotaxique ou la chirurgie quand les lésions sont peu "
        "nombreuses, et les traitements médicaux du cancer d'origine.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD) du cancer "
        "d'origine.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos scanners (récents et anciens) et le dossier de "
        "votre cancer.",
    ],
    comprendre=(
        "<p>Le poumon filtre le sang de tout le corps : c'est pourquoi il est un endroit fréquent de métastases. Elles "
        "sont souvent découvertes sur un scanner de surveillance, sans aucun symptôme.</p>"
        "<h3>Plutôt rassurant ou à surveiller de près ?</h3>"
        "<ul>"
        "<li><strong>Plutôt rassurant</strong> : peu de lésions, de petite taille, qui grossissent lentement, chez un "
        "patient dont le cancer d'origine répond bien aux traitements.</li>"
        "<li><strong>À surveiller de près</strong> : des lésions nombreuses, qui apparaissent vite, ou qui gênent la "
        "respiration.</li>"
        "</ul>"
        "<p>Quand les lésions sont peu nombreuses (on parle d'<a href=\"oligometastases-casablanca\">oligométastases</a>"
        "), un traitement local de chacune peut permettre un contrôle durable.</p>"
    ),
    examens=[
        ["Scanner du thorax", "Compter et mesurer les lésions, les comparer aux scanners précédents"],
        ["TEP-scanner", "Vérifier l'absence d'autres localisations, avant un traitement local"],
        ["Biopsie", "Seulement en cas de doute sur la nature de la lésion"],
        ["Tests du souffle", "Évaluer le poumon avant une chirurgie ou une radiothérapie"],
    ],
    traitements=(
        "<h3>Quand les lésions sont peu nombreuses</h3>"
        "<ul>"
        "<li><strong>La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a></strong> "
        ": une dose très précise sur chaque lésion, en quelques séances, sans incision. Le poumon sain est "
        "épargné.</li>"
        "<li><strong>La chirurgie</strong> : elle retire une petite partie du poumon, souvent par des petites "
        "incisions.</li>"
        "<li><strong>La destruction par la chaleur</strong>, à travers la peau, pour certaines petites lésions.</li>"
        "</ul>"
        "<h3>Quand les lésions sont nombreuses</h3>"
        "<p>Les traitements médicaux du cancer d'origine (<a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a>, <a href=\"therapies-ciblees-casablanca\">thérapie "
        "ciblée</a>, <a href=\"hormonotherapie-casablanca\">hormonothérapie</a>) sont le traitement principal.</p>"
        "<h3>Pour soulager</h3>"
        "<p>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> courte peut soulager une toux, un "
        "saignement ou une douleur du thorax.</p>"
    ),
    quotidien=[
        ("Vais-je manquer de souffle ?",
         "Souvent non : les métastases pulmonaires sont fréquemment sans symptôme et le poumon a une grande réserve. Si "
         "une gêne apparaît, des soins adaptés vous aident."),
        ("Faut-il enlever tout le poumon ?",
         "Non. Les traitements actuels sont très ciblés et préservent le poumon sain."),
        ("Faut-il interrompre mon traitement en cours ?",
         "Pas forcément. La radiothérapie stéréotaxique peut souvent être associée au traitement médical, parfois avec "
         "une courte pause. La décision est prise au cas par cas."),
    ],
    faq=[
        ("Qu'est-ce qu'une métastase pulmonaire ?",
         "Une localisation dans le poumon d'un cancer qui a commencé ailleurs. C'est la même maladie qui s'est étendue, "
         "pas un nouveau cancer du poumon."),
        ("Les métastases pulmonaires sont-elles graves ?",
         "Pas forcément. Selon leur nombre et le cancer d'origine, beaucoup de patients vivent longtemps avec une maladie "
         "contrôlée."),
        ("Qu'est-ce que la radiothérapie stéréotaxique du poumon ?",
         "Une radiothérapie très précise, en quelques séances, qui traite chaque lésion en épargnant le poumon sain."),
        ("Faut-il refaire une biopsie ?",
         "Pas toujours. Quand l'aspect au scanner est typique et le cancer d'origine connu, le diagnostic peut être posé "
         "sans biopsie."),
        ("Comment se passe le suivi ?",
         "Par des scanners réguliers, pour vérifier l'efficacité des traitements et détecter tôt toute nouvelle lésion."),
        FAQ_META,
    ],
    coordination="votre oncologue, votre pneumologue et les autres médecins qui suivent votre cancer",
    ald=ALD_META,
    apporter="scanners du thorax récents et anciens (avec les images sur CD ou clé USB), comptes-rendus du cancer "
             "d'origine et des traitements en cours",
    cta_titre="On vous a découvert des métastases pulmonaires ?",
    description="Métastases pulmonaires à Casablanca : radiothérapie stéréotaxique, chirurgie et traitements médicaux "
                "selon le cancer d'origine. Dr Rita Bentahila.",
)
