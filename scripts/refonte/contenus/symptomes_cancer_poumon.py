# Modèle C — article symptôme.
CONTENT = {
    "fichier": "symptomes-cancer-poumon-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Symptômes du cancer du poumon",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Le cancer du poumon ne donne souvent aucun signe au début.</strong> Quand des "
        "symptômes apparaissent, les plus fréquents sont une toux qui dure plus de 3 semaines ou qui change, des "
        "crachats avec du sang, un essoufflement inhabituel, une douleur dans la poitrine et une perte de poids sans "
        "raison. Ces signes ont le plus souvent une autre cause, mais s'ils persistent, surtout chez un fumeur, ils "
        "doivent être vérifiés par un médecin.</p>"
    ),
    "sections": [
        {
            "id": "signes",
            "titre": "Les signes qui doivent faire consulter",
            "blocs": [
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Consultez si vous avez :</strong><ul style="margin:.5rem 0 0;">'
                 "<li>une toux de plus de 3 semaines, ou une toux habituelle de fumeur qui change ;</li>"
                 "<li>des crachats avec du sang, même en petite quantité ;</li>"
                 "<li>un essoufflement nouveau ou qui s'aggrave ;</li>"
                 "<li>une douleur dans la poitrine ou le dos qui persiste ;</li>"
                 "<li>une voix enrouée depuis plusieurs semaines ;</li>"
                 "<li>des bronchites ou pneumonies qui reviennent ;</li>"
                 "<li>une fatigue inhabituelle et une perte de poids sans raison.</li>"
                 "</ul></div>"
                 "<p>Pour en savoir plus sur la toux : <a href=\"toux-persistante-cancer-casablanca\">toux qui dure, "
                 "quand s'inquiéter ?</a></p>"),
            ],
        },
        {
            "id": "risque",
            "titre": "Qui est le plus concerné ?",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Les fumeurs et anciens fumeurs</strong> : le tabac est de loin la première cause. Le risque "
                 "diminue après l'arrêt, mais reste plus élevé pendant des années.</li>"
                 "<li>Le tabagisme passif et le cannabis.</li>"
                 "<li>Certaines expositions au travail : amiante, silice, fumées de soudure, hydrocarbures.</li>"
                 "<li>Des antécédents familiaux de cancer du poumon.</li>"
                 "</ul>"
                 "<p>Le cancer du poumon touche aussi des personnes qui n'ont jamais fumé : un signe qui persiste doit "
                 "être vérifié quel que soit votre profil.</p>"),
            ],
        },
        {
            "id": "examens",
            "titre": "Quels examens ?",
            "blocs": [
                ("table", (["Examen", "À quoi il sert"], [
                    ["Scanner du thorax", "L'examen le plus précis. Une radiographie normale n'exclut pas toujours une "
                     "petite lésion"],
                    ["Fibroscopie des bronches ou biopsie sous scanner", "Prélever un fragment pour confirmer le "
                     "diagnostic"],
                    ["TEP-scanner, IRM du cerveau", "Faire le bilan d'extension si un cancer est confirmé"],
                    ["Analyses de la tumeur", "Choisir le traitement le plus adapté"],
                ])),
                ("html",
                 "<p>Commencez par votre médecin traitant ou un pneumologue. Si un cancer est suspecté ou confirmé, une "
                 "consultation d'oncologie est organisée rapidement.</p>"),
            ],
        },
        {
            "id": "tot",
            "titre": "Pourquoi consulter tôt change tout",
            "blocs": [
                ("html",
                 "<p>Découvert à un stade précoce, le cancer du poumon peut souvent être traité dans le but de guérir, "
                 "par chirurgie ou par <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie "
                 "stéréotaxique</a> en quelques séances. Plus il est découvert tard, plus les options se réduisent. "
                 "Pour tout savoir sur les traitements : <a href=\"cancer-poumon-casablanca\">le cancer du poumon</a>.</p>"),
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
                ("cta", {"titre": "Un scanner a montré une anomalie au poumon ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Symptômes du cancer du poumon : toux qui dure, crachats de sang, essoufflement. Qui est à risque, "
                   "quels examens et quand consulter. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur les symptômes du cancer du poumon",
    "faq": [
        ("Quels sont les premiers signes du cancer du poumon ?",
         "Souvent aucun au début. Ensuite, une toux qui dure ou qui change, des crachats avec du sang, un "
         "essoufflement, une douleur dans la poitrine ou une perte de poids."),
        ("Une toux qui dure est-elle un cancer ?",
         "Très rarement. Elle a le plus souvent une cause bénigne, mais au-delà de 3 semaines, surtout chez un fumeur, "
         "elle doit être vérifiée."),
        ("Une radio des poumons suffit-elle ?",
         "Pas toujours. Le scanner du thorax est plus précis et peut montrer une petite lésion invisible à la radio."),
        ("Peut-on avoir un cancer du poumon sans avoir fumé ?",
         "Oui. Le tabac est la première cause, mais le cancer du poumon touche aussi des non-fumeurs."),
        ("Quel médecin consulter ?",
         "Votre médecin traitant ou un pneumologue d'abord. L'oncologue intervient si un cancer est suspecté ou "
         "confirmé."),
    ],
    "sources": [
        "<strong>NICE</strong> — Suspected cancer: recognition and referral (cancer du poumon).",
        "<strong>Institut National du Cancer (INCa)</strong> — Les cancers du poumon.",
        "<strong>ESMO</strong> — Guides pour les patients : cancer du poumon.",
    ],
}
