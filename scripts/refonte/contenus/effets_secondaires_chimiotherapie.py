# Modèle C — article.
H1_ANCIEN = "<h1 class=pg-h1>Effets secondaires de la chimiothérapie : tout savoir au Maroc"
H1_NOUVEAU = "<h1 class=pg-h1>Effets secondaires de la chimiothérapie : les reconnaître et les soulager"

CONTENT = {
    "fichier": "effets-secondaires-chimiotherapie-casablanca.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Effets secondaires de la chimiothérapie : nausées, fatigue, cheveux | Dr Rita Bentahila",
    "remplacements": [(H1_ANCIEN, H1_NOUVEAU)],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Les effets secondaires de la chimiothérapie sont fréquents, mais le plus souvent "
        "passagers et bien soulagés.</strong> Les plus courants sont la fatigue, les nausées, la chute des cheveux et la "
        "baisse des globules. Ils dépendent des médicaments utilisés et varient d'une personne à l'autre. Une "
        "<strong>fièvre à 38 °C ou plus</strong> pendant le traitement doit toujours faire appeler rapidement.</p>"
    ),
    "sections": [
        {
            "id": "frequents",
            "titre": "Les effets les plus fréquents et ce qui aide",
            "blocs": [
                ("table", (["Effet", "Ce qui aide"], [
                    ["Fatigue", "Marche quotidienne, activité physique douce, sommeil régulier, courtes siestes"],
                    ["Nausées, vomissements", "Médicaments préventifs donnés avant et après la cure, petits repas "
                     "fréquents, éviter les odeurs fortes"],
                    ["Chute des cheveux", "Selon les médicaments ; couper court avant, foulard ou perruque ; les cheveux "
                     "repoussent en quelques mois"],
                    ["Baisse des globules blancs", "Prise de sang avant chaque cure, hygiène des mains, parfois une "
                     "injection pour aider la moelle"],
                    ["Aphtes, bouche irritée", "Brosse à dents souple, bains de bouche au bicarbonate, éviter les "
                     "aliments épicés ou acides"],
                    ["Diarrhée ou constipation", "Boire suffisamment, alimentation adaptée, médicament si besoin"],
                    ["Fourmillements des mains et des pieds", "À signaler : la dose peut être adaptée"],
                    ["Peau sèche, ongles fragiles", "Crème hydratante, protection solaire, gants pour le ménage"],
                ])),
                ("html",
                 "<p>Tous ces effets n'arrivent pas chez tout le monde. Votre médecin vous dit à l'avance lesquels sont "
                 "possibles avec votre traitement. La plupart disparaissent dans les semaines qui suivent la fin de la "
                 "chimiothérapie.</p>"
                 "<p>Si vous êtes jeune et souhaitez avoir des enfants, parlez-en <strong>avant</strong> de commencer : "
                 "la chimiothérapie peut affecter la fertilité, et des solutions de préservation existent.</p>"),
            ],
        },
        {
            "id": "alerte",
            "titre": "Quand appeler sans attendre ?",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Contactez rapidement le secrétariat ou rendez-vous aux urgences en cas de '
                 ':</strong><ul style="margin:.5rem 0 0;">'
                 "<li>fièvre à 38 °C ou plus, ou frissons ;</li>"
                 "<li>saignement inhabituel (nez, gencives, urines, selles) ou bleus sans raison ;</li>"
                 "<li>diarrhée importante ou vomissements qui empêchent de boire ;</li>"
                 "<li>essoufflement, douleur dans la poitrine ou palpitations ;</li>"
                 "<li>éruption étendue ou gonflement du visage ;</li>"
                 "<li>confusion ou somnolence inhabituelle.</li>"
                 "</ul></div>"
                 "<p>La fièvre est le signe le plus important : quand les globules blancs sont bas, une infection peut "
                 "s'aggraver vite. En dehors de ces situations, notez les effets gênants et signalez-les à la "
                 "consultation suivante.</p>"),
            ],
        },
        {
            "id": "quotidien",
            "titre": "Au quotidien pendant la chimiothérapie",
            "blocs": [
                ("acc", [
                    {"q": "Que manger ?",
                     "a": "Une alimentation variée et riche en protéines (viande, poisson, œufs, légumineuses), en petits "
                          "repas si vous avez des nausées. Buvez régulièrement. Quand les globules blancs sont bas, évitez "
                          "les aliments crus à risque : œufs crus, fromages au lait cru, viande ou poisson cru. Voir "
                          "aussi <a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant les "
                          "traitements</a>."},
                    {"q": "Puis-je continuer à bouger ?",
                     "a": "Oui, c'est même recommandé : une activité physique douce et régulière est l'un des moyens les "
                          "plus efficaces contre la fatigue."},
                    {"q": "Puis-je travailler ?",
                     "a": "Souvent, avec des aménagements selon votre fatigue et votre métier. Voir "
                          "<a href=\"travailler-pendant-chimiotherapie-casablanca\">travailler pendant la "
                          "chimiothérapie</a>."},
                    {"q": "Et les autres médicaments ?",
                     "a": "Signalez tout médicament, complément alimentaire ou plante que vous prenez : certains peuvent "
                          "interagir avec le traitement."},
                ]),
            ],
        },
        {
            "id": "autres",
            "titre": "Et les autres traitements médicaux ?",
            "blocs": [
                ("html",
                 "<p>L'<a href=\"immunotherapie-casablanca\">immunothérapie</a>, les "
                 "<a href=\"therapies-ciblees-casablanca\">thérapies ciblées</a> et l'"
                 "<a href=\"hormonotherapie-casablanca\">hormonothérapie</a> ne sont pas des chimiothérapies : leurs "
                 "effets secondaires sont différents. Chacune de ces pages les détaille.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous "
                 "explique avant le début les effets possibles de votre traitement, prescrit les médicaments qui les "
                 "préviennent, vous voit avant chaque cure et adapte le traitement si besoin.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un effet secondaire vous inquiète ?",
                         "texte": "Le secrétariat du Dr Rita Bentahila organise un avis rapide."}),
            ],
        },
    ],
    "description": "Effets secondaires de la chimiothérapie : fatigue, nausées, cheveux, globules. Ce qui aide et "
                   "quand appeler. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur les effets secondaires de la chimiothérapie",
    "faq": [
        ("Quels sont les effets secondaires les plus fréquents ?",
         "La fatigue, les nausées, la chute des cheveux et la baisse des globules. Ils dépendent des médicaments et "
         "varient d'une personne à l'autre."),
        ("Va-t-on forcément vomir ?",
         "Non. Des médicaments préventifs sont donnés avant et après chaque cure, et la plupart des patients vomissent "
         "peu ou pas du tout."),
        ("Les cheveux tombent-ils toujours ?",
         "Non, cela dépend des médicaments. Quand ils tombent, c'est en général quelques semaines après la première "
         "cure, et ils repoussent quelques mois après la fin."),
        ("Pourquoi une prise de sang avant chaque cure ?",
         "Pour vérifier que les globules sont remontés. S'ils sont trop bas, la cure peut être décalée ou adaptée."),
        ("Que faire en cas de fièvre ?",
         "Une fièvre à 38 °C ou plus pendant une chimiothérapie doit faire appeler rapidement le secrétariat ou aller "
         "aux urgences."),
        ("Les effets durent-ils après la fin du traitement ?",
         "La plupart disparaissent en quelques semaines. Certains, comme la fatigue ou les fourmillements, peuvent "
         "durer plus longtemps et sont suivis en consultation."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Comprendre la chimiothérapie.",
        "<strong>ESMO</strong> — Guides pour les patients : effets secondaires des traitements.",
        "<strong>MASCC / ESMO</strong> — Recommandations sur la prévention des nausées et vomissements.",
    ],
}
