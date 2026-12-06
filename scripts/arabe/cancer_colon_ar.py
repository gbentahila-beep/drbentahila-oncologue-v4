#!/usr/bin/env python3
"""Page arabe « Cancer du côlon » (ar/cancer-colon-casablanca.html).

Usage : python3 scripts/arabe/cancer_colon_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-colon-casablanca"
DATE = "2026-12-05"
NOM = "سرطان القولون"
DIGESTIFS = "السرطانات الهضمية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي وعلاجات أخرى. التكفّل عبر CNSS "
               "والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة. د. غيثة بنتهيلة.")
AQ = "À quoi il sert"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-digestifs-casablanca">Cancers digestifs</a> › '
     "Cancer du côlon</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-digestifs-casablanca">{DIGESTIFS}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer du côlon à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du côlon à Casablanca : signes, examens, chirurgie, chimiothérapie et autres traitements. '
     "Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي وعلاجات أخرى. التكفّل '
     "عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، "
     "والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du côlon à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ('<a href="#comprendre">Comprendre</a><a href="#examens">Examens</a><a href="#traitements">Traitements</a><a '
     'href="#quotidien">Au quotidien</a>',
     '<a href="#comprendre">فهم المرض</a><a href="#examens">الفحوصات</a><a href="#traitements">العلاجات</a><a '
     'href="#quotidien">في الحياة اليومية</a>'),
    ('<a href="#sources">Sources scientifiques et ce qu\'elles changent pour vous</a>',
     '<a href="#sources">المراجع العلمية وما الذي تغيّره بالنسبة لك</a>'),
    ("<li><strong>Est-ce grave ?</strong> Découvert tôt, il se guérit dans la grande majorité des cas. Même à un stade "
     "avancé, il peut souvent être contrôlé longtemps.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، يُشفى في الغالبية العظمى من الحالات. وحتى في مرحلة متقدمة، "
     "يمكن غالبًا السيطرة عليه لمدة طويلة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal, parfois complétée par une "
     "chimiothérapie. D'autres traitements médicaux sont utilisés aux stades avancés.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي، ويُكمَّل أحيانًا بعلاج كيميائي. وتُستعمل علاجات دوائية "
     "أخرى في المراحل المتقدمة.</li>"),
    ("<li><strong>Vais-je avoir une poche ?</strong> Pour le côlon, c'est rare et le plus souvent temporaire.</li>",
     "<li><strong>هل سأحمل كيسًا؟</strong> بالنسبة للقولون، هذا نادر وفي الغالب مؤقت.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (coloscopie, biopsies, scanner) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (تنظير القولون، والخزعات، والسكانير) بالدار البيضاء.</li>"),
    (f'data-label="{AQ}"', 'data-label="فائدته"'),
    ('data-label="Examen"', 'data-label="الفحص"'),
    ("<p>La <strong>chirurgie</strong> retire la partie du côlon atteinte et les ganglions voisins, le plus souvent par "
     "cœlioscopie (petites incisions). Les deux extrémités de l'intestin sont ensuite raccordées.</p>",
     "<p>تستأصل <strong>الجراحة</strong> الجزء المصاب من القولون والعقد اللمفاوية المجاورة، في الغالب بالمنظار (شقوق "
     "صغيرة). ثم يُوصل طرفا الأمعاء.</p>"),
    ('<p>Si les ganglions sont touchés, ou en cas de risque particulier, une <a href="chimiotherapie-casablanca">'
     "chimiothérapie</a> est proposée après l'opération, pendant 3 à 6 mois, pour réduire le risque de récidive. La "
     "radiothérapie n'est habituellement pas utilisée pour le cancer du côlon (contrairement au <a "
     'href="cancer-rectum-casablanca">cancer du rectum</a>).</p>',
     '<p>إذا كانت العقد اللمفاوية مصابة، أو في حالة خطر خاص، يُقترح <a href="chimiotherapie-casablanca">علاج '
     "كيميائي</a> بعد العملية، لمدة 3 إلى 6 أشهر، لتقليل خطر الانتكاس. ولا يُستعمل العلاج بالأشعة عادة في سرطان القولون "
     '(على خلاف <a href="cancer-rectum-casablanca">سرطان المستقيم</a>).</p>'),
    ("<p>L'objectif est de contrôler la maladie le plus longtemps possible avec une bonne qualité de vie. Le traitement "
     'repose sur la chimiothérapie, associée selon le profil de la tumeur à une <a href="therapies-ciblees-casablanca">'
     'thérapie ciblée</a> ou remplacée par une <a href="immunotherapie-casablanca">immunothérapie</a>.</p>',
     "<p>الهدف هو السيطرة على المرض أطول مدة ممكنة مع جودة حياة جيدة. ويرتكز العلاج على العلاج الكيميائي، المقرون حسب "
     'نمط الورم ب<a href="therapies-ciblees-casablanca">علاج موجّه</a>، أو المستبدَل ب<a href="immunotherapie-casablanca">'
     "علاج مناعي</a>.</p>"),
    ('<p>Quand il n\'y a que quelques <a href="metastases-casablanca">métastases</a>, au foie ou aux poumons, elles peuvent '
     'parfois être retirées par chirurgie ou traitées par <a href="radiotherapie-stereotaxique-sbrt-casablanca">'
     "radiothérapie stéréotaxique</a>, avec l'objectif d'un contrôle durable.</p>",
     '<p>حين لا توجد سوى بعض <a href="metastases-casablanca">النقائل</a>، في الكبد أو الرئتين، يمكن أحيانًا استئصالها '
     'جراحيًا أو علاجها ب<a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>، بهدف سيطرة '
     "دائمة.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> avoir une poche (stomie) ?</span></summary>",
     "<summary>هل سأحمل كيسًا (فغرة)؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q>Que <span class=nw>pourrai-je</span> manger après l'opération ?</span></summary>",
     "<summary>ماذا يمكنني أن آكل بعد العملية؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<summary><span class=q>Ce cancer <span class=nw>est-il</span> héréditaire ?</span></summary>",
     "<summary>هل هذا السرطان وراثي؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gastro-entérologue, "
     "votre chirurgien digestif et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الجهاز الهضمي، وجرّاح الجهاز الهضمي، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de coloscopie, de biopsie et d'opération si elle a eu lieu, scanner "
     "sur CD ou clé USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير تنظير القولون والخزعة والعملية إن أُجريت، والسكانير على قرص مدمج أو "
     "مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le cancer du côlon <span class=nw>est-il</span> toujours grave ?</span></summary>",
     "<summary>هل سرطان القولون خطير دائمًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours une chimiothérapie après l'opération ?</span></summary>",
     "<summary>هل يلزم دائمًا علاج كيميائي بعد العملية؟</summary>"),
    ("<summary><span class=q><span class=nw>Existe-t-il</span> un dépistage ?</span></summary>",
     "<summary>هل يوجد كشف مبكر؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> guérir quand il y a des métastases ?</span></summary>",
     "<summary>هل يمكن الشفاء عند وجود نقائل؟</summary>"),
    faq_pec(feminin=False),
    ('<section aria-label="Lexique : les mots techniques expliqués" id="lexique">',
     '<section aria-label="المصطلحات: شرح الكلمات التقنية" id="lexique">'),
    # sources
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Localized and Metastatic "
     "Colon Cancer.</strong> Ce que ça change : encadre les indications de chimiothérapie adjuvante et le choix des "
     "thérapies ciblées en métastatique selon le profil RAS/BRAF/MSI.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان القولون الموضعي والنقيلي."
     "</strong> ما الذي تغيّره: تؤطّر دواعي العلاج الكيميائي المساعد واختيار العلاجات الموجّهة في المرحلة النقيلية حسب "
     "النمط الجزيئي (<bdi>RAS/BRAF/MSI</bdi>).</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Colon Cancer Guidelines.</strong> Ce que ça change : "
     "définit les seuils précis pour la chirurgie des métastases, la SBRT et les nouvelles immunothérapies MSI-H.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان القولون.</strong> ما الذي تغيّره: تحدّد العتبات "
     "الدقيقة لجراحة النقائل، والعلاج بالأشعة التجسيمي، والعلاجات المناعية الجديدة للأورام ذات عدم الاستقرار المرتفع في "
     "الحمض النووي (<span class=nw><bdi>MSI-H</bdi></span>).</li>"),
    ("<li><strong>ASCO (American Society of Clinical Oncology) — Recommendations.</strong> Ce que ça change : actualise les "
     "durées de chimiothérapie adjuvante (3 ou 6 mois selon le risque) et les indications de l'immunothérapie en première "
     "ligne.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات.</strong> ما الذي تغيّره: تحيّن مدد العلاج "
     "الكيميائي المساعد (3 أو 6 أشهر حسب الخطر) ودواعي العلاج المناعي في الخط الأول.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — Oligometastatic Disease Consensus.</strong> Ce "
     "que ça change : encadre l'usage de la SBRT sur métastases hépatiques et pulmonaires d'origine colique.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول المرض قليل النقائل.</strong> ما الذي "
     "تغيّره: تؤطّر استعمال العلاج بالأشعة التجسيمي على النقائل الكبدية والرئوية ذات المصدر القولوني.</li>"),
    ("<li><strong>OMS / WHO — Classification of Tumours of the Digestive System.</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique utilisée dans le compte-rendu de votre biopsie.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز الهضمي.</strong> ما الذي تغيّره: توحّد المصطلحات "
     "التشريحية المرضية المستعملة في تقرير خزعتك.</li>"),
]

D = {
    "Comprendre le cancer du côlon": f"فهم {NOM}",
    "Le côlon est la plus grande partie du gros intestin. Le cancer du côlon se développe le plus souvent lentement, à "
    "partir d'un polype (une petite excroissance bénigne) qui se transforme au fil des années. C'est pourquoi le "
    "dépistage, qui permet de retirer les polypes avant qu'ils ne deviennent cancéreux, est si utile.":
        "القولون هو الجزء الأكبر من الأمعاء الغليظة. ويتطور سرطان القولون في الغالب ببطء، انطلاقًا من سليلة (زائدة صغيرة "
        "حميدة) تتحوّل مع مرور السنوات. ولهذا يكون الكشف المبكر، الذي يتيح إزالة السلائل قبل أن تصبح سرطانية، مفيدًا "
        "جدًا.",
    "Le stade": "المرحلة",
    "Le stade décrit l'étendue de la maladie : limitée à la paroi du côlon, étendue aux ganglions voisins, ou à d'autres "
    "organes (le foie ou les poumons le plus souvent). Il est précisé par l'analyse de ce qui a été retiré pendant "
    "l'opération.":
        "تصف المرحلة مدى انتشار المرض: محصور في جدار القولون، أو ممتد إلى العقد اللمفاوية المجاورة، أو إلى أعضاء أخرى "
        "(الكبد أو الرئتان في الغالب). وتُحدَّد بدقة بتحليل ما استؤصل خلال العملية.",
    "Le profil de la tumeur": "نمط الورم",
    "Des analyses de la tumeur permettent de connaître son profil. Elles sont surtout utiles aux stades avancés, pour "
    "choisir entre plusieurs traitements médicaux : certaines tumeurs répondent particulièrement bien à l'immunothérapie, "
    "d'autres à une thérapie ciblée.":
        "تتيح تحاليل الورم معرفة نمطه. وهي مفيدة خاصة في المراحل المتقدمة، للاختيار بين عدة علاجات دوائية: فبعض الأورام "
        "تستجيب بشكل جيد خاصة للعلاج المناعي، وأخرى لعلاج موجّه.",
    "Les examens et à quoi ils servent": "الفحوصات وفائدتها",
    "Examen": "الفحص",
    AQ: "فائدته",
    "Coloscopie et biopsies": "تنظير القولون والخزعات",
    "Voir la tumeur, la prélever et confirmer le cancer": "رؤية الورم وأخذ عيّنة منه وتأكيد السرطان",
    "Scanner du thorax, de l'abdomen et du bassin": "سكانير الصدر والبطن والحوض",
    "Vérifier l'étendue de la maladie, notamment au foie et aux poumons":
        "التحقق من مدى انتشار المرض، خاصة في الكبد والرئتين",
    "IRM du foie ou TEP-scanner": "الرنين المغناطيسي للكبد أو التصوير المقطعي بالإصدار البوزيتروني",
    "Préciser une anomalie vue au scanner, selon la situation": "توضيح شذوذ ظهر في السكانير، حسب الحالة",
    "Prise de sang (marqueur ACE)": "تحليل الدم (الواسم ACE)",
    "Servir de référence pour la surveillance": "مرجع للمراقبة",
    "Analyses de la tumeur": "تحاليل الورم",
    "Connaître son profil avant un traitement des stades avancés": "معرفة نمطه قبل علاج المراحل المتقدمة",
    "Tous ces examens ne sont pas nécessaires pour chaque patient : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريض: فهي تُطلب حسب حالتك.",
    "Les traitements selon la situation": "العلاجات حسب الحالة",
    "Quand le cancer est localisé": "حين يكون السرطان موضعيًا",
    "Quand le cancer s'est étendu": "حين يكون السرطان قد انتشر",
    "Pour le cancer du côlon, une poche définitive est rare. Une poche temporaire est parfois posée pour protéger la "
    "cicatrice de l'intestin, puis retirée quelques semaines plus tard.":
        "بالنسبة لسرطان القولون، الكيس الدائم نادر. وقد يوضع أحيانًا كيس مؤقت لحماية ندبة الأمعاء، ثم يُزال بعد بضعة "
        "أسابيع.",
    "La chimiothérapie donnée après l'opération fait rarement tomber tous les cheveux ; ils peuvent s'éclaircir. Certaines "
    "chimiothérapies utilisées aux stades avancés provoquent une chute plus marquée, temporaire.":
        "نادرًا ما يُسقط العلاج الكيميائي المعطى بعد العملية الشعر كله، وإن كان قد يصبح أخفّ. وبعض أنواع العلاج الكيميائي المستعملة "
        "في المراحل المتقدمة تسبّب تساقطًا أشد، لكنه مؤقت.",
    "L'alimentation redevient le plus souvent normale après quelques semaines. Le transit peut être modifié au début ; des "
    "conseils diététiques vous aident.":
        "تعود التغذية في الغالب إلى طبيعتها بعد بضعة أسابيع. وقد يتغيّر العبور المعوي في البداية؛ وتساعدك نصائح غذائية.",
    "Souvent oui après la convalescence, en adaptant le rythme pendant la chimiothérapie.":
        "غالبًا نعم بعد فترة النقاهة، مع تكييف الوتيرة خلال العلاج الكيميائي.",
    "Le plus souvent non. Une petite partie est liée à une prédisposition familiale : une consultation de génétique est "
    "proposée en cas de cancer jeune ou de plusieurs cas dans la famille.":
        "في الغالب لا. فجزء صغير فقط مرتبط باستعداد عائلي: وتُقترح استشارة في علم الوراثة في حالة سرطان في سن مبكرة أو "
        "عدة حالات في العائلة.",
    "Non. Découvert tôt, il se guérit dans la grande majorité des cas grâce à la chirurgie. Même à un stade avancé, il peut "
    "souvent être contrôlé pendant longtemps.":
        "لا. إذا اكتُشف مبكرًا، يُشفى في الغالبية العظمى من الحالات بفضل الجراحة. وحتى في مرحلة متقدمة، يمكن غالبًا "
        "السيطرة عليه لمدة طويلة.",
    "Quels sont les signes du cancer du côlon ?": "ما علامات سرطان القولون؟",
    "Du sang dans les selles, un changement durable du transit, des douleurs du ventre, une fatigue ou une perte de poids "
    "inexpliquées. Ces signes ont souvent une autre cause, mais justifient de consulter.":
        "دم في البراز، أو تغيّر دائم في العبور المعوي، أو آلام في البطن، أو تعب أو فقدان وزن غير مفسَّرين. ولهذه العلامات "
        "غالبًا سبب آخر، لكنها تستدعي الاستشارة.",
    "Non. Elle est proposée surtout quand les ganglions sont touchés ou en cas de risque particulier de récidive. Pour les "
    "formes débutantes, une surveillance suffit souvent.":
        "لا. فهو يُقترح خاصة حين تكون العقد اللمفاوية مصابة أو في حالة خطر خاص للانتكاس. وبالنسبة للأشكال المبكرة، تكفي "
        "المراقبة غالبًا.",
    "Oui. À partir de 50 ans, un test de recherche de sang dans les selles est recommandé ; une coloscopie est proposée "
    "s'il est positif ou en cas d'antécédents familiaux.":
        "نعم. ابتداءً من سن 50، يُنصح باختبار البحث عن الدم في البراز؛ ويُقترح تنظير القولون إذا كان إيجابيًا أو في حالة "
        "سوابق عائلية.",
    "Parfois oui, quand les métastases sont peu nombreuses et peuvent être retirées ou traitées localement. Dans les autres "
    "cas, l'objectif est de contrôler la maladie le plus longtemps possible.":
        "أحيانًا نعم، حين تكون النقائل قليلة العدد ويمكن استئصالها أو علاجها موضعيًا. وفي الحالات الأخرى، يكون الهدف هو "
        "السيطرة على المرض أطول مدة ممكنة.",
    "coloscopie": "تنظير القولون",
    "examen du côlon avec une caméra fine introduite par l'anus, sous anesthésie":
        "فحص القولون بكاميرا رفيعة تُدخل عبر فتحة الشرج، تحت التخدير",
    "polype": "السليلة",
    "petite excroissance sur la paroi du côlon, qui peut évoluer en cancer":
        "زائدة صغيرة على جدار القولون، قد تتطور إلى سرطان",
    "ACE": "ACE",
    "antigène carcino-embryonnaire — marqueur sanguin utile au suivi du cancer du côlon":
        "المستضد السرطاني المضغي: واسم في الدم مفيد لمتابعة سرطان القولون",
    "métastases": "النقائل",
    "cellules cancéreuses qui se sont propagées dans d'autres organes (foie, poumon)":
        "خلايا سرطانية انتشرت في أعضاء أخرى (الكبد، الرئة)",
    "Sources scientifiques et ce qu'elles changent pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للقولون"],
             possibleTreatment=["استئصال القولون (بالمنظار أو بالجراحة المفتوحة)", "العلاج الكيميائي المساعد",
                                "العلاج الكيميائي في المراحل المتقدمة", "العلاج الموجّه",
                                "العلاج المناعي للأورام ذات عدم الاستقرار المرتفع (MSI-H)",
                                "العلاج بالأشعة التجسيمي على النقائل الكبدية أو الرئوية"],
             typicalTest=["تنظير القولون مع الخزعات", "سكانير الصدر والبطن والحوض", "الرنين المغناطيسي للكبد",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG)", "الواسم ACE",
                          "النمط الجزيئي (RAS، BRAF، MSI، HER2)"])})
