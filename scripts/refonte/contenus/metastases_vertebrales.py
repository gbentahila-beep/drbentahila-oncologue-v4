from _modele_a import page_a
from metastases_osseuses import ALD_META, FAQ_META

CONTENT = page_a(
    fichier="metastases-vertebrales-casablanca.html",
    nom="les métastases vertébrales",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Des localisations dans les vertèbres d'un cancer qui a commencé ailleurs "
        "(sein, prostate, poumon, rein…). La colonne est l'endroit le plus fréquent des métastases osseuses.",
        "<strong>Les objectifs</strong> : soulager la douleur, maintenir la solidité de la colonne et protéger la "
        "moelle épinière.",
        "<strong>Quels traitements ?</strong> La radiothérapie, dont la radiothérapie stéréotaxique très précise ; "
        "parfois une consolidation de la vertèbre ou une chirurgie.",
        "<strong>Urgence</strong> : une faiblesse des jambes ou des troubles urinaires doivent faire consulter "
        "immédiatement.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre IRM de la colonne et le dossier de votre "
        "cancer.",
    ],
    comprendre=(
        "<p>Les vertèbres sont les os qui forment la colonne et protègent la moelle épinière. Une métastase peut "
        "provoquer une douleur du dos, fragiliser la vertèbre (risque de tassement) ou, plus rarement, appuyer sur la "
        "moelle épinière.</p>"
        '<div style="background:#fdecec;border-left:4px solid #c0392b;padding:.9rem 1.1rem;margin:1.2rem 0;'
        'border-radius:6px;"><strong>Consultez immédiatement aux urgences</strong> en cas de faiblesse, de lourdeur ou '
        "de fourmillements dans les jambes, de difficulté à marcher, de troubles pour uriner ou aller à la selle, ou "
        "d'une douleur du dos qui s'aggrave brutalement. Il peut s'agir d'une compression de la moelle épinière, "
        "qui se traite d'autant mieux qu'elle est prise en charge vite.</div>"
    ),
    examens=[
        ["IRM de toute la colonne", "Repérer les vertèbres atteintes et vérifier la moelle épinière"],
        ["Scanner de la colonne", "Évaluer la solidité de la vertèbre"],
        ["Scintigraphie ou TEP-scanner", "Faire le point sur les autres localisations"],
    ],
    traitements=(
        "<h3>La radiothérapie pour soulager</h3>"
        "<p>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> courte, en une ou quelques séances, "
        "soulage la douleur chez la majorité des patients.</p>"
        "<h3>La radiothérapie stéréotaxique</h3>"
        "<p>La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> délivre une dose "
        "élevée sur la métastase tout en protégeant la moelle épinière, avec une précision millimétrique. Elle offre un "
        "contrôle durable, notamment quand il y a peu de métastases, et permet parfois de retraiter une zone déjà "
        "irradiée.</p>"
        "<h3>Consolider la vertèbre</h3>"
        "<p>Une injection de ciment dans la vertèbre (vertébroplastie), réalisée par un radiologue ou un chirurgien, "
        "soulage et renforce une vertèbre fragilisée. En cas d'instabilité ou de compression, une chirurgie de la "
        "colonne peut être nécessaire, suivie d'une radiothérapie.</p>"
        "<h3>Les traitements médicaux</h3>"
        "<p>Les traitements du cancer d'origine et des médicaments qui renforcent l'os complètent la prise en charge.</p>"
    ),
    quotidien=[
        ("Puis-je continuer à bouger ?",
         "Oui, le plus souvent, en évitant les efforts violents et le port de charges lourdes. Un corset est parfois "
         "conseillé temporairement."),
        ("La radiothérapie de la colonne est-elle bien tolérée ?",
         "Oui. Les séances sont indolores. Selon la zone, une fatigue, des nausées ou une gêne pour avaler passagères "
         "sont possibles."),
        ("Quand dois-je consulter en urgence ?",
         "En cas de faiblesse ou de fourmillements des jambes, de difficulté à marcher, ou de troubles urinaires ou "
         "digestifs nouveaux."),
    ],
    faq=[
        ("Qu'est-ce qu'une métastase vertébrale ?",
         "Une localisation dans une vertèbre d'un cancer qui a commencé ailleurs. C'est l'endroit le plus fréquent des "
         "métastases osseuses."),
        ("La radiothérapie stéréotaxique protège-t-elle la moelle épinière ?",
         "Oui. Sa très grande précision permet de traiter la métastase tout en respectant strictement la dose reçue par "
         "la moelle."),
        ("Combien de séances ?",
         "Une à quelques séances pour soulager la douleur ou en stéréotaxie, selon la situation."),
        ("Faut-il opérer ?",
         "Seulement en cas d'instabilité de la colonne ou de compression de la moelle épinière. Une consolidation par "
         "ciment suffit parfois."),
        ("Quels sont les signes d'une compression de la moelle ?",
         "Faiblesse ou fourmillements des jambes, difficulté à marcher, troubles urinaires ou digestifs : c'est une "
         "urgence."),
        FAQ_META,
    ],
    coordination="votre oncologue, le chirurgien de la colonne et les autres médecins qui suivent votre cancer",
    ald=ALD_META,
    apporter="IRM et scanner de la colonne (avec les images sur CD ou clé USB), comptes-rendus du cancer d'origine et "
             "des traitements en cours",
    cta_titre="Des métastases vertébrales vous inquiètent ?",
    description="Métastases vertébrales à Casablanca : radiothérapie stéréotaxique, consolidation de la vertèbre, "
                "signes d'urgence. Dr Rita Bentahila, oncologue-radiothérapeute.",
)
