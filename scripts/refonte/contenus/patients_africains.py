# Modèle E — patients venant d'Afrique (absorbe l'ancienne page « continuité des soins Maroc-Afrique »).
from _modele_d import grille

CONTENT = {
    "fichier": "patients-africains-cancer-maroc.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Se faire soigner du cancer au Maroc depuis l'Afrique | Dr Rita Bentahila, Casablanca",
    "headline": "Se faire soigner du cancer au Maroc : patients d'Afrique francophone",
    "remplacements": [("<h1 class=pg-h1>Se faire soigner du cancer au Maroc — Patients d'Afrique francophone à "
                       "Casablanca</h1>",
                       "<h1 class=pg-h1>Se faire soigner du cancer au Maroc : patients d'Afrique francophone</h1>")],
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\">Chaque année, des patients du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon, "
        "de Mauritanie et d'autres pays d'Afrique viennent à Casablanca pour leur traitement du cancer. "
        "<strong>Votre dossier peut être étudié avant le voyage</strong>, pour savoir quel traitement est proposé et "
        "combien de temps prévoir sur place. Au retour, le suivi est organisé avec votre médecin dans votre pays.</p>"
    ),
    "sections": [
        {
            "id": "etapes",
            "titre": "Les étapes, de votre pays au retour",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Envoyez votre dossier</strong> au secrétariat par WhatsApp ou e-mail : comptes rendus de "
                 "biopsie, d'opération, d'imagerie et prises de sang récentes.</li>"
                 "<li><strong>Le dossier est étudié</strong> : vous recevez une première orientation, une estimation de "
                 "la durée du séjour et la liste des examens éventuellement à compléter.</li>"
                 "<li><strong>À Casablanca</strong>, une consultation confirme le traitement, puis celui-ci "
                 "commence.</li>"
                 "<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour votre médecin, et le suivi est "
                 "organisé à distance avec lui.</li>"
                 "</ol>"
                 "<p>Un avis à distance ne remplace pas la consultation : le traitement est toujours confirmé après "
                 "vous avoir examiné.</p>"),
                ("cta", {"titre": "Faire étudier votre dossier avant de venir",
                         "texte": "Envoyez vos comptes rendus au secrétariat du Dr Rita Bentahila par WhatsApp ou "
                                  "e-mail."}),
            ],
        },
        {
            "id": "duree",
            "titre": "Combien de temps rester à Casablanca ?",
            "blocs": [
                ("table", (["Traitement", "Durée habituelle sur place"], [
                    ["Consultation et avis, avec examens complémentaires", "Quelques jours"],
                    ["Radiothérapie seule", "De une à six semaines selon le cancer"],
                    ["Radiothérapie associée à une chimiothérapie", "Souvent six à huit semaines"],
                    ["Radiothérapie stéréotaxique", "Une à deux semaines"],
                    ["Chimiothérapie", "Selon le protocole : parfois une partie des cures peut se faire au pays"],
                ])),
                ("html", "<p>La durée exacte vous est indiquée après l'étude de votre dossier.</p>"),
            ],
        },
        {
            "id": "pratique",
            "titre": "Préparer le voyage",
            "blocs": [
                ("acc", [
                    {"q": "Faut-il un visa ?",
                     "a": "Cela dépend de votre nationalité : beaucoup de pays d'Afrique francophone en sont dispensés "
                          "pour un court séjour, d'autres non. Vérifiez auprès de l'ambassade du Maroc. Une attestation "
                          "de rendez-vous peut vous être remise pour faciliter les démarches."},
                    {"q": "Quels documents apporter ?",
                     "a": "Passeport, tous les comptes rendus médicaux, les images (CD ou clé USB), la liste de vos "
                          "médicaments et, si possible, une lettre de votre médecin."},
                    {"q": "Où loger ?",
                     "a": "Hôtels, résidences hôtelières ou appartements meublés pour les séjours longs. Le logement "
                          "n'est pas organisé par l'hôpital ; choisissez-le près de l'établissement où vous serez "
                          "traité pour limiter les trajets."},
                    {"q": "Puis-je venir accompagné ?",
                     "a": "Oui, c'est même conseillé. Un proche peut vous soutenir au quotidien et assister aux "
                          "consultations avec votre accord."},
                    {"q": "Combien cela coûte-t-il ?",
                     "a": "Le coût dépend du cancer et du traitement. Une estimation vous est remise avant le début du "
                          "traitement. Renseignez-vous aussi sur ce que votre assurance ou votre employeur peut "
                          "prendre en charge."},
                ]),
            ],
        },
        {
            "id": "retour",
            "titre": "Le suivi au retour dans votre pays",
            "blocs": [
                ("html",
                 "<p>La continuité des soins est préparée dès le départ :</p>"
                 "<ul>"
                 "<li>un compte rendu détaillé du traitement reçu est remis pour votre médecin ;</li>"
                 "<li>les examens de contrôle peuvent souvent être faits dans votre pays, et leurs résultats envoyés au "
                 "secrétariat ;</li>"
                 "<li>votre médecin peut échanger avec le Dr Bentahila si besoin ;</li>"
                 "<li>une nouvelle venue n'est proposée que si elle est utile.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "cancers",
            "titre": "Selon votre cancer",
            "blocs": [
                ("html", grille([
                    ("traitement-cancer-sein-maroc-patientes-afrique", "Cancer du sein",
                     "Venir de l'étranger pour une radiothérapie ou un traitement médical du sein."),
                    ("cancer-prostate-radiotherapie-maroc-afrique", "Cancer de la prostate",
                     "Radiothérapie et curiethérapie de la prostate pour les patients venant d'Afrique."),
                    ("cancers-digestifs-traitement-maroc-afrique", "Cancers digestifs",
                     "Rectum, œsophage, estomac, côlon : organiser son traitement à Casablanca."),
                    ("cancers-gynecologiques-casablanca", "Cancers gynécologiques",
                     "Col de l'utérus, endomètre, ovaire : radiothérapie et curiethérapie."),
                    ("traitement-cancer-maroc", "Se soigner au Maroc",
                     "Le guide pratique pour tous les patients venant de l'étranger."),
                    ("second-avis-cancer-maroc", "Deuxième avis",
                     "Faire relire son dossier avant de décider."),
                ])),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca, formée à Paris, "
                 "Bordeaux et Lausanne. Elle étudie les dossiers avant le voyage, assure les traitements médicaux et la "
                 "radiothérapie, puis organise le suivi avec votre médecin. Les échanges se font en français.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi).</p>"),
            ],
        },
    ],
    "description": "Patients d'Afrique : se faire soigner du cancer à Casablanca. Envoi du dossier, durée du séjour, "
                   "visa, logement et suivi au retour. Dr Rita Bentahila.",
    "faq_titre": "Questions fréquentes des patients venant d'Afrique",
    "faq": [
        ("Comment se faire soigner d'un cancer au Maroc depuis l'Afrique ?",
         "Envoyez d'abord votre dossier au secrétariat. Après son étude, vous recevez une orientation et une estimation "
         "de la durée du séjour, puis le traitement est confirmé en consultation à Casablanca."),
        ("Mon dossier peut-il être étudié avant de venir ?",
         "Oui. C'est même conseillé, pour préparer le séjour et éviter des examens en double."),
        ("Combien de temps faut-il rester ?",
         "De quelques jours pour un avis à six à huit semaines pour une radiothérapie associée à une chimiothérapie."),
        ("Faut-il un visa pour le Maroc ?",
         "Cela dépend de votre nationalité. Vérifiez auprès de l'ambassade du Maroc dans votre pays."),
        ("Comment se passe le suivi après le retour ?",
         "Un compte rendu est remis pour votre médecin, et les examens de contrôle peuvent souvent être faits dans "
         "votre pays, avec un suivi à distance."),
        ("Dans quelle langue se passent les consultations ?",
         "En français. L'arabe et l'anglais sont aussi parlés."),
    ],
}
