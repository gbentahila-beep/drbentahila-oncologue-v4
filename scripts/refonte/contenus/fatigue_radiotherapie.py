# Modèle C — article.
H1_ANCIEN = "<h1 class=pg-h1>Fatigue pendant la radiothérapie : conseils pratiques pour les patients au Maroc"
H1_NOUVEAU = "<h1 class=pg-h1>Fatigue pendant la radiothérapie : pourquoi et comment la gérer"

CONTENT = {
    "fichier": "fatigue-radiotherapie-conseils-casablanca.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Fatigue pendant la radiothérapie : causes et conseils | Dr Rita Bentahila",
    "headline": "Fatigue pendant la radiothérapie : pourquoi et comment la gérer",
    "fil": "Fatigue pendant la radiothérapie",
    "remplacements": [(H1_ANCIEN, H1_NOUVEAU)],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>La fatigue est l'effet le plus fréquent de la radiothérapie, et elle est "
        "normale.</strong> Elle s'installe progressivement, est plus marquée en fin de traitement puis diminue dans les "
        "semaines qui suivent. Le moyen le plus efficace pour la réduire est, paradoxalement, de "
        "<strong>bouger un peu chaque jour</strong>.</p>"
    ),
    "sections": [
        {
            "id": "pourquoi",
            "titre": "Pourquoi la radiothérapie fatigue-t-elle ?",
            "blocs": [
                ("html",
                 "<p>Plusieurs causes s'additionnent :</p>"
                 "<ul>"
                 "<li>le corps dépense de l'énergie pour réparer les tissus sains touchés par les rayons ;</li>"
                 "<li>les déplacements quotidiens pour les séances ;</li>"
                 "<li>le stress et l'inquiétude liés à la maladie ;</li>"
                 "<li>les autres traitements (chirurgie récente, chimiothérapie, hormonothérapie) ;</li>"
                 "<li>parfois un manque de globules rouges (anémie), un mauvais sommeil, une douleur ou une alimentation "
                 "difficile.</li>"
                 "</ul>"
                 "<p>Certaines de ces causes se traitent : parlez de votre fatigue en consultation.</p>"),
            ],
        },
        {
            "id": "conseils",
            "titre": "Les conseils qui aident vraiment",
            "blocs": [
                ("acc", [
                    {"q": "Bouger chaque jour",
                     "a": "Une marche de 20 à 30 minutes à votre rythme, de la gymnastique douce ou des étirements. "
                          "L'activité physique réduit la fatigue, améliore le sommeil et le moral. Évitez seulement les "
                          "efforts violents."},
                    {"q": "Bien manger et boire",
                     "a": "Des repas plus petits et plus fréquents, des protéines à chaque repas (poulet, poisson, œufs, "
                          "lentilles, laitages) et environ 1,5 litre de boisson par jour. Les conseils sont adaptés à la "
                          "zone traitée : voir <a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant "
                          "la radiothérapie</a>."},
                    {"q": "Mieux dormir",
                     "a": "Des horaires réguliers, une courte sieste de 20 à 30 minutes en début d'après-midi si "
                          "besoin, pas d'écran ni de café le soir, une chambre fraîche et calme. Ne prenez pas de "
                          "somnifère sans avis médical."},
                    {"q": "Organiser son quotidien",
                     "a": "Prévoyez les tâches importantes aux moments où vous êtes en forme, acceptez l'aide de vos "
                          "proches et organisez les trajets vers les séances. Si vous travaillez, des aménagements sont "
                          "souvent possibles : voir <a href=\"travailler-pendant-radiotherapie-casablanca\">travailler "
                          "pendant la radiothérapie</a>."},
                    {"q": "Prendre soin du moral",
                     "a": "L'anxiété fatigue aussi. Parler à un psychologue, pratiquer la relaxation ou la respiration "
                          "profonde peut aider. Votre médecin peut vous orienter."},
                ]),
            ],
        },
        {
            "id": "apres",
            "titre": "Combien de temps dure la fatigue après le traitement ?",
            "blocs": [
                ("table", (["Après la fin de la radiothérapie", "En général"], [
                    ["2 à 4 semaines", "L'énergie revient nettement"],
                    ["2 à 3 mois", "Retour proche de la normale pour la plupart des patients"],
                    ["Plus longtemps", "Possible après plusieurs traitements, une zone étendue ou chez les personnes "
                     "âgées"],
                ])),
            ],
        },
        {
            "id": "alerte",
            "titre": "Quand en parler sans attendre ?",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Signalez rapidement :</strong><ul style="margin:.5rem 0 0;">'
                 "<li>une fatigue qui vous empêche de vous lever ou de faire votre toilette ;</li>"
                 "<li>un essoufflement au moindre effort, des palpitations ;</li>"
                 "<li>une fièvre ;</li>"
                 "<li>une perte de poids ou une difficulté importante à manger ;</li>"
                 "<li>une tristesse permanente ou une perte d'envie.</li>"
                 "</ul></div>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pendant la "
                 "radiothérapie, elle évalue votre fatigue à chaque consultation, recherche une cause qui se traite "
                 "(anémie, douleur, mauvais sommeil, alimentation) et vous oriente si besoin vers un diététicien, un "
                 "kinésithérapeute ou un psychologue.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "La fatigue vous pèse ?",
                         "texte": "Parlez-en au Dr Rita Bentahila : des solutions existent."}),
            ],
        },
    ],
    "description": "Fatigue pendant la radiothérapie : pourquoi elle apparaît, conseils pour la réduire (activité, "
                   "alimentation, sommeil) et durée. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur la fatigue pendant la radiothérapie",
    "faq": [
        ("Est-il normal d'être fatigué pendant la radiothérapie ?",
         "Oui. C'est l'effet le plus fréquent. Elle augmente progressivement et est plus marquée en fin de traitement."),
        ("Faut-il se reposer ou bouger ?",
         "Les deux : de courtes siestes si besoin, mais aussi une activité physique douce chaque jour, qui est le moyen "
         "le plus efficace de réduire la fatigue."),
        ("Combien de temps dure la fatigue après la radiothérapie ?",
         "Elle diminue en quelques semaines. La plupart des patients retrouvent une énergie proche de la normale en 2 "
         "à 3 mois."),
        ("Peut-on prendre des vitamines contre la fatigue ?",
         "Ne prenez pas de complément sans en parler à votre médecin. Une alimentation variée suffit le plus souvent ; "
         "un manque précis (fer par exemple) se traite s'il est démontré."),
        ("La fatigue veut-elle dire que le traitement ne marche pas ?",
         "Non. La fatigue est liée au traitement lui-même et ne dit rien de son efficacité."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Fatigue et cancer.",
        "<strong>NCCN</strong> — Guidelines for patients : Cancer-related fatigue.",
        "<strong>ESMO</strong> — Clinical practice guidelines : cancer-related fatigue.",
    ],
}
