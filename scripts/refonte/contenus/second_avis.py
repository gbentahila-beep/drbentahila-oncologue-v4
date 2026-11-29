# Modèle C — article.
CONTENT = {
    "fichier": "second-avis-cancer-maroc.html",
    "fin": r"<div class=pnrow>",
    "fil": "Deuxième avis en cancérologie",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Demander un deuxième avis est un droit et une démarche courante en "
        "cancérologie.</strong> Il permet de confirmer un diagnostic ou un traitement proposé, ou de mieux comprendre "
        "les options possibles. Il ne remet pas en cause votre médecin et, organisé rapidement, il ne retarde pas le "
        "traitement. Il demande une consultation avec relecture de tout le dossier.</p>"
    ),
    "sections": [
        {
            "id": "quand",
            "titre": "Quand un deuxième avis est-il utile ?",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li>avant de commencer un traitement lourd ou long ;</li>"
                 "<li>quand plusieurs options sont possibles (par exemple chirurgie ou radiothérapie pour la "
                 "prostate) ;</li>"
                 "<li>pour un cancer rare ou une situation complexe ;</li>"
                 "<li>en cas de récidive, pour choisir la suite ;</li>"
                 "<li>tout simplement si vous avez un doute ou besoin d'être rassuré.</li>"
                 "</ul>"
                 "<p>Dans les situations courantes où le traitement suit clairement les recommandations, il n'est pas "
                 "toujours nécessaire.</p>"),
            ],
        },
        {
            "id": "comment",
            "titre": "Comment l'obtenir ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Prenez rendez-vous directement</strong> auprès du secrétariat, en précisant qu'il s'agit "
                 "d'un deuxième avis. L'accord de votre médecin actuel n'est pas nécessaire.</li>"
                 "<li><strong>Rassemblez votre dossier</strong> : vous avez le droit d'obtenir une copie de vos "
                 "comptes rendus.</li>"
                 "<li><strong>Envoyez-le si possible avant</strong> la consultation, pour qu'il puisse être étudié.</li>"
                 "<li><strong>Lors de la consultation</strong>, le médecin relit le dossier, vous examine, puis vous "
                 "donne son avis et le rédige dans un compte rendu que vous pouvez transmettre à votre médecin.</li>"
                 "</ol>"),
                ("table", (["Documents à apporter", "Pourquoi"], [
                    ["Compte rendu de biopsie ou d'opération (anatomopathologie)", "C'est la base du diagnostic"],
                    ["Comptes rendus et images (scanner, IRM, TEP-scanner) sur CD ou clé USB", "Pour relire les images "
                     "elles-mêmes"],
                    ["Prises de sang récentes", "Pour connaître votre état général"],
                    ["Traitement proposé ou reçu", "Pour donner un avis précis"],
                ])),
            ],
        },
        {
            "id": "apres",
            "titre": "Et après ?",
            "blocs": [
                ("html",
                 "<p>Le plus souvent, le deuxième avis confirme le traitement proposé : vous le commencez alors plus "
                 "sereinement. S'il diffère, il est discuté avec votre médecin. Vous restez libre de choisir où vous "
                 "faire traiter.</p>"
                 "<p>Pour les patients venant d'autres pays d'Afrique, le dossier peut être étudié avant le voyage. "
                 "Voir <a href=\"patients-africains-cancer-maroc\">patients africains</a>.</p>"),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle donne des "
                 "deuxièmes avis sur les traitements médicaux comme sur la radiothérapie, après relecture complète du "
                 "dossier et consultation, et rédige un compte rendu pour votre médecin.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Vous souhaitez un deuxième avis ?",
                         "texte": "Le secrétariat du Dr Rita Bentahila vous indique les documents à envoyer."}),
            ],
        },
    ],
    "description": "Deuxième avis en cancérologie au Maroc : quand le demander, documents à apporter, déroulement de la "
                   "consultation. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur le deuxième avis",
    "faq": [
        ("Ai-je le droit de demander un deuxième avis ?",
         "Oui. C'est un droit du patient, et vous n'avez pas besoin de l'accord de votre médecin."),
        ("Mon médecin va-t-il mal le prendre ?",
         "C'est une démarche courante en cancérologie. Le compte rendu du deuxième avis peut d'ailleurs lui être "
         "transmis."),
        ("Le deuxième avis retarde-t-il le traitement ?",
         "Non, s'il est organisé rapidement : il est en général obtenu en quelques jours."),
        ("Peut-on donner un avis sans consultation ?",
         "Un avis fiable demande une consultation avec relecture du dossier et examen."),
        ("Quels documents faut-il ?",
         "Le compte rendu de biopsie ou d'opération, les imageries avec les images, les prises de sang et le traitement "
         "proposé."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Le parcours de soins en cancérologie.",
        "<strong>ESMO</strong> — Guides pour les patients.",
    ],
}
