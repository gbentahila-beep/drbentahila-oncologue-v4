#!/usr/bin/env python3
"""Page arabe « Hormonothérapie » (ar/hormonotherapie-casablanca.html).

Usage : python3 scripts/arabe/hormonotherapie_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "hormonotherapie-casablanca"
DATE = "2026-12-05"
TITRE = "العلاج الهرموني بالدار البيضاء: دليل المريض | د. بنتهيلة"
DESCRIPTION = ("العلاج الهرموني بالدار البيضاء: كيف يؤثر في سرطانَي الثدي والبروستاتا، ومدته، وآثاره الجانبية، ونصائح. "
               "د. غيثة بنتهيلة.")
PLACE = "مكانة العلاج الهرموني"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Hormonothérapie</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج الهرموني</nav>'),
    ('<h1 class="pg-h1">Hormonothérapie à Casablanca : guide patient, indications et suivi prolongé</h1>',
     '<h1 class="pg-h1">العلاج الهرموني بالدار البيضاء: دليل المريض، والدواعي، والمتابعة الطويلة</h1>'),
    ('<p class="pg-lead">Hormonothérapie à Casablanca : comment elle agit sur les cancers du sein et de la prostate, durée, '
     'effets secondaires et conseils.</p>',
     '<p class="pg-lead">العلاج الهرموني بالدار البيضاء: كيف يؤثر في سرطانَي الثدي والبروستاتا، ومدته، وآثاره '
     'الجانبية، ونصائح.</p>'),
    ('alt="Hormonothérapie à Casablanca par Dr Rita Bentahila"', 'alt="العلاج الهرموني بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ('data-label="Place de l\'hormonothérapie"', f'data-label="{PLACE}"'),
    ('<a href="cancer-sein-casablanca">Sein</a> hormonosensible',
     '<a href="cancer-sein-casablanca">الثدي</a> الحساس للهرمونات'),
    ('<a href="cancer-prostate-casablanca">Prostate</a>', '<a href="cancer-prostate-casablanca">البروستاتا</a>'),
    ('<a href="cancer-endometre-casablanca">Endomètre</a>, certains sarcomes de l\'utérus',
     '<a href="cancer-endometre-casablanca">بطانة الرحم</a>، وبعض أنواع ساركوما الرحم'),
    ("<li><strong>Les comprimés</strong> se prennent chaque jour, à heure fixe, à la maison.</li>",
     "<li><strong>الأقراص</strong> تؤخذ يوميًا، في ساعة محددة، في المنزل.</li>"),
    ("<li><strong>Les injections</strong> sont faites tous les un à six mois, selon le produit.</li>",
     "<li><strong>الحقن</strong> تُعطى كل شهر إلى ستة أشهر، حسب الدواء.</li>"),
    ("<li><strong>Le suivi</strong> comprend des consultations régulières, et selon le traitement une prise de sang, une "
     "surveillance des os ou un examen gynécologique.</li>",
     "<li><strong>المتابعة</strong> تشمل استشارات منتظمة، وحسب العلاج تحليل دم، أو مراقبة العظام، أو فحصًا نسائيًا.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit "
     "l'hormonothérapie, notamment lorsqu'elle est associée à la radiothérapie, et vous aide à gérer ses effets sur la "
     "durée.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تصف "
     "العلاج الهرموني وتتابعه، خاصة عندما يكون مقرونًا بالعلاج بالأشعة، وتساعدك على التعامل مع آثاره على المدى "
     "الطويل.</p>"),
    ("<summary><span class=q>L'hormonothérapie <span class=nw>fait-elle</span> tomber les cheveux ?</span></summary>",
     "<summary>هل يسبّب العلاج الهرموني تساقط الشعر؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> arrêter si les effets sont trop gênants ?</span></summary>",
     "<summary>هل يمكنني التوقف إذا كانت الآثار مزعجة جدًا؟</summary>"),
    ("<summary><span class=q>L'hormonothérapie <span class=nw>fait-elle</span> grossir ?</span></summary>",
     "<summary>هل يسبّب العلاج الهرموني زيادة الوزن؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> avoir des enfants pendant le traitement ?</span></summary>",
     "<summary>هل يمكن الإنجاب خلال العلاج؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل به؟</summary>"),
    # sources
    ("<li><strong>ESMO — Breast Cancer Clinical Practice Guidelines (sections hormonothérapie).</strong> Ce qui change pour "
     "vous : cadrent la durée et les choix de molécules selon le statut ménopausique et le risque.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات سرطان الثدي، أقسام العلاج الهرموني.</strong> ما الذي "
     "تغيّره بالنسبة لك: تؤطّر مدة العلاج واختيار الأدوية حسب انقطاع الطمث ودرجة الخطر.</li>"),
    ("<li><strong>ESMO / EAU — Prostate Cancer Clinical Practice Guidelines.</strong> Ce qui change pour vous : actualisent "
     "les indications de l'hormonothérapie combinée à la radiothérapie ou en métastatique.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام والجمعية الأوروبية لطب المسالك البولية (ESMO / EAU): إرشادات سرطان "
     "البروستاتا.</strong> ما الذي تغيّره بالنسبة لك: تحدّث دواعي العلاج الهرموني المقرون بالعلاج بالأشعة أو في "
     "المرحلة النقيلية.</li>"),
    ("<li><strong>NCCN — Breast Cancer / Prostate Cancer Guidelines.</strong> Ce qui change pour vous : harmonisent les "
     "standards internationaux et les durées optimales.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الثدي وسرطان البروستاتا.</strong> ما الذي تغيّره "
     "بالنسبة لك: توحّد المعايير الدولية والمدد المثلى.</li>"),
    ("<li><strong>ASCO — Bone Health and Hormonal Therapies Guidelines.</strong> Ce qui change pour vous : encadrent la "
     "prévention et la surveillance de l'ostéoporose iatrogène.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): إرشادات صحة العظام والعلاجات الهرمونية.</strong> ما الذي "
     "تغيّره بالنسبة لك: تؤطّر الوقاية من هشاشة العظام الناتجة عن العلاج ومراقبتها.</li>"),
    ("<li><strong>St Gallen Consensus Conference on Early Breast Cancer.</strong> Ce qui change pour vous : oriente les "
     "durées prolongées (5 vs 10 ans) en fonction du risque.</li>",
     "<li><strong>مؤتمر سانت غالن للإجماع حول سرطان الثدي المبكر.</strong> ما الذي تغيّره بالنسبة لك: يوجّه اختيار "
     "المدد الطويلة (5 أو 10 سنوات) حسب درجة الخطر.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    # l'essentiel
    "Un traitement qui empêche les hormones de stimuler certains cancers.": "علاج يمنع الهرمونات من تحفيز بعض السرطانات.",
    "Surtout le cancer du sein hormonosensible et le cancer de la prostate.":
        "خاصة سرطان الثدي الحساس للهرمونات وسرطان البروستاتا.",
    "Le plus souvent en comprimés à la maison, parfois en injections, pendant plusieurs mois ou plusieurs années.":
        "في أغلب الأحيان أقراص في المنزل، وأحيانًا حقن، لمدة عدة أشهر أو عدة سنوات.",
    "Ils ressemblent souvent à ceux de la ménopause (bouffées de chaleur, douleurs articulaires…) et peuvent être soulagés.":
        "تشبه غالبًا أعراض انقطاع الطمث (هبّات الحرارة، وآلام المفاصل…) ويمكن تخفيفها.",
    "Cela dépend du médicament : certaines hormonothérapies sont couvertes par votre caisse, d'autres ne le sont pas. Votre "
    "médecin vous le précise avant de commencer.":
        "يتوقف ذلك على الدواء: بعض العلاجات الهرمونية يغطيها صندوقك، وبعضها الآخر غير مغطى. ويوضّح لك طبيبك ذلك قبل "
        "البدء.",
    # comment
    "Comment fonctionne l'hormonothérapie": "كيف يعمل العلاج الهرموني",
    "Certains cancers ont besoin d'hormones pour se développer : les hormones féminines (œstrogènes) pour beaucoup de "
    "cancers du sein, et les hormones masculines (testostérone) pour le cancer de la prostate. L'hormonothérapie bloque la "
    "production de ces hormones ou leur action sur les cellules cancéreuses.":
        "تحتاج بعض السرطانات إلى الهرمونات لتنمو: الهرمونات الأنثوية (الإستروجين) في كثير من سرطانات الثدي، والهرمونات "
        "الذكرية (التستوستيرون) في سرطان البروستاتا. ويوقف العلاج الهرموني إنتاج هذه الهرمونات أو تأثيرها في الخلايا "
        "السرطانية.",
    "Ce n'est pas une chimiothérapie : elle ne fait pas tomber les cheveux et se prend le plus souvent à la maison. Elle est "
    "souvent prescrite sur une longue durée, car son efficacité se construit dans le temps.":
        "وهو ليس علاجًا كيميائيًا: لا يسبّب تساقط الشعر، ويؤخذ في أغلب الأحيان في المنزل. ويوصف غالبًا لمدة طويلة، لأن "
        "فعاليته تتحقق مع مرور الوقت.",
    # tableau
    "Place de l'hormonothérapie": PLACE,
    "Après les autres traitements, pendant 5 à 10 ans, pour réduire le risque de récidive":
        "بعد العلاجات الأخرى، لمدة 5 إلى 10 سنوات، للحد من خطر عودة المرض",
    "Associée à la radiothérapie pendant quelques mois à quelques années ; traitement de base aux stades avancés":
        "مع العلاج بالأشعة لمدة تتراوح بين بضعة أشهر وبضع سنوات؛ وهو العلاج الأساسي في المراحل المتقدمة",
    "Dans certaines situations": "في بعض الحالات",
    "C'est l'analyse de la tumeur (récepteurs hormonaux) qui indique si une hormonothérapie peut être efficace.":
        "تحليل الورم (المستقبلات الهرمونية) هو الذي يبيّن ما إذا كان العلاج الهرموني يمكن أن يكون فعّالًا.",
    # déroulement
    "Il est important de ne pas arrêter le traitement sans en parler à votre médecin, même si vous vous sentez bien : son "
    "efficacité dépend de sa régularité et de sa durée.":
        "ومن المهم ألا توقف العلاج دون الحديث مع طبيبك، حتى لو كنت تشعر بتحسن: ففعاليته تتوقف على انتظامه ومدته.",
    # effets
    "Bouffées de chaleur": "هبّات الحرارة",
    "Vêtements légers, éviter les boissons chaudes et l'alcool ; traitements possibles":
        "ملابس خفيفة، وتجنّب المشروبات الساخنة والكحول؛ وعلاجات ممكنة",
    "Douleurs des articulations": "آلام المفاصل",
    "Activité physique régulière, antalgiques simples": "نشاط بدني منتظم، ومسكّنات بسيطة",
    "Activité physique douce, sommeil régulier": "نشاط بدني خفيف، ونوم منتظم",
    "Prise de poids": "زيادة الوزن",
    "Alimentation équilibrée, activité physique": "تغذية متوازنة، ونشاط بدني",
    "Fragilité des os": "هشاشة العظام",
    "Surveillance, calcium, vitamine D, traitement si besoin": "مراقبة، وكالسيوم، وفيتامين د، وعلاج عند الحاجة",
    "Baisse du désir sexuel": "انخفاض الرغبة الجنسية",
    "En parler : des solutions existent": "تحدّث عن ذلك: توجد حلول",
    "Ces effets sont variables d'une personne à l'autre et diminuent souvent avec le temps. Signalez-les : un changement de "
    "traitement est parfois possible.":
        "تختلف هذه الآثار من شخص لآخر وتخفّ غالبًا مع الوقت. أبلغ عنها، فتغيير العلاج ممكن أحيانًا.",
    "Une hormonothérapie vous a été prescrite ?": "هل وُصف لك علاج هرموني؟",
    # questions fréquentes
    "Non. Ce n'est pas une chimiothérapie. Un léger affinement des cheveux est parfois possible.":
        "لا. فهو ليس علاجًا كيميائيًا. وقد يحدث أحيانًا ترقّق خفيف للشعر.",
    "Pour le cancer du sein, en général 5 à 10 ans. Pour le cancer de la prostate, de quelques mois à quelques années selon "
    "la situation.":
        "في سرطان الثدي، عادة من 5 إلى 10 سنوات. وفي سرطان البروستاتا، من بضعة أشهر إلى بضع سنوات حسب الحالة.",
    "N'arrêtez pas seul. Parlez-en à votre médecin : il existe des solutions pour soulager les effets, ou un autre "
    "traitement peut être proposé.":
        "لا تتوقف من تلقاء نفسك. تحدّث مع طبيبك: توجد حلول لتخفيف الآثار، أو يمكن اقتراح علاج آخر.",
    "Une prise de poids est possible. Une alimentation équilibrée et une activité physique régulière aident à la limiter.":
        "زيادة الوزن ممكنة. وتساعد التغذية المتوازنة والنشاط البدني المنتظم على الحد منها.",
    "Une grossesse est déconseillée pendant l'hormonothérapie du cancer du sein. Si vous avez un projet, parlez-en avec "
    "votre médecin.":
        "يُنصح بتجنّب الحمل خلال العلاج الهرموني لسرطان الثدي. وإذا كان لديك مشروع إنجاب، تحدّث عنه مع طبيبك.",
    # lexique
    "Traitement qui bloque l'action des hormones stimulant certaines tumeurs":
        "علاج يوقف تأثير الهرمونات التي تحفّز بعض الأورام",
    "Récepteurs hormonaux (RH+)": "المستقبلات الهرمونية",
    "Protéines à la surface des cellules tumorales qui captent les hormones":
        "بروتينات على سطح الخلايا الورمية تلتقط الهرمونات",
    "Œstrogènes": "الإستروجين",
    "Hormones féminines stimulant certaines tumeurs du sein": "هرمونات أنثوية تحفّز بعض أورام الثدي",
    "sensations brusques de chaleur, avec rougeur et sueurs": "إحساس مفاجئ بالحرارة، مع احمرار وتعرّق",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج الهرموني"],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("العلاج الهرموني", ["العلاج الهرموني المضاد للسرطان"])})
