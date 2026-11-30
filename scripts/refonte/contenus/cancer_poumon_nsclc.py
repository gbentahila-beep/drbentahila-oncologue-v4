from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du poumon non à petites cellules"
CONTENT = page_a(
    fichier="cancer-poumon-nsclc-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Cela dépend du stade. Découvert tôt, il peut être guéri par la chirurgie ou "
        "une radiothérapie très précise. Aux stades avancés, les traitements récents permettent souvent un contrôle "
        "prolongé.",
        "<strong>Quels traitements ?</strong> Chirurgie, radiothérapie, chimiothérapie, immunothérapie et thérapies "
        "ciblées, seuls ou associés selon le stade.",
        "<strong>Pourquoi chaque patient est différent ?</strong> Le profil de la tumeur, analysé sur la biopsie, "
        "permet souvent de choisir un traitement « sur mesure ».",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner, biopsie, analyses "
        "de la tumeur) à Casablanca.",
    ],
    comprendre=(
        "<p>C'est la forme la plus fréquente de cancer du poumon (environ 85 % des cas). Le tabac en est la "
        "principale cause, mais il peut aussi toucher des personnes qui n'ont jamais fumé.</p>"
        "<h3>Le stade</h3>"
        "<p>Il décrit l'étendue de la maladie : limitée au poumon (stades I et II), étendue aux ganglions du thorax "
        "(stade III) ou à d'autres organes (stade IV). C'est lui qui oriente le traitement.</p>"
        "<h3>Le profil de la tumeur</h3>"
        "<p>Des analyses de la biopsie recherchent des anomalies particulières de la tumeur. Quand l'une d'elles est "
        "trouvée, un traitement ciblé, souvent en comprimés, peut être très efficace. Ces analyses demandent quelques "
        "jours à quelques semaines : ce délai est normal et permet de choisir le meilleur traitement.</p>"
    ),
    examens=[
        ["Scanner du thorax", "Repérer et mesurer la tumeur"],
        ["Biopsie (par fibroscopie ou à travers la peau)", "Confirmer le cancer et préciser son type"],
        ["Analyses de la tumeur", "Rechercher les anomalies qui permettent un traitement ciblé"],
        ["TEP-scanner et IRM du cerveau", "Vérifier l'étendue de la maladie"],
        ["Tests du souffle", "Évaluer si une chirurgie est possible"],
    ],
    traitements=(
        "<h3>Stades I et II</h3>"
        "<p>La <strong>chirurgie</strong>, qui retire la partie du poumon atteinte, est le traitement de référence. "
        "Quand elle n'est pas possible, la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie "
        "stéréotaxique</a>, en quelques séances, offre un très bon contrôle. Après l'opération, une "
        "<a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, une <a href=\"immunotherapie-casablanca\">"
        "immunothérapie</a> ou une <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> peuvent être "
        "proposées selon le risque et le profil de la tumeur.</p>"
        "<h3>Stade III</h3>"
        "<p>Le traitement associe le plus souvent une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> "
        "du thorax et une chimiothérapie, pendant environ 6 semaines, suivies d'une immunothérapie pendant plusieurs "
        "mois. Pour certaines tumeurs, une chirurgie est intégrée au traitement.</p>"
        "<h3>Stade IV</h3>"
        "<p>Selon le profil de la tumeur : une thérapie ciblée, souvent en comprimés, ou une immunothérapie, seule ou "
        "avec une chimiothérapie. L'objectif est de contrôler la maladie le plus longtemps possible. La radiothérapie "
        "peut traiter quelques <a href=\"metastases-casablanca\">métastases</a> ou soulager un symptôme.</p>"
    ),
    quotidien=[
        ("Pourrai-je respirer normalement après le traitement ?",
         "Votre souffle est évalué avant tout traitement. Les techniques modernes préservent au maximum le poumon sain, "
         "et une kinésithérapie respiratoire aide à récupérer après une chirurgie."),
        ("Vais-je perdre mes cheveux ?",
         "Pas avec la radiothérapie stéréotaxique, l'immunothérapie ou la plupart des thérapies ciblées. Certaines "
         "chimiothérapies, oui, de façon temporaire."),
        ("Faut-il arrêter de fumer maintenant ?",
         "Oui. Même après le diagnostic, l'arrêt améliore la tolérance et l'efficacité des traitements. Un "
         "accompagnement vous est proposé."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui, en adaptant le rythme. De nombreux traitements se prennent à domicile ou en hôpital de jour."),
    ],
    faq=[
        ("Le cancer du poumon est-il toujours grave ?",
         "Non. Découvert tôt, il peut être guéri. Aux stades avancés, les traitements récents permettent souvent de le "
         "contrôler longtemps."),
        ("Pourquoi attendre les analyses de la tumeur ?",
         "Parce qu'elles permettent de savoir si un traitement ciblé, souvent très efficace, est possible. Ce délai fait "
         "partie d'une prise en charge de qualité."),
        ("Qu'est-ce que la radiothérapie stéréotaxique du poumon ?",
         "Une radiothérapie très précise en quelques séances, sans ouverture, qui offre un très bon contrôle des petites "
         "tumeurs quand la chirurgie n'est pas possible."),
        ("Thérapie ciblée ou immunothérapie : comment choisir ?",
         "Le choix dépend du profil de la tumeur : si une anomalie particulière est trouvée, une thérapie ciblée est "
         "privilégiée ; sinon, une immunothérapie est souvent proposée."),
        ("Quels sont les signes du cancer du poumon ?",
         "Une toux qui dure, du sang dans les crachats, un essoufflement, une douleur thoracique, une perte de poids. "
         "Voir aussi <a href=\"symptomes-cancer-poumon-casablanca\">les symptômes du cancer du poumon</a>."),
        FAQ_ALD(NOM),
    ],
    coordination="votre pneumologue, votre chirurgien thoracique et les autres médecins qui vous suivent",
    apporter="comptes-rendus de scanner, de TEP-scanner, de biopsie et des analyses de la tumeur (avec les images sur "
             "CD ou clé USB), derniers bilans sanguins",
    description="Cancer du poumon non à petites cellules à Casablanca : stades, examens, chirurgie, radiothérapie, "
                "immunothérapie, thérapies ciblées. Prise en charge ALD.",
)
