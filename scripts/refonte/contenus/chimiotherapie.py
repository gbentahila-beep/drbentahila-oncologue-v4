# Page pilote — Modèle B (traitement)
CONTENT = {
    "fichier": "chimiotherapie-casablanca.html",
    "sommaire": [
        ("comment", "Comment ça marche"),
        ("pourquoi", "Pour quels cancers"),
        ("deroulement", "Déroulement"),
        ("effets", "Effets secondaires"),
        ("prise-en-charge", "Prise en charge"),
        ("faq", "FAQ"),
    ],
    "essentiel_titre": "L'essentiel en 30 secondes",
    "essentiel": [
        "<strong>Qu'est-ce que c'est ?</strong> Un traitement par médicaments qui agit dans tout le corps pour détruire "
        "les cellules cancéreuses ou freiner leur développement.",
        "<strong>Comment ça se passe ?</strong> Le plus souvent en hôpital de jour, par perfusion ou en comprimés, avec "
        "des périodes de repos entre les séances. Vous rentrez chez vous le jour même.",
        "<strong>Les effets secondaires ?</strong> Ils dépendent du traitement et varient d'une personne à l'autre. "
        "La plupart sont prévenus et bien contrôlés aujourd'hui.",
        "<strong>Une règle à retenir :</strong> sous chimiothérapie, toute fièvre à 38 °C ou plus est une urgence.",
        "<strong>Est-ce pris en charge ?</strong> Oui. Le cancer est une affection de longue durée (ALD) : AMO, CNSS, "
        "CNOPS et mutuelles couvrent une grande partie des soins.",
    ],
    "sections": [
        {
            "id": "comment",
            "titre": "Comment fonctionne la chimiothérapie",
            "blocs": [
                ("html",
                 "<p>La chimiothérapie utilise des médicaments qui s'attaquent aux cellules qui se multiplient vite, "
                 "comme les cellules cancéreuses. Elle circule dans le sang et agit dans tout le corps : on parle de "
                 "traitement « général ».</p>"
                 "<p>Certaines cellules saines se renouvellent aussi rapidement : celles des cheveux, de la bouche, de "
                 "l'intestin et de la moelle osseuse (qui fabrique les globules). C'est ce qui explique la plupart des "
                 "effets secondaires. Ils sont temporaires et s'atténuent après le traitement.</p>"
                 "<h3>Par cycles</h3>"
                 "<p>Le traitement est donné par <strong>cycles</strong> : une séance, puis une période de repos de "
                 "quelques jours à quelques semaines, pour laisser les cellules saines récupérer. Le nombre de cycles "
                 "dépend du cancer et de votre situation.</p>"
                 "<h3>Perfusion ou comprimés</h3>"
                 "<p>La chimiothérapie se donne le plus souvent par perfusion. Pour protéger les veines des bras, un petit "
                 "boîtier peut être placé sous la peau, sous la clavicule : la <strong>chambre implantable</strong>. Il "
                 "est posé sous anesthésie locale et retiré à la fin du traitement. Certaines chimiothérapies se "
                 "prennent en comprimés, à la maison.</p>"),
            ],
        },
        {
            "id": "pourquoi",
            "titre": "Pour quels cancers et à quel moment",
            "blocs": [
                ("html",
                 "<p>La chimiothérapie est utilisée dans de nombreux cancers (sein, côlon, poumon, ORL, col de l'utérus, "
                 "ovaire…). Selon la situation, elle peut être donnée :</p>"),
                ("table", (["Moment", "Objectif"], [
                    ["Avant la chirurgie", "Réduire la taille de la tumeur pour faciliter l'opération"],
                    ["Après la chirurgie", "Diminuer le risque que la maladie revienne"],
                    ["En même temps que la radiothérapie", "Rendre la radiothérapie plus efficace"],
                    ["Quand le cancer s'est étendu", "Contrôler la maladie et préserver la qualité de vie"],
                ])),
                ("html",
                 "<p>Elle peut être associée à d'autres traitements médicaux : "
                 "<a href=\"immunotherapie-casablanca\">immunothérapie</a>, "
                 "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> ou "
                 "<a href=\"hormonotherapie-casablanca\">hormonothérapie</a>. Le choix dépend du type de cancer, de son "
                 "stade et de votre état de santé. Il vous est expliqué en consultation.</p>"),
            ],
        },
        {
            "id": "deroulement",
            "titre": "Le déroulement, étape par étape",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Avant de commencer</strong> : prise de sang, parfois examen du cœur, contrôle dentaire. "
                 "Si vous êtes jeune, une <strong>préservation de la fertilité</strong> peut être proposée : il faut en "
                 "parler dès le début, avant le premier cycle.</li>"
                 "<li><strong>Le jour de la séance</strong> : vous venez en hôpital de jour. Une prise de sang récente est "
                 "vérifiée, des médicaments contre les nausées sont donnés, puis la perfusion est faite. Elle dure de "
                 "quelques minutes à quelques heures. Vous rentrez chez vous le soir.</li>"
                 "<li><strong>Entre deux séances</strong> : une prise de sang contrôle vos globules. Si nécessaire, la "
                 "séance suivante est décalée de quelques jours ou la dose est adaptée, pour votre sécurité.</li>"
                 "<li><strong>À la fin du traitement</strong> : des examens font le point sur l'efficacité et la suite "
                 "du parcours (chirurgie, radiothérapie ou surveillance).</li>"
                 "</ol>"),
                ("cta", {"titre": "Une chimiothérapie vous a été proposée ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous "
                                  "expliquer chaque étape."}),
            ],
        },
        {
            "id": "effets",
            "titre": "Les effets secondaires et comment les gérer",
            "blocs": [
                ("html",
                 '<div style="background:#fdecec;border-left:4px solid #c0392b;padding:.9rem 1.1rem;margin:1rem 0 1.2rem;'
                 'border-radius:6px;"><strong>Urgence : fièvre à 38 °C ou plus.</strong> La chimiothérapie peut faire '
                 "baisser les globules blancs, qui protègent contre les infections. En cas de fièvre, contactez votre "
                 "équipe ou rendez-vous aux urgences sans attendre.</div>"),
                ("table", (["Effet", "Ce qui aide"], [
                    ["Fatigue (le plus fréquent)", "Rythme adapté, sommeil, activité physique douce et régulière"],
                    ["Nausées", "Médicaments donnés avant chaque séance et à la maison ; petits repas fractionnés"],
                    ["Chute des cheveux (selon le traitement)", "Elle est presque toujours réversible ; perruque ou foulard en attendant"],
                    ["Bouche douloureuse (mucite)", "Hygiène de la bouche, bains de bouche prescrits, aliments tièdes et doux"],
                    ["Baisse des globules", "Prises de sang régulières, précautions contre les infections"],
                    ["Fourmillements des mains et des pieds", "À signaler rapidement : le traitement peut être adapté"],
                ])),
                ("html",
                 "<p>Vous ne ressentirez pas forcément tous ces effets. Un accompagnement peut être proposé tout au long "
                 "du traitement : nutrition, soutien psychologique, prise en charge de la douleur, activité physique "
                 "adaptée. Pour plus de détails : <a href=\"effets-secondaires-chimiotherapie-casablanca\">effets "
                 "secondaires de la chimiothérapie</a>.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Votre prise en charge avec le Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et "
                 "suit les traitements médicaux du cancer, dont la chimiothérapie, et coordonne votre parcours avec les "
                 "autres médecins qui vous suivent. Lorsque chimiothérapie et radiothérapie sont associées, elle organise "
                 "les deux traitements ensemble.</p>"
                 "<ul>"
                 "<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa "
                 "(Casablanca) et Hôpital Général de Casablanca (Sidi Bernoussi).</li>"
                 "<li><strong>Prise en charge :</strong> le cancer est reconnu comme affection de longue durée (ALD). "
                 "L'AMO, la CNSS, la CNOPS et la plupart des mutuelles couvrent une grande partie des soins, après accord "
                 "préalable. Voir <a href=\"prix-chimiotherapie-casablanca-maroc\">la prise en charge de la "
                 "chimiothérapie</a>.</li>"
                 "<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération, imageries sur CD ou clé USB, "
                 "derniers bilans sanguins.</li>"
                 "</ul>"),
                ("avis", None),
            ],
        },
    ],
    "description": "Chimiothérapie à Casablanca : comment elle fonctionne, déroulement des séances, effets secondaires "
                   "et prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
    "valide_le": ("novembre 2026", "2026-11-28"),
    "faq_titre": "Questions fréquentes",
    "faq": [
        ("Comment se déroule une séance de chimiothérapie ?",
         "Le plus souvent en hôpital de jour. Après une vérification de la prise de sang et des médicaments contre les "
         "nausées, la perfusion dure de quelques minutes à quelques heures. Vous rentrez chez vous le jour même."),
        ("Vais-je perdre mes cheveux ?",
         "Pas forcément : cela dépend des médicaments utilisés. Quand la chute survient, elle est presque toujours "
         "réversible à la fin du traitement."),
        ("Que faire en cas de fièvre ?",
         "Toute fièvre à 38 °C ou plus pendant une chimiothérapie est une urgence. Contactez votre équipe ou rendez-vous "
         "immédiatement aux urgences."),
        ("Pourrai-je avoir des enfants après ?",
         "La chimiothérapie peut réduire la fertilité. Si vous avez un projet de grossesse, parlez-en dès la première "
         "consultation : une préservation de la fertilité peut être organisée avant le début du traitement."),
        ("Pourrai-je continuer à travailler ?",
         "C'est souvent possible en adaptant votre rythme, surtout entre les séances. La fatigue est l'effet le plus "
         "gênant. Un arrêt de travail peut être prescrit si besoin."),
        ("Qu'est-ce qu'une chambre implantable ?",
         "Un petit boîtier placé sous la peau et relié à une veine. Il évite de piquer les veines des bras à chaque "
         "séance. Il est posé sous anesthésie locale et retiré à la fin du traitement."),
    ],
}
