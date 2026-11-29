# Modèle E — cancers digestifs, patients venant d'Afrique.
from _modele_e import page_e

CONTENT = page_e(
    fichier="cancers-digestifs-traitement-maroc-afrique.html",
    nom="cancers digestifs",
    page_medicale="cancers-digestifs-casablanca",
    titre_page="Cancers digestifs : se faire traiter à Casablanca depuis l'Afrique | Dr Rita Bentahila",
    headline="Cancers digestifs : venir se faire traiter à Casablanca depuis l'Afrique",
    remplacements=[
        ("<h1 class=pg-h1>Cancers digestifs : traitement à Casablanca pour les patients d'Afrique francophone</h1>",
         "<h1 class=pg-h1>Cancers digestifs : venir se faire traiter à Casablanca depuis l'Afrique</h1>"),
        ("<span class=rel-card-title>SBRT métastases — patients africains</span>",
         "<span class=rel-card-title>Radiothérapie stéréotaxique</span>"),
    ],
    intro="Des patients de toute l'Afrique viennent à Casablanca pour le traitement d'un cancer du "
          "<strong>rectum</strong>, de l'<strong>œsophage</strong>, de l'<strong>estomac</strong>, du "
          "<strong>côlon</strong> ou du <strong>foie</strong>. Selon le cas, il s'agit d'une radiothérapie, souvent "
          "associée à une chimiothérapie, ou d'un traitement médical seul. Votre dossier peut être étudié avant le "
          "voyage.",
    dossier=[
        "le compte rendu de l'endoscopie (coloscopie ou fibroscopie) et de la biopsie (anatomopathologie) ;",
        "le scanner et, pour le rectum, l'IRM du bassin, avec les images ;",
        "le compte rendu d'opération si vous avez été opéré ;",
        "une prise de sang récente, avec les marqueurs si dosés, vos autres maladies et médicaments.",
    ],
    durees=[
        ["Avis et examens complémentaires", "Quelques jours"],
        ["Radiothérapie associée à une chimiothérapie (rectum, œsophage)", "Souvent cinq à six semaines"],
        ["Radiothérapie courte du rectum", "Environ une semaine"],
        ["Chimiothérapie", "Plusieurs mois : parfois en alternance avec votre pays"],
    ],
    sur_place="La chirurgie, quand elle est prévue, se fait souvent quelques semaines après la radiothérapie : elle "
              "peut être réalisée à Casablanca ou dans votre pays, selon ce qui est possible.",
    retour="Au retour, vous recevez un compte rendu détaillé pour votre médecin et votre chirurgien. Les examens de "
           "contrôle (scanner, prise de sang, endoscopie) peuvent souvent être faits dans votre pays, avec un suivi à "
           "distance.",
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle étudie votre dossier "
         "avant le voyage, réalise la radiothérapie, prescrit la chimiothérapie et les autres traitements médicaux, et "
         "organise le suivi avec votre gastro-entérologue et votre chirurgien.",
    faq=[
        ("Quels cancers digestifs peuvent être traités à Casablanca ?",
         "Les cancers du rectum, de l'œsophage, de l'estomac, du côlon, du foie et du pancréas, selon le traitement "
         "proposé."),
        ("Combien de temps faut-il rester ?",
         "Souvent cinq à six semaines pour une radiothérapie associée à une chimiothérapie, environ une semaine pour "
         "une radiothérapie courte du rectum."),
        ("L'opération peut-elle se faire dans mon pays ?",
         "Parfois, oui. Cela se discute selon le cancer et ce qui est possible dans votre pays."),
        ("Quels documents envoyer ?",
         "Les comptes rendus d'endoscopie, de biopsie et d'imagerie avec les images, et le compte rendu d'opération "
         "si vous avez été opéré."),
        ("Le suivi peut-il se faire dans mon pays ?",
         "Oui, le plus souvent, avec un compte rendu pour votre médecin et un suivi à distance."),
    ],
    description="Cancers digestifs : venir de l'Afrique pour un traitement à Casablanca (rectum, œsophage, estomac, "
                "côlon, foie). Dossier, durée du séjour, suivi.",
)
