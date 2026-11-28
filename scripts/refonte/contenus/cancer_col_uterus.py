from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du col de l'utérus"
CONTENT = page_a(
    fichier="cancer-col-uterus-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Découvert tôt, il se guérit dans la grande majorité des cas. Les formes plus "
        "étendues se traitent aussi avec de très bons résultats.",
        "<strong>Quels traitements ?</strong> La chirurgie pour les formes débutantes ; l'association radiothérapie, "
        "chimiothérapie et curiethérapie pour les formes plus étendues.",
        "<strong>Quelle cause ?</strong> Presque toujours un virus, le papillomavirus (HPV). Ce cancer n'est pas "
        "contagieux en lui-même.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.",
    ],
    comprendre=(
        "<p>Le col est la partie basse de l'utérus, qui s'ouvre sur le vagin. Le cancer du col se développe lentement, "
        "sur plusieurs années, à partir de lésions qui ne sont pas encore cancéreuses. C'est pourquoi le dépistage "
        "(frottis, test HPV) est si efficace.</p>"
        "<h3>Le rôle du papillomavirus (HPV)</h3>"
        "<p>Presque tous les cancers du col sont liés à une infection persistante par certains papillomavirus, "
        "transmis lors des rapports sexuels. Cette infection est très fréquente et disparaît le plus souvent seule. "
        "Ce n'est que lorsqu'elle persiste des années qu'elle peut évoluer vers un cancer. La vaccination des jeunes "
        "filles et des jeunes garçons protège contre ce risque.</p>"
        "<h3>Le stade</h3>"
        "<p>Le stade décrit l'étendue de la maladie : limitée au col, étendue aux tissus voisins ou aux ganglions, ou "
        "plus rarement à d'autres organes. C'est lui qui détermine le traitement.</p>"
        '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1.2rem 0;'
        'border-radius:6px;"><strong>Pourquoi faut-il attendre les résultats ?</strong> L\'analyse de la biopsie et '
        "les examens d'imagerie demandent en général une à deux semaines. Ce délai permet de choisir le traitement "
        "le plus adapté et ne fait pas perdre de chances.</div>"
    ),
    examens=[
        ["Colposcopie et biopsie", "Regarder le col avec une loupe et prélever un fragment pour confirmer le cancer"],
        ["IRM du bassin", "Mesurer la tumeur et voir si elle s'étend aux tissus ou aux ganglions voisins"],
        ["TEP-scanner", "Rechercher une atteinte des ganglions plus éloignés ou d'autres organes"],
        ["Examens de la vessie ou du rectum", "Seulement si l'IRM fait suspecter une extension vers ces organes"],
    ],
    traitements=(
        "<h3>Quand le cancer est débutant</h3>"
        "<p>La <strong>chirurgie</strong> est le traitement principal. Selon l'étendue, elle retire une petite partie du "
        "col (conisation), le col seul, ou l'utérus avec les ganglions voisins. Chez une femme jeune qui souhaite une "
        "grossesse, une chirurgie qui conserve l'utérus est parfois possible. Une "
        "<a href=\"radiotherapie-apres-chirurgie-casablanca\">radiothérapie après la chirurgie</a> peut être ajoutée "
        "si l'analyse montre un risque de récidive.</p>"
        "<h3>Quand le cancer est plus étendu</h3>"
        "<p>Le traitement de référence associe trois traitements, sans chirurgie :</p>"
        "<ul>"
        "<li><strong>La <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a></strong> du bassin, en "
        "séances quotidiennes pendant plusieurs semaines ;</li>"
        "<li><strong>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a></strong> donnée en même temps, qui "
        "rend la radiothérapie plus efficace ;</li>"
        "<li><strong>Une <a href=\"curietherapie-casablanca\">curiethérapie</a></strong> en fin de traitement : la "
        "source de rayons est placée au contact du col, pour traiter la tumeur avec une grande précision. Elle est "
        "essentielle à la guérison.</li>"
        "</ul>"
        "<p>L'ensemble dure en général 7 à 8 semaines.</p>"
        "<h3>Quand le cancer s'est étendu à distance</h3>"
        "<p>L'objectif est de contrôler la maladie le plus longtemps possible avec une bonne qualité de vie. Le "
        "traitement repose sur la chimiothérapie, souvent associée à une <a href=\"therapies-ciblees-casablanca\">"
        "thérapie ciblée</a> et, selon le profil de la tumeur, à une <a href=\"immunotherapie-casablanca\">"
        "immunothérapie</a>. La radiothérapie peut soulager une douleur ou un saignement.</p>"
    ),
    quotidien=[
        ("Pourrai-je encore avoir des enfants ?",
         "Pour certaines formes très débutantes, une chirurgie qui conserve l'utérus est possible. La radiothérapie du "
         "bassin et la chimiothérapie, elles, empêchent en général une grossesse ultérieure : parlez de votre projet "
         "avant le traitement, une préservation de la fertilité peut être organisée."),
        ("Vais-je être ménopausée ?",
         "C'est possible si les ovaires sont retirés ou reçoivent des rayons. Des traitements existent pour soulager les "
         "symptômes : parlez-en avec votre médecin."),
        ("Ma vie intime sera-t-elle changée ?",
         "La radiothérapie peut rendre le vagin plus sec et moins souple. Des soins locaux et une rééducation simple "
         "aident à préserver une vie intime de qualité. N'hésitez pas à en parler."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui, en adaptant votre rythme. La fatigue augmente en fin de traitement puis diminue progressivement."),
        ("Est-ce contagieux ?",
         "Non. Le cancer n'est pas contagieux. Le papillomavirus, lui, se transmet par voie sexuelle : la vaccination "
         "protège les jeunes avant toute exposition."),
    ],
    faq=[
        ("Le cancer du col de l'utérus est-il toujours grave ?",
         "Non. Découvert tôt, il se guérit dans la grande majorité des cas. Les formes plus étendues se traitent aussi "
         "efficacement par l'association radiothérapie, chimiothérapie et curiethérapie."),
        ("Qu'est-ce que la curiethérapie du col ?",
         "C'est une radiothérapie interne : la source de rayons est placée au contact du col, par voie vaginale. Elle "
         "complète la radiothérapie externe et joue un rôle essentiel dans la guérison."),
        ("Combien de temps dure le traitement ?",
         "Quand radiothérapie, chimiothérapie et curiethérapie sont associées, le traitement dure en général 7 à 8 "
         "semaines, avec des séances du lundi au vendredi."),
        ("Quels sont les premiers signes ?",
         "Des saignements anormaux (après les rapports, entre les règles ou après la ménopause), des pertes "
         "inhabituelles ou des douleurs du bas-ventre. Ces signes ont souvent une autre cause, mais doivent faire "
         "consulter."),
        ("Le vaccin HPV sert-il encore après un diagnostic ?",
         "Le vaccin sert surtout à prévenir l'infection chez les jeunes, avant toute exposition. Il ne soigne pas un "
         "cancer existant. Parlez-en à votre médecin pour vos enfants."),
        FAQ_ALD(NOM),
    ],
    description="Cancer du col de l'utérus à Casablanca : examens, traitements (chirurgie, radiothérapie, "
                "curiethérapie) et prise en charge AMO, CNSS, CNOPS.",
    coordination="votre gynécologue et les autres médecins qui vous suivent",
    apporter="comptes-rendus de biopsie et d'opération si elle a eu lieu, IRM et TEP-scanner sur CD ou clé USB, "
             "derniers bilans sanguins",
)
