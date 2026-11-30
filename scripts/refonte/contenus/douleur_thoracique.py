# Modèle C — article symptôme.
CONTENT = {
    "fichier": "douleur-thoracique-oncologue-casablanca.html",
    "fin": r"<div class=pnrow>",
    "fil": "Douleur thoracique",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une douleur dans la poitrine est rarement due à un cancer.</strong> Elle vient le "
        "plus souvent des muscles, des côtes, de l'estomac ou du stress. Mais une douleur brutale, qui serre ou qui "
        "s'accompagne d'un essoufflement peut être une urgence cardiaque : <strong>rendez-vous immédiatement aux "
        "urgences</strong>. Une douleur qui dure des semaines, surtout chez un fumeur, mérite un bilan.</p>"
    ),
    "sections": [
        {
            "id": "urgence",
            "titre": "D'abord : reconnaître une urgence",
            "blocs": [
                ("html",
                 '<div style="background:#fdecec;border-left:4px solid #b91c1c;padding:.9rem 1.1rem;margin:1rem 0;'
                 'border-radius:6px;"><strong>Allez aux urgences sans attendre si la douleur :</strong><ul '
                 'style="margin:.5rem 0 0;">'
                 "<li>serre ou écrase la poitrine et dure plus de quelques minutes ;</li>"
                 "<li>s'étend au bras, à la mâchoire, au dos ou à l'épaule ;</li>"
                 "<li>s'accompagne d'essoufflement, de sueurs, de nausées ou d'un malaise ;</li>"
                 "<li>apparaît brutalement avec un essoufflement important ou des crachats de sang.</li>"
                 "</ul></div>"
                 "<p>Ces signes peuvent correspondre à un problème du cœur, à un caillot dans le poumon (embolie pulmonaire) ou à un "
                 "autre problème urgent. Ne prenez pas la route seul : faites-vous accompagner ou appelez les "
                 "secours.</p>"),
            ],
        },
        {
            "id": "causes",
            "titre": "Les causes les plus fréquentes",
            "blocs": [
                ("table", (["Origine", "Exemples"], [
                    ["Muscles et côtes", "Contracture, douleur d'un cartilage, choc ; la douleur est réveillée quand on "
                     "appuie"],
                    ["Digestive", "Reflux avec brûlures derrière le sternum"],
                    ["Nerfs", "Névralgie, zona (douleur en bande d'un côté avec des boutons)"],
                    ["Poumons", "Infection, inflammation de la plèvre"],
                    ["Stress et anxiété", "Après avoir écarté les autres causes"],
                    ["Cancer (plus rarement)", "Poumon, atteinte de la plèvre ou d'un os, œsophage"],
                ])),
            ],
        },
        {
            "id": "cancer",
            "titre": "Quand penser à un cancer ?",
            "blocs": [
                ("html",
                 "<p>Une douleur thoracique doit faire chercher un cancer surtout si elle :</p>"
                 "<ul>"
                 "<li>dure depuis plusieurs semaines et ne s'améliore pas ;</li>"
                 "<li>est localisée sur une côte, le sternum ou la colonne et réveille la nuit ;</li>"
                 "<li>s'accompagne d'une toux qui dure, de crachats de sang, d'un essoufflement, d'une voix enrouée ou "
                 "d'une perte de poids ;</li>"
                 "<li>survient chez un fumeur, une personne exposée à l'amiante ou ayant déjà eu un cancer.</li>"
                 "</ul>"
                 "<p>Voir aussi <a href=\"symptomes-cancer-poumon-casablanca\">les symptômes du cancer du poumon</a> et "
                 "<a href=\"metastases-osseuses-casablanca\">les métastases osseuses</a>.</p>"),
            ],
        },
        {
            "id": "bilan",
            "titre": "Quel bilan ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Un examen par votre médecin</strong>, un électrocardiogramme et une prise de sang pour "
                 "écarter une cause cardiaque.</li>"
                 "<li><strong>Un scanner du thorax</strong> si la douleur persiste, surtout chez un fumeur.</li>"
                 "<li><strong>D'autres examens</strong> selon les résultats : imagerie des os, TEP-scanner, biopsie.</li>"
                 "</ol>"
                 "<p>L'oncologue intervient si le bilan montre une anomalie évocatrice d'un cancer.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un examen "
                 "montre une anomalie suspecte, elle peut organiser la suite du bilan avec votre médecin, puis assurer "
                 "le traitement si un cancer est confirmé. La radiothérapie peut aussi soulager efficacement une "
                 "douleur liée à une atteinte osseuse.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Un scanner a montré une anomalie ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca."}),
            ],
        },
    ],
    "description": "Douleur dans la poitrine : reconnaître une urgence, causes fréquentes, quand penser à un cancer et "
                   "quel bilan faire. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur la douleur thoracique",
    "faq": [
        ("Une douleur dans la poitrine peut-elle être un cancer ?",
         "Rarement. Elle vient le plus souvent des muscles, des côtes, de l'estomac ou du stress. Une douleur qui dure "
         "des semaines, surtout chez un fumeur, doit être vérifiée."),
        ("Quand faut-il aller aux urgences ?",
         "Si la douleur serre la poitrine, s'étend au bras ou à la mâchoire, ou s'accompagne d'essoufflement, de "
         "sueurs ou d'un malaise."),
        ("Une douleur quand j'appuie sur une côte, est-ce grave ?",
         "Le plus souvent, c'est une douleur musculaire ou d'un cartilage. Si elle persiste ou réveille la nuit, "
         "consultez."),
        ("Quel examen faire ?",
         "Votre médecin commence par écarter une cause cardiaque. Un scanner du thorax est demandé si la douleur "
         "persiste ou s'il existe des signes associés."),
        ("Quel médecin consulter ?",
         "Votre médecin traitant d'abord, ou les urgences en cas de signe d'alerte. L'oncologue intervient si un "
         "cancer est suspecté."),
    ],
    "sources": [
        "<strong>ESC</strong> — European Society of Cardiology, recommandations sur la douleur thoracique.",
        "<strong>NICE</strong> — Suspected cancer: recognition and referral.",
        "<strong>Institut National du Cancer (INCa)</strong> — Les cancers du poumon.",
    ],
}
