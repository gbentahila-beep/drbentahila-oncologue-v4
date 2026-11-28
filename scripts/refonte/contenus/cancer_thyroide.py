from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de la thyroïde"
CONTENT = page_a(
    fichier="cancer-thyroide-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Dans la grande majorité des cas, non : les formes les plus fréquentes se "
        "guérissent très bien.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal, parfois suivie d'un traitement "
        "par iode radioactif.",
        "<strong>Un traitement à vie ?</strong> Si toute la thyroïde est retirée, un comprimé d'hormone thyroïdienne "
        "chaque matin remplace sa fonction.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (échographie, cytoponction, "
        "bilan sanguin) à Casablanca.",
    ],
    comprendre=(
        "<p>La thyroïde est une petite glande en forme de papillon, à la base du cou. Elle fabrique des hormones qui "
        "règlent de nombreuses fonctions du corps.</p>"
        "<h3>Un nodule n'est pas forcément un cancer</h3>"
        "<p>Les nodules (petites boules) de la thyroïde sont très fréquents et presque toujours bénins. L'échographie "
        "et, si besoin, une <strong>cytoponction</strong> (prélèvement de quelques cellules à l'aiguille fine, en "
        "consultation) permettent de faire la différence.</p>"
        "<h3>Plusieurs types de cancer</h3>"
        "<ul>"
        "<li><strong>Les formes les plus fréquentes</strong> (papillaire et folliculaire, environ 9 cas sur 10) ont un "
        "excellent pronostic.</li>"
        "<li><strong>La forme médullaire</strong>, plus rare, est parfois héréditaire : un test génétique est alors "
        "proposé, ainsi qu'à la famille.</li>"
        "<li><strong>La forme anaplasique</strong>, rare, est plus agressive et demande une prise en charge "
        "rapide.</li>"
        "</ul>"
    ),
    examens=[
        ["Échographie de la thyroïde et du cou", "Décrire le nodule et rechercher des ganglions"],
        ["Cytoponction", "Prélever des cellules du nodule pour savoir s'il est bénin ou non"],
        ["Prise de sang", "Vérifier le fonctionnement de la thyroïde ; doser des marqueurs selon le type"],
        ["Examen des cordes vocales", "Avoir une référence avant l'opération"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle retire la moitié de la thyroïde pour les petits cancers à faible risque, ou toute la thyroïde dans "
        "les autres cas, avec parfois les ganglions du cou. L'hospitalisation est courte.</p>"
        "<h3>L'iode radioactif</h3>"
        "<p>Pour certaines formes fréquentes, après l'ablation complète de la thyroïde, un traitement par <strong>iode "
        "radioactif</strong> (une capsule à avaler) détruit les cellules thyroïdiennes restantes. Il nécessite une "
        "courte hospitalisation en chambre protégée et un régime pauvre en iode les semaines précédentes.</p>"
        "<h3>L'hormone thyroïdienne</h3>"
        "<p>Après l'ablation complète, un comprimé quotidien d'hormone thyroïdienne remplace la fonction de la "
        "glande. Sa dose est ajustée par des prises de sang régulières.</p>"
        "<h3>Les autres traitements</h3>"
        "<p>La <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a> et les "
        "<a href=\"therapies-ciblees-casablanca\">thérapies ciblées</a> sont réservées à des situations particulières : "
        "formes rares ou agressives, maladie qui ne répond plus à l'iode, métastases.</p>"
    ),
    quotidien=[
        ("Aurai-je une cicatrice visible ?",
         "Une petite cicatrice horizontale à la base du cou, qui s'estompe nettement en quelques mois."),
        ("Ma voix sera-t-elle touchée ?",
         "Le chirurgien protège avec soin le nerf des cordes vocales. Une voix enrouée passagère est possible ; elle "
         "récupère le plus souvent."),
        ("L'iode radioactif est-il dangereux pour mes proches ?",
         "Pendant quelques jours après le traitement, des précautions simples sont nécessaires (distance avec les "
         "enfants et les femmes enceintes, hygiène). Elles vous sont expliquées en détail."),
        ("Pourrai-je avoir des enfants ?",
         "Oui. Il est seulement recommandé d'attendre quelques mois après un traitement par iode radioactif avant une "
         "grossesse."),
    ],
    faq=[
        ("Le cancer de la thyroïde est-il grave ?",
         "Dans la grande majorité des cas, non : les formes les plus fréquentes se guérissent très bien. Certaines "
         "formes rares demandent un traitement plus important."),
        ("Tous les nodules de la thyroïde sont-ils des cancers ?",
         "Non, la grande majorité sont bénins. L'échographie et la cytoponction permettent de faire la différence."),
        ("Qu'est-ce que le traitement par iode radioactif ?",
         "Une capsule d'iode radioactif, captée par les cellules thyroïdiennes restantes, qui les détruit de "
         "l'intérieur. Il se fait lors d'une courte hospitalisation."),
        ("Pourquoi un traitement hormonal à vie ?",
         "Parce qu'après l'ablation de toute la thyroïde, le corps ne fabrique plus ces hormones indispensables. Un "
         "comprimé quotidien les remplace."),
        ("Comment se passe le suivi ?",
         "Par des prises de sang et des échographies du cou régulières, pendant plusieurs années."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien, votre endocrinologue et votre médecin nucléaire",
    apporter="comptes-rendus d'échographie, de cytoponction et d'opération si elle a eu lieu, derniers bilans "
             "sanguins",
    description="Cancer de la thyroïde à Casablanca : nodule, cytoponction, chirurgie, iode radioactif et suivi. "
                "Prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
)
