from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de l'ovaire"
CONTENT = page_a(
    fichier="cancer-ovaire-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Il est souvent découvert tard, car ses signes sont discrets. Mais les progrès "
        "récents permettent des rémissions de plus en plus longues.",
        "<strong>Quels traitements ?</strong> Une chirurgie la plus complète possible et une chimiothérapie, souvent "
        "suivies d'un traitement d'entretien.",
        "<strong>Un test génétique ?</strong> Oui, il est proposé systématiquement : il oriente le traitement et peut "
        "concerner votre famille.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (imageries, marqueurs, "
        "biopsie) à Casablanca.",
    ],
    comprendre=(
        "<p>Les ovaires sont deux petits organes situés de chaque côté de l'utérus. Le cancer de l'ovaire se développe "
        "souvent sans bruit : ses premiers signes (ventre gonflé, sensation d'être vite rassasiée, douleurs du "
        "bas-ventre, envies fréquentes d'uriner) ressemblent à des troubles digestifs banals. C'est pourquoi il est "
        "souvent découvert à un stade avancé.</p>"
        "<h3>Le rôle de la génétique</h3>"
        "<p>Une partie des cancers de l'ovaire est liée à une anomalie génétique héréditaire (gènes BRCA). Un test est "
        "donc proposé à toutes les patientes. Son résultat aide à choisir le traitement d'entretien, et peut conduire "
        "à proposer un dépistage aux membres de la famille.</p>"
        "<h3>Le stade</h3>"
        "<p>Le cancer de l'ovaire s'étend souvent à la membrane qui tapisse l'intérieur du ventre (le péritoine). Le "
        "stade décrit cette extension et guide le choix entre une chirurgie d'emblée ou une chimiothérapie d'abord.</p>"
    ),
    examens=[
        ["Échographie du bassin", "Repérer et décrire la masse de l'ovaire"],
        ["IRM du bassin et scanner", "Préciser l'étendue de la maladie dans le ventre et ailleurs"],
        ["Prise de sang (marqueur CA 125)", "Aider au diagnostic puis suivre l'efficacité du traitement"],
        ["Cœlioscopie avec biopsies", "Confirmer le cancer et évaluer si une chirurgie complète est possible"],
        ["Test génétique", "Rechercher une anomalie héréditaire qui oriente le traitement"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Son objectif est de retirer toute la maladie visible : c'est l'un des éléments les plus importants pour le "
        "pronostic. Elle est réalisée par un chirurgien spécialisé, à l'hôpital, et retire en général l'utérus, les "
        "ovaires et les zones atteintes dans le ventre.</p>"
        "<h3>La chimiothérapie</h3>"
        "<p>Elle est presque toujours nécessaire. Selon l'étendue de la maladie, elle est donnée <strong>après la "
        "chirurgie</strong>, ou en partie <strong>avant</strong>, pour réduire la maladie et rendre l'opération plus "
        "complète. Elle peut être associée à une <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>.</p>"
        "<h3>Le traitement d'entretien</h3>"
        "<p>Quand la chimiothérapie a bien fonctionné, un traitement d'entretien, souvent en comprimés, peut être "
        "proposé pendant plusieurs mois pour prolonger la rémission. Son choix dépend du résultat du test "
        "génétique.</p>"
        "<h3>En cas de récidive</h3>"
        "<p>Plusieurs traitements restent possibles, choisis selon le délai écoulé depuis le dernier traitement. La "
        "<a href=\"radiotherapie-cancer-casablanca\">radiothérapie</a> a une place limitée, surtout pour soulager une "
        "douleur ou un saignement.</p>"
    ),
    quotidien=[
        ("Pourquoi n'a-t-on pas découvert ce cancer plus tôt ?",
         "Ses premiers signes sont discrets et ressemblent à des troubles digestifs courants. Il n'existe pas de "
         "dépistage efficace pour toutes les femmes. Ce n'est la faute de personne."),
        ("Vais-je perdre mes cheveux ?",
         "La chimiothérapie utilisée fait souvent tomber les cheveux, de façon temporaire. Ils repoussent après le "
         "traitement."),
        ("Ma famille est-elle concernée ?",
         "Si le test génétique montre une anomalie héréditaire, une consultation de génétique peut être proposée à vos "
         "proches pour organiser une surveillance adaptée."),
        ("Pourrai-je continuer à travailler ?",
         "Après la convalescence de la chirurgie, c'est souvent possible en adaptant le rythme, surtout entre les "
         "séances de chimiothérapie."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer de l'ovaire ?",
         "Un ventre gonflé qui persiste, une sensation d'être vite rassasiée, des douleurs du bas-ventre ou des envies "
         "fréquentes d'uriner. Ces signes sont souvent banals, mais s'ils durent plusieurs semaines, il faut "
         "consulter."),
        ("Pourquoi le test génétique est-il systématique ?",
         "Parce qu'une partie de ces cancers est liée à une anomalie héréditaire. Le résultat oriente le traitement "
         "d'entretien et peut concerner votre famille."),
        ("La chirurgie est-elle toujours faite en premier ?",
         "Non. Si la maladie est très étendue, une chimiothérapie est souvent donnée d'abord pour la réduire, puis la "
         "chirurgie est réalisée, suivie de la fin de la chimiothérapie."),
        ("Qu'est-ce qu'un traitement d'entretien ?",
         "C'est un traitement, souvent en comprimés, donné après la chimiothérapie pour prolonger la rémission."),
        ("Combien de temps dure le traitement ?",
         "En général plusieurs mois : la chirurgie, environ 6 séances de chimiothérapie espacées de 3 semaines, puis "
         "éventuellement un traitement d'entretien."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gynécologue, votre chirurgien et les autres médecins qui vous suivent",
    description="Cancer de l'ovaire à Casablanca : signes, examens, chirurgie, chimiothérapie, traitement d'entretien et "
                "test génétique. Prise en charge AMO, CNSS, CNOPS.",
)
