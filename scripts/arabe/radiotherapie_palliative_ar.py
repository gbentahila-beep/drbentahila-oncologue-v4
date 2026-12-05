#!/usr/bin/env python3
"""Page arabe « Radiothérapie palliative » (ar/radiotherapie-palliative-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_palliative_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-palliative-casablanca"
DATE = "2026-12-05"
NOM = "العلاج بالأشعة التلطيفي"
TITRE = f"{NOM} بالدار البيضاء: تخفيف الألم"
DESCRIPTION = (f"{NOM} بالدار البيضاء: تخفيف ألم العظام أو النزيف أو الانضغاط في بضع جلسات. لمن، والنتائج، والآثار. "
               "د. غيثة بنتهيلة.")
CA = "Ce que la radiothérapie peut apporter"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Radiothérapie '
     "palliative</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Radiothérapie palliative à Casablanca : soulager la douleur et les symptômes</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: تخفيف الألم والأعراض</h1>'),
    ('<p class="pg-lead"><strong>La radiothérapie ne sert pas seulement à guérir : elle est aussi l\'un des traitements les '
     "plus efficaces pour soulager.</strong> Une douleur due à une métastase osseuse, un saignement, une tumeur qui comprime "
     "un organe peuvent souvent être traités en une à quelques séances courtes, avec peu d'effets secondaires.</p>",
     '<p class="pg-lead"><strong>لا يقتصر دور العلاج بالأشعة على الشفاء: فهو أيضًا من أنجع العلاجات للتخفيف.</strong> '
     "فالألم الناتج عن نقيلة عظمية، أو النزيف، أو الورم الذي يضغط على عضو، يمكن في الغالب علاجها بجلسة واحدة إلى بضع "
     "جلسات قصيرة، مع آثار جانبية قليلة.</p>"),
    ('alt="Radiothérapie palliative pour soulager la douleur"', f'alt="{NOM} لتخفيف الألم"'),
    ('<a href="#douleur">Soulager la douleur</a><a href="#urgence">Les urgences</a>',
     '<a href="#douleur">تخفيف الألم</a><a href="#urgence">الحالات المستعجلة</a>'),
    ("<li><strong>Le but</strong> : soulager un symptôme et améliorer la qualité de vie, quand le cancer s'est étendu.</li>",
     "<li><strong>الهدف</strong>: تخفيف عرض وتحسين جودة الحياة، حين يكون السرطان قد انتشر.</li>"),
    ("<li><strong>Combien de séances ?</strong> Souvent une à dix, parfois une seule.</li>",
     "<li><strong>كم عدد الجلسات؟</strong> غالبًا من جلسة إلى عشر، وأحيانًا جلسة واحدة فقط.</li>"),
    ("<li><strong>Efficace ?</strong> La douleur d'une métastase osseuse est soulagée chez la majorité des patients, en "
     "quelques jours à quelques semaines, pour plusieurs mois.</li>",
     "<li><strong>هل هو فعّال؟</strong> يخفّ ألم النقيلة العظمية لدى أغلب المرضى، في غضون أيام إلى بضعة أسابيع، ولعدة "
     "أشهر.</li>"),
    ("<li><strong>Effets secondaires</strong> : en général légers et passagers, car la dose est modérée et la zone "
     "limitée.</li>",
     "<li><strong>الآثار الجانبية</strong>: خفيفة وعابرة عمومًا، لأن الجرعة معتدلة والمنطقة محدودة.</li>"),
    ("<li><strong>Peut-on la refaire ?</strong> Oui, sur la même zone dans certains cas, ou sur une autre zone.</li>",
     "<li><strong>هل يمكن إعادته؟</strong> نعم، على المنطقة نفسها في بعض الحالات، أو على منطقة أخرى.</li>"),
    (f'data-label="{CA}"', 'data-label="ما يمكن أن يقدّمه العلاج بالأشعة"'),
    ('<p>Voir aussi <a href="metastases-osseuses-casablanca">les métastases osseuses</a>, <a '
     'href="metastases-vertebrales-casablanca">les métastases vertébrales</a> et <a '
     'href="metastases-cerebrales-casablanca">les métastases cérébrales</a>.</p>',
     '<p>اطّلع أيضًا على <a href="metastases-osseuses-casablanca">النقائل العظمية</a>، و<a '
     'href="metastases-vertebrales-casablanca">النقائل الفقرية</a>، و<a '
     'href="metastases-cerebrales-casablanca">النقائل الدماغية</a>.</p>'),
    ("<p>C'est la situation la plus fréquente. La radiothérapie est le <strong>traitement de référence des métastases "
     "osseuses douloureuses</strong>. Elle agit sur la tumeur qui irrite l'os, et la douleur diminue progressivement : en "
     "quelques jours à quelques semaines.</p>",
     "<p>إنها الحالة الأكثر شيوعًا. فالعلاج بالأشعة هو <strong>العلاج المرجعي للنقائل العظمية المؤلمة</strong>. يؤثر في "
     "الورم الذي يهيّج العظم، فيخفّ الألم تدريجيًا: في غضون أيام إلى بضعة أسابيع.</p>"),
    ("<p>Une métastase dans une vertèbre peut comprimer la <strong>moelle épinière</strong>. Les signes d'alerte sont une "
     "faiblesse ou des fourmillements dans les jambes, une difficulté à marcher, des troubles pour uriner ou aller à la "
     "selle, associés à une douleur du dos.</p>",
     "<p>يمكن لنقيلة في فقرة أن تضغط على <strong>النخاع الشوكي</strong>. وعلامات الإنذار هي ضعف أو تنميل في الساقين، "
     "وصعوبة في المشي، واضطرابات في التبول أو التبرز، مصحوبة بألم في الظهر.</p>"),
    ("<li><strong>La consultation</strong> : le Dr Bentahila examine la zone douloureuse, relit l'imagerie et discute avec "
     "vous du nombre de séances.</li>",
     "<li><strong>الاستشارة</strong>: تفحص الدكتورة بنتهيلة المنطقة المؤلمة، وتعيد قراءة فحوصات التصوير وتناقش معك عدد "
     "الجلسات.</li>"),
    ("<li><strong>Le scanner de préparation</strong>, dans la position du traitement, souvent le même jour ou dans les jours "
     "qui suivent : le traitement peut commencer rapidement.</li>",
     "<li><strong>فحص السكانير التحضيري</strong>، في وضعية العلاج، غالبًا في اليوم نفسه أو في الأيام التالية: يمكن أن "
     "يبدأ العلاج بسرعة.</li>"),
    ("<li><strong>Les séances</strong> : quelques minutes chacune, sans douleur. Si rester allongé est difficile, un "
     "antalgique est donné avant.</li>",
     "<li><strong>الجلسات</strong>: بضع دقائق لكل منها، دون ألم. وإذا كان الاستلقاء صعبًا، يُعطى مسكّن قبلها.</li>"),
    ("<li><strong>Le suivi</strong> : l'effet sur la douleur est évalué dans les semaines qui suivent, en lien avec votre "
     "oncologue et votre médecin traitant.</li>",
     "<li><strong>المتابعة</strong>: يُقيَّم الأثر على الألم في الأسابيع التالية، بالتنسيق مع طبيب الأورام المعالج "
     "وطبيبك المعالج.</li>"),
    ('<p>Quand les métastases sont peu nombreuses et que l\'état général est bon, une <a '
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>, plus précise et à dose plus '
     'élevée, peut viser un contrôle durable : voir <a href="oligometastases-casablanca">les oligométastases</a>.</p>',
     '<p>حين تكون النقائل قليلة العدد والحالة العامة جيدة، يمكن لـ<a href="radiotherapie-stereotaxique-sbrt-casablanca">'
     "العلاج بالأشعة التجسيمي</a>، الأكثر دقة وبجرعة أعلى، أن يستهدف سيطرة دائمة: اطّلع على <a "
     'href="oligometastases-casablanca">النقائل القليلة</a>.</p>'),
    ("<p>Ils dépendent de la zone traitée et restent en général légers : fatigue passagère, rougeur de la peau, nausées si "
     "le ventre est dans le champ, gêne pour avaler si l'œsophage l'est. Ils apparaissent pendant le traitement ou dans les "
     'jours qui suivent et disparaissent ensuite. Voir <a href="effets-secondaires-radiotherapie-casablanca">les effets '
     "secondaires de la radiothérapie</a>.</p>",
     "<p>تتوقف على المنطقة المعالَجة وتبقى خفيفة عمومًا: تعب عابر، واحمرار الجلد، وغثيان إذا كان البطن ضمن مجال "
     "الأشعة، وانزعاج عند البلع إذا كان المريء ضمنه. تظهر خلال العلاج أو في الأيام التالية ثم تزول. اطّلع على <a "
     'href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle réalise les radiothérapies "
     "palliatives et stéréotaxiques, en lien avec votre oncologue, votre chirurgien et l'équipe qui traite votre "
     "douleur.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تُجري العلاجات "
     "بالأشعة التلطيفية والتجسيمية، بالتنسيق مع طبيب الأورام المعالج وجرّاحك والفريق الذي يعالج ألمك.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général "
     "de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, "
     "CNOPS, FAR, mutuelle ou assurance privée) avant le début de la radiothérapie. La reconnaissance en affection de longue "
     "durée (ALD) réduit fortement la part restant à votre charge.</li>",
     "<li><strong>التكفّل:</strong> يُرسل طلب موافقة مسبقة إلى صندوقك (CNSS التي تدبّر التأمين الإجباري عن المرض، أو "
     "CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص) قبل بدء العلاج بالأشعة. والاعتراف بالمرض المزمن طويل الأمد يقلّص "
     "كثيرًا المبلغ الباقي على عاتقك.</li>"),
    ("<li><strong>À apporter :</strong> la dernière imagerie (scanner, IRM, scintigraphie ou TEP-scanner) sur CD ou clé USB, "
     "les comptes rendus et la liste de vos médicaments contre la douleur.</li>",
     "<li><strong>ما يجب إحضاره:</strong> آخر فحص تصوير (سكانير، أو رنين مغناطيسي، أو تصوير ومضاني، أو تصوير مقطعي "
     "بالإصدار البوزيتروني) على قرص مدمج أو مفتاح USB، والتقارير، وقائمة أدويتك المسكّنة للألم.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la radiothérapie palliative ?</span></summary>",
     f"<summary>ما هو {NOM}؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q>En combien de temps la douleur <span class=nw>diminue-t-elle</span> ?</span></summary>",
     "<summary>في غضون كم من الوقت يخفّ الألم؟</summary>"),
    ("<summary><span class=q>La radiothérapie palliative <span class=nw>veut-elle</span> dire que c'est la fin ?</span>"
     "</summary>",
     f"<summary>هل يعني {NOM} أنها النهاية؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> refaire une radiothérapie au même endroit ?</span></summary>",
     "<summary>هل يمكن إعادة العلاج بالأشعة في المكان نفسه؟</summary>"),
    # sources
    ("<li><strong>ASTRO — Radiothérapie palliative des métastases osseuses, recommandations (mise à jour 2024).</strong> Ce "
     "qui change pour vous : confirme qu'une séance unique soulage la douleur aussi bien que plusieurs dans la plupart des "
     "cas.</li>",
     "<li><strong>الجمعية الأمريكية للعلاج بالأشعة في الأورام (ASTRO): العلاج بالأشعة التلطيفي للنقائل العظمية، توصيات "
     "(تحديث 2024).</strong> ما الذي تغيّره بالنسبة لك: تؤكد أن جلسة واحدة تخفّف الألم بقدر عدة جلسات في أغلب "
     "الحالات.</li>"),
    ("<li><strong>ESMO — Bone health in cancer, recommandations de pratique clinique (2020).</strong> Ce qui change pour vous "
     ": décrivent la prise en charge urgente de la compression de la moelle épinière.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): صحة العظام لدى مرضى السرطان، توصيات الممارسة السريرية "
     "(2020).</strong> ما الذي تغيّره بالنسبة لك: تصف التكفّل المستعجل بانضغاط النخاع الشوكي.</li>"),
    ("<li><strong>ESMO — Prise en charge de la douleur du cancer chez l'adulte, recommandations (2018).</strong> Ce qui change "
     "pour vous : placent la radiothérapie parmi les traitements de la douleur osseuse, avec les antalgiques.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): التكفّل بألم السرطان لدى البالغين، توصيات (2018).</strong> ما "
     "الذي تغيّره بالنسبة لك: تضع العلاج بالأشعة ضمن علاجات ألم العظام، إلى جانب المسكّنات.</li>"),
]

D = {
    "Dans quelles situations ?": "في أي حالات؟",
    "La radiothérapie antalgique des métastases osseuses": "العلاج بالأشعة المسكّن للنقائل العظمية",
    "Les situations urgentes": "الحالات المستعجلة",
    "Comment se passe le traitement ?": "كيف يجري العلاج؟",
    "Les effets secondaires": "الآثار الجانبية",
    "La radiothérapie palliative est proposée quand un cancer qui s'est étendu provoque un symptôme gênant. Elle traite "
    "uniquement la zone responsable :":
        f"يُقترح {NOM} حين يسبّب سرطان منتشر عرضًا مزعجًا. وهو يعالج المنطقة المسؤولة فقط:",
    "Situation": "الحالة",
    CA: "ما يمكن أن يقدّمه العلاج بالأشعة",
    "Douleur d'une métastase osseuse": "ألم نقيلة عظمية",
    "Soulager la douleur, souvent en une à quelques séances": "تخفيف الألم، غالبًا بجلسة واحدة إلى بضع جلسات",
    "Compression de la moelle épinière": "انضغاط النخاع الشوكي",
    "Protéger la moelle et la marche, en urgence, parfois après une chirurgie":
        "حماية النخاع والقدرة على المشي، بشكل مستعجل، وأحيانًا بعد جراحة",
    "Métastases cérébrales": "النقائل الدماغية",
    "Contrôler les lésions et soulager les maux de tête ou les troubles neurologiques":
        "السيطرة على الآفات وتخفيف الصداع أو الاضطرابات العصبية",
    "Saignement d'une tumeur": "نزيف ورم",
    "Arrêter ou réduire le saignement (radiothérapie dite hémostatique)":
        "إيقاف النزيف أو تقليله (ما يُسمّى العلاج بالأشعة المرقئ)",
    "Tumeur qui comprime ou bouche un organe": "ورم يضغط على عضو أو يسدّه",
    "Réduire la gêne pour respirer, avaler ou uriner": "تقليل الانزعاج عند التنفس أو البلع أو التبول",
    "Une seule séance est souvent aussi efficace que plusieurs pour soulager la douleur ; plusieurs séances peuvent être "
    "préférées dans certaines situations, par exemple quand l'os est fragilisé. Pendant ce temps, vos antalgiques sont "
    "adaptés : ne les arrêtez pas sans avis médical, la baisse se fait progressivement.":
        "غالبًا ما تكون جلسة واحدة بفعالية عدة جلسات في تخفيف الألم؛ وقد تُفضَّل عدة جلسات في بعض الحالات، مثلًا حين "
        "يكون العظم هشًّا. وفي الأثناء تُكيَّف مسكّناتك: لا توقفها دون رأي طبي، فالتخفيض يتم تدريجيًا.",
    "Une douleur peut augmenter brièvement dans les jours qui suivent la séance : ce « flare » est passager et se soulage "
    "par un traitement de courte durée.":
        "قد يزداد الألم لفترة وجيزة في الأيام التي تلي الجلسة: هذا «التوهّج» عابر ويُخفَّف بعلاج قصير المدة.",
    "Ces signes imposent d'aller aux urgences, le jour même.": "هذه العلامات تستوجب الذهاب إلى المستعجلات في اليوم نفسه.",
    "La radiothérapie palliative se combine avec les autres soins : traitements du cancer, antalgiques, kinésithérapie, "
    "soutien nutritionnel et psychologique. Son but est toujours le même : que vous viviez mieux.":
        f"يُقرن {NOM} بالعلاجات الأخرى: علاجات السرطان، والمسكّنات، والترويض الطبي، والدعم الغذائي والنفسي. وهدفه "
        "يبقى دائمًا نفسه: أن تعيش بشكل أفضل.",
    "Une radiothérapie dont le but est de soulager un symptôme (douleur, saignement, compression) et d'améliorer la qualité "
    "de vie, quand le cancer s'est étendu.":
        "علاج بالأشعة هدفه تخفيف عرض (ألم، نزيف، انضغاط) وتحسين جودة الحياة، حين يكون السرطان قد انتشر.",
    "Souvent une à dix. Pour une douleur osseuse, une seule séance suffit souvent.":
        "غالبًا من جلسة إلى عشر. وفي حالة ألم العظام، تكفي جلسة واحدة في الغالب.",
    "En quelques jours à quelques semaines. La douleur peut augmenter brièvement juste après la séance : c'est passager. "
    "Vos antalgiques sont diminués progressivement, avec votre médecin.":
        "في غضون أيام إلى بضعة أسابيع. قد يزداد الألم لفترة وجيزة مباشرة بعد الجلسة: وهذا عابر. وتُخفَّض مسكّناتك "
        "تدريجيًا، مع طبيبك.",
    "Non. Elle sert à vivre mieux, souvent pendant de longs mois, en parallèle des traitements du cancer.":
        "لا. فهو يساعد على العيش بشكل أفضل، غالبًا لأشهر طويلة، بالموازاة مع علاجات السرطان.",
    "Oui, dans certains cas, si la douleur revient. La décision tient compte de la dose déjà reçue.":
        "نعم، في بعض الحالات، إذا عاد الألم. ويأخذ القرار بعين الاعتبار الجرعة التي سبق تلقّيها.",
    "Quels signes doivent faire consulter en urgence ?": "ما العلامات التي تستوجب استشارة مستعجلة؟",
    "Une faiblesse ou des fourmillements dans les jambes, une difficulté à marcher ou des troubles pour uriner, avec une "
    "douleur du dos : ils peuvent signaler une compression de la moelle épinière.":
        "ضعف أو تنميل في الساقين، أو صعوبة في المشي، أو اضطرابات في التبول، مع ألم في الظهر: قد تدل على انضغاط النخاع "
        "الشوكي.",
    # lexique
    "Palliatif": "تلطيفي",
    "qui vise à soulager et à améliorer la qualité de vie, quand la guérison n'est pas possible":
        "يهدف إلى التخفيف وتحسين جودة الحياة، حين لا يكون الشفاء ممكنًا",
    "Antalgique": "مسكّن",
    "qui calme la douleur": "يهدّئ الألم",
    "Hémostatique": "مرقئ",
    "qui arrête un saignement": "يوقف النزيف",
    "Métastase": "نقيلة",
    "localisation d'un cancer à distance de l'organe où il a commencé": "توطّن السرطان بعيدًا عن العضو الذي بدأ فيه",
    "Compression médullaire": "انضغاط النخاع",
    "écrasement de la moelle épinière par une tumeur, une urgence": "انسحاق النخاع الشوكي بفعل ورم، وهي حالة مستعجلة",
    "Flare": "التوهّج",
    "augmentation passagère de la douleur dans les jours qui suivent la séance":
        "ازدياد عابر للألم في الأيام التي تلي الجلسة",
    # pages liées
    "Métastases osseuses": "النقائل العظمية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie(NOM, ["العلاج بالأشعة المسكّن", "العلاج بالأشعة المرقئ",
                                                    "العلاج بالأشعة لتحسين الراحة"])})
