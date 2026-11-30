from _modele_a import page_a

CONTENT = page_a(
    fichier="metastases-cerebrales-casablanca.html",
    nom="les métastases cérébrales",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Des tumeurs dans le cerveau provenant d'un cancer qui a commencé ailleurs "
        "(poumon, sein, rein, peau…).",
        "<strong>Est-ce trop tard ?</strong> Non. Leur traitement a beaucoup progressé, et de nombreux patients "
        "gardent une bonne qualité de vie pendant longtemps.",
        "<strong>Quels traitements ?</strong> Surtout la radiothérapie stéréotaxique, très précise ; parfois la "
        "chirurgie ; et les traitements médicaux du cancer d'origine.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD) du cancer "
        "d'origine : AMO, CNSS, CNOPS et mutuelles.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre IRM et le dossier de votre cancer.",
    ],
    comprendre=(
        "<p>Les métastases cérébrales se forment quand des cellules d'un cancer situé ailleurs dans le corps atteignent "
        "le cerveau par le sang. Ce ne sont pas des tumeurs « du cerveau » au sens strict : elles gardent les "
        "caractéristiques du cancer d'origine.</p>"
        "<h3>Les signes</h3>"
        "<p>Maux de tête inhabituels, nausées, crise d'épilepsie, faiblesse d'un côté, troubles de la parole, de "
        "l'équilibre ou de la vision. Elles sont aussi parfois découvertes lors d'une IRM de surveillance, sans "
        "symptôme.</p>"
        "<h3>Ce qui guide le traitement</h3>"
        "<p>Le nombre et la taille des métastases, leur position, le type de cancer d'origine et son contrôle ailleurs "
        "dans le corps, et votre état général.</p>"
    ),
    examens=[
        ["IRM du cerveau", "Compter et mesurer les métastases, avec une grande précision"],
        ["Scanner ou TEP-scanner du corps", "Faire le point sur le cancer d'origine"],
        ["Analyses de la tumeur d'origine", "Savoir si des traitements ciblés efficaces dans le cerveau sont possibles"],
    ],
    traitements=(
        "<h3>La radiothérapie stéréotaxique</h3>"
        "<p>C'est aujourd'hui le traitement de référence pour une ou plusieurs métastases de petite ou moyenne taille. La "
        "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> vise chaque métastase "
        "avec une précision millimétrique, en épargnant le cerveau sain. Elle se fait en une ou quelques séances, sans "
        "hospitalisation, et peut être répétée si de nouvelles métastases apparaissent.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est proposée pour une métastase volumineuse qui appuie sur le cerveau, ou quand le diagnostic doit être "
        "confirmé. Elle est souvent complétée par une radiothérapie stéréotaxique.</p>"
        "<h3>La radiothérapie de tout le cerveau</h3>"
        "<p>Elle est réservée aux situations où les métastases sont très nombreuses. Des techniques modernes protègent "
        "les zones de la mémoire.</p>"
        "<h3>Les traitements médicaux</h3>"
        "<p>Certaines <a href=\"therapies-ciblees-casablanca\">thérapies ciblées</a> et "
        "<a href=\"immunotherapie-casablanca\">immunothérapies</a> agissent aussi dans le cerveau. Elles sont choisies "
        "selon le cancer d'origine et souvent associées à la radiothérapie.</p>"
    ),
    quotidien=[
        ("Cela veut-il dire que c'est la fin ?",
         "Non. Le traitement des métastases cérébrales a beaucoup progressé. Selon la situation, de nombreux patients "
         "vivent longtemps avec une bonne qualité de vie."),
        ("La radiothérapie va-t-elle abîmer ma mémoire ?",
         "La radiothérapie stéréotaxique a très peu d'effet sur la mémoire. Quand une radiothérapie de tout le cerveau "
         "est nécessaire, des techniques modernes réduisent ce risque."),
        ("Puis-je conduire ?",
         "En cas de crise d'épilepsie ou de troubles neurologiques, la conduite est déconseillée. Parlez-en avec votre "
         "médecin."),
        ("Comment gérer les maux de tête ?",
         "Des médicaments réduisent le gonflement autour des métastases et soulagent rapidement les maux de tête. "
         "Signalez toute aggravation."),
    ],
    faq=[
        ("Qu'est-ce qu'une métastase cérébrale ?",
         "Une tumeur dans le cerveau qui provient d'un cancer situé ailleurs (poumon, sein, rein, peau…). Elle garde les "
         "caractéristiques de ce cancer d'origine."),
        ("Combien de séances de radiothérapie stéréotaxique ?",
         "Une à quelques séances seulement, selon la taille et la position des métastases."),
        ("Peut-on traiter plusieurs métastases en même temps ?",
         "Oui. La radiothérapie stéréotaxique peut traiter plusieurs métastases lors de la même séance."),
        ("La radiothérapie peut-elle être refaite ?",
         "Oui. Si de nouvelles métastases apparaissent, la radiothérapie stéréotaxique peut être répétée."),
        ("Comment se passe le suivi ?",
         "Par des IRM régulières, souvent tous les 2 à 3 mois au début, pour vérifier l'efficacité et détecter tôt toute "
         "nouvelle lésion."),
        ("Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?",
         "Le traitement entre dans le cadre de l'affection de longue durée (ALD) de votre cancer. Après un accord "
         "préalable, une grande partie des soins est prise en charge."),
    ],
    coordination="votre oncologue, votre neurochirurgien et les autres médecins qui suivent votre cancer",
    ald=("<li><strong>Prise en charge :</strong> le traitement entre dans le cadre de l'affection de longue durée (ALD) "
         "de votre cancer ; il est couvert par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, après accord "
         "préalable.</li>"),
    apporter="IRM du cerveau (avec les images sur CD ou clé USB), comptes-rendus du cancer d'origine et des traitements "
             "en cours, derniers bilans sanguins",
    cta_titre="On vous a découvert des métastases cérébrales ?",
    description="Métastases cérébrales à Casablanca : radiothérapie stéréotaxique, chirurgie et traitements médicaux. "
                "Dr Rita Bentahila, oncologue-radiothérapeute.",
)
