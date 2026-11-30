from _modele_a import page_a, FAQ_ALD

NOM = "le gliome de bas grade"
CONTENT = page_a(
    fichier="gliomes-bas-grade-casablanca.html",
    nom=NOM,
    nom_court="les gliomes de bas grade",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Une tumeur du cerveau d'évolution lente, qui touche souvent l'adulte "
        "jeune.",
        "<strong>Quels traitements ?</strong> La chirurgie quand elle est possible ; selon le profil de la tumeur, "
        "une radiothérapie, une chimiothérapie ou une simple surveillance.",
        "<strong>Pourquoi chaque patient est différent ?</strong> Le profil de la tumeur, analysé au laboratoire, "
        "change beaucoup le pronostic et le traitement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, compte-rendu "
        "d'opération et d'analyse) à Casablanca.",
    ],
    comprendre=(
        "<p>Les gliomes naissent des cellules qui soutiennent et protègent les neurones. Les gliomes de « bas grade » "
        "évoluent lentement, souvent sur plusieurs années, contrairement au glioblastome.</p>"
        "<h3>Les signes</h3>"
        "<p>Le plus souvent une <strong>crise d'épilepsie</strong>, parfois des maux de tête ou des troubles du "
        "langage, de la mémoire ou de la force. Ils sont parfois découverts par hasard sur une IRM.</p>"
        "<h3>Le profil de la tumeur</h3>"
        "<p>L'analyse de la tumeur recherche des marqueurs précis. Ils permettent de distinguer plusieurs types de "
        "gliomes, dont l'évolution et le traitement diffèrent. Certains profils sont particulièrement favorables.</p>"
    ),
    examens=[
        ["IRM du cerveau", "Voir la tumeur, sa taille et sa position"],
        ["Opération ou biopsie", "Confirmer le diagnostic et analyser la tumeur"],
        ["Analyse des marqueurs de la tumeur", "Connaître son type et guider le traitement"],
        ["Bilan de la mémoire et de la concentration", "Avoir une référence avant le traitement"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Retirer la tumeur le plus complètement possible, sans abîmer les fonctions du cerveau, est l'étape la plus "
        "importante. Pour les tumeurs proches des zones du langage ou du mouvement, l'opération se fait parfois "
        "éveillé. Si la tumeur n'est pas accessible, une biopsie permet d'obtenir le diagnostic.</p>"
        "<h3>Après la chirurgie</h3>"
        "<ul>"
        "<li><strong>Une surveillance par IRM</strong> peut suffire pour certains patients jeunes, quand l'opération a "
        "été complète.</li>"
        "<li><strong>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a></strong> de précision, suivie "
        "d'une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, est proposée quand le risque d'évolution est "
        "plus élevé.</li>"
        "<li><strong>Une <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a></strong> en comprimés peut être "
        "proposée pour certains profils de tumeur, afin de retarder la radiothérapie.</li>"
        "</ul>"
    ),
    quotidien=[
        ("Aurai-je des séquelles ?",
         "Cela dépend de la position de la tumeur. Les techniques modernes réduisent les risques. Un bilan de la mémoire "
         "avant et après le traitement permet de repérer et d'accompagner d'éventuelles difficultés."),
        ("Comment gérer les crises d'épilepsie ?",
         "Un traitement antiépileptique est prescrit et ajusté. La plupart des patients ont peu ou pas de crises sous "
         "traitement."),
        ("Puis-je conduire ?",
         "Après une crise d'épilepsie, la conduite est déconseillée pendant une période définie par votre neurologue."),
        ("Pourrai-je reprendre une vie normale ?",
         "Souvent oui : de nombreux patients reprennent leur travail et leurs activités, avec une surveillance "
         "régulière."),
    ],
    faq=[
        ("Un gliome de bas grade est-il un cancer ?",
         "C'est une tumeur du cerveau qui évolue lentement, mais qui peut se transformer avec le temps. C'est pourquoi "
         "un traitement ou une surveillance régulière sont nécessaires."),
        ("Faut-il toujours opérer ?",
         "L'opération est recommandée quand elle est possible sans risque important. Sinon, une biopsie permet d'obtenir "
         "le diagnostic."),
        ("Quand la radiothérapie est-elle proposée ?",
         "Quand le risque d'évolution est plus élevé, par exemple si la tumeur n'a pas pu être retirée complètement ou "
         "selon son profil."),
        ("Comment se passe la surveillance ?",
         "Par des IRM régulières, d'abord rapprochées puis plus espacées, pendant de nombreuses années."),
        ("Quel est le pronostic ?",
         "Il dépend surtout du type de gliome, révélé par l'analyse de la tumeur. Certains types sont contrôlés pendant "
         "de très longues années."),
        FAQ_ALD(NOM),
    ],
    coordination="votre neurochirurgien, votre neurologue et les autres médecins qui vous suivent",
    apporter="IRM (avec les images sur CD ou clé USB), comptes-rendus d'opération et d'analyse, liste de vos "
             "médicaments",
    description="Gliomes de bas grade à Casablanca : signes, IRM, chirurgie, radiothérapie, chimiothérapie et "
                "surveillance. Prise en charge AMO, CNSS, CNOPS.",
)
