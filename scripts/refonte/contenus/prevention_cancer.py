# Modèle C — article.
H1_ANCIEN = "<h1>Prévention du cancer&nbsp;: facteurs de risque, dépistage et gestes qui sauvent</h1>"
H1_NOUVEAU = "<h1>Prévention du cancer&nbsp;: les gestes qui réduisent le risque</h1>"

CONTENT = {
    "fichier": "prevention-cancer-casablanca.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Prévention du cancer : facteurs de risque, vaccins et dépistage | Dr Rita Bentahila",
    "headline": "Prévention du cancer : les gestes qui réduisent le risque",
    "fil": "Prévention du cancer",
    "remplacements": [(H1_ANCIEN, H1_NOUVEAU)],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Une part importante des cancers, de l'ordre de 4 sur 10, est liée à des "
        "facteurs sur lesquels on peut agir</strong> : tabac, alcool, surpoids, sédentarité, alimentation, soleil et "
        "certaines infections. La prévention repose sur trois gestes : limiter ces facteurs, se faire vacciner (HPV, "
        "hépatite B) et se faire dépister selon son âge.</p>"
    ),
    "sections": [
        {
            "id": "facteurs",
            "titre": "Les facteurs de risque sur lesquels agir",
            "blocs": [
                ("table", (["Facteur", "Cancers concernés", "Ce qui aide"], [
                    ["Tabac", "Poumon, gorge, bouche, vessie, œsophage, pancréas…", "Arrêter, à tout âge ; une aide "
                     "médicale existe"],
                    ["Alcool", "Bouche et gorge, œsophage, foie, sein, côlon", "Le moins possible ; aucun verre n'est "
                     "sans risque"],
                    ["Surpoids, sédentarité", "Sein après la ménopause, côlon, utérus, rein", "30 minutes d'activité par "
                     "jour, la marche rapide compte"],
                    ["Alimentation", "Côlon, estomac", "Plus de fruits, légumes, légumineuses ; moins de viande rouge, "
                     "charcuterie et produits très transformés"],
                    ["Soleil", "Peau", "Éviter les heures chaudes, chapeau, vêtements, crème solaire"],
                    ["Expositions au travail", "Poumon, plèvre, vessie…", "Respecter les protections (amiante, "
                     "solvants, poussières)"],
                ])),
            ],
        },
        {
            "id": "vaccins",
            "titre": "Deux vaccins qui préviennent des cancers",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Le vaccin contre le HPV (papillomavirus)</strong> prévient la plupart des "
                 "<a href=\"cancer-col-uterus-casablanca\">cancers du col de l'utérus</a> et d'autres cancers liés à ce "
                 "virus. Il est plus efficace quand il est fait tôt, avant le début de la vie sexuelle ; au Maroc, il est "
                 "proposé aux jeunes filles dans le cadre du programme national de vaccination.</li>"
                 "<li><strong>Le vaccin contre l'hépatite B</strong>, donné aux nourrissons, protège contre une cause "
                 "majeure de <a href=\"cancer-foie-casablanca\">cancer du foie</a>.</li>"
                 "</ul>"
                 "<p>Traiter certaines infections aide aussi : l'hépatite C, ou la bactérie de l'estomac "
                 "<em>Helicobacter pylori</em>.</p>"),
            ],
        },
        {
            "id": "depistage",
            "titre": "Les dépistages selon l'âge",
            "blocs": [
                ("table", (["Cancer", "Dépistage", "À partir de"], [
                    ["<a href=\"depistage-cancer-sein-casablanca\">Sein</a>", "Mammographie tous les 2 ans",
                     "50 ans, plus tôt en cas d'antécédents familiaux"],
                    ["<a href=\"cancer-col-uterus-casablanca\">Col de l'utérus</a>", "Frottis ou test HPV régulier",
                     "25 à 30 ans"],
                    ["<a href=\"cancer-colon-casablanca\">Côlon et rectum</a>", "Test de recherche de sang dans les selles, "
                     "coloscopie selon le risque", "50 ans, plus tôt en cas d'antécédents familiaux"],
                    ["<a href=\"cancer-prostate-symptomes-casablanca\">Prostate</a>", "PSA, à discuter avec le médecin",
                     "50 ans, 45 ans en cas de risque"],
                ])),
                ("html",
                 "<p>En cas de plusieurs cancers dans la famille, parlez-en à votre médecin : un dépistage plus précoce "
                 "ou une consultation de génétique peut être proposé.</p>"),
            ],
        },
        {
            "id": "alerte",
            "titre": "Les signes qui doivent faire consulter",
            "blocs": [
                ("html",
                 "<p>La prévention ne remplace pas la vigilance. Consultez en cas de "
                 "<a href=\"ganglion-gonfle-cancer-casablanca\">boule ou ganglion</a> qui persiste, de saignement "
                 "inhabituel, de <a href=\"toux-persistante-cancer-casablanca\">toux qui dure</a>, de "
                 "<a href=\"perte-poids-cancer-casablanca\">perte de poids inexpliquée</a>, de grain de beauté qui "
                 "change ou de plaie qui ne guérit pas.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. En consultation, "
                 "elle peut vous conseiller sur le dépistage adapté à vos antécédents familiaux et, si un cancer est "
                 "découvert, assurer le bilan, les traitements et le suivi.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Plusieurs cancers dans votre famille ?",
                         "texte": "Le Dr Rita Bentahila peut vous conseiller sur le dépistage adapté."}),
            ],
        },
    ],
    "description": "Prévention du cancer : tabac, alcool, poids, activité, alimentation, vaccins HPV et hépatite B, "
                   "dépistages selon l'âge. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur la prévention du cancer",
    "faq": [
        ("Peut-on vraiment prévenir le cancer ?",
         "En partie. Environ 4 cancers sur 10 sont liés à des facteurs sur lesquels on peut agir, comme le tabac, "
         "l'alcool, le surpoids ou la sédentarité."),
        ("Arrêter de fumer tard sert-il encore ?",
         "Oui. Le risque diminue après l'arrêt, quel que soit l'âge."),
        ("À quel âge faire le vaccin HPV ?",
         "Idéalement au début de l'adolescence, avant le début de la vie sexuelle. Parlez-en à votre médecin pour un "
         "rattrapage."),
        ("Quels dépistages faire après 50 ans ?",
         "Mammographie pour les femmes, dépistage du cancer du côlon pour tous, et discussion du PSA pour les hommes."),
        ("Les antécédents familiaux changent-ils le dépistage ?",
         "Oui. Il peut commencer plus tôt ou être plus fréquent, et une consultation de génétique peut être proposée."),
    ],
    "sources": [
        "<strong>Centre International de Recherche sur le Cancer (CIRC)</strong> — Code européen contre le cancer.",
        "<strong>Organisation Mondiale de la Santé (OMS)</strong> — Prévention du cancer.",
        "<strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.",
    ],
}
