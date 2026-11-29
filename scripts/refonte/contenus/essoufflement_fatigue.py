# Modèle C — article symptôme.
CONTENT = {
    "fichier": "essoufflement-fatigue-cancer-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Essoufflement et fatigue inexpliqués",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une fatigue ou un essoufflement qui dure a le plus souvent une cause "
        "courante</strong> : anémie, problème de thyroïde, maladie du cœur ou des poumons, manque de sommeil, stress. "
        "Le cancer est une cause plus rare. Si ces symptômes durent plus de 3 à 4 semaines, s'aggravent ou "
        "s'accompagnent d'autres signes, un bilan simple chez votre médecin permet le plus souvent de trouver la "
        "cause.</p>"
    ),
    "sections": [
        {
            "id": "urgence",
            "titre": "Quand consulter sans attendre ?",
            "blocs": [
                ("html",
                 '<div style="background:#fdecec;border-left:4px solid #b91c1c;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Allez aux urgences si l\'essoufflement est brutal</strong>, avec une '
                 "douleur dans la poitrine, des crachats de sang, des lèvres bleutées ou un malaise.</div>"
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Consultez rapidement votre médecin si :</strong><ul '
                 'style="margin:.5rem 0 0;">'
                 "<li>vous êtes essoufflé pour des efforts habituels, ou la nuit en position couchée ;</li>"
                 "<li>la fatigue dure plus de 3 à 4 semaines et ne passe pas avec le repos ;</li>"
                 "<li>s'y ajoutent une perte de poids, de la fièvre, des sueurs la nuit, des ganglions, une toux qui "
                 "dure ou des douleurs.</li>"
                 "</ul></div>"),
            ],
        },
        {
            "id": "causes",
            "titre": "Les causes possibles",
            "blocs": [
                ("table", (["Cause", "Signes qui peuvent orienter"], [
                    ["Anémie (manque de globules rouges)", "Pâleur, essoufflement à l'effort, palpitations"],
                    ["Thyroïde qui fonctionne au ralenti", "Fatigue, frilosité, prise de poids"],
                    ["Maladie du cœur", "Jambes gonflées, palpitations, essoufflement couché"],
                    ["Maladie des poumons (asthme, bronchite chronique)", "Toux, sifflements, tabac"],
                    ["Infection qui traîne, dont la tuberculose", "Fièvre, sueurs, toux"],
                    ["Diabète déséquilibré, manque de sommeil, dépression, médicaments", "Selon le contexte"],
                    ["Plus rarement, un cancer", "Perte de poids, ganglions, sueurs la nuit, toux qui dure"],
                ])),
            ],
        },
        {
            "id": "cancer",
            "titre": "Quand penser à un cancer ?",
            "blocs": [
                ("html",
                 "<p>Une fatigue ou un essoufflement peut révéler un cancer surtout quand ils s'accompagnent d'autres "
                 "signes : <a href=\"perte-poids-cancer-casablanca\">perte de poids inexpliquée</a>, "
                 "<a href=\"ganglion-gonfle-cancer-casablanca\">ganglion qui grossit</a>, sueurs la nuit, "
                 "<a href=\"toux-persistante-cancer-casablanca\">toux qui dure</a> ou anémie sans explication. Les "
                 "cancers concernés sont notamment les lymphomes et leucémies, le cancer du poumon ou certains cancers "
                 "digestifs.</p>"),
            ],
        },
        {
            "id": "bilan",
            "titre": "Quel bilan ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Une consultation chez votre médecin traitant</strong>, avec un examen complet.</li>"
                 "<li><strong>Une prise de sang</strong> : numération des globules, fer, thyroïde, sucre, fonction des "
                 "reins et du foie, inflammation.</li>"
                 "<li><strong>Selon les résultats</strong> : électrocardiogramme, échographie du cœur, radiographie ou "
                 "scanner du thorax, tests du souffle.</li>"
                 "</ol>"
                 "<p>L'oncologue intervient si le bilan oriente vers un cancer.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si le bilan "
                 "montre une anomalie évocatrice d'un cancer, elle peut organiser la suite des examens avec votre "
                 "médecin, puis assurer le traitement si le diagnostic est confirmé.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un examen a montré une anomalie ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Essoufflement et fatigue qui durent : causes fréquentes, signes qui doivent alerter, quand penser à "
                   "un cancer et quel bilan faire. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur l'essoufflement et la fatigue",
    "faq": [
        ("Une fatigue qui dure peut-elle être un cancer ?",
         "C'est possible mais rare. Les causes les plus fréquentes sont l'anémie, la thyroïde, le manque de sommeil, le "
         "stress ou une infection."),
        ("À partir de quand une fatigue est-elle anormale ?",
         "Quand elle dure plus de 3 à 4 semaines, ne passe pas avec le repos et gêne vos activités habituelles."),
        ("Quelle prise de sang faire ?",
         "Votre médecin demande en général les globules, le fer, la thyroïde, le sucre, les reins, le foie et "
         "l'inflammation."),
        ("Être essoufflé en montant les escaliers, est-ce grave ?",
         "Cela peut venir d'un manque d'activité, mais un essoufflement nouveau ou qui s'aggrave doit être vérifié."),
        ("Quand aller aux urgences ?",
         "En cas d'essoufflement brutal, de douleur dans la poitrine, de crachats de sang ou de malaise."),
    ],
    "sources": [
        "<strong>NICE</strong> — Suspected cancer: recognition and referral (symptômes non spécifiques).",
        "<strong>Haute Autorité de Santé (HAS)</strong> — Fatigue chez l'adulte : démarche diagnostique.",
    ],
}
