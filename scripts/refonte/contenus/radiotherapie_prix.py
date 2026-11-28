# Modèle C — page n°1 du site en trafic (requêtes « prix radiothérapie Maroc »).
# Titre et H1 conservés à l'identique.
CONTENT = {
    "fichier": "radiotherapie-prix-maroc-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "description": "Coût de la radiothérapie au Maroc : ce que couvrent l'AMO, la CNSS, la CNOPS et les mutuelles, "
                   "démarches et documents. Dr Rita Bentahila, Casablanca.",
    "reponse": (
        "<p style=\"margin:0;\"><strong>La radiothérapie est bien prise en charge au Maroc.</strong> Le cancer est "
        "reconnu comme <strong>affection de longue durée (ALD)</strong> : l'AMO, la CNSS, la CNOPS et les mutuelles "
        "couvrent une grande partie du traitement, après accord préalable. Le montant exact dépend de votre "
        "couverture, du centre, de la technique et du nombre de séances : demandez toujours un devis avant de "
        "commencer.</p>"
    ),
    "sections": [
        {
            "id": "ald",
            "titre": "Le cancer est une affection de longue durée (ALD)",
            "blocs": [
                ("html",
                 "<p>Au Maroc, le cancer fait partie des affections de longue durée. Cette reconnaissance ouvre droit à "
                 "une couverture renforcée de tous les soins liés au cancer, dont la radiothérapie.</p>"
                 "<ul>"
                 "<li><strong>Comment l'obtenir ?</strong> Votre médecin remplit un formulaire ALD, accompagné des "
                 "comptes-rendus médicaux (biopsie, imageries). Le dossier est envoyé à votre organisme.</li>"
                 "<li><strong>Combien de temps est-elle valable ?</strong> En général plusieurs années, avec un "
                 "renouvellement selon l'évolution.</li>"
                 "<li><strong>Et la mutuelle privée ?</strong> Elle peut compléter la couverture de base. Vérifiez les "
                 "garanties « hospitalisation » et « ALD » de votre contrat.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "couvert",
            "titre": "Ce qui est pris en charge",
            "blocs": [
                ("html", "<p>Avec l'accord préalable, l'ensemble du parcours de radiothérapie est concerné :</p>"),
                ("table", (["Étape", "En quoi elle consiste"], [
                    ["Consultation", "Le médecin étudie votre dossier et choisit le traitement adapté"],
                    ["Scanner de préparation", "Un scanner fait dans la position du traitement, pour repérer la zone à traiter"],
                    ["Planification", "Le calcul précis du traitement par le médecin et le physicien"],
                    ["Les séances", "Du lundi au vendredi, pendant la durée prévue"],
                    ["Le suivi", "Les consultations pendant et après le traitement"],
                ])),
                ("html",
                 "<p>Cela vaut aussi pour les techniques modernes : radiothérapie de haute précision (IMRT), "
                 "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique (SBRT)</a>, "
                 "<a href=\"radiotherapie-igrt-casablanca\">guidage par l'image (IGRT)</a> et "
                 "<a href=\"curietherapie-casablanca\">curiethérapie</a>.</p>"
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1.2rem 0;'
                 'border-radius:6px;"><strong>Bon à savoir :</strong> pour certaines techniques de pointe, comme la '
                 "radiothérapie en arc (VMAT), certains centres demandent un complément. Renseignez-vous auprès du "
                 "centre avant le début du traitement.</div>"
                 "<p>Le reste à payer dépend de votre contrat et de la convention du centre. Si vous n'avez pas "
                 "d'assurance, parlez-en au secrétariat : des solutions peuvent être étudiées.</p>"),
            ],
        },
        {
            "id": "demarches",
            "titre": "Les démarches, étape par étape",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Le diagnostic est confirmé</strong> par la biopsie : c'est la base de toutes les "
                 "démarches.</li>"
                 "<li><strong>La déclaration ALD</strong> est remplie par le médecin et envoyée à votre organisme.</li>"
                 "<li><strong>Le centre établit un devis</strong> du traitement prévu.</li>"
                 "<li><strong>La demande d'accord préalable</strong> est déposée. La réponse prend de quelques jours à "
                 "quelques semaines selon les organismes.</li>"
                 "<li><strong>Le traitement commence</strong> une fois l'accord obtenu.</li>"
                 "</ol>"
                 "<p><strong>Documents habituellement demandés :</strong> carte d'assuré et CIN, compte-rendu de "
                 "biopsie, comptes-rendus d'imagerie, bilan sanguin récent, ordonnance de radiothérapie, et "
                 "comptes-rendus d'opération ou de traitements antérieurs le cas échéant.</p>"),
                ("cta", {"titre": "Besoin d'aide pour vos démarches ?",
                         "texte": "Le secrétariat du Dr Rita Bentahila vous accompagne, de la déclaration ALD jusqu'au "
                                  "suivi de l'accord préalable."}),
            ],
        },
        {
            "id": "conseils",
            "titre": "Nos conseils",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Demandez un devis écrit</strong> avant de commencer, qui distingue ce qui est couvert "
                 "et ce qui pourrait rester à votre charge.</li>"
                 "<li><strong>Ne commencez pas sans l'accord préalable</strong> de votre organisme.</li>"
                 "<li><strong>Gardez tous vos justificatifs</strong> (ordonnances, factures, remboursements) dans "
                 "un même dossier.</li>"
                 "<li><strong>Appelez votre mutuelle</strong> pour connaître exactement vos garanties.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle étudie votre "
                 "dossier, vous propose la technique adaptée, rédige le rapport médical nécessaire à l'accord préalable "
                 "et vous informe clairement sur la prise en charge. Son secrétariat vous aide dans les démarches.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi).</p>"),
            ],
        },
    ],
    "faq_titre": "Questions fréquentes sur le coût de la radiothérapie",
    "faq": [
        ("Combien coûte une radiothérapie au Maroc ?",
         "Le prix dépend du centre, de la technique et du nombre de séances. Comme le cancer est une affection de "
         "longue durée (ALD), l'AMO, la CNSS, la CNOPS et les mutuelles en prennent en charge une grande partie, après "
         "accord préalable. Le centre vous remet un devis avant le début du traitement."),
        ("Le nombre de séances change-t-il la prise en charge ?",
         "Non. Quel que soit le nombre de séances prévu, c'est l'ensemble du traitement qui fait l'objet de l'accord "
         "préalable. Le nombre de séances influe sur le devis, pas sur le principe de la prise en charge."),
        ("La radiothérapie stéréotaxique (SBRT) et la curiethérapie sont-elles couvertes ?",
         "Oui, dans les mêmes conditions que la radiothérapie classique, avec accord préalable. Vérifiez auprès du "
         "centre que la technique y est disponible."),
        ("Pourquoi un complément peut-il être demandé ?",
         "Certains centres demandent un complément pour des techniques de pointe, comme la radiothérapie en arc "
         "(VMAT). Renseignez-vous auprès du centre avant de commencer."),
        ("Combien de temps pour obtenir l'accord préalable ?",
         "De quelques jours à quelques semaines selon votre organisme. Le secrétariat vous aide à préparer un dossier "
         "complet pour éviter les retards."),
        ("Que faire si je n'ai pas d'assurance ?",
         "Parlez-en dès la première consultation. Des solutions peuvent être étudiées, comme la régularisation de "
         "votre couverture ou des programmes d'aide sociale."),
    ],
    "sources": [
        "<strong>Agence Nationale de l'Assurance Maladie (ANAM)</strong> — Liste des affections de longue durée (ALD) "
        "et affections lourdes et coûteuses (ALC).",
        "<strong>CNSS</strong> — Assurance maladie obligatoire : prise en charge des ALD et accord préalable.",
    ],
}
