"""Nouvelle page : curiethérapie gynécologique (col de l'utérus, endomètre) à Casablanca.
Pratique confirmée par le Dr : curiethérapie à haut débit du col et de l'endomètre, sur place à l'Hôpital Cheikh Khalifa,
dans une clinique partenaire pour les patientes suivies à l'Hôpital Général."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "curietherapie-gynecologique-casablanca",
    "date": "2026-11-30",
    "titre": "Curiethérapie gynécologique à Casablanca : col, endomètre",
    "description": "Curiethérapie à haut débit du col de l'utérus et de l'endomètre à Casablanca : pour qui, déroulement des séances, "
                   "effets, vie intime. Dr Bentahila.",
    "ariane": [("Accueil", "/"), ("Traitements", "traitements-cancer-casablanca"), ("Curiethérapie", "curietherapie-casablanca")],
    "ariane_courant": "Curiethérapie gynécologique",
    "surtitre": "Curiethérapie",
    "h1": "Curiethérapie gynécologique à Casablanca : col de l'utérus et endomètre",
    "chapo": "<strong>La curiethérapie est une étape clé du traitement de nombreux cancers du col de l'utérus et de l'endomètre.</strong> "
             "Elle délivre une dose élevée au plus près de la tumeur ou de la cicatrice vaginale, en protégeant la vessie et le rectum. "
             "Le Dr Rita Bentahila la réalise à haut débit, à Casablanca.",
    "image": {"base": "dr-bentahila-curietherapie-bloc", "avif": False,
              "alt": "Le Dr Rita Bentahila au bloc opératoire pendant une curiethérapie guidée par échographie"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Qu'est-ce que c'est ?</strong> Une radiothérapie interne : une source radioactive est placée dans le vagin ou l'utérus, "
            "au plus près de la zone à traiter, pendant quelques minutes, puis retirée.</li>"
            "<li><strong>Pour qui ?</strong> La plupart des cancers du col de l'utérus traités par radiothérapie, et de nombreux cancers de "
            "l'endomètre après la chirurgie.</li>"
            "<li><strong>Combien de séances ?</strong> En général 2 à 4, sur une à trois semaines.</li>"
            "<li><strong>Est-ce douloureux ?</strong> Pour le col, la mise en place se fait sous anesthésie. Pour l'endomètre, un simple "
            "cylindre est placé, sans anesthésie.</li>"
            "<li><strong>Où ?</strong> À l'Hôpital Cheikh Khalifa ; pour les patientes suivies à l'Hôpital Général, dans une clinique partenaire.</li>"
            "</ul></div>"},
        {"id": "col", "court": "Cancer du col de l'utérus", "titre": "Pour le cancer du col de l'utérus", "html":
            '<p>Quand un <a href="cancer-col-uterus-casablanca">cancer du col de l\'utérus</a> est traité par radiothérapie (formes localement '
            "avancées, ou quand la chirurgie n'est pas possible), le traitement se fait en deux temps : une radio-chimiothérapie externe "
            "d'environ cinq semaines, puis la curiethérapie. Les recommandations internationales la jugent <strong>indispensable</strong> : "
            "aucune autre technique, même très précise, n'atteint une dose aussi élevée sur la tumeur en protégeant autant les organes voisins.</p>"
            "<h3>Comment se passe une séance</h3><ol>"
            "<li><strong>La mise en place</strong> : sous anesthésie (générale ou rachianesthésie), un applicateur est placé dans l'utérus et le "
            "vagin ; de fines aiguilles sont parfois ajoutées pour couvrir toute la tumeur.</li>"
            "<li><strong>L'imagerie</strong> : un scanner ou une IRM est réalisé avec l'applicateur en place. Le plan de traitement est calculé "
            "au millimètre, pour vous seule.</li>"
            "<li><strong>L'irradiation</strong> : quelques minutes, dans une salle protégée, sous surveillance permanente. La source est ensuite "
            "retirée : vous n'êtes pas radioactive.</li>"
            "<li><strong>Le retrait</strong> de l'applicateur, puis le retour à domicile le jour même ou après une courte hospitalisation.</li></ol>"
            "<p>Il faut en général 3 ou 4 séances. L'ensemble du traitement (radiothérapie externe puis curiethérapie) doit idéalement être "
            "terminé en sept à huit semaines, car un traitement qui s'allonge perd en efficacité : les dates sont donc planifiées dès le début.</p>"},
        {"id": "endometre", "court": "Cancer de l'endomètre", "titre": "Pour le cancer de l'endomètre", "html":
            '<p>Après l\'ablation de l\'utérus pour un <a href="cancer-endometre-casablanca">cancer de l\'endomètre</a>, une curiethérapie du '
            "fond du vagin est souvent proposée pour réduire le risque de récidive à cet endroit, le plus fréquent. Elle est faite seule ou après "
            "une radiothérapie externe du bassin, selon les caractéristiques de la tumeur.</p><ul>"
            "<li>Un petit cylindre est placé dans le vagin, <strong>sans anesthésie</strong>, comme pour un examen gynécologique.</li>"
            "<li>L'irradiation dure quelques minutes, puis le cylindre est retiré.</li>"
            "<li>2 à 4 séances, sans hospitalisation, sur une à trois semaines.</li></ul>"
            '<p>Plus rarement, la curiethérapie est aussi utilisée pour les <a href="cancer-vagin-casablanca">cancers du vagin</a> et certaines récidives.</p>'},
        {"id": "effets", "court": "Effets et vie intime", "titre": "Effets secondaires et vie intime", "html":
            "<p>Les effets sont le plus souvent modérés et passagers : envies fréquentes d'uriner, brûlures urinaires, selles plus fréquentes, "
            "petits saignements ou pertes vaginales pendant quelques jours.</p>"
            "<p>À distance, la paroi du vagin peut devenir plus sèche et se rétrécir. Pour l'éviter, l'usage de dilatateurs vaginaux et la reprise "
            "des rapports, avec un lubrifiant, sont conseillés quelques semaines après la fin du traitement. N'hésitez pas à en parler : ces soins "
            "préservent la vie intime et facilitent les examens de surveillance.</p>"
            "<p>La fatigue, quand elle existe, est surtout liée à la radio-chimiothérapie qui précède la curiethérapie.</p>"
            '<div class="cta-medical"><div><div>Une curiethérapie vous a été proposée ?</div><div>Le Dr Rita Bentahila vous explique son '
            'déroulement en consultation à Casablanca.</div></div><a href="contact">Prendre rendez-vous →</a></div>'},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à la curiethérapie gynécologique à "
        "l'Institut Gustave Roussy, elle pose l'indication, réalise la curiethérapie et calcule le plan de traitement, en lien avec votre "
        "gynécologue et votre chirurgien.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa ; pour les patientes suivies à l'Hôpital Général "
        "de Casablanca, dans une clinique partenaire.</li>"
        "<li><strong>Prise en charge :</strong> comme pour la radiothérapie, une demande d'accord préalable est envoyée à votre caisse "
        "(CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle privée) avant de commencer. La reconnaissance en affection de longue durée (ALD), "
        "à demander, réduit fortement la part restant à votre charge.</li>"
        "<li><strong>À apporter :</strong> comptes rendus de biopsie et d'opération, IRM et scanner sur CD ou clé USB, derniers bilans sanguins.</li></ul>",
    "faq": [
        ("La curiethérapie du col est-elle douloureuse ?",
         "La mise en place de l'applicateur se fait sous anesthésie : vous ne sentez rien à ce moment-là. Une gêne dans le bas du ventre est "
         "possible ensuite ; elle est soulagée par des antalgiques simples."),
        ("Suis-je radioactive après la séance ?",
         "Non. Avec la curiethérapie à haut débit, la source est retirée à la fin de chaque séance : vous pouvez approcher vos proches, "
         "enfants et femmes enceintes compris."),
        ("Combien de séances faut-il ?",
         "En général 3 ou 4 pour le cancer du col de l'utérus, 2 à 4 pour le cancer de l'endomètre, à quelques jours d'intervalle."),
        ("Peut-on remplacer la curiethérapie par une radiothérapie externe ?",
         "Pour le cancer du col de l'utérus, non : aucune technique externe, même stéréotaxique, n'atteint la même dose sur la tumeur "
         "en protégeant autant la vessie et le rectum. Les recommandations la jugent indispensable."),
        ("Pourrai-je reprendre une vie intime ?",
         "Oui. Les rapports peuvent en général reprendre quelques semaines après la fin du traitement ; avec les dilatateurs, ils aident "
         "même à éviter le rétrécissement du vagin."),
        ("La curiethérapie est-elle prise en charge ?",
         "Oui, comme la radiothérapie : une demande d'accord préalable est envoyée à votre caisse avant le début du traitement. "
         "La reconnaissance en ALD réduit fortement le reste à charge."),
    ],
    "lexique": [
        ("Curiethérapie à haut débit", "la source radioactive est introduite quelques minutes par séance, puis retirée"),
        ("Applicateur", "petit dispositif placé dans l'utérus et le vagin qui guide la source au bon endroit"),
        ("Hystérectomie", "ablation chirurgicale de l'utérus"),
        ("Dilatateur vaginal", "tube lisse utilisé quelques minutes par jour pour garder le vagin souple après le traitement"),
    ],
    "sources": [
        ("ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer du col de l'utérus (2023)",
         "confirment que la curiethérapie guidée par l'image est indispensable après la radio-chimiothérapie, et que le traitement doit être "
         "mené sans retard."),
        ("ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer de l'endomètre (2021)",
         "précisent quand proposer une curiethérapie du fond vaginal après la chirurgie."),
        ("GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie gynécologique guidée par l'image",
         "imposent une planification sur IRM ou scanner, adaptée à chaque séance."),
        ("Étude PORTEC-2 (The Lancet, 2010)",
         "a montré que la curiethérapie vaginale protège aussi bien qu'une radiothérapie du bassin contre la récidive vaginale, avec moins "
         "d'effets digestifs."),
        ("SFRO — RECORAD, recommandations françaises de radiothérapie et de curiethérapie (2022)",
         "décrivent les techniques et les doses de référence pour chaque situation."),
    ],
    "sujet": {"@type": "RadiationTherapy", "name": "Curiethérapie gynécologique à haut débit",
              "alternateName": ["Curiethérapie utéro-vaginale", "Curiethérapie du fond vaginal", "Brachythérapie gynécologique"],
              "relevantSpecialty": "https://schema.org/Oncologic"},
    "precedent": ("Curiethérapie", "curietherapie-casablanca"),
    "suivant": ("Curiethérapie de la prostate", "curietherapie-prostate-casablanca"),
    "liees": [("Catégorie", "Curiethérapie", "curietherapie-casablanca"),
              ("Localisation", "Cancer du col de l'utérus", "cancer-col-uterus-casablanca"),
              ("Localisation", "Cancer de l'endomètre", "cancer-endometre-casablanca"),
              ("Catégorie", "Cancers gynécologiques", "cancers-gynecologiques-casablanca"),
              ("Traitement", "Radiothérapie externe", "radiotherapie-externe-casablanca"),
              ("Patient", "Effets secondaires", "effets-secondaires-radiotherapie-casablanca")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
