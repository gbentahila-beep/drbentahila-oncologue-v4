#!/usr/bin/env python3
"""Page arabe « Effets secondaires de la chimiothérapie » (ar/effets-secondaires-chimiotherapie-casablanca.html).

Usage : python3 scripts/arabe/effets_secondaires_chimiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "effets-secondaires-chimiotherapie-casablanca"
DATE = "2026-12-05"
NOM = "الآثار الجانبية للعلاج الكيميائي"
TITRE = f"{NOM} | د. غيثة بنتهيلة"
DESCRIPTION = (f"{NOM}: التعب، والغثيان، والشعر، والكريات. ما يساعد ومتى تتصل. د. غيثة بنتهيلة، الدار البيضاء.")
CA = "Ce qui aide"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Effets '
     "secondaires de la chimiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Effets secondaires de la chimiothérapie : les reconnaître et les soulager</h1>',
     f'<h1 class="pg-h1">{NOM}: التعرّف عليها وتخفيفها</h1>'),
    ('<p class="pg-lead"><strong>Les effets secondaires de la chimiothérapie sont fréquents, mais le plus souvent '
     "passagers et bien soulagés.</strong> Les plus courants sont la fatigue, les nausées, la chute des cheveux et la "
     "baisse des globules. Ils dépendent des médicaments utilisés et varient d'une personne à l'autre. Une <strong>fièvre "
     "à 38 °C ou plus</strong> pendant le traitement doit toujours faire appeler rapidement.</p>",
     '<p class="pg-lead"><strong>الآثار الجانبية للعلاج الكيميائي شائعة، لكنها في الغالب عابرة وتُخفَّف جيدًا.</strong> '
     "وأكثرها شيوعًا التعب، والغثيان، وتساقط الشعر، وانخفاض الكريات. وتتوقف على الأدوية المستعملة وتختلف من شخص لآخر. "
     "و<strong>الحمّى بدرجة 38 مئوية أو أكثر</strong> خلال العلاج تستوجب دائمًا الاتصال بسرعة.</p>"),
    ('alt="Effets secondaires de la chimiothérapie à Casablanca par Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    (f"<thead><tr><th>Effet</th><th>{CA}</th></tr></thead>", "<thead><tr><th>الأثر</th><th>ما يساعد</th></tr></thead>"),
    ('data-label="Effet"', 'data-label="الأثر"'),
    (f'data-label="{CA}"', 'data-label="ما يساعد"'),
    ("<p>Si vous êtes jeune et souhaitez avoir des enfants, parlez-en <strong>avant</strong> de commencer : la "
     "chimiothérapie peut affecter la fertilité, et des solutions de préservation existent.</p>",
     "<p>إذا كنت شابًا وترغب في الإنجاب، فتحدّث في الأمر <strong>قبل</strong> البدء: فالعلاج الكيميائي قد يؤثر في "
     "الخصوبة، وتوجد حلول للحفاظ عليها.</p>"),
    ("<strong>Contactez rapidement le secrétariat ou rendez-vous aux urgences en cas de :</strong>",
     "<strong>اتصل بالكتابة بسرعة أو توجّه إلى المستعجلات في حال:</strong>"),
    ("Une alimentation variée et riche en protéines (viande, poisson, œufs, légumineuses), en petits repas si vous avez "
     "des nausées. Buvez régulièrement. Quand les globules blancs sont bas, évitez les aliments crus à risque : œufs crus, "
     "fromages au lait cru, viande ou poisson cru. Voir aussi <a href=\"radiotherapie-alimentation-casablanca\">"
     "l'alimentation pendant les traitements</a>.",
     "تغذية متنوعة وغنية بالبروتينات (اللحم، والسمك، والبيض، والبقوليات)، في وجبات صغيرة إذا كنت تعاني من الغثيان. "
     "واشرب بانتظام. وحين تكون الكريات البيضاء منخفضة، تجنّب الأطعمة النيئة الخطرة: البيض النيء، والأجبان المصنوعة من "
     'الحليب غير المبستر، واللحم أو السمك النيء. اطّلع أيضًا على <a href="radiotherapie-alimentation-casablanca">التغذية '
     "خلال العلاجات</a>."),
    ("<summary><span class=q><span class=nw>Puis-je</span> continuer à bouger ?</span></summary>",
     "<summary>هل يمكنني مواصلة الحركة؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> travailler ?</span></summary>",
     "<summary>هل يمكنني العمل؟</summary>"),
    ("Souvent, avec des aménagements selon votre fatigue et votre métier. Voir "
     '<a href="travailler-pendant-chimiotherapie-casablanca">travailler pendant la chimiothérapie</a>.',
     "غالبًا نعم، مع بعض التعديلات حسب تعبك ومهنتك. اطّلع على "
     '<a href="travailler-pendant-chimiotherapie-casablanca">العمل خلال العلاج الكيميائي</a>.'),
    ('<p>L\'<a href="immunotherapie-casablanca">immunothérapie</a>, les <a href="therapies-ciblees-casablanca">thérapies '
     'ciblées</a> et l\'<a href="hormonotherapie-casablanca">hormonothérapie</a> ne sont pas des chimiothérapies : leurs '
     "effets secondaires sont différents. Chacune de ces pages les détaille.</p>",
     '<p><a href="immunotherapie-casablanca">العلاج المناعي</a>، و<a href="therapies-ciblees-casablanca">العلاجات '
     'الموجّهة</a>، و<a href="hormonotherapie-casablanca">العلاج الهرموني</a> ليست علاجات كيميائية: وآثارها الجانبية '
     "مختلفة. وتفصّلها كل صفحة من هذه الصفحات.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous explique avant le "
     "début les effets possibles de votre traitement, prescrit les médicaments qui les préviennent, vous voit avant chaque "
     "cure et adapte le traitement si besoin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تشرح لك قبل "
     "البدء الآثار المحتملة لعلاجك، وتصف الأدوية التي تقي منها، وتراك قبل كل دورة، وتكيّف العلاج عند الحاجة.</p>"),
    ("<summary><span class=q><span class=nw>Va-t-on</span> forcément vomir ?</span></summary>",
     "<summary>هل التقيؤ حتمي؟</summary>"),
    ("<summary><span class=q>Les cheveux <span class=nw>tombent-ils</span> toujours ?</span></summary>",
     "<summary>هل يتساقط الشعر دائمًا؟</summary>"),
    ("<summary><span class=q>Les effets <span class=nw>durent-ils</span> après la fin du traitement ?</span></summary>",
     "<summary>هل تدوم الآثار بعد نهاية العلاج؟</summary>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Comprendre la chimiothérapie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: فهم العلاج الكيميائي.</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients : effets secondaires des traitements.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى، الآثار الجانبية للعلاجات.</li>"),
    ("<li><strong>MASCC / ESMO</strong> — Recommandations sur la prévention des nausées et vomissements.</li>",
     "<li><strong>الجمعية متعددة الجنسيات للرعاية الداعمة في السرطان والجمعية الأوروبية لطب الأورام (MASCC / ESMO)"
     "</strong>: توصيات حول الوقاية من الغثيان والتقيؤ.</li>"),
]

D = {
    "Les effets les plus fréquents et ce qui aide": "الآثار الأكثر شيوعًا وما يساعد",
    "Fatigue": "التعب",
    "Marche quotidienne, activité physique douce, sommeil régulier, courtes siestes":
        "المشي اليومي، والنشاط البدني الخفيف، والنوم المنتظم، والقيلولات القصيرة",
    "Nausées, vomissements": "الغثيان، والتقيؤ",
    "Médicaments préventifs donnés avant et après la cure, petits repas fréquents, éviter les odeurs fortes":
        "أدوية وقائية تُعطى قبل الدورة وبعدها، ووجبات صغيرة ومتكررة، وتجنّب الروائح القوية",
    "Chute des cheveux": "تساقط الشعر",
    "Selon les médicaments ; couper court avant, foulard ou perruque ; les cheveux repoussent en quelques mois":
        "حسب الأدوية؛ قصّ الشعر قبل ذلك، ووشاح أو شعر مستعار؛ ويعود الشعر إلى النمو في بضعة أشهر",
    "Baisse des globules blancs": "انخفاض الكريات البيضاء",
    "Prise de sang avant chaque cure, hygiène des mains, parfois une injection pour aider la moelle":
        "تحليل دم قبل كل دورة، ونظافة اليدين، وأحيانًا حقنة لمساعدة نخاع العظم",
    "Aphtes, bouche irritée": "القرح الفموية، وتهيّج الفم",
    "Brosse à dents souple, bains de bouche au bicarbonate, éviter les aliments épicés ou acides":
        "فرشاة أسنان ليّنة، ومضمضة بالبيكربونات، وتجنّب الأطعمة الحارة أو الحامضة",
    "Diarrhée ou constipation": "الإسهال أو الإمساك",
    "Boire suffisamment, alimentation adaptée, médicament si besoin": "شرب كمية كافية، وتغذية مناسبة، ودواء عند الحاجة",
    "Fourmillements des mains et des pieds": "التنميل في اليدين والقدمين",
    "À signaler : la dose peut être adaptée": "يجب الإبلاغ عنه: فقد تُكيَّف الجرعة",
    "Peau sèche, ongles fragiles": "جفاف الجلد، وهشاشة الأظافر",
    "Crème hydratante, protection solaire, gants pour le ménage": "كريم مرطّب، وحماية من الشمس، وقفازات لأعمال المنزل",
    "Tous ces effets n'arrivent pas chez tout le monde. Votre médecin vous dit à l'avance lesquels sont possibles avec "
    "votre traitement. La plupart disparaissent dans les semaines qui suivent la fin de la chimiothérapie.":
        "لا تحدث كل هذه الآثار لدى الجميع. ويخبرك طبيبك مسبقًا بالآثار الممكنة مع علاجك. وأغلبها يختفي خلال الأسابيع التي "
        "تلي نهاية العلاج الكيميائي.",
    "Quand appeler sans attendre ?": "متى تتصل دون انتظار؟",
    "fièvre à 38 °C ou plus, ou frissons ;": "حمّى بدرجة 38 مئوية أو أكثر، أو قشعريرة؛",
    "saignement inhabituel (nez, gencives, urines, selles) ou bleus sans raison ;":
        "نزيف غير معتاد (الأنف، أو اللثة، أو البول، أو البراز) أو كدمات دون سبب؛",
    "diarrhée importante ou vomissements qui empêchent de boire ;": "إسهال شديد أو تقيؤ يمنع من الشرب؛",
    "essoufflement, douleur dans la poitrine ou palpitations ;": "ضيق في التنفس، أو ألم في الصدر، أو خفقان؛",
    "éruption étendue ou gonflement du visage ;": "طفح جلدي واسع أو انتفاخ في الوجه؛",
    "confusion ou somnolence inhabituelle.": "تشوّش ذهني أو نعاس غير معتاد.",
    "La fièvre est le signe le plus important : quand les globules blancs sont bas, une infection peut s'aggraver vite. "
    "En dehors de ces situations, notez les effets gênants et signalez-les à la consultation suivante.":
        "الحمّى هي العلامة الأهم: فحين تكون الكريات البيضاء منخفضة، قد تتفاقم العدوى بسرعة. وخارج هذه الحالات، دوّن الآثار "
        "المزعجة وأبلغ عنها في الاستشارة التالية.",
    "Au quotidien pendant la chimiothérapie": "الحياة اليومية خلال العلاج الكيميائي",
    "Que manger ?": "ماذا آكل؟",
    "Oui, c'est même recommandé : une activité physique douce et régulière est l'un des moyens les plus efficaces contre "
    "la fatigue.":
        "نعم، بل يُنصح بذلك: فالنشاط البدني الخفيف والمنتظم من أنجع الوسائل لمواجهة التعب.",
    "Et les autres médicaments ?": "وماذا عن الأدوية الأخرى؟",
    "Signalez tout médicament, complément alimentaire ou plante que vous prenez : certains peuvent interagir avec le "
    "traitement.":
        "أبلغ عن كل دواء، أو مكمّل غذائي، أو عشبة تتناولها: فبعضها قد يتفاعل مع العلاج.",
    "Et les autres traitements médicaux ?": "وماذا عن العلاجات الدوائية الأخرى؟",
    "Un effet secondaire vous inquiète ?": "يقلقك أثر جانبي؟",
    "Questions fréquentes sur les effets secondaires de la chimiothérapie": f"أسئلة شائعة حول {NOM}",
    "Quels sont les effets secondaires les plus fréquents ?": "ما الآثار الجانبية الأكثر شيوعًا؟",
    "La fatigue, les nausées, la chute des cheveux et la baisse des globules. Ils dépendent des médicaments et varient "
    "d'une personne à l'autre.":
        "التعب، والغثيان، وتساقط الشعر، وانخفاض الكريات. وتتوقف على الأدوية وتختلف من شخص لآخر.",
    "Non. Des médicaments préventifs sont donnés avant et après chaque cure, et la plupart des patients vomissent peu ou "
    "pas du tout.":
        "لا. تُعطى أدوية وقائية قبل كل دورة وبعدها، وأغلب المرضى يتقيؤون قليلًا أو لا يتقيؤون إطلاقًا.",
    "Non, cela dépend des médicaments. Quand ils tombent, c'est en général quelques semaines après la première cure, et "
    "ils repoussent quelques mois après la fin.":
        "لا، يتوقف ذلك على الأدوية. وحين يتساقط، يكون ذلك عمومًا بعد بضعة أسابيع من الدورة الأولى، ويعود إلى النمو بعد "
        "بضعة أشهر من النهاية.",
    "Pourquoi une prise de sang avant chaque cure ?": "لماذا تحليل الدم قبل كل دورة؟",
    "Pour vérifier que les globules sont remontés. S'ils sont trop bas, la cure peut être décalée ou adaptée.":
        "للتحقق من أن الكريات قد عادت إلى الارتفاع. وإذا كانت منخفضة جدًا، فقد تؤجَّل الدورة أو تُكيَّف.",
    "Que faire en cas de fièvre ?": "ما العمل في حال الحمّى؟",
    "Une fièvre à 38 °C ou plus pendant une chimiothérapie doit faire appeler rapidement le secrétariat ou aller aux "
    "urgences.":
        "الحمّى بدرجة 38 مئوية أو أكثر خلال العلاج الكيميائي تستوجب الاتصال بالكتابة بسرعة أو التوجّه إلى المستعجلات.",
    "La plupart disparaissent en quelques semaines. Certains, comme la fatigue ou les fourmillements, peuvent durer plus "
    "longtemps et sont suivis en consultation.":
        "أغلبها يختفي في بضعة أسابيع. وبعضها، مثل التعب أو التنميل، قد يدوم مدة أطول ويُتابَع في الاستشارة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
