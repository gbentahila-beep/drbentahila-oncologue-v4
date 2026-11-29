# Modèle E — cancer du sein, patientes venant d'Afrique.
from _modele_e import page_e

CONTENT = page_e(
    fichier="traitement-cancer-sein-maroc-patientes-afrique.html",
    nom="cancer du sein",
    page_medicale="cancer-sein-casablanca",
    titre_page="Cancer du sein : se soigner à Casablanca depuis l'Afrique",
    headline="Cancer du sein : venir se faire traiter à Casablanca depuis l'Afrique",
    remplacements=[
        ("<h1 class=pg-h1>Cancer du sein : traitement à Casablanca pour les patientes d'Afrique francophone</h1>",
         "<h1 class=pg-h1>Cancer du sein : venir se faire traiter à Casablanca depuis l'Afrique</h1>"),
    ],
    intro="Des patientes du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon et d'autres pays d'Afrique "
          "viennent à Casablanca pour la <strong>radiothérapie</strong> ou les <strong>traitements médicaux</strong> "
          "de leur cancer du sein. Votre dossier peut être étudié avant le voyage. L'hormonothérapie, souvent prise "
          "pendant plusieurs années, se poursuit ensuite dans votre pays.",
    dossier=[
        "le compte rendu de la biopsie et, si vous avez été opérée, celui de l'opération (anatomopathologie), avec "
        "les résultats des récepteurs hormonaux et de HER2 ;",
        "la mammographie, l'échographie et, si elles ont été faites, l'IRM ou le scanner, avec les images ;",
        "les traitements déjà reçus (chimiothérapie, chirurgie, hormonothérapie), avec les dates ;",
        "une prise de sang récente, vos autres maladies et médicaments.",
    ],
    durees=[
        ["Avis et examens complémentaires", "Quelques jours"],
        ["Radiothérapie après chirurgie", "Le plus souvent trois à cinq semaines, parfois une seule"],
        ["Chimiothérapie", "Plusieurs mois : parfois une partie des cures peut se faire dans votre pays"],
    ],
    sur_place="Venir accompagnée est conseillé. Pendant la radiothérapie, les séances ont lieu en semaine : le week-end "
              "reste libre.",
    retour="Au retour, vous recevez un compte rendu détaillé. L'hormonothérapie, quand elle est prescrite, se poursuit "
           "avec votre médecin, et les contrôles (examen, mammographie) se font dans votre pays, avec un suivi à "
           "distance si besoin.",
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle étudie votre dossier "
         "avant le voyage, réalise la radiothérapie du sein, prescrit les traitements médicaux et organise le suivi avec "
         "votre médecin.",
    faq=[
        ("Peut-on venir uniquement pour la radiothérapie ?",
         "Oui. L'opération et la chimiothérapie peuvent être faites dans votre pays, et la radiothérapie à "
         "Casablanca."),
        ("Combien de temps faut-il rester pour une radiothérapie du sein ?",
         "Le plus souvent trois à cinq semaines, parfois une seule, selon le schéma proposé."),
        ("Quels documents envoyer ?",
         "Les comptes rendus de biopsie et d'opération, l'imagerie avec les images, et les traitements déjà reçus."),
        ("L'hormonothérapie peut-elle être suivie dans mon pays ?",
         "Oui. Elle se prend en comprimés ou en injections, avec un suivi par votre médecin."),
        ("Puis-je venir accompagnée ?",
         "Oui, c'est conseillé, pour le soutien au quotidien et les consultations."),
    ],
    description="Cancer du sein : venir de l'Afrique pour un traitement à Casablanca. Dossier à envoyer, durée du "
                "séjour, suivi au retour. Dr Rita Bentahila.",
)
