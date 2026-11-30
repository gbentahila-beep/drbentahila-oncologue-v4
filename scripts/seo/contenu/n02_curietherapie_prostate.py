"""Nouvelle page : curiethérapie de la prostate à haut débit à Casablanca.
Pratique confirmée par le Dr : curiethérapie de prostate à HAUT DÉBIT uniquement, sur place à l'Hôpital Cheikh Khalifa,
dans une clinique partenaire pour les patients suivis à l'Hôpital Général."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "curietherapie-prostate-casablanca",
    "date": "2026-11-30",
    "titre": "Curiethérapie de la prostate à Casablanca (haut débit)",
    "description": "Curiethérapie de la prostate à haut débit à Casablanca : pour qui, déroulement, effets urinaires et sexuels, "
                   "suivi du PSA. Dr Rita Bentahila.",
    "ariane": [("Accueil", "/"), ("Traitements", "traitements-cancer-casablanca"), ("Curiethérapie", "curietherapie-casablanca")],
    "ariane_courant": "Curiethérapie de la prostate",
    "surtitre": "Curiethérapie",
    "h1": "Curiethérapie de la prostate à haut débit à Casablanca",
    "chapo": "<strong>La curiethérapie à haut débit traite la prostate de l'intérieur.</strong> De fines aiguilles guident une source "
             "radioactive pendant quelques minutes, puis tout est retiré. Elle est utilisée seule pour certains cancers localisés, ou en "
             "complément de la radiothérapie externe. Le Dr Rita Bentahila la réalise à Casablanca.",
    "image": {"base": "prostate", "avif": True, "alt": "Curiethérapie de la prostate à haut débit à Casablanca"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Pour qui ?</strong> Certains cancers localisés de la prostate : seule, ou associée à la radiothérapie externe et "
            "parfois à une hormonothérapie.</li>"
            "<li><strong>Comment ?</strong> Sous anesthésie, de fines aiguilles sont placées dans la prostate à travers la peau du périnée, "
            "guidées par échographie, sans incision. L'irradiation dure quelques minutes.</li>"
            "<li><strong>Combien de séances ?</strong> Le plus souvent une ou deux.</li>"
            "<li><strong>Hospitalisation ?</strong> Courte : retour à domicile le jour même ou le lendemain.</li>"
            "<li><strong>Où ?</strong> À l'Hôpital Cheikh Khalifa ; pour les patients suivis à l'Hôpital Général, dans une clinique partenaire.</li>"
            "</ul></div>"},
        {"id": "pour-qui", "court": "Pour qui ?", "titre": "Pour qui ?", "html":
            '<p>La curiethérapie fait partie des traitements reconnus du <a href="cancer-prostate-casablanca">cancer de la prostate</a> '
            "localisé. Elle est proposée dans trois situations :</p><ul>"
            "<li><strong>Seule</strong>, pour certains cancers localisés de risque faible ou intermédiaire, quand un traitement est préféré "
            "à la surveillance.</li>"
            "<li><strong>En complément de la radiothérapie externe</strong>, pour les cancers de risque intermédiaire ou élevé : elle augmente "
            "la dose dans la prostate après quelques semaines de rayons externes, souvent avec une hormonothérapie.</li>"
            "<li><strong>En cas de récidive</strong> dans la prostate après une première radiothérapie, dans des cas sélectionnés.</li></ul>"
            "<p>Elle ne convient pas à tous : une prostate très volumineuse, des troubles urinaires importants ou une ancienne opération de la "
            "prostate par les voies naturelles peuvent la contre-indiquer. Le bilan (IRM, volume de la prostate, qualité du jet urinaire) "
            "permet de décider avec vous.</p>"},
        {"id": "deroulement", "court": "Déroulement", "titre": "Le déroulement", "html":
            "<ol><li><strong>La préparation</strong> : IRM de la prostate, consultation d'anesthésie et explications sur la journée.</li>"
            "<li><strong>La mise en place</strong> : sous rachianesthésie ou anesthésie générale, une sonde urinaire est posée, puis de fines "
            "aiguilles sont introduites dans la prostate à travers le périnée, sous contrôle échographique. Il n'y a pas d'incision.</li>"
            "<li><strong>Le calcul du plan</strong> : la dose est calculée sur les images, au millimètre, pour traiter la prostate en protégeant "
            "l'urètre et le rectum.</li>"
            "<li><strong>L'irradiation</strong> : la source passe dans les aiguilles pendant quelques minutes, puis elle est retirée.</li>"
            "<li><strong>Le retrait</strong> des aiguilles et, le plus souvent, de la sonde ; retour à domicile le jour même ou le lendemain.</li></ol>"
            "<h3>Haut débit ou grains permanents ?</h3>"
            "<p>Il existe deux techniques de curiethérapie de prostate. Avec les grains permanents, de petites sources sont laissées "
            "définitivement dans la prostate. Avec le <strong>haut débit</strong>, que pratique le Dr Bentahila, rien ne reste dans votre corps : "
            "la source est retirée à la fin de la séance, sans précaution particulière à la maison. Les deux techniques sont reconnues par les "
            "recommandations ; le choix dépend de la situation.</p>"},
        {"id": "effets", "court": "Effets secondaires", "titre": "Les effets secondaires", "html":
            "<ul><li><strong>Urinaires</strong> : brûlures, envies fréquentes ou jet plus faible pendant quelques semaines, soulagés par un "
            "traitement. Une difficulté à uriner nécessitant une sonde quelques jours est rare.</li>"
            "<li><strong>Sexuels</strong> : l'érection peut diminuer progressivement au fil des mois ou des années, plutôt moins souvent "
            "qu'après une chirurgie ; des traitements efficaces existent. Le volume de l'éjaculation peut diminuer, et un peu de sang dans "
            "le sperme est possible au début, sans gravité.</li>"
            "<li><strong>Rectaux</strong> : rares, grâce à la précision du traitement.</li></ul>"
            '<div class="cta-medical"><div><div>Une curiethérapie de prostate vous a été proposée ?</div><div>Le Dr Rita Bentahila vous '
            'explique ses avantages et ses limites en consultation à Casablanca.</div></div><a href="contact">Prendre rendez-vous →</a></div>'},
        {"id": "suivi", "court": "Suivi du PSA", "titre": "Le suivi après le traitement", "html":
            "<p>Le PSA baisse lentement, sur un à deux ans. Il est contrôlé tous les 3 à 6 mois au début, avec une consultation. "
            "Une remontée passagère du PSA, appelée « rebond », est possible dans les premières années : elle ne signifie pas une récidive "
            "et se corrige seule. Votre médecin interprète l'évolution sur plusieurs dosages.</p>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à la curiethérapie urologique à "
        "l'Institut Gustave Roussy, elle pose l'indication avec votre urologue, réalise la curiethérapie et coordonne, si besoin, la "
        "radiothérapie externe et l'hormonothérapie.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa ; pour les patients suivis à l'Hôpital Général "
        "de Casablanca, dans une clinique partenaire.</li>"
        "<li><strong>Prise en charge :</strong> comme pour la radiothérapie, une demande d'accord préalable est envoyée à votre caisse "
        "(CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle privée) avant de commencer. La reconnaissance en affection de longue durée (ALD), "
        "à demander, réduit fortement la part restant à votre charge.</li>"
        "<li><strong>À apporter :</strong> compte rendu de biopsie, IRM de la prostate sur CD ou clé USB, derniers dosages du PSA.</li></ul>",
    "faq": [
        ("La curiethérapie de prostate est-elle douloureuse ?",
         "Elle se fait sous anesthésie : vous ne sentez pas la mise en place des aiguilles. Une gêne au niveau du périnée est possible "
         "quelques jours, soulagée par des antalgiques simples."),
        ("Suis-je radioactif après la séance ?",
         "Non. Avec la curiethérapie à haut débit, la source est retirée à la fin de la séance : aucune précaution n'est nécessaire avec vos proches."),
        ("Combien de temps dure l'hospitalisation ?",
         "Le plus souvent, vous rentrez chez vous le jour même ou le lendemain. Les activités habituelles reprennent en quelques jours."),
        ("Vais-je perdre mes érections ?",
         "Pas forcément. L'érection peut diminuer progressivement, plutôt moins souvent qu'après une chirurgie, et des traitements "
         "efficaces existent. Le risque dépend aussi de votre âge, de vos érections avant le traitement et d'une éventuelle hormonothérapie."),
        ("Curiethérapie, radiothérapie externe ou chirurgie : que choisir ?",
         "Pour un cancer localisé, ces traitements sont souvent d'efficacité comparable ; ils diffèrent par leurs effets et leur déroulement. "
         "Le choix se fait avec vous, avec votre urologue et votre oncologue radiothérapeute. Un deuxième avis est possible."),
        ("La curiethérapie est-elle prise en charge ?",
         "Oui, comme la radiothérapie : une demande d'accord préalable est envoyée à votre caisse avant le début du traitement. "
         "La reconnaissance en ALD réduit fortement le reste à charge."),
    ],
    "lexique": [
        ("Curiethérapie à haut débit", "la source radioactive passe quelques minutes dans des aiguilles, puis elle est retirée"),
        ("Périnée", "zone de peau située entre les bourses et l'anus, par laquelle passent les aiguilles"),
        ("PSA", "protéine sécrétée par la prostate, dosée dans le sang pour suivre l'efficacité du traitement"),
        ("Rebond du PSA", "remontée passagère du PSA après une radiothérapie ou une curiethérapie, sans signification de récidive"),
    ],
    "sources": [
        ("EAU – EANM – ESTRO – ESUR – ISUP – SIOG — Recommandations européennes sur le cancer de la prostate",
         "placent la curiethérapie, seule ou en complément de la radiothérapie externe, parmi les traitements de référence du cancer localisé."),
        ("Association française d'urologie (CCAFU) — Recommandations françaises sur le cancer de la prostate",
         "précisent les indications de la curiethérapie selon le groupe de risque."),
        ("GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie de prostate à haut débit",
         "décrivent la technique, le calcul de dose et les contre-indications."),
        ("SFRO — RECORAD, recommandations françaises de radiothérapie et de curiethérapie (2022)",
         "fixent les doses et les associations de référence."),
    ],
    "sujet": {"@type": "RadiationTherapy", "name": "Curiethérapie de la prostate à haut débit",
              "alternateName": ["Curiethérapie HDR de la prostate", "Brachythérapie prostatique à haut débit"],
              "relevantSpecialty": "https://schema.org/Oncologic"},
    "precedent": ("Curiethérapie gynécologique", "curietherapie-gynecologique-casablanca"),
    "suivant": ("Cancer de la prostate", "cancer-prostate-casablanca"),
    "liees": [("Catégorie", "Curiethérapie", "curietherapie-casablanca"),
              ("Localisation", "Cancer de la prostate", "cancer-prostate-casablanca"),
              ("Article", "Symptômes du cancer de la prostate", "cancer-prostate-symptomes-casablanca"),
              ("Traitement", "Radiothérapie externe", "radiotherapie-externe-casablanca"),
              ("Traitement", "Hormonothérapie", "hormonotherapie-casablanca"),
              ("Avis", "Deuxième avis", "second-avis-cancer-maroc")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
