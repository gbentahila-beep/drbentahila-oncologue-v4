#!/usr/bin/env python3
"""Page arabe « Effets secondaires de la radiothérapie » (ar/effets-secondaires-radiotherapie-casablanca.html).

Usage : python3 scripts/arabe/effets_secondaires_radiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, SOURCES_RADIO, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "effets-secondaires-radiotherapie-casablanca"
DATE = "2026-12-05"
NOM = "الآثار الجانبية للعلاج بالأشعة"
TITRE = f"{NOM} | د. غيثة بنتهيلة"
DESCRIPTION = (f"{NOM}: التعب، والجلد، والآثار حسب المنطقة المعالَجة، ونصائح لتخفيفها. د. غيثة بنتهيلة، الدار "
               "البيضاء.")
EP = "Effets possibles pendant le traitement"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Effets '
     "secondaires de la radiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ("<h1 class=\"pg-h1\">Effets secondaires de la radiothérapie : à quoi s'attendre et comment les soulager</h1>",
     f'<h1 class="pg-h1">{NOM}: ماذا تتوقع وكيف تخففها</h1>'),
    ('<p class="pg-lead"><strong>Les effets secondaires de la radiothérapie concernent surtout la zone traitée.</strong> Les '
     "plus fréquents sont la fatigue et une rougeur de la peau. Ils apparaissent progressivement après quelques séances, "
     "sont le plus souvent modérés et disparaissent dans les semaines qui suivent la fin du traitement. Les séances "
     "elles-mêmes sont indolores.</p>",
     f'<p class="pg-lead"><strong>تخص {NOM} أساسًا المنطقة المعالَجة.</strong> وأكثرها شيوعًا التعب واحمرار الجلد. وهي '
     "تظهر تدريجيًا بعد بضع جلسات، وتكون في أغلب الأحيان معتدلة، وتختفي خلال الأسابيع التي تلي نهاية العلاج. أما الجلسات "
     "نفسها فهي غير مؤلمة.</p>"),
    ('alt="Effets secondaires de la radiothérapie"', f'alt="{NOM}"'),
    ("<li><strong>La fatigue</strong> s'installe progressivement, est plus marquée en fin de traitement et dure encore "
     "quelques semaines après.</li>",
     "<li><strong>التعب</strong> يظهر تدريجيًا، ويكون أشد في نهاية العلاج، ويستمر بضعة أسابيع بعده.</li>"),
    ("<li><strong>La rougeur de la peau</strong> sur la zone traitée ressemble à un coup de soleil : peau sensible, sèche, "
     "qui peut peler. Elle se soigne bien avec les crèmes prescrites.</li>",
     "<li><strong>احمرار الجلد</strong> في المنطقة المعالَجة يشبه ضربة الشمس: جلد حساس وجاف وقد يتقشر. ويُعالَج جيدًا "
     "بالكريمات الموصوفة.</li>"),
    ('data-label="Zone traitée"', 'data-label="المنطقة المعالَجة"'),
    (f'data-label="{EP}"', 'data-label="الآثار المحتملة خلال العلاج"'),
    ('<a href="cancer-sein-casablanca">Sein</a>', '<a href="cancer-sein-casablanca">الثدي</a>'),
    ('<a href="cancers-orl-casablanca">Tête et cou</a>', '<a href="cancers-orl-casablanca">الرأس والعنق</a>'),
    ('<p>Avec la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> ou la <a '
     'href="curietherapie-casablanca">curiethérapie</a>, très précises, les effets sont souvent limités. La radiothérapie '
     "ne fait pas tomber les cheveux, sauf si la tête est traitée.</p>",
     '<p>مع <a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> أو <a '
     'href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a>، وهما دقيقان جدًا، تكون الآثار في الغالب محدودة. ولا '
     "يُسقط العلاج بالأشعة الشعر، إلا إذا عولج الرأس.</p>"),
    ("<p>Ils sont devenus rares grâce aux techniques actuelles, qui protègent mieux les organes voisins. Selon la zone, il "
     "peut s'agir d'une peau plus ferme ou plus foncée, d'une bouche sèche, de troubles urinaires ou digestifs, ou d'une "
     "sécheresse vaginale. Des soins simples et un suivi régulier permettent de les prévenir et de les traiter. Ces risques "
     'vous sont expliqués avant de commencer. Voir aussi <a href="apres-radiotherapie-casablanca">après une '
     "radiothérapie</a>.</p>",
     "<p>أصبحت نادرة بفضل التقنيات الحالية، التي تحمي الأعضاء المجاورة بشكل أفضل. وحسب المنطقة، قد يتعلق الأمر بجلد أكثر "
     "صلابة أو أدكن لونًا، أو جفاف الفم، أو اضطرابات بولية أو هضمية، أو جفاف المهبل. وتسمح العناية البسيطة والمتابعة "
     "المنتظمة بالوقاية منها وعلاجها. وتُشرح لك هذه المخاطر قبل البدء. اطّلع أيضًا على <a "
     'href="apres-radiotherapie-casablanca">ما بعد العلاج بالأشعة</a>.</p>'),
    ("Une activité physique douce chaque jour (la marche par exemple), un sommeil régulier, de courtes siestes et une "
     'alimentation suffisante. Voir <a href="fatigue-radiotherapie-conseils-casablanca">nos conseils contre la '
     "fatigue</a>.",
     "نشاط بدني خفيف كل يوم (المشي مثلًا)، ونوم منتظم، وقيلولات قصيرة، وتغذية كافية. اطّلع على <a "
     'href="fatigue-radiotherapie-conseils-casablanca">نصائحنا لمواجهة التعب</a>.'),
    ("Les conseils dépendent de la zone traitée : alimentation molle pour la gorge, moins de fibres en cas de diarrhée, "
     "bonne hydratation pour la vessie. Voir <a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant la "
     "radiothérapie</a>.",
     "تتوقف النصائح على المنطقة المعالَجة: أكل لين بالنسبة للحلق، وألياف أقل في حالة الإسهال، وشرب جيد للماء بالنسبة "
     'للمثانة. اطّلع على <a href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج بالأشعة</a>.'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous explique avant le début "
     "les effets possibles selon votre zone de traitement, vous voit régulièrement pendant la radiothérapie pour adapter "
     "les soins, puis assure le suivi après le traitement.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تشرح لك قبل "
     "البدء الآثار المحتملة حسب منطقة العلاج، وتراك بانتظام خلال العلاج بالأشعة لتكييف العناية، ثم تتولى المتابعة بعد "
     "العلاج.</p>"),
    # questions fréquentes
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> mal ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-ce</span> que je deviens radioactif ?</span></summary>",
     "<summary>هل أصبح مشعًّا؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> tomber les cheveux ?</span></summary>",
     "<summary>هل يُسقط العلاج بالأشعة الشعر؟</summary>"),
    ("<summary><span class=q>Y <span class=nw>a-t-il</span> des effets à long terme ?</span></summary>",
     "<summary>هل توجد آثار على المدى البعيد؟</summary>"),
    *SOURCES_RADIO,
]

D = {
    "Les deux effets les plus fréquents": "الأثران الأكثر شيوعًا",
    "Ces effets n'apparaissent pas dès la première séance. Leur intensité dépend de la zone, de la dose et de l'association "
    "éventuelle avec une chimiothérapie.":
        "لا تظهر هذه الآثار منذ الجلسة الأولى. وتتوقف شدتها على المنطقة، والجرعة، والجمع المحتمل مع العلاج الكيميائي.",
    "Les effets selon la zone traitée": "الآثار حسب المنطقة المعالَجة",
    "Zone traitée": "المنطقة المعالَجة",
    EP: "الآثار المحتملة خلال العلاج",
    "Rougeur de la peau, sein sensible ou un peu gonflé": "احمرار الجلد، وثدي حساس أو منتفخ قليلًا",
    "Aphtes et douleurs de la bouche, bouche sèche, goût modifié, difficulté à avaler":
        "تقرحات وآلام في الفم، وجفاف الفم، وتغيّر الذوق، وصعوبة في البلع",
    "Thorax (poumon, œsophage)": "الصدر (الرئة، والمريء)",
    "Gêne pour avaler, toux sèche": "صعوبة في البلع، وسعال جاف",
    "Ventre et bassin (prostate, utérus, rectum, vessie)": "البطن والحوض (البروستاتا، والرحم، والمستقيم، والمثانة)",
    "Envies fréquentes d'uriner, brûlures, diarrhée, irritation du rectum":
        "رغبة متكررة في التبول، وحرقة، وإسهال، وتهيّج المستقيم",
    "Cerveau": "الدماغ",
    "Fatigue, chute des cheveux sur la zone traitée, maux de tête": "التعب، وتساقط الشعر في المنطقة المعالَجة، وصداع",
    "Les effets à long terme": "الآثار على المدى البعيد",
    "Comment soulager les effets": "كيف تخفف الآثار",
    "Prendre soin de sa peau": "العناية بالجلد",
    "Toilette à l'eau tiède avec un savon doux, séchage en tamponnant sans frotter, crème prescrite appliquée après la "
    "séance. Évitez parfum, déodorant et alcool sur la zone, portez des vêtements amples en coton et protégez la zone du "
    "soleil pendant et après le traitement.":
        "الاغتسال بماء فاتر وصابون لطيف، والتجفيف بالتربيت دون فرك، ووضع الكريم الموصوف بعد الجلسة. تجنّب العطر ومزيل "
        "العرق والكحول على المنطقة، والبس ملابس قطنية واسعة، واحمِ المنطقة من الشمس خلال العلاج وبعده.",
    "Lutter contre la fatigue": "مواجهة التعب",
    "Bien manger et boire": "الأكل والشرب جيدًا",
    "Signaler les effets": "الإبلاغ عن الآثار",
    "Une consultation régulière pendant le traitement permet d'adapter les soins. N'attendez pas : signalez une douleur, une "
    "plaie de la peau, une fièvre ou une difficulté à manger.":
        "تسمح الاستشارة المنتظمة خلال العلاج بتكييف العناية. لا تنتظر: أبلغ عن أي ألم، أو جرح في الجلد، أو حمى، أو صعوبة "
        "في الأكل.",
    # questions fréquentes
    "Questions fréquentes sur les effets secondaires de la radiothérapie": "أسئلة شائعة حول الآثار الجانبية للعلاج بالأشعة",
    "Quels sont les effets secondaires les plus fréquents ?": "ما هي الآثار الجانبية الأكثر شيوعًا؟",
    "La fatigue et une rougeur de la peau sur la zone traitée. Les autres effets dépendent de la zone : bouche, vessie, "
    "intestin…":
        "التعب واحمرار الجلد في المنطقة المعالَجة. أما الآثار الأخرى فتتوقف على المنطقة: الفم، والمثانة، والأمعاء…",
    "Non, les séances sont indolores. Les effets, comme la rougeur de la peau, apparaissent progressivement et se soignent.":
        "لا، الجلسات غير مؤلمة. والآثار، مثل احمرار الجلد، تظهر تدريجيًا وتُعالَج.",
    "Quand les effets apparaissent-ils ?": "متى تظهر الآثار؟",
    "En général après une à deux semaines de traitement. Ils sont plus marqués en fin de traitement puis s'atténuent dans "
    "les semaines qui suivent.":
        "عادة بعد أسبوع إلى أسبوعين من العلاج. وتكون أشد في نهاية العلاج ثم تخفّ خلال الأسابيع التالية.",
    "Non. Avec la radiothérapie externe, vous n'êtes pas radioactif : vous pouvez être en contact avec vos proches, y "
    "compris les enfants.":
        "لا. مع العلاج بالأشعة الخارجية، لا تصبح مشعًّا: يمكنك أن تكون على اتصال بأقاربك، بمن فيهم الأطفال.",
    "Seulement si la tête est traitée, et uniquement sur la zone irradiée.":
        "فقط إذا عولج الرأس، وفي المنطقة المعرّضة للأشعة وحدها.",
    "Ils sont rares avec les techniques actuelles. Selon la zone, ils sont surveillés et traités lors du suivi.":
        "هي نادرة مع التقنيات الحالية. وحسب المنطقة، تُراقَب وتُعالَج خلال المتابعة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
