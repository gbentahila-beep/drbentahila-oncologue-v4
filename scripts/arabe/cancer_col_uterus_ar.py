#!/usr/bin/env python3
"""Page arabe « Cancer du col de l'utérus » (ar/cancer-col-uterus-casablanca.html).

Usage : python3 scripts/arabe/cancer_col_uterus_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-col-uterus-casablanca"
DATE = "2026-12-05"
NOM = "سرطان عنق الرحم"
GYNECO = "السرطانات النسائية"
TITRE = f"{NOM}: العلاج بالدار البيضاء"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلاج بالجراحة أو بالعلاج الإشعاعي الكيميائي والعلاج الإشعاعي الموضعي، "
               "والفحوصات، والتكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")
AQ = "À quoi il sert"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-gynecologiques-casablanca">Cancers '
     "gynécologiques</a> › Cancer du col de l'utérus</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-gynecologiques-casablanca">{GYNECO}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer du col de l\'utérus à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du col de l\'utérus à Casablanca : traitement par chirurgie ou radio-chimiothérapie et '
     "curiethérapie, examens, prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلاج بالجراحة أو بالعلاج الإشعاعي الكيميائي والعلاج الإشعاعي '
     "الموضعي، والفحوصات، والتكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du col de l\'utérus à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ('<a href="#comprendre">Comprendre</a><a href="#examens">Examens</a><a href="#traitements">Traitements</a><a '
     'href="#quotidien">Au quotidien</a>',
     '<a href="#comprendre">فهم المرض</a><a href="#examens">الفحوصات</a><a href="#traitements">العلاجات</a><a '
     'href="#quotidien">في الحياة اليومية</a>'),
    ('<a href="#sources">Sources scientifiques et ce qu\'elles changent pour vous</a>',
     '<a href="#sources">المراجع العلمية وما الذي تغيّره بالنسبة لك</a>'),
    ("<li><strong>Est-ce grave ?</strong> Découvert tôt, il se guérit dans la grande majorité des cas. Les formes plus "
     "étendues se traitent aussi avec de très bons résultats.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، يُشفى في الغالبية العظمى من الحالات. والأشكال الأكثر امتدادًا "
     "تُعالَج أيضًا بنتائج جيدة جدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie pour les formes débutantes ; l'association radiothérapie, "
     "chimiothérapie et curiethérapie pour les formes plus étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة للأشكال المبكرة؛ والجمع بين العلاج بالأشعة والعلاج الكيميائي والعلاج "
     "الإشعاعي الموضعي للأشكال الأكثر امتدادًا.</li>"),
    ("<li><strong>Quelle cause ?</strong> Presque toujours un virus, le papillomavirus (HPV). Ce cancer n'est pas contagieux "
     "en lui-même.</li>",
     "<li><strong>ما السبب؟</strong> في كل الحالات تقريبًا فيروس، هو فيروس الورم الحليمي البشري (HPV). وهذا السرطان "
     "ليس معديًا في حد ذاته.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي) بالدار البيضاء.</li>"),
    ("<p>Le col est la partie basse de l'utérus, qui s'ouvre sur le vagin. Le cancer du col se développe lentement, sur "
     "plusieurs années, à partir de lésions qui ne sont pas encore cancéreuses. C'est pourquoi le dépistage (frottis, test "
     "HPV) est si efficace.</p>",
     "<p>العنق هو الجزء السفلي من الرحم، الذي ينفتح على المهبل. ويتطور سرطان العنق ببطء، على مدى عدة سنوات، انطلاقًا "
     "من آفات ليست سرطانية بعد. ولهذا يكون الكشف المبكر (اللطاخة، واختبار HPV) فعّالًا جدًا.</p>"),
    ('<div class="callout callout-alerte"><strong>Pourquoi faut-il attendre les résultats ?</strong> L\'analyse de la '
     "biopsie et les examens d'imagerie demandent en général une à deux semaines. Ce délai permet de choisir le traitement "
     "le plus adapté et ne fait pas perdre de chances.</div>",
     '<div class="callout callout-alerte"><strong>لماذا يجب انتظار النتائج؟</strong> يتطلب تحليل الخزعة وفحوصات التصوير '
     "عادة أسبوعًا إلى أسبوعين. ويتيح هذا الأجل اختيار العلاج الأنسب ولا يُفقد أي فرصة.</div>"),
    (f'data-label="{AQ}"', 'data-label="فائدته"'),
    ('data-label="Examen"', 'data-label="الفحص"'),
    ("<p>La <strong>chirurgie</strong> est le traitement principal. Selon l'étendue, elle retire une petite partie du col "
     "(conisation), le col seul, ou l'utérus avec les ganglions voisins. Chez une femme jeune qui souhaite une grossesse, "
     'une chirurgie qui conserve l\'utérus est parfois possible. Une <a href="radiotherapie-apres-chirurgie-casablanca">'
     "radiothérapie après la chirurgie</a> peut être ajoutée si l'analyse montre un risque de récidive.</p>",
     "<p><strong>الجراحة</strong> هي العلاج الرئيسي. وحسب الامتداد، تستأصل جزءًا صغيرًا من العنق (الاستئصال المخروطي)، "
     "أو العنق وحده، أو الرحم مع العقد اللمفاوية المجاورة. ولدى امرأة شابة ترغب في الحمل، تكون الجراحة المحافِظة على "
     'الرحم ممكنة أحيانًا. ويمكن إضافة <a href="radiotherapie-apres-chirurgie-casablanca">علاج بالأشعة بعد الجراحة</a> '
     "إذا أظهر التحليل خطر انتكاس.</p>"),
    ('<li><strong>La <a href="radiotherapie-externe-casablanca">radiothérapie externe</a></strong> du bassin, en séances '
     "quotidiennes pendant plusieurs semaines ;</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a></strong> للحوض، بجلسات يومية '
     "لعدة أسابيع؛</li>"),
    ('<li><strong>Une <a href="chimiotherapie-casablanca">chimiothérapie</a></strong> donnée en même temps, qui rend la '
     "radiothérapie plus efficace ;</li>",
     '<li><strong><a href="chimiotherapie-casablanca">علاج كيميائي</a></strong> يُعطى في الوقت نفسه، ويجعل العلاج '
     "بالأشعة أكثر فعالية؛</li>"),
    ('<li><strong>Une <a href="curietherapie-gynecologique-casablanca">curiethérapie</a></strong> en fin de traitement : la '
     "source de rayons est placée au contact du col, pour traiter la tumeur avec une grande précision. Elle est essentielle "
     "à la guérison.</li>",
     '<li><strong><a href="curietherapie-gynecologique-casablanca">علاج إشعاعي موضعي</a></strong> في نهاية العلاج: يوضع '
     "مصدر الأشعة ملامسًا للعنق، لعلاج الورم بدقة كبيرة. وهو أساسي للشفاء.</li>"),
    ("<p>L'objectif est de contrôler la maladie le plus longtemps possible avec une bonne qualité de vie. Le traitement "
     'repose sur la chimiothérapie, souvent associée à une <a href="therapies-ciblees-casablanca">thérapie ciblée</a> et, '
     'selon le profil de la tumeur, à une <a href="immunotherapie-casablanca">immunothérapie</a>. La radiothérapie peut '
     "soulager une douleur ou un saignement.</p>",
     "<p>الهدف هو السيطرة على المرض أطول مدة ممكنة مع جودة حياة جيدة. ويرتكز العلاج على العلاج الكيميائي، المقرون غالبًا "
     'بـ<a href="therapies-ciblees-casablanca">علاج موجّه</a>، وحسب نمط الورم، بـ<a href="immunotherapie-casablanca">'
     "علاج مناعي</a>. ويمكن للعلاج بالأشعة تخفيف ألم أو نزيف.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> encore avoir des enfants ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب بعد ذلك؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> être ménopausée ?</span></summary>",
     "<summary>هل سأدخل سن اليأس؟</summary>"),
    ("<summary><span class=q>Ma vie intime <span class=nw>sera-t-elle</span> changée ?</span></summary>",
     "<summary>هل ستتغير حياتي الحميمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-ce</span> contagieux ?</span></summary>",
     "<summary>هل هو معدٍ؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gynécologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب النساء والأطباء الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, IRM et TEP-scanner sur CD "
     "ou clé USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، والرنين المغناطيسي والتصوير المقطعي بالإصدار "
     "البوزيتروني على قرص مدمج أو مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le cancer du col de l'utérus <span class=nw>est-il</span> toujours grave ?</span></summary>",
     "<summary>هل سرطان عنق الرحم خطير دائمًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la curiethérapie du col ?</span></summary>",
     "<summary>ما هو العلاج الإشعاعي الموضعي للعنق؟</summary>"),
    ("<summary><span class=q>Le vaccin HPV <span class=nw>sert-il</span> encore après un diagnostic ?</span></summary>",
     "<summary>هل يفيد لقاح HPV بعد التشخيص؟</summary>"),
    faq_pec(feminin=True),
    ('<section aria-label="Lexique : les mots techniques expliqués" id="lexique">',
     '<section aria-label="المصطلحات: شرح الكلمات التقنية" id="lexique">'),
    # sources
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Cervical Cancer.</strong> Ce "
     "que ça change : encadre la séquence radio-chimiothérapie + curiethérapie comme standard des formes localement "
     "avancées et actualise les indications de l'immunothérapie en PD-L1+.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان عنق الرحم.</strong> ما الذي "
     "تغيّره: تؤطّر تسلسل العلاج الإشعاعي الكيميائي ثم العلاج الإشعاعي الموضعي كمعيار للأشكال المتقدمة موضعيًا، وتحيّن "
     "دواعي العلاج المناعي في حالة إيجابية <bdi>PD-L1</bdi>.</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Cervical Cancer Guidelines.</strong> Ce que ça change : "
     "définit les critères de fertilité préservante (trachélectomie) et les seuils d'adjonction de l'immunothérapie.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان عنق الرحم.</strong> ما الذي تغيّره: تحدّد معايير "
     "الجراحة الحافظة للخصوبة (استئصال العنق) وعتبات إضافة العلاج المناعي.</li>"),
    ("<li><strong>ASCO (American Society of Clinical Oncology) — Recommendations.</strong> Ce que ça change : actualise les "
     "protocoles de chimiothérapie + thérapie ciblée et de immunothérapie en première ligne métastatique.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات.</strong> ما الذي تغيّره: تحيّن بروتوكولات العلاج "
     "الكيميائي مع العلاج الموجّه، والعلاج المناعي، في الخط الأول للمرحلة النقيلية.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) / GEC-ESTRO — Cervical Cancer Consensus.</strong> "
     "Ce que ça change : encadre la planification IMRT pelvienne et la curiethérapie guidée par IRM (techniques "
     "modernes).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO) ومجموعتها للعلاج الإشعاعي الموضعي (<span class=nw><bdi>GEC-ESTRO</bdi></span>): "
     "إجماع حول سرطان عنق الرحم.</strong> ما الذي تغيّره: تؤطّر تخطيط العلاج بالأشعة معدَّل الشدة (IMRT) للحوض، والعلاج "
     "الإشعاعي الموضعي الموجَّه بالرنين المغناطيسي (تقنيات حديثة).</li>"),
    ("<li><strong>OMS / WHO — Cervical Cancer Elimination Initiative.</strong> Ce que ça change : valide la stratégie "
     "globale vaccination HPV + dépistage + traitement, applicable au contexte marocain.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): مبادرة القضاء على سرطان عنق الرحم.</strong> ما الذي تغيّره: تعتمد "
     "الاستراتيجية الشاملة القائمة على التلقيح ضد HPV والكشف المبكر والعلاج، وهي قابلة للتطبيق في السياق المغربي.</li>"),
]

D = {
    "Comprendre le cancer du col de l'utérus": f"فهم {NOM}",
    "Le rôle du papillomavirus (HPV)": "دور فيروس الورم الحليمي البشري (HPV)",
    "Presque tous les cancers du col sont liés à une infection persistante par certains papillomavirus, transmis lors des "
    "rapports sexuels. Cette infection est très fréquente et disparaît le plus souvent seule. Ce n'est que lorsqu'elle "
    "persiste des années qu'elle peut évoluer vers un cancer. La vaccination des jeunes filles et des jeunes garçons "
    "protège contre ce risque.":
        "ترتبط كل سرطانات العنق تقريبًا بعدوى مستمرة ببعض فيروسات الورم الحليمي، التي تنتقل خلال العلاقات الجنسية. وهذه "
        "العدوى شائعة جدًا وتزول في الغالب من تلقاء نفسها. ولا يمكن أن تتطور إلى سرطان إلا حين تستمر لسنوات. وتلقيح "
        "الفتيات والفتيان يحمي من هذا الخطر.",
    "Le stade": "المرحلة",
    "Le stade décrit l'étendue de la maladie : limitée au col, étendue aux tissus voisins ou aux ganglions, ou plus "
    "rarement à d'autres organes. C'est lui qui détermine le traitement.":
        "تصف المرحلة مدى انتشار المرض: محصور في العنق، أو ممتد إلى الأنسجة المجاورة أو العقد اللمفاوية، أو بشكل أندر إلى "
        "أعضاء أخرى. وهي التي تحدّد العلاج.",
    "Les examens et à quoi ils servent": "الفحوصات وفائدتها",
    "Examen": "الفحص",
    AQ: "فائدته",
    "Colposcopie et biopsie": "تنظير عنق الرحم والخزعة",
    "Regarder le col avec une loupe et prélever un fragment pour confirmer le cancer":
        "فحص العنق بعدسة مكبّرة وأخذ عيّنة لتأكيد السرطان",
    "IRM du bassin": "الرنين المغناطيسي للحوض",
    "Mesurer la tumeur et voir si elle s'étend aux tissus ou aux ganglions voisins":
        "قياس الورم ومعرفة ما إذا كان يمتد إلى الأنسجة أو العقد اللمفاوية المجاورة",
    "TEP-scanner": "التصوير المقطعي بالإصدار البوزيتروني",
    "Rechercher une atteinte des ganglions plus éloignés ou d'autres organes":
        "البحث عن إصابة العقد اللمفاوية الأبعد أو أعضاء أخرى",
    "Examens de la vessie ou du rectum": "فحوصات المثانة أو المستقيم",
    "Seulement si l'IRM fait suspecter une extension vers ces organes":
        "فقط إذا أثار الرنين المغناطيسي الشك في امتداد نحو هذه الأعضاء",
    "Tous ces examens ne sont pas nécessaires pour chaque patiente : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريضة: فهي تُطلب حسب حالتك.",
    "Les traitements selon la situation": "العلاجات حسب الحالة",
    "Quand le cancer est débutant": "حين يكون السرطان في بدايته",
    "Quand le cancer est plus étendu": "حين يكون السرطان أكثر امتدادًا",
    "Le traitement de référence associe trois traitements, sans chirurgie :":
        "يجمع العلاج المرجعي بين ثلاثة علاجات، دون جراحة:",
    "L'ensemble dure en général 7 à 8 semaines.": "يدوم المجموع عادة من 7 إلى 8 أسابيع.",
    "Quand le cancer s'est étendu à distance": "حين يكون السرطان قد انتشر إلى أعضاء بعيدة",
    "Pour certaines formes très débutantes, une chirurgie qui conserve l'utérus est possible. La radiothérapie du bassin et "
    "la chimiothérapie, elles, empêchent en général une grossesse ultérieure : parlez de votre projet avant le traitement, "
    "une préservation de la fertilité peut être organisée.":
        "بالنسبة لبعض الأشكال المبكرة جدًا، تكون الجراحة المحافِظة على الرحم ممكنة. أما العلاج بالأشعة للحوض والعلاج "
        "الكيميائي فيمنعان عمومًا الحمل لاحقًا: تحدّثي عن مشروعك قبل العلاج، إذ يمكن تنظيم الحفاظ على الخصوبة.",
    "C'est possible si les ovaires sont retirés ou reçoivent des rayons. Des traitements existent pour soulager les "
    "symptômes : parlez-en avec votre médecin.":
        "هذا ممكن إذا استؤصل المبيضان أو تعرّضا للأشعة. وتوجد علاجات لتخفيف الأعراض: تحدّثي عن ذلك مع طبيبك.",
    "La radiothérapie peut rendre le vagin plus sec et moins souple. Des soins locaux et une rééducation simple aident à "
    "préserver une vie intime de qualité. N'hésitez pas à en parler.":
        "قد يجعل العلاج بالأشعة المهبل أكثر جفافًا وأقل مرونة. وتساعد العناية الموضعية وإعادة تأهيل بسيطة على الحفاظ على "
        "حياة حميمة جيدة. لا تتردّدي في الحديث عن ذلك.",
    "Souvent oui, en adaptant votre rythme. La fatigue augmente en fin de traitement puis diminue progressivement.":
        "غالبًا نعم، مع تكييف وتيرتك. ويزداد التعب في نهاية العلاج ثم يخفّ تدريجيًا.",
    "Non. Le cancer n'est pas contagieux. Le papillomavirus, lui, se transmet par voie sexuelle : la vaccination protège les "
    "jeunes avant toute exposition.":
        "لا. فالسرطان ليس معديًا. أما فيروس الورم الحليمي فينتقل عن طريق العلاقات الجنسية: والتلقيح يحمي الشباب قبل أي "
        "تعرّض.",
    "Non. Découvert tôt, il se guérit dans la grande majorité des cas. Les formes plus étendues se traitent aussi "
    "efficacement par l'association radiothérapie, chimiothérapie et curiethérapie.":
        "لا. إذا اكتُشف مبكرًا، يُشفى في الغالبية العظمى من الحالات. والأشكال الأكثر امتدادًا تُعالَج أيضًا بفعالية "
        "بالجمع بين العلاج بالأشعة والعلاج الكيميائي والعلاج الإشعاعي الموضعي.",
    "C'est une radiothérapie interne : la source de rayons est placée au contact du col, par voie vaginale. Elle complète "
    "la radiothérapie externe et joue un rôle essentiel dans la guérison.":
        "هو علاج بالأشعة من الداخل: يوضع مصدر الأشعة ملامسًا للعنق، عن طريق المهبل. وهو يكمّل العلاج بالأشعة الخارجية "
        "ويؤدي دورًا أساسيًا في الشفاء.",
    "Quand radiothérapie, chimiothérapie et curiethérapie sont associées, le traitement dure en général 7 à 8 semaines, avec "
    "des séances du lundi au vendredi.":
        "حين يُجمع بين العلاج بالأشعة والعلاج الكيميائي والعلاج الإشعاعي الموضعي، يدوم العلاج عادة من 7 إلى 8 أسابيع، "
        "بجلسات من الاثنين إلى الجمعة.",
    "Quels sont les premiers signes ?": "ما العلامات الأولى؟",
    "Des saignements anormaux (après les rapports, entre les règles ou après la ménopause), des pertes inhabituelles ou des "
    "douleurs du bas-ventre. Ces signes ont souvent une autre cause, mais doivent faire consulter.":
        "نزيف غير طبيعي (بعد العلاقات الزوجية، أو بين فترات الحيض، أو بعد سن اليأس)، أو إفرازات غير معتادة، أو آلام "
        "أسفل البطن. ولهذه العلامات غالبًا سبب آخر، لكنها تستوجب الاستشارة.",
    "Le vaccin sert surtout à prévenir l'infection chez les jeunes, avant toute exposition. Il ne soigne pas un cancer "
    "existant. Parlez-en à votre médecin pour vos enfants.":
        "يُستعمل اللقاح أساسًا للوقاية من العدوى لدى الشباب، قبل أي تعرّض. ولا يعالج سرطانًا موجودًا. تحدّثي مع طبيبك "
        "بشأن أطفالك.",
    "colposcopie": "تنظير عنق الرحم",
    "examen détaillé du col de l'utérus avec une loupe": "فحص مفصّل لعنق الرحم بعدسة مكبّرة",
    "Sources scientifiques et ce qu'elles changent pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
    "Cancer de l'endomètre": "سرطان بطانة الرحم",
    "Tous les cancers gynécologiques": "جميع السرطانات النسائية",
    "Prévention HPV": "الوقاية من فيروس HPV",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", GYNECO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانة عنق الرحم"],
             possibleTreatment=["الاستئصال المخروطي أو استئصال العنق (الأشكال المبكرة جدًا)",
                                "الاستئصال الجذري للرحم مع إزالة العقد اللمفاوية", "العلاج بالأشعة الخارجية (IMRT/VMAT)",
                                "العلاج الإشعاعي الموضعي الرحمي المهبلي (منخفض أو عالي الجرعة)", "العلاج الكيميائي المتزامن",
                                "العلاج الكيميائي مع علاج موجّه في المرحلة النقيلية",
                                "العلاج المناعي في حالة إيجابية PD-L1"],
             typicalTest=["لطاخة عنق الرحم", "اختبار HPV", "تنظير عنق الرحم مع الخزعات", "الرنين المغناطيسي للحوض",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG)", "تحديد حالة PD-L1 على الخزعة"],
             riskFactor=["عدوى مستمرة بفيروس HPV عالي الخطورة (16، 18)"])})
