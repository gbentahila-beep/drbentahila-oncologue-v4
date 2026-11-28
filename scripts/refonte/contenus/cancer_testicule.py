from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du testicule"
CONTENT = page_a(
    fichier="cancer-testicule-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est l'un des cancers qui se guérissent le mieux : plus de 9 patients sur 10 "
        "guérissent, même aux stades avancés.",
        "<strong>Qui est concerné ?</strong> Surtout les hommes jeunes, entre 20 et 40 ans.",
        "<strong>Quels traitements ?</strong> D'abord l'ablation du testicule atteint ; ensuite, selon le type et le "
        "stade, simple surveillance, chimiothérapie ou plus rarement radiothérapie.",
        "<strong>Et la fertilité ?</strong> Une conservation de sperme est proposée avant tout traitement.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (échographie, marqueurs "
        "sanguins, compte-rendu d'opération) à Casablanca.",
    ],
    comprendre=(
        "<p>Le cancer du testicule se manifeste le plus souvent par une <strong>boule ou un durcissement du "
        "testicule</strong>, souvent indolore, parfois une sensation de lourdeur. Tout changement doit faire consulter "
        "rapidement.</p>"
        "<h3>Deux grandes familles</h3>"
        "<ul>"
        "<li><strong>Le séminome</strong> : il évolue souvent lentement et est très sensible aux traitements.</li>"
        "<li><strong>Les autres tumeurs (non séminomateuses)</strong> : elles demandent souvent une chimiothérapie, "
        "mais se guérissent aussi très bien.</li>"
        "</ul>"
        "<h3>Les marqueurs sanguins</h3>"
        "<p>Certaines substances mesurées dans le sang (AFP, hCG, LDH) aident au diagnostic, au choix du traitement et "
        "à la surveillance. Ils sont dosés avant et après l'opération.</p>"
    ),
    examens=[
        ["Échographie des testicules", "Décrire la boule et examiner l'autre testicule"],
        ["Prise de sang (marqueurs)", "Aider au diagnostic, puis surveiller l'efficacité du traitement"],
        ["Scanner du thorax, de l'abdomen et du bassin", "Rechercher une atteinte des ganglions ou des poumons"],
        ["Conservation de sperme", "Préserver la possibilité d'avoir des enfants, avant tout traitement"],
    ],
    traitements=(
        "<h3>L'opération, toujours en premier</h3>"
        "<p>Le testicule atteint est retiré par une petite incision au niveau de l'aine. Ce geste confirme le "
        "diagnostic et constitue souvent l'essentiel du traitement. Une prothèse peut être posée pour l'aspect.</p>"
        "<h3>Ensuite, selon le type et le stade</h3>"
        "<ul>"
        "<li><strong>Une simple surveillance</strong> (marqueurs et scanners réguliers) est souvent proposée quand la "
        "maladie est limitée au testicule. Elle évite des traitements inutiles.</li>"
        "<li><strong>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a></strong> est utilisée en cas de "
        "risque de récidive ou quand la maladie s'est étendue. Elle est très efficace.</li>"
        "<li><strong>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a></strong> peut être proposée "
        "pour certains séminomes avec une atteinte limitée des ganglions.</li>"
        "<li><strong>Une chirurgie des ganglions</strong> est parfois nécessaire pour retirer des ganglions restants "
        "après la chimiothérapie.</li>"
        "</ul>"
    ),
    quotidien=[
        ("Pourrai-je avoir des enfants ?",
         "Le plus souvent oui : avec un seul testicule, la fertilité est en général conservée. La chimiothérapie peut la "
         "diminuer, parfois durablement : c'est pourquoi une conservation de sperme est proposée avant tout traitement."),
        ("Ma vie sexuelle sera-t-elle touchée ?",
         "En général non : l'autre testicule assure la production d'hormones. Si besoin, un traitement hormonal peut "
         "être prescrit."),
        ("Pourrai-je continuer mes études ou mon travail ?",
         "Souvent oui, en adaptant le rythme pendant une éventuelle chimiothérapie."),
        ("Le suivi est-il important ?",
         "Oui, surtout en cas de surveillance seule : les prises de sang et scanners réguliers permettent de traiter "
         "très tôt une éventuelle récidive, avec d'excellents résultats."),
    ],
    faq=[
        ("Quels sont les signes du cancer du testicule ?",
         "Une boule ou un durcissement du testicule, souvent indolore, parfois une sensation de lourdeur. Tout "
         "changement doit faire consulter rapidement."),
        ("Le cancer du testicule se guérit-il ?",
         "Oui, c'est l'un des cancers qui se guérissent le mieux, même quand il s'est étendu."),
        ("Faut-il toujours une chimiothérapie après l'opération ?",
         "Non. Quand la maladie est limitée au testicule, une surveillance rapprochée suffit souvent."),
        ("Pourquoi conserver du sperme ?",
         "Parce que la chimiothérapie peut réduire la fertilité. La conservation, faite avant le traitement, préserve "
         "la possibilité d'avoir des enfants."),
        ("L'autopalpation est-elle utile ?",
         "Oui. Examiner ses testicules de temps en temps permet de repérer tôt un changement."),
        FAQ_ALD(NOM),
    ],
    coordination="votre urologue et les autres médecins qui vous suivent",
    apporter="compte-rendu d'opération et d'analyse, résultats des marqueurs sanguins (avant et après l'opération), "
             "scanner sur CD ou clé USB",
    description="Cancer du testicule à Casablanca : signes, examens, chirurgie, surveillance, chimiothérapie et "
                "conservation de sperme. Prise en charge AMO, CNSS, CNOPS.",
)
