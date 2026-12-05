from _modele_a import page_a, FAQ_ALD

NOM = "le sarcome utérin"
CONTENT = page_a(
    fichier="sarcome-uterin-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Une tumeur rare qui naît du muscle ou du tissu de soutien de l'utérus. "
        "Elle est différente du cancer de l'endomètre.",
        "<strong>Pourquoi l'a-t-on découvert après l'opération ?</strong> C'est fréquent : avant l'opération, un sarcome "
        "ressemble souvent à un fibrome bénin.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal. Selon le type, une "
        "chimiothérapie, une hormonothérapie ou une radiothérapie peuvent s'y ajouter.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec le compte-rendu de l'opération et de l'analyse à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le sarcome utérin est une tumeur rare de l'utérus. Il se développe le plus souvent dans la paroi musculaire "
        "de l'utérus, et non dans sa muqueuse comme le cancer de l'endomètre.</p>"
        "<h3>Un diagnostic souvent fait après l'opération</h3>"
        "<p>Avant l'opération, un sarcome ressemble beaucoup à un fibrome, une tumeur bénigne très fréquente. C'est "
        "souvent l'analyse de l'utérus retiré qui révèle le diagnostic. Cette situation est fréquente et ne signifie "
        "pas qu'une erreur a été commise.</p>"
        "<h3>Plusieurs types</h3>"
        "<p>Il existe plusieurs sortes de sarcomes utérins. Ils n'évoluent pas de la même façon et ne se traitent pas "
        "de la même manière. Certains sont sensibles aux hormones, ce qui permet un traitement par "
        "hormonothérapie.</p>"
    ),
    examens=[
        ["IRM du bassin", "Décrire la masse de l'utérus et orienter le diagnostic"],
        ["Analyse de l'utérus retiré", "Confirmer le sarcome et préciser son type"],
        ["Scanner du thorax, de l'abdomen et du bassin", "Vérifier l'absence d'atteinte ailleurs, notamment aux poumons"],
        ["Relecture par un spécialiste des sarcomes", "Confirmer le type exact, car le traitement en dépend"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle retire l'utérus, et souvent les ovaires selon l'âge et le type de sarcome. Elle se fait de préférence "
        "par une incision classique, pour retirer la tumeur en un seul bloc. Si le diagnostic a été fait après une "
        "première opération, un complément de chirurgie est parfois discuté.</p>"
        "<h3>Les traitements complémentaires</h3>"
        "<ul>"
        "<li><strong>Une <a href=\"hormonotherapie-casablanca\">hormonothérapie</a></strong> pour les sarcomes "
        "sensibles aux hormones.</li>"
        "<li><strong>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a></strong> pour certains sarcomes "
        "agressifs ou étendus.</li>"
        "<li><strong>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a></strong> dans des situations "
        "précises, par exemple si la tumeur n'a pas pu être retirée avec une marge suffisante.</li>"
        "</ul>"
        "<h3>Quand la maladie s'est étendue</h3>"
        "<p>Le traitement vise à contrôler la maladie le plus longtemps possible. Des lésions peu nombreuses peuvent "
        "parfois être traitées par chirurgie ou par <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a>.</p>"
    ),
    quotidien=[
        ("Pourquoi n'a-t-on pas vu ce sarcome avant l'opération ?",
         "Parce qu'il ressemble beaucoup à un fibrome bénin, à l'échographie comme à l'IRM. C'est l'analyse de "
         "l'utérus retiré qui permet de faire la différence."),
        ("Vais-je être ménopausée ?",
         "Si les ovaires sont retirés avant la ménopause, oui. Votre médecin vous explique les conséquences et les "
         "solutions possibles."),
        ("Vais-je perdre mes cheveux ?",
         "Seulement si une chimiothérapie est nécessaire, et de façon temporaire. La chirurgie, l'hormonothérapie et "
         "la radiothérapie ne font pas tomber les cheveux."),
        ("Le suivi est-il important ?",
         "Oui. Des examens réguliers, notamment un scanner, permettent de détecter tôt une éventuelle récidive."),
    ],
    faq=[
        ("Quels sont les signes d'un sarcome utérin ?",
         "Des saignements anormaux, surtout après la ménopause, un utérus qui grossit rapidement, des douleurs ou une "
         "masse dans le bas-ventre. Ces signes ressemblent à ceux d'un fibrome."),
        ("Comment fait-on la différence avec un fibrome ?",
         "L'IRM peut orienter, mais la différence est souvent difficile à faire avant l'opération. C'est l'analyse de "
         "l'utérus retiré qui confirme le diagnostic."),
        ("Quel est le traitement principal ?",
         "La chirurgie. Selon le type de sarcome, elle peut être complétée par une hormonothérapie, une chimiothérapie "
         "ou une radiothérapie."),
        ("Pourquoi faire relire l'analyse par un spécialiste ?",
         "Parce que les sarcomes sont rares et de plusieurs types, et que le traitement dépend du type exact."),
        ("Le sarcome utérin est-il un cancer de l'endomètre ?",
         "Non. Il naît du muscle ou du tissu de soutien de l'utérus, alors que le cancer de l'endomètre naît de sa "
         "muqueuse. Leurs traitements sont différents."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gynécologue, votre chirurgien et les autres médecins qui vous suivent",
    apporter="compte-rendu de l'opération et de l'analyse de l'utérus, IRM et scanner sur CD ou clé USB, derniers "
             "bilans sanguins",
    cta_titre="On vient de vous annoncer un sarcome utérin ?",
    description="Sarcome utérin à Casablanca : comprendre ce diagnostic souvent fait après l'opération, les examens et "
                "les traitements. Prise en charge AMO, CNSS, CNOPS.",
)
