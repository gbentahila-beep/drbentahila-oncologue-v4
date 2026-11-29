# Modèle C — article symptôme.
CONTENT = {
    "fichier": "cancer-prostate-symptomes-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Symptômes du cancer de la prostate",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Le cancer de la prostate ne donne le plus souvent aucun symptôme au "
        "début.</strong> C'est pourquoi un dépistage par prise de sang (PSA) est discuté avec le médecin à partir de 50 "
        "ans, ou plus tôt en cas de risque. Les troubles urinaires (jet faible, envies fréquentes la nuit) sont "
        "fréquents après 50 ans et sont le plus souvent dus à une augmentation bénigne du volume de la prostate.</p>"
    ),
    "sections": [
        {
            "id": "signes",
            "titre": "Les signes qui doivent faire consulter",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Consultez si vous avez :</strong><ul style="margin:.5rem 0 0;">'
                 "<li>des difficultés à uriner, un jet faible ou qui s'interrompt ;</li>"
                 "<li>des envies fréquentes d'uriner, surtout la nuit, ou l'impression de ne pas vider la vessie ;</li>"
                 "<li>du sang dans les urines ou dans le sperme ;</li>"
                 "<li>des troubles de l'érection récents ;</li>"
                 "<li>des douleurs dans le bas du dos, le bassin ou les hanches qui persistent, avec fatigue ou perte "
                 "de poids.</li>"
                 "</ul></div>"
                 "<p>Ces signes sont le plus souvent dus à une <strong>hypertrophie bénigne de la prostate</strong> "
                 "(très fréquente après 60 ans) ou à une infection. Seul un bilan permet de faire la différence.</p>"),
            ],
        },
        {
            "id": "depistage",
            "titre": "Le dépistage : PSA et examen",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Le PSA</strong> est mesuré par une simple prise de sang. Un taux élevé peut être dû à un "
                 "cancer, mais aussi à une prostate augmentée de volume ou à une infection.</li>"
                 "<li><strong>Le toucher rectal</strong>, rapide, permet au médecin d'apprécier la prostate.</li>"
                 "</ul>"),
                ("table", (["Votre situation", "Quand en parler avec votre médecin"], [
                    ["Pas de facteur de risque particulier", "À partir de 50 ans"],
                    ["Père ou frère atteint, origine africaine subsaharienne", "À partir de 45 ans"],
                    ["Plusieurs cas jeunes dans la famille ou anomalie génétique connue", "Dès 40 ans"],
                ])),
            ],
        },
        {
            "id": "anormal",
            "titre": "Que se passe-t-il si le PSA est élevé ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Un nouveau dosage</strong> quelques semaines plus tard, pour écarter une cause passagère "
                 "(infection, examen récent).</li>"
                 "<li><strong>Une IRM de la prostate</strong> pour repérer une éventuelle zone suspecte.</li>"
                 "<li><strong>Des biopsies</strong> si l'IRM le justifie : ce sont elles qui confirment ou non le "
                 "cancer, et précisent son agressivité.</li>"
                 "</ol>"
                 "<p>Si un cancer est confirmé, de nombreuses options existent, parfois une simple surveillance pour "
                 "les formes peu agressives. Voir <a href=\"cancer-prostate-casablanca\">le cancer de la prostate et ses "
                 "traitements</a>.</p>"),
            ],
        },
        {
            "id": "risque",
            "titre": "Les facteurs de risque",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>l'âge : le risque augmente après 50 ans ;</li>"
                 "<li>un père ou un frère atteint ;</li>"
                 "<li>une origine africaine subsaharienne ;</li>"
                 "<li>certaines anomalies génétiques familiales ;</li>"
                 "<li>le surpoids et la sédentarité, sur lesquels on peut agir.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer de la "
                 "prostate est confirmé, elle vous explique les options en lien avec votre urologue, puis assure la "
                 "radiothérapie, la curiethérapie ou l'hormonothérapie si elles sont proposées.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un PSA élevé ou une biopsie positive ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Symptômes du cancer de la prostate : troubles urinaires, sang, douleurs. Dépistage par PSA, quand "
                   "le faire et que faire s'il est élevé. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur les symptômes du cancer de la prostate",
    "faq": [
        ("Quels sont les premiers symptômes du cancer de la prostate ?",
         "Souvent aucun. Quand ils apparaissent, ce sont surtout des troubles urinaires, qui ont le plus souvent une "
         "cause bénigne."),
        ("Un PSA élevé veut-il dire cancer ?",
         "Non. Le PSA augmente aussi avec une prostate augmentée de volume ou une infection. D'autres examens sont "
         "nécessaires."),
        ("À partir de quel âge faire un PSA ?",
         "Le dépistage est discuté avec votre médecin à partir de 50 ans, dès 45 ans en cas d'antécédent familial ou "
         "d'origine africaine subsaharienne."),
        ("Se lever la nuit pour uriner, est-ce grave ?",
         "C'est fréquent après 50 ans et le plus souvent lié à une hypertrophie bénigne. Un avis médical permet de le "
         "vérifier."),
        ("Le cancer de la prostate se soigne-t-il bien ?",
         "Découvert tôt, il se traite très bien. Certaines formes peu agressives sont seulement surveillées."),
    ],
    "sources": [
        "<strong>Association Française d'Urologie (AFU)</strong> — Recommandations sur le cancer de la prostate.",
        "<strong>EAU</strong> — European Association of Urology, Prostate cancer guidelines.",
        "<strong>Institut National du Cancer (INCa)</strong> — Les cancers de la prostate.",
    ],
}
