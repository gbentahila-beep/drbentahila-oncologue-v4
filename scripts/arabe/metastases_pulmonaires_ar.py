#!/usr/bin/env python3
"""Page arabe « Métastases pulmonaires » (ar/metastases-pulmonaires-casablanca.html).

Usage : python3 scripts/arabe/metastases_pulmonaires_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CANCERS, METASTASES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC,  # noqa: E402
                           faq_pec, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "metastases-pulmonaires-casablanca"
DATE = "2026-12-05"
NOM = "النقائل الرئوية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، والجراحة، والعلاجات الدوائية حسب السرطان الأصلي. "
               "د. غيثة بنتهيلة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-casablanca">Cancers</a> › <a '
     'href="metastases-casablanca">Métastases</a> › Métastases pulmonaires</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-casablanca">{CANCERS}</a> › <a '
     f'href="metastases-casablanca">{METASTASES}</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Métastases pulmonaires à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Métastases pulmonaires à Casablanca : radiothérapie stéréotaxique, chirurgie et traitements '
     "médicaux selon le cancer d'origine.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، والجراحة، والعلاجات الدوائية حسب السرطان '
     "الأصلي.</p>"),
    ('alt="Métastases pulmonaires traitement Casablanca — Dr Rita Bentahila"',
     f'alt="علاج {NOM} بالدار البيضاء، الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Des localisations dans les poumons d'un cancer qui a commencé ailleurs "
     "(sein, côlon, rein, sarcome, mélanome…). Ce n'est pas un nouveau cancer du poumon.</li>",
     "<li><strong>ما هي؟</strong> مواضع في الرئتين لسرطان بدأ في مكان آخر (الثدي، أو القولون، أو الكلية، أو الساركوما، أو "
     "الورم الميلانيني…). وليست سرطان رئة جديدًا.</li>"),
    ("<li><strong>Est-ce forcément grave ?</strong> Non. Tout dépend du nombre de lésions et du cancer d'origine ; de "
     "nombreux patients vivent longtemps avec une maladie contrôlée.</li>",
     "<li><strong>هل هي خطيرة بالضرورة؟</strong> لا. فكل شيء يتوقف على عدد الآفات والسرطان الأصلي؛ ويعيش كثير من المرضى "
     "طويلًا مع مرض تحت السيطرة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie stéréotaxique ou la chirurgie quand les lésions sont peu "
     "nombreuses, et les traitements médicaux du cancer d'origine.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج بالأشعة التجسيمي أو الجراحة حين تكون الآفات قليلة العدد، والعلاجات "
     "الدوائية للسرطان الأصلي.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos scanners (récents et anciens) et le dossier de "
     "votre cancer.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات السكانير (الحديثة والقديمة) وملف سرطانك.</li>"),
    ("<li><strong>Plutôt rassurant</strong> : peu de lésions, de petite taille, qui grossissent lentement, chez un patient "
     "dont le cancer d'origine répond bien aux traitements.</li>",
     "<li><strong>مطمئن نسبيًا</strong>: آفات قليلة، صغيرة الحجم، تكبر ببطء، لدى مريض يستجيب سرطانه الأصلي جيدًا "
     "للعلاجات.</li>"),
    ("<li><strong>À surveiller de près</strong> : des lésions nombreuses, qui apparaissent vite, ou qui gênent la "
     "respiration.</li>",
     "<li><strong>يستدعي مراقبة دقيقة</strong>: آفات كثيرة، أو تظهر بسرعة، أو تُعيق التنفس.</li>"),
    ("<p>Quand les lésions sont peu nombreuses (on parle d'<a href=\"oligometastases-casablanca\">oligométastases</a>), un "
     "traitement local de chacune peut permettre un contrôle durable.</p>",
     "<p>حين تكون الآفات قليلة العدد (نتحدث عن <a href=\"oligometastases-casablanca\">النقائل القليلة</a>)، قد يتيح علاج "
     "كل منها موضعيًا سيطرة دائمة.</p>"),
    ('<li><strong>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a></strong> : une '
     "dose très précise sur chaque lésion, en quelques séances, sans incision. Le poumon sain est épargné.</li>",
     '<li><strong><a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a></strong>: جرعة دقيقة '
     "جدًا على كل آفة، في بضع جلسات، دون شقّ. وتُجنَّب الرئة السليمة.</li>"),
    ("<li><strong>La chirurgie</strong> : elle retire une petite partie du poumon, souvent par des petites incisions.</li>",
     "<li><strong>الجراحة</strong>: تستأصل جزءًا صغيرًا من الرئة، غالبًا عبر شقوق صغيرة.</li>"),
    ("<li><strong>La destruction par la chaleur</strong>, à travers la peau, pour certaines petites lésions.</li>",
     "<li><strong>الإتلاف بالحرارة</strong>، عبر الجلد، لبعض الآفات الصغيرة.</li>"),
    ('<p>Les traitements médicaux du cancer d\'origine (<a href="chimiotherapie-casablanca">chimiothérapie</a>, <a '
     'href="immunotherapie-casablanca">immunothérapie</a>, <a href="therapies-ciblees-casablanca">thérapie ciblée</a>, <a '
     'href="hormonotherapie-casablanca">hormonothérapie</a>) sont le traitement principal.</p>',
     '<p>العلاجات الدوائية للسرطان الأصلي (<a href="chimiotherapie-casablanca">العلاج الكيميائي</a>، و<a '
     'href="immunotherapie-casablanca">العلاج المناعي</a>، و<a href="therapies-ciblees-casablanca">العلاج الموجّه</a>، و<a '
     'href="hormonotherapie-casablanca">العلاج الهرموني</a>) هي العلاج الرئيسي.</p>'),
    ('<p>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a> courte peut soulager une toux, un saignement ou '
     "une douleur du thorax.</p>",
     '<p>يمكن لـ<a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> قصير أن يخفّف السعال، أو النزيف، أو ألم الصدر.'
     "</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> manquer de souffle ?</span></summary>",
     "<summary>هل سأعاني من ضيق التنفس؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> enlever tout le poumon ?</span></summary>",
     "<summary>هل يجب استئصال الرئة كلها؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> interrompre mon traitement en cours ?</span></summary>",
     "<summary>هل يجب إيقاف علاجي الجاري؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre oncologue, votre "
     "pneumologue et les autres médecins qui suivent votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأورام، وطبيب الأمراض التنفسية، والأطباء الآخرين "
     "الذين يتابعون سرطانك.</p>"),
    ("<li><strong>À apporter :</strong> scanners du thorax récents et anciens (avec les images sur CD ou clé USB), "
     "comptes-rendus du cancer d'origine et des traitements en cours.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات سكانير الصدر الحديثة والقديمة (مع الصور على قرص مدمج أو مفتاح USB)، "
     "وتقارير السرطان الأصلي والعلاجات الجارية.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une métastase pulmonaire ?</span></summary>",
     "<summary>ما هي النقيلة الرئوية؟</summary>"),
    ("<summary><span class=q>Les métastases pulmonaires <span class=nw>sont-elles</span> graves ?</span></summary>",
     f"<summary>هل {NOM} خطيرة؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la radiothérapie stéréotaxique du poumon ?</span>"
     "</summary>",
     "<summary>ما هو العلاج بالأشعة التجسيمي للرئة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> refaire une biopsie ?</span></summary>",
     "<summary>هل يجب إعادة الخزعة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Clinical Practice Guidelines: Oligometastatic Disease.</strong> Ce que ça change : définit "
     "l'oligométastase et précise les indications de traitement local agressif (SBRT, chirurgie) dans cette situation.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للمرض قليل النقائل.</strong> "
     f"{CHANGE} تعرّف النقائل القليلة وتحدّد دواعي العلاج الموضعي المكثّف (العلاج بالأشعة التجسيمي، والجراحة) في هذه "
     "الحالة.</li>"),
    ("<li><strong>ASTRO — Guideline on Stereotactic Body Radiation Therapy (SBRT).</strong> Ce que ça change : encadre "
     "l'utilisation de la SBRT pulmonaire (sélection des patients, contraintes de dose, suivi).</li>",
     "<li><strong>الجمعية الأمريكية للعلاج بالأشعة (ASTRO): إرشادات حول العلاج بالأشعة التجسيمي للجسم (SBRT).</strong> "
     f"{CHANGE} تؤطّر استعمال العلاج بالأشعة التجسيمي للرئة (اختيار المرضى، وحدود الجرعة، والمتابعة).</li>"),
    ("<li><strong>NCCN — Non-Small Cell Lung Cancer / Site-Specific Metastasis Guidelines.</strong> Ce que ça change : "
     "standardise la prise en charge des métastases pulmonaires selon l'origine et le contexte.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الرئة غير صغير الخلايا والنقائل حسب الموضع."
     f"</strong> {CHANGE} توحّد التكفّل بالنقائل الرئوية حسب المصدر والسياق.</li>"),
    ("<li><strong>EORTC — Standards d'imagerie pulmonaire en oncologie.</strong> Ce que ça change : harmonise les "
     "protocoles de scanner et de TEP pour la détection et le suivi des métastases.</li>",
     "<li><strong>المنظمة الأوروبية لأبحاث وعلاج السرطان (EORTC): معايير التصوير الرئوي في طب الأورام.</strong> "
     f"{CHANGE} توحّد بروتوكولات السكانير والتصوير المقطعي بالإصدار البوزيتروني للكشف عن النقائل ومتابعتها.</li>"),
    ("<li><strong>ESTRO — Recommandations sur la radiothérapie stéréotaxique extracrânienne.</strong> Ce que ça change : "
     "référence européenne pour les techniques, contrôles qualité et suivi à long terme de la SBRT.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة التجسيمي خارج الجمجمة."
     f"</strong> {CHANGE} المرجع الأوروبي لتقنيات العلاج بالأشعة التجسيمي ومراقبة جودته ومتابعته على المدى الطويل.</li>"),
]

D = {
    "Métastases": METASTASES,
    "Comprendre les métastases pulmonaires": f"فهم {NOM}",
    "Le poumon filtre le sang de tout le corps : c'est pourquoi il est un endroit fréquent de métastases. Elles sont "
    "souvent découvertes sur un scanner de surveillance, sans aucun symptôme.":
        "تصفّي الرئة دم الجسم كله: لذلك فهي موضع شائع للنقائل. وتُكتشف غالبًا في سكانير للمراقبة، دون أي أعراض.",
    "Plutôt rassurant ou à surveiller de près ?": "مطمئن نسبيًا أم يستدعي مراقبة دقيقة؟",
    "Scanner du thorax": "سكانير الصدر",
    "Compter et mesurer les lésions, les comparer aux scanners précédents":
        "عدّ الآفات وقياسها، ومقارنتها بفحوصات السكانير السابقة",
    "TEP-scanner": "التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'autres localisations, avant un traitement local": "التحقق من عدم وجود مواضع أخرى، قبل علاج موضعي",
    "Biopsie": "الخزعة",
    "Seulement en cas de doute sur la nature de la lésion": "فقط في حالة الشك في طبيعة الآفة",
    "Tests du souffle": "اختبارات التنفس",
    "Évaluer le poumon avant une chirurgie ou une radiothérapie": "تقييم الرئة قبل الجراحة أو العلاج بالأشعة",
    "Quand les lésions sont peu nombreuses": "حين تكون الآفات قليلة العدد",
    "Quand les lésions sont nombreuses": "حين تكون الآفات كثيرة",
    "Pour soulager": "للتخفيف",
    "On vous a découvert des métastases pulmonaires ?": f"اكتُشفت لديك {NOM}؟",
    "Souvent non : les métastases pulmonaires sont fréquemment sans symptôme et le poumon a une grande réserve. Si une "
    "gêne apparaît, des soins adaptés vous aident.":
        "غالبًا لا: فالنقائل الرئوية كثيرًا ما تكون دون أعراض، وللرئة احتياطي كبير. وإذا ظهر انزعاج، تساعدك رعاية مناسبة.",
    "Non. Les traitements actuels sont très ciblés et préservent le poumon sain.":
        "لا. فالعلاجات الحالية دقيقة الاستهداف جدًا وتحافظ على الرئة السليمة.",
    "Pas forcément. La radiothérapie stéréotaxique peut souvent être associée au traitement médical, parfois avec une "
    "courte pause. La décision est prise au cas par cas.":
        "ليس بالضرورة. فالعلاج بالأشعة التجسيمي يمكن غالبًا الجمع بينه وبين العلاج الدوائي، وأحيانًا مع توقف قصير. ويُتخذ "
        "القرار حالة بحالة.",
    "Une localisation dans le poumon d'un cancer qui a commencé ailleurs. C'est la même maladie qui s'est étendue, pas "
    "un nouveau cancer du poumon.":
        "موضع في الرئة لسرطان بدأ في مكان آخر. إنه المرض نفسه وقد امتد، وليس سرطان رئة جديدًا.",
    "Pas forcément. Selon leur nombre et le cancer d'origine, beaucoup de patients vivent longtemps avec une maladie "
    "contrôlée.":
        "ليس بالضرورة. فحسب عددها والسرطان الأصلي، يعيش كثير من المرضى طويلًا مع مرض تحت السيطرة.",
    "Une radiothérapie très précise, en quelques séances, qui traite chaque lésion en épargnant le poumon sain.":
        "علاج بالأشعة دقيق جدًا، في بضع جلسات، يعالج كل آفة مع تجنيب الرئة السليمة.",
    "Pas toujours. Quand l'aspect au scanner est typique et le cancer d'origine connu, le diagnostic peut être posé sans "
    "biopsie.":
        "ليس دائمًا. فحين يكون المظهر في السكانير نموذجيًا والسرطان الأصلي معروفًا، يمكن وضع التشخيص دون خزعة.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des scanners réguliers, pour vérifier l'efficacité des traitements et détecter tôt toute nouvelle lésion.":
        "بفحوصات سكانير منتظمة، للتحقق من فعالية العلاجات والكشف المبكر عن أي آفة جديدة.",
    "Métastases pulmonaires": NOM,
    "Cellules cancéreuses qui se sont propagées depuis le cancer initial vers un autre organe, ici le poumon":
        "خلايا سرطانية انتشرت من السرطان الأولي إلى عضو آخر، وهو هنا الرئة",
    "Oligométastases": "النقائل القليلة",
    "Nombre limité de métastases (en pratique jusqu'à environ cinq), situation favorable à un traitement local":
        "عدد محدود من النقائل (عمليًا حتى خمس نقائل تقريبًا)، وهي حالة مواتية لعلاج موضعي",
    "Métastases vertébrales": "النقائل الفقرية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, METASTASES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["المواضع الرئوية الثانوية"], anatomie="الرئة",
             signOrSymptom=["السعال", "ضيق التنفس", "نفث الدم", "ألم الصدر"],
             typicalTest=["سكانير الصدر", "التصوير المقطعي بالإصدار البوزيتروني", "خزعة الرئة"],
             possibleTreatment=["العلاج بالأشعة التجسيمي (SBRT)", "العلاج الكيميائي", "العلاج المناعي"])})
