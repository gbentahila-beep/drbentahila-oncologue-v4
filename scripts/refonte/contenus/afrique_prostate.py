# Modèle E — cancer de la prostate, patients venant d'Afrique.
from _modele_e import page_e

CONTENT = page_e(
    fichier="cancer-prostate-radiotherapie-maroc-afrique.html",
    nom="cancer de la prostate",
    page_medicale="cancer-prostate-casablanca",
    titre_page="Cancer de la prostate : se faire traiter à Casablanca depuis l'Afrique | Dr Rita Bentahila",
    headline="Cancer de la prostate : venir se faire traiter à Casablanca depuis l'Afrique",
    remplacements=[
        ("<h1 class=pg-h1>Cancer de la prostate : radiothérapie et traitement à Casablanca pour les patients d'Afrique "
         "francophone</h1>",
         "<h1 class=pg-h1>Cancer de la prostate : venir se faire traiter à Casablanca depuis l'Afrique</h1>"),
        ("<span class=rel-card-title>SBRT métastases — patients africains</span>",
         "<span class=rel-card-title>Radiothérapie stéréotaxique</span>"),
    ],
    intro="Des patients du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon et d'autres pays d'Afrique "
          "viennent à Casablanca pour la <strong>radiothérapie</strong> ou la <strong>curiethérapie</strong> de leur "
          "cancer de la prostate. Votre dossier peut être étudié avant le voyage. L'hormonothérapie et la surveillance "
          "du PSA peuvent ensuite se poursuivre dans votre pays, avec votre urologue.",
    dossier=[
        "les derniers résultats de PSA, avec les dates ;",
        "le compte rendu des biopsies de la prostate (anatomopathologie) ;",
        "l'IRM de la prostate et, si elles ont été faites, la scintigraphie osseuse ou le TEP-scanner, avec les "
        "images ;",
        "les traitements déjà reçus, notamment une hormonothérapie, avec les dates ;",
        "vos autres maladies et médicaments.",
    ],
    durees=[
        ["Avis et examens complémentaires", "Quelques jours"],
        ["Radiothérapie de la prostate", "De une à six semaines selon le schéma proposé"],
        ["Curiethérapie", "Quelques jours, parfois en complément d'une radiothérapie"],
        ["Radiothérapie stéréotaxique", "Une à deux semaines"],
    ],
    sur_place="Une hormonothérapie, quand elle est proposée, est souvent commencée avant la radiothérapie : elle peut "
              "parfois débuter dans votre pays, ce qui raccourcit le séjour.",
    retour="Au retour, vous recevez un compte rendu détaillé. Le PSA est contrôlé régulièrement dans votre pays et les "
           "résultats peuvent être envoyés au secrétariat. Les injections d'hormonothérapie se poursuivent avec votre "
           "urologue ou votre médecin.",
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle étudie votre dossier "
         "avant le voyage, réalise la radiothérapie et la curiethérapie de la prostate, prescrit l'hormonothérapie et "
         "organise le suivi avec votre urologue.",
    faq=[
        ("Peut-on venir à Casablanca uniquement pour la radiothérapie ?",
         "Oui. Le diagnostic et l'hormonothérapie peuvent être faits dans votre pays, et la radiothérapie à "
         "Casablanca."),
        ("Combien de temps faut-il rester ?",
         "De une à six semaines pour une radiothérapie, selon le schéma proposé. La durée exacte est indiquée après "
         "l'étude du dossier."),
        ("Quels documents envoyer ?",
         "Les PSA avec leurs dates, le compte rendu des biopsies, l'IRM de la prostate et les traitements déjà "
         "reçus."),
        ("Le suivi peut-il se faire dans mon pays ?",
         "Oui. Le PSA est contrôlé sur place et les résultats envoyés au secrétariat ; l'hormonothérapie se poursuit "
         "avec votre médecin."),
        ("Mon dossier peut-il être étudié avant de venir ?",
         "Oui, c'est même conseillé, pour préparer le séjour et éviter des examens en double."),
    ],
    description="Cancer de la prostate : venir de l'Afrique pour une radiothérapie à Casablanca. Dossier à envoyer, "
                "durée du séjour, suivi au retour. Dr Rita Bentahila.",
)
