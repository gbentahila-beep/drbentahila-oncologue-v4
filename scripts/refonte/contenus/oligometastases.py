from _modele_a import page_a
from metastases_osseuses import ALD_META, FAQ_META

CONTENT = page_a(
    fichier="oligometastases-casablanca.html",
    nom="les oligométastases",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Un cancer qui s'est étendu, mais à un petit nombre d'endroits seulement "
        "(en général 1 à 5 métastases).",
        "<strong>Pourquoi c'est important ?</strong> Dans cette situation, traiter chaque métastase peut permettre un "
        "contrôle durable de la maladie, parfois très prolongé.",
        "<strong>Quels traitements ?</strong> Surtout la radiothérapie stéréotaxique, parfois la chirurgie ou la "
        "destruction locale, associées au traitement médical du cancer.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD) du cancer "
        "d'origine.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre bilan d'imagerie récent et le dossier de votre "
        "cancer.",
    ],
    comprendre=(
        "<p>Longtemps, un cancer avec des métastases était considéré comme une maladie à traiter seulement par des "
        "médicaments. On sait aujourd'hui que, lorsque les métastases sont <strong>peu nombreuses</strong>, les traiter "
        "une par une peut ralentir durablement la maladie.</p>"
        "<h3>Qui est concerné ?</h3>"
        "<p>Les patients dont le cancer d'origine est contrôlé et qui ont un petit nombre de métastases, par exemple dans "
        "les poumons, le foie, les os, les ganglions ou le cerveau. Cela concerne notamment les cancers du sein, de la "
        "prostate, du côlon, du rein et du poumon.</p>"
        "<h3>Un bilan précis</h3>"
        "<p>Avant tout traitement, un bilan complet (souvent par TEP-scanner) vérifie qu'il n'existe pas d'autres "
        "métastases.</p>"
    ),
    examens=[
        ["TEP-scanner", "Compter précisément les métastases dans tout le corps"],
        ["IRM du cerveau", "Vérifier l'absence de métastase cérébrale, selon le cancer"],
        ["IRM ou scanner de chaque zone atteinte", "Préparer un traitement très précis"],
        ["Biopsie", "Parfois, confirmer qu'il s'agit bien d'une métastase"],
    ],
    traitements=(
        "<h3>La radiothérapie stéréotaxique</h3>"
        "<p>C'est le traitement le plus utilisé. La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a> délivre une dose élevée sur chaque métastase, en quelques séances, sans "
        "incision ni hospitalisation, en épargnant les tissus voisins. Elle peut traiter plusieurs endroits du corps et "
        "être répétée si une nouvelle métastase apparaît.</p>"
        "<h3>La chirurgie et la destruction locale</h3>"
        "<p>Selon la position, une métastase peut aussi être retirée par chirurgie ou détruite par la chaleur ou le "
        "froid, à travers la peau.</p>"
        "<h3>Le traitement médical</h3>"
        "<p>Le traitement du cancer d'origine (<a href=\"hormonotherapie-casablanca\">hormonothérapie</a>, "
        "<a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, <a href=\"immunotherapie-casablanca\">"
        "immunothérapie</a> ou <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>) est le plus souvent "
        "poursuivi en parallèle.</p>"
    ),
    quotidien=[
        ("Peut-on guérir ?",
         "Chez certains patients, la maladie reste contrôlée pendant de nombreuses années. L'objectif réaliste est "
         "discuté avec vous selon votre situation."),
        ("La radiothérapie stéréotaxique est-elle lourde ?",
         "Non. Elle se fait en quelques séances courtes, sans hospitalisation, et est le plus souvent bien tolérée."),
        ("Que se passe-t-il si une nouvelle métastase apparaît ?",
         "Si elle reste isolée, elle peut souvent être traitée à son tour de la même façon."),
    ],
    faq=[
        ("Qu'est-ce qu'une oligométastase ?",
         "Une situation où le cancer s'est étendu à un petit nombre d'endroits seulement, en général 1 à 5 métastases."),
        ("Pourquoi traiter les métastases une par une ?",
         "Parce que, quand elles sont peu nombreuses, les traiter localement peut contrôler la maladie durablement, en "
         "complément des médicaments."),
        ("Combien de séances de radiothérapie stéréotaxique ?",
         "En général 1 à 5 séances par métastase, sur une à deux semaines."),
        ("Le traitement médical s'arrête-t-il ?",
         "Le plus souvent non : il est poursuivi en parallèle, selon le cancer d'origine."),
        ("Comment se passe le suivi ?",
         "Par des imageries régulières, pour vérifier l'efficacité et détecter tôt toute nouvelle lésion."),
        FAQ_META,
    ],
    coordination="votre oncologue et les autres médecins qui suivent votre cancer",
    ald=ALD_META,
    apporter="TEP-scanner et imageries récentes (avec les images sur CD ou clé USB), comptes-rendus du cancer "
             "d'origine et des traitements en cours",
    cta_titre="Vous avez peu de métastases ?",
    description="Oligométastases à Casablanca : traiter un petit nombre de métastases par radiothérapie stéréotaxique "
                "pour un contrôle durable. Dr Rita Bentahila.",
)
