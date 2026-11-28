from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de la vulve"
CONTENT = page_a(
    fichier="cancer-vulve-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer rare, souvent découvert tôt grâce à une lésion visible ou des "
        "démangeaisons qui persistent. À ce stade, il se guérit très bien.",
        "<strong>Quels traitements ?</strong> La chirurgie pour les formes débutantes ; la radiothérapie, souvent avec "
        "une chimiothérapie, pour les formes plus étendues.",
        "<strong>Faudra-t-il tout enlever ?</strong> Non, dans la grande majorité des cas : la chirurgie moderne "
        "préserve au maximum l'anatomie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, imageries) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>La vulve correspond aux organes génitaux externes de la femme. Le cancer de la vulve est rare et touche "
        "surtout les femmes âgées, mais il peut aussi survenir plus jeune.</p>"
        "<h3>Deux situations différentes</h3>"
        "<ul>"
        "<li><strong>Chez la femme âgée</strong>, il apparaît souvent sur une maladie de peau chronique de la vulve "
        "(lichen scléreux), qui provoque des démangeaisons.</li>"
        "<li><strong>Chez la femme plus jeune</strong>, il est plutôt lié à une infection persistante par certains "
        "papillomavirus (HPV).</li>"
        "</ul>"
        "<p>Une démangeaison qui persiste, une plaie qui ne guérit pas, une petite boule ou une zone de couleur "
        "inhabituelle doivent faire consulter.</p>"
    ),
    examens=[
        ["Examen de la vulve à la loupe", "Repérer et cartographier les zones suspectes"],
        ["Biopsie sous anesthésie locale", "Confirmer le cancer et préciser son type"],
        ["Échographie de l'aine", "Rechercher une atteinte des ganglions"],
        ["IRM du bassin, scanner ou TEP-scanner", "Préciser l'étendue de la maladie, selon la situation"],
    ],
    traitements=(
        "<h3>Quand le cancer est débutant</h3>"
        "<p>La <strong>chirurgie</strong> retire la lésion avec une marge de tissu sain, en préservant au maximum "
        "l'anatomie et les fonctions (vie intime, continence). Les ganglions de l'aine sont explorés par la technique "
        "du <strong>ganglion sentinelle</strong> : on ne retire que le ou les premiers ganglions, ce qui évite le plus "
        "souvent un curage complet et le gonflement des jambes qu'il peut provoquer.</p>"
        "<p>Une <a href=\"radiotherapie-apres-chirurgie-casablanca\">radiothérapie après la chirurgie</a> peut être "
        "ajoutée si les marges sont insuffisantes ou si les ganglions sont touchés.</p>"
        "<h3>Quand le cancer est plus étendu</h3>"
        "<p>Si l'opération devait être trop mutilante, une <a href=\"radiotherapie-externe-casablanca\">radiothérapie"
        "</a> associée à une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> est proposée, seule ou avant une "
        "chirurgie plus limitée.</p>"
    ),
    quotidien=[
        ("Vais-je perdre toute ma vulve ?",
         "Non, dans la grande majorité des cas. La chirurgie moderne retire seulement la lésion avec une marge de "
         "sécurité, en préservant autant que possible l'anatomie."),
        ("Vais-je avoir les jambes gonflées ?",
         "Ce risque existe surtout après un curage complet des ganglions. La technique du ganglion sentinelle permet "
         "de l'éviter dans la plupart des cas."),
        ("Ma vie intime sera-t-elle changée ?",
         "Elle peut l'être, mais des solutions existent : soins locaux, rééducation, accompagnement. N'hésitez pas à "
         "en parler."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui après la cicatrisation, en adaptant votre rythme si une radiothérapie est nécessaire."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer de la vulve ?",
         "Des démangeaisons qui persistent, une plaie qui ne guérit pas, une petite boule, une zone blanche ou rouge, "
         "un saignement. Tout symptôme persistant doit faire consulter un gynécologue."),
        ("Quels sont les facteurs de risque ?",
         "Une maladie chronique de la peau de la vulve (lichen scléreux), une infection persistante par certains "
         "papillomavirus, le tabac et une baisse des défenses immunitaires."),
        ("Qu'est-ce que le ganglion sentinelle ?",
         "C'est une technique qui repère et retire seulement le premier ganglion de l'aine. S'il est sain, on évite un "
         "curage complet et ses effets secondaires."),
        ("Quand la radiothérapie est-elle utile ?",
         "Après la chirurgie si le risque de récidive est élevé, ou à la place de la chirurgie, avec une "
         "chimiothérapie, quand le cancer est plus étendu."),
        ("Le suivi est-il important après le traitement ?",
         "Oui. Des consultations régulières permettent de surveiller la cicatrice et de traiter rapidement une "
         "éventuelle récidive ou une maladie de peau associée."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gynécologue, votre chirurgien et les autres médecins qui vous suivent",
    description="Cancer de la vulve à Casablanca : signes, examens, chirurgie, ganglion sentinelle et radiothérapie. "
                "Prise en charge AMO, CNSS, CNOPS.",
)
