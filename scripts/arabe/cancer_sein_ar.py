#!/usr/bin/env python3
"""Page arabe « Cancer du sein » (ar/cancer-sein-casablanca.html).

Usage : python3 scripts/arabe/cancer_sein_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CANCERS_TRAITES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_cancer,  # noqa: E402
                           ESSENTIEL_PEC, faq_pec, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-sein-casablanca"
DATE = "2026-12-10"
NOM = "سرطان الثدي"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات والعلاجات"
DESCRIPTION = (f"{NOM} بالدار البيضاء: فهم التشخيص والفحوصات والعلاجات. التكفّل عبر CNSS والتأمين الإجباري عن المرض و"
               "CNOPS والتعاضديات والتأمينات الخاصة. د. غيثة بنتهيلة.")
AQ = "À quoi il sert"

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_cancer("Cancer du sein", NOM),
    ('<h1 class="pg-h1">Cancer du sein à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du sein à Casablanca : comprendre le diagnostic, les examens et les traitements. Prise en '
     "charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: فهم التشخيص والفحوصات والعلاجات. التكفّل عبر الصندوق الوطني للضمان '
     "الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات "
     "الخاصة.</p>"),
    ('alt="Cancer du sein à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ('<a href="#comprendre">Comprendre</a><a href="#examens">Examens</a><a href="#traitements">Traitements</a><a '
     'href="#quotidien">Au quotidien</a>',
     '<a href="#comprendre">فهم المرض</a><a href="#examens">الفحوصات</a><a href="#traitements">العلاجات</a><a '
     'href="#quotidien">في الحياة اليومية</a>'),
    ('<a href="#sources">Sources scientifiques et ce qu\'elles changent pour vous</a>',
     '<a href="#sources">المراجع العلمية وما الذي تغيّره بالنسبة لك</a>'),
    # l'essentiel
    ("<li><strong>Est-ce grave ?</strong> Détecté tôt, le cancer du sein se soigne très bien dans la grande majorité des "
     "cas. Même à un stade avancé, il peut être contrôlé pendant de longues années.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، يُعالَج سرطان الثدي بشكل جيد جدًا في الغالبية العظمى من "
     "الحالات. وحتى في مرحلة متقدمة، يمكن السيطرة عليه لسنوات طويلة.</li>"),
    ("<li><strong>Quels traitements ?</strong> Chirurgie, radiothérapie et traitements médicaux (chimiothérapie, "
     "hormonothérapie, thérapie ciblée, immunothérapie). Ils sont souvent associés.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة، والعلاج بالأشعة، والعلاجات الدوائية (العلاج الكيميائي، والعلاج الهرموني، "
     "والعلاج الموجّه، والعلاج المناعي). وغالبًا ما يُجمع بينها.</li>"),
    ("<li><strong>Pourquoi chaque patiente est différente ?</strong> Le traitement dépend du stade et du « profil » de la "
     "tumeur, connu grâce à la biopsie.</li>",
     "<li><strong>لماذا تختلف كل مريضة عن الأخرى؟</strong> يتوقف العلاج على المرحلة وعلى «نمط» الورم، الذي يُعرف "
     "بفضل الخزعة.</li>"),
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, imageries) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، وفحوصات التصوير) بالدار البيضاء.</li>"),
    # profil
    ('<li><strong>Hormonosensible</strong> (le plus fréquent) : la tumeur est stimulée par les hormones. Une <a '
     'href="hormonotherapie-casablanca">hormonothérapie</a> fait partie du traitement.</li>',
     '<li><strong>حساس للهرمونات</strong> (الأكثر شيوعًا): الورم تحفّزه الهرمونات. ويكون <a '
     'href="hormonotherapie-casablanca">العلاج الهرموني</a> جزءًا من العلاج.</li>'),
    ('<li><strong>HER2 positif</strong> : la tumeur possède une protéine particulière, HER2. Une <a '
     'href="therapies-ciblees-casablanca">thérapie ciblée</a> est alors ajoutée.</li>',
     '<li><strong>إيجابي لـ HER2</strong>: يحمل الورم بروتينًا خاصًا يُسمّى HER2. فيُضاف حينئذ <a '
     'href="therapies-ciblees-casablanca">علاج موجّه</a>.</li>'),
    ("<li><strong>Triple négatif</strong> : la tumeur n'est ni hormonosensible, ni HER2 positive. Le traitement repose "
     'surtout sur la <a href="chimiotherapie-casablanca">chimiothérapie</a>, parfois associée à l\'<a '
     'href="immunotherapie-casablanca">immunothérapie</a>.</li>',
     "<li><strong>ثلاثي السلبية</strong>: الورم ليس حساسًا للهرمونات ولا إيجابيًا لـ HER2. ويرتكز العلاج أساسًا على <a "
     'href="chimiotherapie-casablanca">العلاج الكيميائي</a>، المقرون أحيانًا ب<a href="immunotherapie-casablanca">'
     "العلاج المناعي</a>.</li>"),
    ("<p>Le stade décrit l'étendue de la maladie. Le cancer est dit <strong>localisé</strong> lorsqu'il reste dans le sein, "
     "avec ou sans atteinte des ganglions de l'aisselle. Il est dit <strong>métastatique</strong> lorsqu'il s'est étendu à "
     "d'autres organes.</p>",
     "<p>تصف المرحلة مدى انتشار المرض. يُقال إن السرطان <strong>موضعي</strong> حين يبقى في الثدي، مع إصابة العقد "
     "اللمفاوية للإبط أو بدونها. ويُقال إنه <strong>نقيلي</strong> حين يكون قد انتشر إلى أعضاء أخرى.</p>"),
    ('<div class="callout callout-alerte"><strong>Pourquoi faut-il attendre les résultats ?</strong> L\'analyse complète de '
     "la biopsie demande en général 10 à 15 jours. Le traitement ne peut être décidé qu'avec ce résultat : ce délai est "
     "normal et ne fait pas perdre de chances.</div>",
     '<div class="callout callout-alerte"><strong>لماذا يجب انتظار النتائج؟</strong> يتطلب التحليل الكامل للخزعة عادة '
     "من 10 إلى 15 يومًا. ولا يمكن تقرير العلاج إلا بهذه النتيجة: هذا الأجل عادي ولا يُفقدك أي فرصة.</div>"),
    (f'data-label="{AQ}"', 'data-label="فائدته"'),
    ('data-label="Examen"', 'data-label="الفحص"'),
    # traitements
    ("<li><strong>La chirurgie</strong> retire la tumeur. Dans de nombreux cas, le sein peut être conservé (tumorectomie). "
     "Une ablation du sein (mastectomie) est parfois nécessaire, selon la taille et la localisation de la tumeur.</li>",
     "<li><strong>الجراحة</strong> تستأصل الورم. وفي كثير من الحالات، يمكن الحفاظ على الثدي (استئصال الورم). وقد يلزم "
     "أحيانًا استئصال الثدي، حسب حجم الورم وموضعه.</li>"),
    ('<li><strong>La <a href="radiotherapie-externe-casablanca">radiothérapie</a></strong> suit presque toujours une '
     "chirurgie conservatrice. Elle réduit fortement le risque que la maladie revienne dans le sein. Pour le sein gauche, "
     "une technique de respiration contrôlée permet d'éloigner le cœur des rayons.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a></strong> يلي في كل الحالات تقريبًا '
     "الجراحة المحافِظة. وهو يقلّل كثيرًا خطر عودة المرض في الثدي. وبالنسبة للثدي الأيسر، تتيح تقنية التنفس المتحكَّم "
     "فيه إبعاد القلب عن الأشعة.</li>"),
    ("<li><strong>Les traitements médicaux</strong> agissent dans tout le corps : chimiothérapie, hormonothérapie, thérapie "
     "ciblée ou immunothérapie, selon le profil de la tumeur.</li>",
     "<li><strong>العلاجات الدوائية</strong> تعمل في الجسم كله: العلاج الكيميائي، أو العلاج الهرموني، أو العلاج الموجّه، "
     "أو العلاج المناعي، حسب نمط الورم.</li>"),
    ("<p>L'objectif est de contrôler la maladie le plus longtemps possible, en préservant votre qualité de vie. Grâce aux "
     "progrès récents, le cancer du sein métastatique se soigne souvent comme une maladie chronique. Les traitements "
     "médicaux sont choisis selon le profil de la tumeur. La radiothérapie peut soulager une douleur ou traiter un petit "
     'nombre de lésions de façon très précise (<a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     "stéréotaxique</a>).</p>",
     "<p>الهدف هو السيطرة على المرض أطول مدة ممكنة، مع الحفاظ على جودة حياتك. وبفضل التقدم الحديث، يُعالَج سرطان الثدي "
     "النقيلي غالبًا كمرض مزمن. وتُختار العلاجات الدوائية حسب نمط الورم. ويمكن للعلاج بالأشعة تخفيف ألم أو علاج عدد "
     'قليل من الآفات بدقة كبيرة (<a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>).</p>'),
    # questions du quotidien
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mon sein ?</span></summary>",
     "<summary>هل سأفقد ثديي؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ('<div class="acc-body">Souvent oui, en adaptant votre rythme. La fatigue varie selon le traitement et votre état '
     'général. Voir aussi <a href="travailler-pendant-chimiotherapie-casablanca">travailler pendant une '
     "chimiothérapie</a>.</div>",
     '<div class="acc-body">غالبًا نعم، مع تكييف وتيرتك. ويختلف التعب حسب العلاج وحالتك العامة. اطّلعي أيضًا على <a '
     'href="travailler-pendant-chimiotherapie-casablanca">العمل خلال العلاج الكيميائي</a>.</div>'),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants après le traitement ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب بعد العلاج؟</summary>"),
    # prise en charge
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec les autres médecins qui "
     "vous suivent (chirurgien, gynécologue, médecin traitant).</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع الأطباء الآخرين الذين يتابعونك (الجرّاح، وطبيب "
     "النساء، والطبيب المعالج).</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et de chirurgie si elle a eu lieu, imageries "
     "(mammographie, échographie, IRM) sur CD ou clé USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والجراحة إن أُجريت، وفحوصات التصوير (تصوير الثدي الشعاعي، "
     "والفحص بالصدى، والرنين المغناطيسي) على قرص مدمج أو مفتاح USB، وآخر تحاليل الدم.</li>"),
    # FAQ
    ("<summary><span class=q>Le cancer du sein <span class=nw>est-il</span> toujours grave ?</span></summary>",
     "<summary>هل سرطان الثدي خطير دائمًا؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> tomber les cheveux ?</span></summary>",
     "<summary>هل يُسقط العلاج بالأشعة الشعر؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> jeûner pendant le Ramadan pendant le traitement ?</span>"
     "</summary>",
     "<summary>هل يمكن الصيام في رمضان خلال العلاج؟</summary>"),
    faq_pec(feminin=True),
    ESSENTIEL_PEC,
    ('<section aria-label="Lexique : les mots techniques expliqués" id="lexique">',
     '<section aria-label="المصطلحات: شرح الكلمات التقنية" id="lexique">'),
    # sources
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines Breast Cancer.</strong> Ce que "
     "ça change : encadre les indications de chimiothérapie et de thérapies ciblées selon le profil biologique, garantissant "
     "une décision alignée sur le standard européen.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الثدي.</strong> ما الذي تغيّره: "
     "تؤطّر دواعي العلاج الكيميائي والعلاجات الموجّهة حسب النمط البيولوجي، مما يضمن قرارًا مطابقًا للمعيار "
     "الأوروبي.</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Breast Cancer Guidelines.</strong> Ce que ça change : "
     "définit les seuils précis pour la chimiothérapie néoadjuvante, la mastectomie versus chirurgie conservatrice et la "
     "séquence des traitements ciblés.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الثدي.</strong> ما الذي تغيّره: تحدّد العتبات "
     "الدقيقة للعلاج الكيميائي المُمهِّد، والاختيار بين استئصال الثدي والجراحة المحافِظة، وتسلسل العلاجات الموجّهة.</li>"),
    ("<li><strong>ASCO (American Society of Clinical Oncology) — Recommendations.</strong> Ce que ça change : actualise les "
     "durées d'hormonothérapie (5 ou 10 ans) selon le risque de récidive et les indications des thérapies ciblées en "
     "situation métastatique.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات.</strong> ما الذي تغيّره: تحيّن مدد العلاج "
     "الهرموني (5 أو 10 سنوات) حسب خطر الانتكاس، ودواعي العلاجات الموجّهة في المرحلة النقيلية.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — Breast Cancer Consensus.</strong> Ce que ça "
     "change : encadre l'usage de la respiration contrôlée pour le sein gauche et l'hypofractionnement modéré (protocole "
     "court).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول سرطان الثدي.</strong> ما الذي تغيّره: "
     "تؤطّر استعمال التنفس المتحكَّم فيه بالنسبة للثدي الأيسر، وتقليص عدد الجلسات بشكل معتدل (بروتوكول قصير).</li>"),
    ("<li><strong>OMS / WHO — Classification of Tumours of the Breast.</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique utilisée dans le compte-rendu de votre biopsie.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الثدي.</strong> ما الذي تغيّره: توحّد المصطلحات التشريحية "
     "المرضية المستعملة في تقرير خزعتك.</li>"),
]

D = {
    "Comprendre le cancer du sein": f"فهم {NOM}",
    "Le cancer du sein naît de cellules de la glande mammaire qui se multiplient de façon anormale. C'est le cancer le plus "
    "fréquent chez la femme au Maroc. Plus il est découvert tôt, plus le traitement est simple et efficace.":
        "ينشأ سرطان الثدي من خلايا الغدة الثديية التي تتكاثر بشكل غير طبيعي. وهو السرطان الأكثر شيوعًا لدى المرأة "
        "بالمغرب. وكلما اكتُشف مبكرًا، كان العلاج أبسط وأنجع.",
    "Le profil de la tumeur": "نمط الورم",
    "Tous les cancers du sein ne se ressemblent pas. L'analyse de la biopsie permet de connaître leur profil, qui oriente le "
    "choix du traitement. On distingue trois grandes familles :":
        "سرطانات الثدي ليست كلها متشابهة. فتحليل الخزعة يتيح معرفة نمطها، الذي يوجّه اختيار العلاج. ونميّز ثلاث عائلات "
        "كبرى:",
    "Le stade": "المرحلة",
    "Les examens et à quoi ils servent": "الفحوصات وفائدتها",
    "Examen": "الفحص",
    AQ: "فائدته",
    "Mammographie et échographie": "تصوير الثدي الشعاعي والفحص بالصدى",
    "Repérer l'anomalie et mesurer sa taille": "رصد الشذوذ وقياس حجمه",
    "Biopsie": "الخزعة",
    "Confirmer le cancer et connaître son profil": "تأكيد السرطان ومعرفة نمطه",
    "IRM des seins": "الرنين المغناطيسي للثديين",
    "Préciser l'étendue de la tumeur, notamment si les seins sont denses":
        "تحديد مدى امتداد الورم، خاصة إذا كان الثديان كثيفين",
    "Scanner ou TEP-scanner": "السكانير أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte ailleurs dans le corps, selon le stade":
        "التحقق من عدم وجود إصابة في مكان آخر من الجسم، حسب المرحلة",
    "Échographie du cœur": "الفحص بالصدى للقلب",
    "Contrôler le cœur avant certains traitements": "مراقبة القلب قبل بعض العلاجات",
    "Tous ces examens ne sont pas nécessaires pour chaque patiente : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريضة: فهي تُطلب حسب حالتك.",
    "Les traitements selon la situation": "العلاجات حسب الحالة",
    "Quand le cancer est localisé": "حين يكون السرطان موضعيًا",
    "Le but est la guérison. Plusieurs traitements sont généralement associés :":
        "الهدف هو الشفاء. وعادة ما يُجمع بين عدة علاجات:",
    "L'ordre des traitements varie. Pour une petite tumeur, la chirurgie vient en général en premier. Pour une tumeur plus "
    "volumineuse, HER2 positive ou triple négative, un traitement médical est souvent proposé d'abord, pour réduire la "
    "tumeur et faciliter la chirurgie.":
        "يختلف ترتيب العلاجات. فبالنسبة لورم صغير، تأتي الجراحة عادة أولًا. وبالنسبة لورم أكبر حجمًا، أو إيجابي لـ "
        "HER2، أو ثلاثي السلبية، يُقترح غالبًا علاج دوائي أولًا، لتقليص الورم وتسهيل الجراحة.",
    "Quand le cancer s'est étendu": "حين يكون السرطان قد انتشر",
    "Pas forcément. Dans de nombreux cas, une chirurgie qui conserve le sein est possible, suivie de radiothérapie. Une "
    "reconstruction peut être proposée après une mastectomie.":
        "ليس بالضرورة. ففي كثير من الحالات، تكون الجراحة المحافِظة على الثدي ممكنة، يليها العلاج بالأشعة. ويمكن اقتراح "
        "إعادة بناء الثدي بعد استئصاله.",
    "Seulement si une chimiothérapie est prescrite, et pas avec toutes. La radiothérapie du sein ne fait pas tomber les "
    "cheveux.":
        "فقط إذا وُصف علاج كيميائي، وليس مع كل أنواعه. فالعلاج بالأشعة للثدي لا يُسقط الشعر.",
    "Certains traitements peuvent réduire la fertilité. Si vous avez un projet de grossesse, parlez-en avant de commencer : "
    "une préservation de la fertilité peut être organisée.":
        "قد تقلّل بعض العلاجات الخصوبة. وإذا كان لديك مشروع حمل، فتحدّثي عنه قبل البدء: إذ يمكن تنظيم الحفاظ على "
        "الخصوبة.",
    "Que dire à mes proches et à mes enfants ?": "ماذا أقول لأقاربي ولأطفالي؟",
    "Il n'y a pas de bonne façon unique. Un accompagnement psychologique peut vous aider, vous et votre entourage, à toutes "
    "les étapes.":
        "لا توجد طريقة واحدة صحيحة. ويمكن لمواكبة نفسية أن تساعدك، أنتِ ومحيطك، في كل المراحل.",
    "Non. Sa gravité dépend du stade et du profil de la tumeur. Découvert tôt, il se guérit dans la grande majorité des cas. "
    "À un stade avancé, il peut souvent être contrôlé pendant de longues années.":
        "لا. فخطورته تتوقف على المرحلة ونمط الورم. وإذا اكتُشف مبكرًا، يُشفى في الغالبية العظمى من الحالات. وفي مرحلة "
        "متقدمة، يمكن غالبًا السيطرة عليه لسنوات طويلة.",
    "Comment se déroule la radiothérapie du sein ?": "كيف يجري العلاج بالأشعة للثدي؟",
    "Les séances ont lieu du lundi au vendredi, pendant 3 semaines le plus souvent, parfois une seule. Elles durent quelques minutes et "
    "sont indolores. Une rougeur de la peau peut apparaître en fin de traitement ; elle est passagère.":
        "تُجرى الجلسات من الاثنين إلى الجمعة، لمدة 3 أسابيع في الغالب، وأحيانًا أسبوع واحد فقط. وتدوم بضع دقائق وهي غير مؤلمة. وقد "
        "يظهر احمرار في الجلد في نهاية العلاج؛ وهو عابر.",
    "Non. La radiothérapie n'agit que sur la zone traitée. La perte de cheveux est liée à certaines chimiothérapies.":
        "لا. فالعلاج بالأشعة لا يؤثر إلا في المنطقة المعالَجة. وتساقط الشعر مرتبط ببعض أنواع العلاج الكيميائي.",
    "Que veut dire « HER2 positif » ?": "ماذا يعني «إيجابي لـ HER2»؟",
    "Cela signifie que la tumeur possède en grande quantité une protéine appelée HER2. Une thérapie ciblée, qui agit "
    "spécifiquement sur cette protéine, est alors ajoutée au traitement.":
        "يعني ذلك أن الورم يحمل بكمية كبيرة بروتينًا يُسمّى HER2. فيُضاف حينئذ إلى العلاج علاج موجّه يعمل تحديدًا على "
        "هذا البروتين.",
    "Cela dépend du traitement et de votre état de santé. Pendant une radiothérapie seule, le jeûne est parfois possible. "
    "Pendant une chimiothérapie ou en cas de fatigue importante, il est en général déconseillé. Parlez-en avec votre "
    "médecin avant le Ramadan.":
        "يتوقف ذلك على العلاج وحالتك الصحية. فخلال علاج بالأشعة وحده، يكون الصيام ممكنًا أحيانًا. أما خلال العلاج "
        "الكيميائي أو في حالة تعب شديد، فلا يُنصح به عمومًا. تحدّثي عن ذلك مع طبيبك قبل رمضان.",
    "mastectomie": "استئصال الثدي",
    "ablation chirurgicale du sein": "الإزالة الجراحية للثدي",
    "tumorectomie": "استئصال الورم",
    "ablation de la tumeur en conservant le sein": "إزالة الورم مع الحفاظ على الثدي",
    "Sources scientifiques et ce qu'elles changent pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS_TRAITES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانة الثدي", "سرطان الغدة الثديية"],
             possibleTreatment=["الجراحة المحافِظة أو استئصال الثدي",
                                "العلاج بالأشعة (IMRT/VMAT) مع تقنيات حماية القلب", "العلاج الهرموني",
                                "العلاج الكيميائي", "العلاجات الموجّهة", "العلاجات الموجّهة المقرونة بالعلاج الهرموني",
                                "العلاج المناعي"],
             typicalTest=["تصوير الثدي الشعاعي", "الفحص بالصدى للثدي", "الرنين المغناطيسي للثدي",
                          "الخزعة الدقيقة الموجَّهة بالصدى",
                          "التحليل التشريحي المرضي (مستقبلات الهرمونات، HER2، Ki67)"])})
