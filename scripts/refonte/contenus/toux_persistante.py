# Page pilote — Modèle C (article pratique / symptôme)
CONTENT = {
    "fichier": "toux-persistante-cancer-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une toux qui dure est très rarement un cancer.</strong> Dans la grande majorité "
        "des cas, elle est due à une infection qui traîne, à un asthme, à un reflux, à une allergie ou à un médicament. "
        "En revanche, une toux de <strong>plus de 3 semaines</strong>, surtout chez un fumeur ou en présence de signes "
        "d'alerte, doit être vérifiée par un médecin.</p>"
    ),
    "sections": [
        {
            "id": "duree",
            "titre": "Toux aiguë, persistante ou chronique : quelle différence ?",
            "blocs": [
                ("table", (["Durée", "Causes habituelles", "Que faire ?"], [
                    ["Moins de 3 semaines (toux aiguë)", "Rhume, grippe, bronchite", "Elle guérit en général seule"],
                    ["De 3 à 8 semaines (toux persistante)", "Toux après une infection, sinusite, reflux",
                     "Consulter votre médecin"],
                    ["Plus de 8 semaines (toux chronique)", "Asthme, bronchite chronique du fumeur, reflux…",
                     "Un bilan est nécessaire"],
                ])),
            ],
        },
        {
            "id": "causes",
            "titre": "Les causes possibles d'une toux qui dure",
            "blocs": [
                ("html",
                 "<p>Les causes les plus fréquentes sont bénignes :</p>"
                 "<ul>"
                 "<li><strong>Une infection qui traîne</strong> : après un rhume ou une bronchite, la toux peut durer "
                 "plusieurs semaines.</li>"
                 "<li><strong>L'asthme</strong> : toux souvent sèche, la nuit ou à l'effort.</li>"
                 "<li><strong>Le reflux gastrique</strong> : toux sèche, surtout en position couchée, parfois avec des "
                 "brûlures.</li>"
                 "<li><strong>Le nez qui coule dans la gorge</strong> : rhinite allergique ou sinusite.</li>"
                 "<li><strong>Certains médicaments</strong>, notamment contre la tension artérielle.</li>"
                 "<li><strong>La bronchite chronique du fumeur.</strong></li>"
                 "</ul>"
                 "<p>Des causes plus sérieuses existent aussi : la <strong>tuberculose</strong>, encore présente au "
                 "Maroc (toux avec fièvre, sueurs la nuit et amaigrissement), une maladie du cœur, ou plus rarement un "
                 "<a href=\"cancer-poumon-casablanca\">cancer du poumon</a>, surtout chez les fumeurs et après 50 ans.</p>"),
            ],
        },
        {
            "id": "alerte",
            "titre": "Quand faut-il s'inquiéter ?",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Consultez rapidement si la toux s\'accompagne de :</strong><ul '
                 'style="margin:.5rem 0 0;">'
                 "<li>crachats avec du sang, même en petite quantité ;</li>"
                 "<li>essoufflement inhabituel ou qui s'aggrave ;</li>"
                 "<li>douleur dans la poitrine qui persiste ;</li>"
                 "<li>voix enrouée depuis plusieurs semaines ;</li>"
                 "<li>perte de poids sans raison, grande fatigue ;</li>"
                 "<li>fièvre ou sueurs la nuit qui durent.</li>"
                 "</ul></div>"
                 "<p>Chez un <strong>fumeur ou ancien fumeur</strong>, toute toux nouvelle de plus de 3 semaines, ou une "
                 "toux habituelle qui change, justifie aussi un avis médical.</p>"),
            ],
        },
        {
            "id": "bilan",
            "titre": "Que faire et quels examens ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Consultez votre médecin traitant ou un pneumologue</strong>, sans paniquer : il vous "
                 "examinera et cherchera la cause la plus probable.</li>"
                 "<li><strong>Une radiographie des poumons</strong> est souvent le premier examen. Attention : une radio "
                 "normale n'exclut pas toujours une petite lésion.</li>"
                 "<li><strong>Un scanner du thorax</strong> est demandé en cas de doute, de signes d'alerte ou de "
                 "tabagisme. C'est l'examen le plus précis.</li>"
                 "<li><strong>D'autres examens</strong> peuvent être utiles selon la situation : tests du souffle, "
                 "analyse des crachats, fibroscopie des bronches si une anomalie est vue au scanner.</li>"
                 "</ol>"
                 "<p>Si un cancer est suspecté ou confirmé, une consultation d'oncologie est organisée rapidement. "
                 "Pour en savoir plus : <a href=\"symptomes-cancer-poumon-casablanca\">symptômes du cancer du "
                 "poumon</a>.</p>"),
                ("cta", {"titre": "Un examen a montré une anomalie au poumon ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et "
                                  "organiser la suite du bilan."}),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer du "
                 "poumon est suspecté, elle peut vous aider à organiser le bilan, en lien avec votre pneumologue, puis "
                 "assurer le traitement si le diagnostic est confirmé.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
            ],
        },
    ],
    "description": "Toux qui dure plus de 3 semaines : est-ce un cancer ? Causes fréquentes, signes d'alerte et examens "
                   "utiles. Dr Rita Bentahila, oncologue à Casablanca.",
    "valide_le": ("novembre 2026", "2026-11-28"),
    "faq_titre": "Questions fréquentes sur la toux persistante",
    "faq": [
        ("À partir de quand une toux est-elle persistante ?",
         "On parle de toux persistante au-delà de 3 semaines, et de toux chronique au-delà de 8 semaines chez l'adulte. "
         "Avant 3 semaines, elle est presque toujours due à une infection banale."),
        ("Une toux qui dure est-elle forcément grave ?",
         "Non. La grande majorité des toux qui durent ont une cause bénigne : infection qui traîne, asthme, reflux, "
         "allergie ou médicament. Elles méritent néanmoins un avis médical pour trouver la cause et la traiter."),
        ("Toux sèche ou toux grasse : qu'est-ce que ça change ?",
         "La toux sèche évoque plutôt un asthme, un reflux ou un médicament. La toux grasse, avec des crachats, évoque "
         "plutôt une bronchite. Des crachats contenant du sang doivent toujours faire consulter rapidement."),
        ("Une radio des poumons normale suffit-elle à me rassurer ?",
         "Pas toujours. Une radio normale est rassurante, mais elle peut manquer une petite lésion. En cas de signes "
         "d'alerte ou de tabagisme, votre médecin peut demander un scanner du thorax."),
        ("Quel médecin consulter pour une toux qui dure ?",
         "Commencez par votre médecin traitant ou un pneumologue. Un oncologue intervient seulement si un cancer est "
         "suspecté ou confirmé."),
    ],
    "sources": [
        "<strong>Société de Pneumologie de Langue Française (SPLF)</strong> — Recommandations pour la prise en charge de la toux chronique de l'adulte.",
        "<strong>European Respiratory Society (ERS)</strong> — Guidelines on the diagnosis and treatment of chronic "
        "cough in adults.",
        "<strong>NICE</strong> — Suspected cancer: recognition and referral (signes d'alerte du cancer du poumon).",
    ],
}
