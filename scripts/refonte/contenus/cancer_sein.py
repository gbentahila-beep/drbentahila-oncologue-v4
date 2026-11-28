# Page pilote — Modèle A (pathologie)
CONTENT = {
    "fichier": "cancer-sein-casablanca.html",
    "sommaire": [
        ("comprendre", "Comprendre"),
        ("examens", "Examens"),
        ("traitements", "Traitements"),
        ("quotidien", "Au quotidien"),
        ("prise-en-charge", "Prise en charge"),
        ("faq", "FAQ"),
    ],
    "essentiel_titre": "L'essentiel en 30 secondes",
    "essentiel": [
        "<strong>Est-ce grave ?</strong> Détecté tôt, le cancer du sein se soigne très bien dans la grande majorité des cas. "
        "Même à un stade avancé, il peut être contrôlé pendant de longues années.",
        "<strong>Quels traitements ?</strong> Chirurgie, radiothérapie et traitements médicaux (chimiothérapie, hormonothérapie, "
        "thérapie ciblée, immunothérapie). Ils sont souvent associés.",
        "<strong>Pourquoi chaque patiente est différente ?</strong> Le traitement dépend du stade et du « profil » de la tumeur, "
        "connu grâce à la biopsie.",
        "<strong>Est-ce pris en charge ?</strong> Oui. Le cancer du sein est reconnu comme affection de longue durée (ALD) : "
        "AMO, CNSS, CNOPS et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, imageries) à Casablanca.",
    ],
    "sections": [
        {
            "id": "comprendre",
            "titre": "Comprendre le cancer du sein",
            "blocs": [
                ("html",
                 "<p>Le cancer du sein naît de cellules de la glande mammaire qui se multiplient de façon anormale. "
                 "C'est le cancer le plus fréquent chez la femme au Maroc. Plus il est découvert tôt, plus le traitement "
                 "est simple et efficace.</p>"
                 "<h3>Le profil de la tumeur</h3>"
                 "<p>Tous les cancers du sein ne se ressemblent pas. L'analyse de la biopsie permet de connaître leur "
                 "profil, qui oriente le choix du traitement. On distingue trois grandes familles :</p>"
                 "<ul>"
                 "<li><strong>Hormonosensible</strong> (le plus fréquent) : la tumeur est stimulée par les hormones. "
                 "Une <a href=\"hormonotherapie-casablanca\">hormonothérapie</a> fait partie du traitement.</li>"
                 "<li><strong>HER2 positif</strong> : la tumeur possède une protéine particulière, HER2. Une "
                 "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> est alors ajoutée.</li>"
                 "<li><strong>Triple négatif</strong> : la tumeur n'est ni hormonosensible, ni HER2 positive. Le traitement "
                 "repose surtout sur la <a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, parfois associée à "
                 "l'<a href=\"immunotherapie-casablanca\">immunothérapie</a>.</li>"
                 "</ul>"
                 "<h3>Le stade</h3>"
                 "<p>Le stade décrit l'étendue de la maladie. Le cancer est dit <strong>localisé</strong> lorsqu'il reste "
                 "dans le sein, avec ou sans atteinte des ganglions de l'aisselle. Il est dit <strong>métastatique</strong> "
                 "lorsqu'il s'est étendu à d'autres organes.</p>"
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1.2rem 0;'
                 'border-radius:6px;"><strong>Pourquoi faut-il attendre les résultats ?</strong> L\'analyse complète de la '
                 "biopsie demande en général 10 à 15 jours. Le traitement ne peut être décidé qu'avec ce résultat : "
                 "ce délai est normal et ne fait pas perdre de chances.</div>"),
            ],
        },
        {
            "id": "examens",
            "titre": "Les examens et à quoi ils servent",
            "blocs": [
                ("table", (["Examen", "À quoi il sert"], [
                    ["Mammographie et échographie", "Repérer l'anomalie et mesurer sa taille"],
                    ["Biopsie", "Confirmer le cancer et connaître son profil"],
                    ["IRM des seins", "Préciser l'étendue de la tumeur, notamment si les seins sont denses"],
                    ["Scanner ou TEP-scanner", "Vérifier l'absence d'atteinte ailleurs dans le corps, selon le stade"],
                    ["Échographie du cœur", "Contrôler le cœur avant certains traitements"],
                ])),
                ("html", "<p>Tous ces examens ne sont pas nécessaires pour chaque patiente : ils sont demandés selon votre "
                         "situation.</p>"),
            ],
        },
        {
            "id": "traitements",
            "titre": "Les traitements selon la situation",
            "blocs": [
                ("html",
                 "<h3>Quand le cancer est localisé</h3>"
                 "<p>Le but est la guérison. Plusieurs traitements sont généralement associés :</p>"
                 "<ul>"
                 "<li><strong>La chirurgie</strong> retire la tumeur. Dans de nombreux cas, le sein peut être conservé "
                 "(tumorectomie). Une ablation du sein (mastectomie) est parfois nécessaire, selon la taille et la "
                 "localisation de la tumeur.</li>"
                 "<li><strong>La <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a></strong> suit presque "
                 "toujours une chirurgie conservatrice. Elle réduit fortement le risque que la maladie revienne dans le "
                 "sein. Pour le sein gauche, une technique de respiration contrôlée permet d'éloigner le cœur des rayons.</li>"
                 "<li><strong>Les traitements médicaux</strong> agissent dans tout le corps : chimiothérapie, "
                 "hormonothérapie, thérapie ciblée ou immunothérapie, selon le profil de la tumeur.</li>"
                 "</ul>"
                 "<p>L'ordre des traitements varie. Pour une petite tumeur, la chirurgie vient en général en premier. "
                 "Pour une tumeur plus volumineuse, HER2 positive ou triple négative, un traitement médical est souvent "
                 "proposé d'abord, pour réduire la tumeur et faciliter la chirurgie.</p>"
                 "<h3>Quand le cancer s'est étendu</h3>"
                 "<p>L'objectif est de contrôler la maladie le plus longtemps possible, en préservant votre qualité de vie. "
                 "Grâce aux progrès récents, le cancer du sein métastatique se soigne souvent comme une maladie chronique. "
                 "Les traitements médicaux sont choisis selon le profil de la tumeur. La radiothérapie peut soulager une "
                 "douleur ou traiter un petit nombre de lésions de façon très précise "
                 "(<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a>).</p>"),
                ("cta", {"titre": "Vous venez d'apprendre votre diagnostic ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous "
                                  "expliquer les options."}),
            ],
        },
        {
            "id": "quotidien",
            "titre": "Vos questions de tous les jours",
            "blocs": [
                ("acc", [
                    ("Vais-je perdre mon sein ?",
                     "Pas forcément. Dans de nombreux cas, une chirurgie qui conserve le sein est possible, suivie de "
                     "radiothérapie. Une reconstruction peut être proposée après une mastectomie."),
                    ("Vais-je perdre mes cheveux ?",
                     "Seulement si une chimiothérapie est prescrite, et pas avec toutes. La radiothérapie du sein ne fait "
                     "pas tomber les cheveux."),
                    ("Pourrai-je continuer à travailler ?",
                     "Souvent oui, en adaptant votre rythme. La fatigue varie selon le traitement et votre état général. "
                     "Voir aussi <a href=\"travailler-pendant-chimiotherapie-casablanca\">travailler pendant une "
                     "chimiothérapie</a>."),
                    ("Pourrai-je avoir des enfants après le traitement ?",
                     "Certains traitements peuvent réduire la fertilité. Si vous avez un projet de grossesse, parlez-en "
                     "avant de commencer : une préservation de la fertilité peut être organisée."),
                    ("Que dire à mes proches et à mes enfants ?",
                     "Il n'y a pas de bonne façon unique. Un accompagnement psychologique peut vous aider, vous et votre "
                     "entourage, à toutes les étapes."),
                ]),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Votre prise en charge avec le Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre "
                 "dossier, vous explique les options de traitement avec des mots simples et coordonne votre parcours avec "
                 "les autres médecins qui vous suivent (chirurgien, gynécologue, médecin traitant).</p>"
                 "<ul>"
                 "<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa "
                 "(Casablanca) et Hôpital Général de Casablanca (Sidi Bernoussi).</li>"
                 "<li><strong>Prise en charge :</strong> en tant qu'affection de longue durée (ALD), le cancer du sein est "
                 "couvert par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, après accord préalable. Le secrétariat "
                 "vous aide à préparer le dossier.</li>"
                 "<li><strong>À apporter :</strong> comptes-rendus de biopsie et de chirurgie si elle a eu lieu, "
                 "imageries (mammographie, échographie, IRM) sur CD ou clé USB, derniers bilans sanguins.</li>"
                 "</ul>"),
                ("avis", None),
            ],
        },
    ],
    "description": "Cancer du sein à Casablanca : comprendre le diagnostic, les examens et les traitements. "
                   "Prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
    "valide_le": ("novembre 2026", "2026-11-28"),
    "faq_titre": "Questions fréquentes",
    "faq": [
        ("Le cancer du sein est-il toujours grave ?",
         "Non. Sa gravité dépend du stade et du profil de la tumeur. Découvert tôt, il se guérit dans la grande majorité "
         "des cas. À un stade avancé, il peut souvent être contrôlé pendant de longues années."),
        ("Comment se déroule la radiothérapie du sein ?",
         "Les séances ont lieu du lundi au vendredi, pendant 3 à 5 semaines selon le protocole. Elles durent quelques "
         "minutes et sont indolores. Une rougeur de la peau peut apparaître en fin de traitement ; elle est passagère."),
        ("La radiothérapie fait-elle tomber les cheveux ?",
         "Non. La radiothérapie n'agit que sur la zone traitée. La perte de cheveux est liée à certaines chimiothérapies."),
        ("Que veut dire « HER2 positif » ?",
         "Cela signifie que la tumeur possède en grande quantité une protéine appelée HER2. Une thérapie ciblée, qui "
         "agit spécifiquement sur cette protéine, est alors ajoutée au traitement."),
        ("Peut-on jeûner pendant le Ramadan pendant le traitement ?",
         "Cela dépend du traitement et de votre état de santé. Pendant une radiothérapie seule, le jeûne est parfois "
         "possible. Pendant une chimiothérapie ou en cas de fatigue importante, il est en général déconseillé. "
         "Parlez-en avec votre médecin avant le Ramadan."),
        ("Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?",
         "Le cancer du sein est reconnu comme affection de longue durée (ALD). Après un accord préalable de votre "
         "organisme, une grande partie des soins est prise en charge. Le secrétariat vous aide à constituer le dossier."),
    ],
}
