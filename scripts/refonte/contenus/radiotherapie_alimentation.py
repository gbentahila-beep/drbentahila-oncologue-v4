# Modèle C — article pratique
CONTENT = {
    "fichier": "radiotherapie-alimentation-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Bien manger fait partie du traitement.</strong> Pendant une radiothérapie, "
        "l'objectif principal est de <strong>ne pas perdre de poids</strong> : cela aide à garder de l'énergie, à "
        "cicatriser et à aller au bout du traitement sans interruption. Les conseils varient selon la zone traitée. "
        "Signalez toute perte de poids à votre médecin.</p>"
    ),
    "sections": [
        {
            "id": "generaux",
            "titre": "Les conseils pour tous",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Fractionnez les repas</strong> : 5 ou 6 petites prises par jour plutôt que 3 gros "
                 "repas, surtout si l'appétit diminue.</li>"
                 "<li><strong>Mettez des protéines à chaque repas</strong> : œufs, poisson, poulet, fromage, yaourt, "
                 "lentilles, pois chiches.</li>"
                 "<li><strong>Enrichissez vos plats</strong> : un filet d'huile d'olive, du fromage râpé, des amandes "
                 "apportent de l'énergie sans augmenter le volume.</li>"
                 "<li><strong>Buvez 1,5 à 2 litres par jour</strong>, de préférence entre les repas : eau, tisanes, "
                 "bouillons.</li>"
                 "<li><strong>Pesez-vous une fois par semaine</strong>, le matin, sur la même balance.</li>"
                 "</ul>"
                 "<p>Si vous n'arrivez pas à manger suffisamment pendant plusieurs jours, parlez-en sans attendre : un "
                 "avis diététique ou des compléments nutritionnels peuvent vous être proposés.</p>"),
            ],
        },
        {
            "id": "zones",
            "titre": "Selon la zone traitée",
            "blocs": [
                ("table", (["Zone traitée", "Ce qui peut gêner", "Ce qui aide"], [
                    ["Gorge, bouche (ORL)", "Douleurs pour avaler, bouche sèche, goût modifié",
                     "Aliments mous ou mixés, tièdes, peu acides et peu épicés ; boire souvent"],
                    ["Sein", "Peu d'effet sur la digestion", "Alimentation équilibrée habituelle"],
                    ["Ventre (estomac, foie, pancréas)", "Nausées, perte d'appétit",
                     "Petits repas, aliments froids ou tièdes, peu gras et peu odorants"],
                    ["Bassin (prostate, utérus, rectum, vessie)", "Diarrhées, ballonnements en fin de traitement",
                     "Moins de fibres pendant le traitement : riz, pâtes, banane, compote ; boire beaucoup"],
                    ["Thorax, poumon", "Gêne pour avaler à mi-traitement",
                     "Aliments mous et tièdes ; éviter les boissons gazeuses"],
                    ["Cerveau", "Fatigue qui coupe l'appétit", "Repas simples et fractionnés"],
                ])),
            ],
        },
        {
            "id": "effets",
            "titre": "Quand manger devient difficile",
            "blocs": [
                ("acc", [
                    ("J'ai des nausées",
                     "Préférez les aliments froids ou tièdes et peu odorants (riz, pâtes, pommes de terre, yaourt, "
                     "compote). Évitez les fritures et les plats épicés. Si les nausées persistent, un médicament peut "
                     "être prescrit."),
                    ("Je n'ai plus d'appétit",
                     "Mangez à heures fixes, même sans faim, en petites portions. Gardez des collations à portée de "
                     "main (yaourts, fruits secs, fromage)."),
                    ("Les aliments ont un goût bizarre",
                     "C'est fréquent, surtout lors d'un traitement de la gorge. Rincez-vous la bouche avant les repas, "
                     "essayez des couverts en plastique et des saveurs douces (citron, menthe, herbes). Le goût revient "
                     "après le traitement."),
                    ("J'ai la diarrhée",
                     "Réduisez les fibres (légumes crus, légumineuses, fruits avec la peau) et buvez beaucoup. Au-delà "
                     "de 4 selles liquides par jour, prévenez votre médecin."),
                    ("J'ai la bouche sèche",
                     "Buvez par petites gorgées tout au long de la journée et évitez l'alcool et le tabac. Des produits "
                     "pour humidifier la bouche peuvent être prescrits."),
                ]),
            ],
        },
        {
            "id": "eviter",
            "titre": "À éviter pendant le traitement",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>L'alcool et le tabac</strong> : ils irritent les muqueuses et ralentissent la "
                 "cicatrisation.</li>"
                 "<li><strong>Les compléments alimentaires non prescrits</strong> : certains, à forte dose, peuvent "
                 "gêner l'action de la radiothérapie. Demandez toujours l'avis de votre médecin.</li>"
                 "<li><strong>Les régimes « anti-cancer »</strong> (jeûne, régimes très restrictifs) : aucun n'a "
                 "prouvé de bénéfice et ils peuvent faire perdre du poids.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "apres",
            "titre": "Après la radiothérapie",
            "blocs": [
                ("html",
                 "<p>Les muqueuses mettent plusieurs semaines à cicatriser. Réintroduisez progressivement les fibres, "
                 "les épices et les aliments crus, selon votre confort. À long terme, une alimentation de type "
                 "méditerranéen (légumes, fruits, poisson, huile d'olive, légumineuses) et une activité physique "
                 "régulière, comme la marche, sont recommandées.</p>"),
                ("cta", {"titre": "Une question sur votre traitement ?",
                         "texte": "Le Dr Rita Bentahila vous reçoit en consultation à Casablanca."}),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pendant la "
                 "radiothérapie, elle surveille votre poids et votre état général, traite les effets digestifs et vous "
                 "oriente vers une diététicienne si besoin.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi).</p>"),
            ],
        },
    ],
    "description": "Que manger pendant et après une radiothérapie ? Conseils simples selon la zone traitée, nausées, "
                   "perte d'appétit. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur l'alimentation",
    "faq": [
        ("Pourquoi faut-il éviter de perdre du poids pendant la radiothérapie ?",
         "Une perte de poids fragilise l'organisme, ralentit la cicatrisation et peut obliger à interrompre le "
         "traitement. C'est pourquoi votre poids est surveillé à chaque consultation."),
        ("Que manger après une séance de radiothérapie ?",
         "Des repas légers et fractionnés, riches en protéines. En cas de nausées, préférez des aliments froids ou "
         "tièdes et peu odorants."),
        ("Que manger pendant une radiothérapie de la gorge ?",
         "Des aliments mous ou mixés, tièdes, peu acides et peu épicés : purées, soupes enrichies, yaourts, compotes. "
         "Un suivi diététique dès le début est très utile."),
        ("Que manger pendant une radiothérapie du bassin (prostate, utérus, rectum) ?",
         "Pendant le traitement, réduisez les fibres (légumes crus, légumineuses) et privilégiez le riz, les pâtes, la "
         "banane et la compote. Buvez beaucoup. Les fibres se réintroduisent ensuite progressivement."),
        ("Faut-il prendre des vitamines ou des compléments ?",
         "Pas sans avis médical : certains compléments à forte dose peuvent gêner la radiothérapie. Si vous mangez peu, "
         "votre médecin peut prescrire des compléments nutritionnels adaptés."),
        ("Peut-on jeûner pendant le Ramadan pendant une radiothérapie ?",
         "Cela dépend de la zone traitée, des autres traitements et de votre état général. Parlez-en à votre médecin "
         "avant le Ramadan : dans certains cas, le jeûne est déconseillé."),
    ],
    "sources": [
        "<strong>ESPEN</strong> (European Society for Clinical Nutrition and Metabolism) — Guidelines on nutrition in "
        "cancer patients.",
        "<strong>Institut National du Cancer (INCa)</strong> — Nutrition et cancer : conseils pendant les traitements.",
    ],
}
