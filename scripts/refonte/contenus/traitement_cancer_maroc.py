# Modèle E — guide pratique du voyage (complète patients-africains, centré sur la préparation concrète).
CONTENT = {
    "fichier": "traitement-cancer-maroc.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Venir se faire soigner d'un cancer au Maroc : guide pratique | Dr Rita Bentahila",
    "headline": "Venir se faire soigner d'un cancer au Maroc : guide pratique",
    "remplacements": [("<h1 class=pg-h1>Venir se faire soigner d'un cancer au Maroc : guide pratique pour patients "
                       "d'Afrique francophone</h1>",
                       "<h1 class=pg-h1>Venir se faire soigner d'un cancer au Maroc : guide pratique</h1>")],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\">Cette page vous aide à <strong>préparer concrètement votre venue à Casablanca</strong> "
        "pour un traitement du cancer : documents, visa, logement, accompagnant, coût et retour. Pour les étapes du "
        "parcours médical, voir <a href=\"patients-africains-cancer-maroc\">patients d'Afrique francophone</a>.</p>"
    ),
    "sections": [
        {
            "id": "checklist",
            "titre": "La liste à préparer avant le départ",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>un passeport valide pour toute la durée du séjour, et un visa si votre nationalité l'exige ;</li>"
                 "<li>tous vos comptes rendus : biopsie et anatomopathologie, opérations, traitements déjà reçus ;</li>"
                 "<li>les images de vos examens (CD ou clé USB), pas seulement les comptes rendus ;</li>"
                 "<li>une prise de sang récente et vos ordonnances en cours ;</li>"
                 "<li>une lettre de votre médecin, si possible ;</li>"
                 "<li>votre logement réservé, au moins pour les premiers jours ;</li>"
                 "<li>une carte bancaire internationale et un peu d'argent en dirhams.</li>"
                 "</ul>"),
                ("cta", {"titre": "Envoyez votre dossier avant de réserver votre billet",
                         "texte": "Le secrétariat du Dr Rita Bentahila vous indique la durée de séjour à prévoir."}),
            ],
        },
        {
            "id": "voyage",
            "titre": "Le voyage et l'arrivée",
            "blocs": [
                ("acc", [
                    {"q": "Visa",
                     "a": "Beaucoup de pays d'Afrique francophone sont dispensés de visa pour un court séjour, d'autres "
                          "non. Vérifiez auprès de l'ambassade du Maroc dans votre pays. Une attestation de rendez-vous "
                          "peut vous être remise si l'ambassade la demande."},
                    {"q": "Vols",
                     "a": "Casablanca est reliée par des vols directs à la plupart des capitales d'Afrique de l'Ouest et "
                          "centrale. Les vols arrivent à l'aéroport Mohammed V, à environ 30 à 45 minutes de la "
                          "ville."},
                    {"q": "Logement",
                     "a": "Hôtels, résidences hôtelières ou appartements meublés pour les séjours de plusieurs semaines. "
                          "Le logement n'est pas organisé par l'hôpital : choisissez-le près de l'établissement où vous "
                          "serez traité, à Hay Hassani ou à Sidi Bernoussi."},
                    {"q": "Accompagnant",
                     "a": "Venir avec un proche est conseillé, pour le soutien au quotidien et les consultations. Les "
                          "mêmes formalités d'entrée s'appliquent à lui."},
                    {"q": "Heure et langue",
                     "a": "Le Maroc est le plus souvent à l'heure GMT+1, avec peu ou pas de décalage avec l'Afrique de "
                          "l'Ouest. Les consultations se font en français ; l'arabe et l'anglais sont aussi parlés."},
                ]),
            ],
        },
        {
            "id": "sejour",
            "titre": "Combien de temps et combien cela coûte ?",
            "blocs": [
                ("table", (["Traitement", "Durée habituelle sur place"], [
                    ["Avis et examens complémentaires", "Quelques jours"],
                    ["Radiothérapie seule", "De une à six semaines"],
                    ["Radiothérapie associée à une chimiothérapie", "Souvent six à huit semaines"],
                    ["Radiothérapie stéréotaxique", "Une à deux semaines"],
                    ["Chimiothérapie", "Selon le protocole, parfois en alternance avec votre pays"],
                ])),
                ("html",
                 "<p>Le coût dépend du cancer et du traitement. Une estimation écrite vous est remise avant le début du "
                 "traitement. Prévoyez aussi le logement, les repas et les trajets. Renseignez-vous sur ce que votre "
                 "assurance, votre mutuelle ou votre employeur peut prendre en charge.</p>"),
            ],
        },
        {
            "id": "retour",
            "titre": "Avant de repartir",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>un compte rendu détaillé du traitement vous est remis pour votre médecin ;</li>"
                 "<li>le calendrier des examens de contrôle est fixé, à faire si possible dans votre pays ;</li>"
                 "<li>vous savez comment envoyer vos résultats au secrétariat et qui appeler en cas de problème.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle étudie votre "
                 "dossier avant le voyage, assure les traitements médicaux et la radiothérapie, et organise le suivi avec "
                 "votre médecin au retour. Voir aussi le <a href=\"second-avis-cancer-maroc\">deuxième avis</a>.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca, Hay "
                 "Hassani) et à l'Hôpital Général de Casablanca (Sidi Bernoussi).</p>"),
            ],
        },
    ],
    "description": "Guide pratique pour venir se faire soigner d'un cancer à Casablanca : documents, visa, vols, "
                   "logement, durée du séjour, coût et retour. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes sur la venue à Casablanca",
    "faq": [
        ("Quels documents médicaux apporter ?",
         "Les comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes sur CD ou clé USB, une "
         "prise de sang récente et vos ordonnances."),
        ("Faut-il un visa ?",
         "Cela dépend de votre nationalité. Vérifiez auprès de l'ambassade du Maroc ; une attestation de rendez-vous "
         "peut être fournie."),
        ("Combien de temps rester ?",
         "De quelques jours pour un avis à six à huit semaines pour une radiothérapie associée à une chimiothérapie."),
        ("Le logement est-il organisé par l'hôpital ?",
         "Non. Vous le choisissez selon votre budget, de préférence près de l'établissement où vous serez traité."),
        ("Peut-on avoir une estimation du coût ?",
         "Oui, une estimation écrite est remise avant le début du traitement."),
        ("Comment se passe le suivi après le retour ?",
         "Un compte rendu est remis pour votre médecin et les contrôles sont souvent faits dans votre pays, avec un "
         "suivi à distance."),
    ],
}
