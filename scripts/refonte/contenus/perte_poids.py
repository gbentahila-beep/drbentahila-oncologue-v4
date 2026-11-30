# Modèle C — article symptôme.
CONTENT = {
    "fichier": "perte-poids-cancer-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Perte de poids inexpliquée",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une perte de poids sans régime a souvent une cause bénigne</strong> (stress, "
        "thyroïde, diabète, problème digestif, infection), mais elle peut aussi révéler un cancer. Perdre plus de "
        "<strong>5 % de son poids en quelques mois sans le vouloir</strong>, soit environ 3 à 4 kg pour une personne de "
        "70 kg, doit faire consulter votre médecin.</p>"
    ),
    "sections": [
        {
            "id": "quand",
            "titre": "Quand faut-il consulter ?",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Consultez si la perte de poids :</strong><ul style="margin:.5rem 0 0;">'
                 "<li>survient sans régime ni changement de vos habitudes ;</li>"
                 "<li>dépasse 5 % de votre poids en quelques mois, ou continue ;</li>"
                 "<li>s'accompagne de fatigue, de fièvre, de sueurs la nuit, de douleurs, de troubles digestifs, d'un "
                 "ganglion ou d'un saignement inhabituel.</li>"
                 "</ul></div>"),
            ],
        },
        {
            "id": "causes",
            "titre": "Les causes possibles",
            "blocs": [
                ("table", (["Cause", "Exemples"], [
                    ["Hormonale", "Thyroïde trop active, diabète déséquilibré"],
                    ["Digestive", "Ulcère, maladie inflammatoire de l'intestin, intolérance au gluten"],
                    ["Infectieuse", "Tuberculose, parasites, autres infections chroniques"],
                    ["Psychologique", "Stress, dépression, anxiété"],
                    ["Médicaments", "Certains traitements diminuent l'appétit"],
                    ["Maladie d'un organe", "Cœur, reins, foie"],
                    ["Cancer", "Estomac, pancréas, œsophage, côlon, foie, poumon, lymphome, ovaire…"],
                ])),
            ],
        },
        {
            "id": "cancer",
            "titre": "Pourquoi un cancer fait-il maigrir ?",
            "blocs": [
                ("html",
                 "<p>Un cancer peut faire perdre du poids parce qu'il gêne l'alimentation (difficulté à avaler, "
                 "estomac vite plein), parce qu'il perturbe la digestion, ou parce qu'il provoque une inflammation qui "
                 "fait fondre les muscles, même quand on mange normalement.</p>"
                 "<p>Pendant les traitements, garder son poids est important : cela aide à mieux les supporter. Voir "
                 "<a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant les traitements</a>.</p>"),
            ],
        },
        {
            "id": "bilan",
            "titre": "Quel bilan ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Une consultation chez votre médecin</strong>, avec un examen complet et la courbe de votre "
                 "poids.</li>"
                 "<li><strong>Une prise de sang</strong> : globules, sucre, thyroïde, inflammation, foie, reins.</li>"
                 "<li><strong>Selon les signes</strong> : échographie ou scanner, fibroscopie de l'estomac, coloscopie, "
                 "radiographie ou scanner du thorax.</li>"
                 "</ol>"
                 "<p>Voir aussi <a href=\"ganglion-gonfle-cancer-casablanca\">ganglion gonflé</a> et "
                 "<a href=\"essoufflement-fatigue-cancer-casablanca\">fatigue inexpliquée</a>.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si le bilan "
                 "oriente vers un cancer, elle peut organiser la suite des examens avec votre médecin, puis assurer le "
                 "traitement. Pendant les traitements, elle veille à votre poids et à votre alimentation, avec l'aide "
                 "d'un diététicien si besoin.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un examen a montré une anomalie ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Perte de poids sans régime : quand consulter, causes fréquentes, lien avec le cancer et examens "
                   "utiles. Dr Rita Bentahila, oncologue à Casablanca.",
    "faq_titre": "Questions fréquentes sur la perte de poids inexpliquée",
    "faq": [
        ("À partir de combien de kilos faut-il s'inquiéter ?",
         "Une perte de plus de 5 % du poids en quelques mois sans le vouloir, soit 3 à 4 kg pour 70 kg, doit faire "
         "consulter."),
        ("Maigrir sans raison, est-ce forcément un cancer ?",
         "Non. Les causes les plus fréquentes sont le stress, la thyroïde, le diabète, un problème digestif ou une "
         "infection."),
        ("Quels cancers font maigrir ?",
         "Surtout les cancers digestifs (estomac, pancréas, œsophage), du poumon, les lymphomes et le cancer de "
         "l'ovaire, mais tous peuvent le faire."),
        ("Quel médecin consulter ?",
         "Votre médecin traitant d'abord. Il demandera les premiers examens et vous orientera si besoin."),
        ("Faut-il manger plus pendant un traitement du cancer ?",
         "Il faut surtout éviter de perdre du poids : des repas plus fréquents et riches en protéines aident. Un "
         "diététicien peut vous conseiller."),
    ],
    "sources": [
        "<strong>NICE</strong> — Suspected cancer: recognition and referral (perte de poids inexpliquée).",
        "<strong>Haute Autorité de Santé (HAS)</strong> — Diagnostic de la dénutrition chez l'adulte.",
        "<strong>ESPEN</strong> — Recommandations sur la nutrition du patient atteint de cancer.",
    ],
}
