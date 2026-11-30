"""Nouvelle page (Google Ads, nov. 2026) : la radiothérapie palliative.
Requêtes couvertes : radiothérapie palliative, antalgique, antalgique osseuse, hémostatique, radiothérapie douleurs,
radiothérapie pour métastases osseuses, radiothérapie métastases cérébrales, radiothérapie de confort.
Formulations reprises des pages métastases osseuses et vertébrales (cohérence du site)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

TABLEAU = (
    '<div class="tbl-wrap"><table class="empile"><thead><tr><th>Situation</th><th>Ce que la radiothérapie peut apporter</th></tr>'
    "</thead><tbody>"
    '<tr><td data-label="Situation">Douleur d\'une métastase osseuse</td><td data-label="Ce que la radiothérapie peut apporter">'
    "Soulager la douleur, souvent en une à quelques séances</td></tr>"
    '<tr><td data-label="Situation">Compression de la moelle épinière</td><td data-label="Ce que la radiothérapie peut apporter">'
    "Protéger la moelle et la marche, en urgence, parfois après une chirurgie</td></tr>"
    '<tr><td data-label="Situation">Métastases cérébrales</td><td data-label="Ce que la radiothérapie peut apporter">'
    "Contrôler les lésions et soulager les maux de tête ou les troubles neurologiques</td></tr>"
    '<tr><td data-label="Situation">Saignement d\'une tumeur</td><td data-label="Ce que la radiothérapie peut apporter">'
    "Arrêter ou réduire le saignement (radiothérapie dite hémostatique)</td></tr>"
    '<tr><td data-label="Situation">Tumeur qui comprime ou bouche un organe</td>'
    '<td data-label="Ce que la radiothérapie peut apporter">Réduire la gêne pour respirer, avaler ou uriner</td></tr>'
    "</tbody></table></div>")

P = {
    "slug": "radiotherapie-palliative-casablanca",
    "date": "2026-11-30",
    "titre": "Radiothérapie palliative à Casablanca : soulager la douleur",
    "description": "Radiothérapie palliative à Casablanca : soulager une douleur osseuse, un saignement ou une compression, en "
                   "quelques séances. Pour qui, résultats, effets.",
    "ariane": [("Accueil", "/"), ("Traitements", "traitements-cancer-casablanca"), ("Radiothérapie", "radiotherapie-cancer-casablanca")],
    "ariane_courant": "Radiothérapie palliative",
    "surtitre": "Radiothérapie",
    "h1": "Radiothérapie palliative à Casablanca : soulager la douleur et les symptômes",
    "chapo": "<strong>La radiothérapie ne sert pas seulement à guérir : elle est aussi l'un des traitements les plus efficaces "
             "pour soulager.</strong> Une douleur due à une métastase osseuse, un saignement, une tumeur qui comprime un organe peuvent "
             "souvent être traités en une à quelques séances courtes, avec peu d'effets secondaires.",
    "image": {"base": "metastase-casablanca", "avif": True, "alt": "Radiothérapie palliative pour soulager la douleur"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Le but</strong> : soulager un symptôme et améliorer la qualité de vie, quand le cancer s'est étendu.</li>"
            "<li><strong>Combien de séances ?</strong> Souvent une à dix, parfois une seule.</li>"
            "<li><strong>Efficace ?</strong> La douleur d'une métastase osseuse est soulagée chez la majorité des patients, en quelques "
            "jours à quelques semaines, pour plusieurs mois.</li>"
            "<li><strong>Effets secondaires</strong> : en général légers et passagers, car la dose est modérée et la zone limitée.</li>"
            "<li><strong>Peut-on la refaire ?</strong> Oui, sur la même zone dans certains cas, ou sur une autre zone.</li></ul></div>"},
        {"id": "situations", "court": "Dans quelles situations ?", "titre": "Dans quelles situations ?", "html":
            "<p>La radiothérapie palliative est proposée quand un cancer qui s'est étendu provoque un symptôme gênant. Elle traite "
            "uniquement la zone responsable :</p>" + TABLEAU +
            '<p>Voir aussi <a href="metastases-osseuses-casablanca">les métastases osseuses</a>, '
            '<a href="metastases-vertebrales-casablanca">les métastases vertébrales</a> et '
            '<a href="metastases-cerebrales-casablanca">les métastases cérébrales</a>.</p>'},
        {"id": "douleur", "court": "Soulager la douleur", "titre": "La radiothérapie antalgique des métastases osseuses", "html":
            "<p>C'est la situation la plus fréquente. La radiothérapie est le <strong>traitement de référence des métastases "
            "osseuses douloureuses</strong>. Elle agit sur la tumeur qui irrite l'os, et la douleur diminue progressivement : en "
            "quelques jours à quelques semaines.</p>"
            "<p>Une seule séance est souvent aussi efficace que plusieurs pour soulager la douleur ; plusieurs séances peuvent être "
            "préférées dans certaines situations, par exemple quand l'os est fragilisé. Pendant ce temps, vos antalgiques sont adaptés : "
            "ne les arrêtez pas sans avis médical, la baisse se fait progressivement.</p>"
            "<p>Une douleur peut augmenter brièvement dans les jours qui suivent la séance : ce « flare » est passager et se soulage "
            "par un traitement de courte durée.</p>"},
        {"id": "urgence", "court": "Les urgences", "titre": "Les situations urgentes", "html":
            "<p>Une métastase dans une vertèbre peut comprimer la <strong>moelle épinière</strong>. Les signes d'alerte sont une "
            "faiblesse ou des fourmillements dans les jambes, une difficulté à marcher, des troubles pour uriner ou aller à la selle, "
            "associés à une douleur du dos.</p>"
            '<div class="cta-medical"><div><div>Ces signes imposent d\'aller aux urgences, le jour même.</div><div>La compression '
            "de la moelle se traite d'autant mieux qu'elle est prise en charge vite : par corticoïdes, radiothérapie et parfois "
            "chirurgie.</div></div><a href=\"contact\">Adresses des hôpitaux →</a></div>"},
        {"id": "deroulement", "court": "Déroulement", "titre": "Comment se passe le traitement ?", "html":
            "<ol><li><strong>La consultation</strong> : le Dr Bentahila examine la zone douloureuse, relit l'imagerie et discute avec "
            "vous du nombre de séances.</li>"
            "<li><strong>Le scanner de préparation</strong>, dans la position du traitement, souvent le même jour ou dans les jours "
            "qui suivent : le traitement peut commencer rapidement.</li>"
            "<li><strong>Les séances</strong> : quelques minutes chacune, sans douleur. Si rester allongé est difficile, un "
            "antalgique est donné avant.</li>"
            "<li><strong>Le suivi</strong> : l'effet sur la douleur est évalué dans les semaines qui suivent, en lien avec votre "
            "oncologue et votre médecin traitant.</li></ol>"
            "<p>Quand les métastases sont peu nombreuses et que l'état général est bon, une "
            '<a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>, plus précise et à dose plus '
            'élevée, peut viser un contrôle durable : voir <a href="oligometastases-casablanca">les oligométastases</a>.</p>'},
        {"id": "effets", "court": "Effets secondaires", "titre": "Les effets secondaires", "html":
            "<p>Ils dépendent de la zone traitée et restent en général légers : fatigue passagère, rougeur de la peau, nausées si le "
            "ventre est dans le champ, gêne pour avaler si l'œsophage l'est. Ils apparaissent pendant le traitement ou dans les jours "
            'qui suivent et disparaissent ensuite. Voir <a href="effets-secondaires-radiotherapie-casablanca">les effets secondaires '
            "de la radiothérapie</a>.</p>"
            "<p>La radiothérapie palliative se combine avec les autres soins : traitements du cancer, antalgiques, kinésithérapie, "
            "soutien nutritionnel et psychologique. Son but est toujours le même : que vous viviez mieux.</p>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle réalise les radiothérapies "
        "palliatives et stéréotaxiques, en lien avec votre oncologue, votre chirurgien et l'équipe qui traite votre douleur.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, CNOPS, "
        "FAR ou mutuelle privée) avant le début de la radiothérapie. La reconnaissance en affection de longue durée (ALD) réduit "
        "fortement la part restant à votre charge.</li>"
        "<li><strong>À apporter :</strong> la dernière imagerie (scanner, IRM, scintigraphie ou TEP-scanner) sur CD ou clé USB, les "
        "comptes rendus et la liste de vos médicaments contre la douleur.</li></ul>",
    "faq": [
        ("Qu'est-ce que la radiothérapie palliative ?",
         "Une radiothérapie dont le but est de soulager un symptôme (douleur, saignement, compression) et d'améliorer la qualité de "
         "vie, quand le cancer s'est étendu."),
        ("Combien de séances faut-il ?",
         "Souvent une à dix. Pour une douleur osseuse, une seule séance suffit souvent."),
        ("En combien de temps la douleur diminue-t-elle ?",
         "En quelques jours à quelques semaines. La douleur peut augmenter brièvement juste après la séance : c'est passager. Vos "
         "antalgiques sont diminués progressivement, avec votre médecin."),
        ("La radiothérapie palliative veut-elle dire que c'est la fin ?",
         "Non. Elle sert à vivre mieux, souvent pendant de longs mois, en parallèle des traitements du cancer."),
        ("Peut-on refaire une radiothérapie au même endroit ?",
         "Oui, dans certains cas, si la douleur revient. La décision tient compte de la dose déjà reçue."),
        ("Quels signes doivent faire consulter en urgence ?",
         "Une faiblesse ou des fourmillements dans les jambes, une difficulté à marcher ou des troubles pour uriner, avec une douleur "
         "du dos : ils peuvent signaler une compression de la moelle épinière."),
    ],
    "lexique": [
        ("Palliatif", "qui vise à soulager et à améliorer la qualité de vie, quand la guérison n'est pas possible"),
        ("Antalgique", "qui calme la douleur"),
        ("Hémostatique", "qui arrête un saignement"),
        ("Métastase", "localisation d'un cancer à distance de l'organe où il a commencé"),
        ("Compression médullaire", "écrasement de la moelle épinière par une tumeur, une urgence"),
        ("Flare", "augmentation passagère de la douleur dans les jours qui suivent la séance"),
    ],
    "sources": [
        ("ASTRO — Radiothérapie palliative des métastases osseuses, recommandations (mise à jour 2024)",
         "confirme qu'une séance unique soulage la douleur aussi bien que plusieurs dans la plupart des cas."),
        ("ESMO — Bone health in cancer, recommandations de pratique clinique (2020)",
         "décrivent la prise en charge urgente de la compression de la moelle épinière."),
        ("ESMO — Prise en charge de la douleur du cancer chez l'adulte, recommandations (2018)",
         "placent la radiothérapie parmi les traitements de la douleur osseuse, avec les antalgiques."),
    ],
    "sujet": {"@type": "RadiationTherapy", "name": "Radiothérapie palliative",
              "alternateName": ["Radiothérapie antalgique", "Radiothérapie hémostatique", "Radiothérapie de confort"]},
    "precedent": ("Radiothérapie stéréotaxique", "radiotherapie-stereotaxique-sbrt-casablanca"),
    "suivant": ("Métastases osseuses", "metastases-osseuses-casablanca"),
    "liees": [("Catégorie", "Radiothérapie", "radiotherapie-cancer-casablanca"),
              ("Situation", "Métastases osseuses", "metastases-osseuses-casablanca"),
              ("Situation", "Métastases vertébrales", "metastases-vertebrales-casablanca"),
              ("Situation", "Métastases cérébrales", "metastases-cerebrales-casablanca"),
              ("Traitement", "Radiothérapie stéréotaxique", "radiotherapie-stereotaxique-sbrt-casablanca"),
              ("Catégorie", "Métastases", "metastases-casablanca")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
