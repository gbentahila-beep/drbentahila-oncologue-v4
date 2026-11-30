from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du rein"
CONTENT = page_a(
    fichier="cancer-rein-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais sa prise en charge a beaucoup progressé. "
        "Découvert tôt, il se guérit très bien par la chirurgie.",
        "<strong>Quels traitements ?</strong> La chirurgie pour les formes localisées, souvent en conservant une partie "
        "du rein ; des traitements médicaux efficaces pour les formes étendues.",
        "<strong>Vivre avec un seul rein ?</strong> C'est tout à fait possible si l'autre rein fonctionne bien.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner, bilan sanguin) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Les reins filtrent le sang pour fabriquer l'urine. On peut vivre normalement avec un seul rein en bonne "
        "santé.</p>"
        "<h3>Souvent découvert par hasard</h3>"
        "<p>Aujourd'hui, de nombreux cancers du rein sont découverts lors d'une échographie ou d'un scanner fait pour "
        "une autre raison, à un stade précoce. Plus rarement, il se révèle par du sang dans les urines, une douleur du "
        "dos ou une perte de poids.</p>"
        "<h3>Plusieurs types</h3>"
        "<p>Le plus fréquent est le carcinome « à cellules claires ». Le type est précisé par l'analyse de la tumeur ; "
        "il oriente les traitements des stades avancés.</p>"
    ),
    examens=[
        ["Scanner (ou IRM) de l'abdomen", "Décrire la tumeur du rein et son étendue"],
        ["Scanner du thorax", "Vérifier l'absence d'atteinte des poumons"],
        ["Prise de sang", "Évaluer le fonctionnement des reins"],
        ["Biopsie", "Pas toujours nécessaire ; utile dans certaines situations"],
    ],
    traitements=(
        "<h3>Quand la tumeur est petite</h3>"
        "<ul>"
        "<li><strong>La chirurgie partielle</strong> retire uniquement la tumeur et préserve le reste du rein. C'est le "
        "traitement de référence, souvent par cœlioscopie.</li>"
        "<li><strong>Une simple surveillance</strong> par imagerie peut être proposée pour les très petites tumeurs, "
        "chez les personnes âgées ou fragiles.</li>"
        "<li><strong>Une destruction locale</strong> (par le froid ou la chaleur) ou une <a href=\"radiotherapie-"
        "stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> sont des alternatives quand la chirurgie est "
        "difficile.</li>"
        "</ul>"
        "<h3>Quand la tumeur est plus grosse</h3>"
        "<p>La chirurgie retire tout le rein. Après l'opération, un traitement par "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a> peut être proposé si le risque de récidive est "
        "élevé.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>L'association d'une <a href=\"immunotherapie-casablanca\">immunothérapie</a> et d'une "
        "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> a transformé le pronostic. Des métastases peu "
        "nombreuses peuvent être traitées par chirurgie ou par radiothérapie stéréotaxique. La radiothérapie soulage "
        "aussi les douleurs osseuses.</p>"
    ),
    quotidien=[
        ("Pourrai-je vivre avec un seul rein ?",
         "Oui, si l'autre rein fonctionne normalement. Le fonctionnement des reins est simplement surveillé par des "
         "prises de sang régulières."),
        ("L'opération est-elle lourde ?",
         "Elle se fait le plus souvent par cœlioscopie (petites incisions), avec une hospitalisation de quelques jours "
         "et une reprise d'activité en quelques semaines."),
        ("Les traitements médicaux sont-ils bien tolérés ?",
         "Ils peuvent provoquer fatigue, troubles digestifs, réactions de la peau ou hypertension. Ces effets sont "
         "surveillés et traités ; les doses peuvent être adaptées."),
        ("Que puis-je faire pour mes reins ?",
         "Bien boire, éviter les médicaments anti-inflammatoires sans avis médical, surveiller sa tension et ne pas "
         "fumer."),
    ],
    faq=[
        ("Quels sont les signes du cancer du rein ?",
         "Souvent aucun : il est fréquemment découvert par hasard. Parfois du sang dans les urines, une douleur du dos ou "
         "une perte de poids."),
        ("Faut-il retirer tout le rein ?",
         "Pas toujours. Pour les petites tumeurs, on retire seulement la tumeur en conservant le reste du rein."),
        ("La radiothérapie a-t-elle une place ?",
         "Oui : la radiothérapie stéréotaxique peut traiter une petite tumeur quand la chirurgie est difficile, ou des "
         "métastases peu nombreuses, et soulager des douleurs osseuses."),
        ("Le cancer du rein se soigne-t-il à un stade avancé ?",
         "Les traitements actuels (immunothérapie, thérapies ciblées) permettent souvent de contrôler la maladie "
         "pendant longtemps."),
        ("Quels sont les facteurs de risque ?",
         "Le tabac, le surpoids, l'hypertension et, plus rarement, une prédisposition familiale."),
        FAQ_ALD(NOM),
    ],
    coordination="votre urologue et les autres médecins qui vous suivent",
    apporter="comptes-rendus de scanner ou d'IRM (avec les images sur CD ou clé USB), compte-rendu d'opération si "
             "elle a eu lieu, derniers bilans sanguins",
    description="Cancer du rein à Casablanca : examens, chirurgie, radiothérapie stéréotaxique, immunothérapie et "
                "thérapies ciblées. Prise en charge AMO, CNSS, CNOPS.",
)
