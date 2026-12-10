#!/usr/bin/env python3
"""Page arabe « Cancer de la prostate » (ar/cancer-prostate-casablanca.html).

Usage : python3 scripts/arabe/cancer_prostate_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CANCERS_TRAITES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_cancer,  # noqa: E402
                           ESSENTIEL_PEC, faq_pec, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-prostate-casablanca"
DATE = "2026-12-10"
NOM = "سرطان البروستاتا"
TITRE = f"{NOM} بالدار البيضاء: العلاجات"
DESCRIPTION = ("سرطان البروستاتا بالدار البيضاء: PSA، والرنين المغناطيسي، والمراقبة، والجراحة، والعلاج بالأشعة، والعلاج الإشعاعي الموضعي. التكفّل عبر CNSS وCNOPS والتعاضديات.")
AQ = "À quoi il sert"

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_cancer("Cancer de la prostate", NOM),
    ('<h1 class="pg-h1">Cancer de la prostate à Casablanca : examens, traitements et suivi</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: الفحوصات والعلاجات والمتابعة</h1>'),
    ('<p class="pg-lead">Cancer de la prostate à Casablanca : PSA, IRM, surveillance, chirurgie, radiothérapie, '
     "curiethérapie à haut débit. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: مؤشر PSA، والرنين المغناطيسي، والمراقبة، والجراحة، والعلاج بالأشعة، '
     "والعلاج الإشعاعي الموضعي عالي الجرعة. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، "
     "والصندوق الوطني لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de la prostate à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ('<a href="#comprendre">Comprendre</a><a href="#examens">Examens</a><a href="#traitements">Traitements</a><a '
     'href="#radiotherapie">Radiothérapie en pratique</a><a href="#quotidien">Au quotidien</a>',
     '<a href="#comprendre">فهم المرض</a><a href="#examens">الفحوصات</a><a href="#traitements">العلاجات</a><a '
     'href="#radiotherapie">العلاج بالأشعة عمليًا</a><a href="#quotidien">في الحياة اليومية</a>'),
    ('<a href="#sources">Sources scientifiques et ce qu\'elles changent pour vous</a>',
     '<a href="#sources">المراجع العلمية وما الذي تغيّره بالنسبة لك</a>'),
    ("<li><strong>Est-ce grave ?</strong> Le plus souvent, non : la plupart des cancers de la prostate évoluent lentement et "
     "se guérissent très bien quand ils sont localisés.</li>",
     "<li><strong>هل هو خطير؟</strong> في الغالب لا: فمعظم سرطانات البروستاتا تتطور ببطء وتُشفى بشكل جيد جدًا حين "
     "تكون موضعية.</li>"),
    ("<li><strong>Quels traitements ?</strong> Selon votre situation : simple surveillance, chirurgie, radiothérapie ou "
     "curiethérapie, parfois associées à une hormonothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> حسب حالتك: مراقبة بسيطة، أو جراحة، أو علاج بالأشعة، أو علاج إشعاعي موضعي، "
     "تُقرن أحيانًا بعلاج هرموني.</li>"),
    ("<li><strong>Faut-il toujours traiter ?</strong> Non. Les formes peu agressives peuvent être simplement surveillées, "
     "pour éviter les effets secondaires d'un traitement inutile.</li>",
     "<li><strong>هل يجب العلاج دائمًا؟</strong> لا. فالأشكال قليلة العدوانية يمكن الاكتفاء بمراقبتها، لتجنّب الآثار "
     "الجانبية لعلاج غير ضروري.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (PSA, IRM, biopsies) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (PSA، والرنين المغناطيسي، والخزعات) بالدار البيضاء.</li>"),
    ("<p>L'analyse des biopsies donne un <strong>score</strong> (Gleason ou ISUP) qui mesure l'agressivité du cancer. Avec "
     "le PSA et l'IRM, il permet de classer le cancer en risque <strong>faible</strong>, <strong>intermédiaire</strong> ou "
     "<strong>élevé</strong>. C'est ce classement qui guide le choix du traitement.</p>",
     "<p>يعطي تحليل الخزعات <strong>درجة</strong> (<bdi>Gleason</bdi> أو ISUP) تقيس عدوانية السرطان. ومع مؤشر PSA والرنين "
     "المغناطيسي، تتيح تصنيف السرطان إلى خطر <strong>منخفض</strong> أو <strong>متوسط</strong> أو <strong>مرتفع</strong>. "
     "وهذا التصنيف هو الذي يوجّه اختيار العلاج.</p>"),
    (f'data-label="{AQ}"', 'data-label="فائدته"'),
    ('data-label="Examen"', 'data-label="الفحص"'),
    ("<p>La <strong>surveillance active</strong> est souvent proposée : PSA, IRM et biopsies de contrôle réguliers, sans "
     "traitement immédiat. Un traitement est commencé seulement si le cancer évolue.</p>",
     "<p>تُقترح <strong>المراقبة النشطة</strong> في الغالب: تحاليل PSA ورنين مغناطيسي وخزعات مراقبة منتظمة، دون علاج "
     "فوري. ولا يُبدأ العلاج إلا إذا تطوّر السرطان.</p>"),
    ("<li><strong>la chirurgie</strong>, qui retire la prostate ;</li>",
     "<li><strong>الجراحة</strong>، التي تستأصل البروستاتا؛</li>"),
    ('<li><strong>la <a href="radiotherapie-externe-casablanca">radiothérapie externe</a></strong>, en séances quotidiennes, '
     'ou en quelques séances seulement avec la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     "stéréotaxique</a> pour certains profils ;</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a></strong>، بجلسات يومية، أو ببضع '
     'جلسات فقط مع <a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> لبعض الحالات؛</li>'),
    ('<li><strong>la <a href="curietherapie-prostate-casablanca">curiethérapie</a></strong>, qui place la source de rayons '
     "dans la prostate, pour des profils sélectionnés.</li>",
     '<li><strong><a href="curietherapie-prostate-casablanca">العلاج الإشعاعي الموضعي</a></strong>، الذي يضع مصدر الأشعة '
     "داخل البروستاتا، لحالات منتقاة.</li>"),
    ('<p>Pour les risques intermédiaire et élevé, une <a href="hormonotherapie-casablanca">hormonothérapie</a> de quelques '
     "mois à quelques années est souvent associée à la radiothérapie.</p>",
     '<p>بالنسبة للخطر المتوسط والمرتفع، غالبًا ما يُقرن العلاج بالأشعة ب<a href="hormonotherapie-casablanca">علاج '
     "هرموني</a> لمدة تتراوح بين بضعة أشهر وبضع سنوات.</p>"),
    ("<p>L'hormonothérapie est le traitement de base, souvent renforcée par d'autres traitements médicaux. L'objectif est de "
     "contrôler la maladie pendant de longues années. La radiothérapie peut traiter un petit nombre de <a "
     'href="metastases-osseuses-casablanca">métastases</a> ou soulager une douleur osseuse.</p>',
     "<p>العلاج الهرموني هو العلاج الأساسي، ويُعزَّز غالبًا بعلاجات دوائية أخرى. والهدف هو السيطرة على المرض لسنوات "
     'طويلة. ويمكن للعلاج بالأشعة علاج عدد قليل من <a href="metastases-osseuses-casablanca">النقائل</a> أو تخفيف ألم '
     "العظام.</p>"),
    ("<li><strong>Radiothérapie externe</strong> : le plus souvent une séance par jour, du lundi au vendredi, pendant environ "
     "4 à 6 semaines (20 à 28 séances) selon le schéma retenu (<a href=\"radiotherapie-externe-casablanca\">la radiothérapie externe en détail</a>).</li>",
     "<li><strong>العلاج بالأشعة الخارجية</strong>: في الغالب جلسة واحدة في اليوم، من الاثنين إلى الجمعة، لمدة 4 إلى 6 "
     'أسابيع (من 20 إلى 28 جلسة) تقريبًا حسب الخطة المعتمدة (<a href="radiotherapie-externe-casablanca">تفاصيل العلاج بالأشعة الخارجية</a>).</li>'),
    ("<li><strong>Radiothérapie stéréotaxique</strong> : 5 séances environ, pour certains cancers localisés (<a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">la radiothérapie stéréotaxique en détail</a>).</li>',
     "<li><strong>العلاج بالأشعة التجسيمي</strong>: نحو 5 جلسات، لبعض السرطانات الموضعية (<a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">تفاصيل العلاج بالأشعة التجسيمي</a>).</li>'),
    ("<li><strong>Curiethérapie à haut débit</strong> : une ou deux séances, seule ou en complément de la radiothérapie "
     'externe (<a href="curietherapie-prostate-casablanca">la curiethérapie de la prostate en détail</a>).</li>',
     "<li><strong>العلاج الإشعاعي الموضعي عالي الجرعة</strong>: جلسة أو جلستان، وحده أو مكمّلًا للعلاج بالأشعة الخارجية "
     '(<a href="curietherapie-prostate-casablanca">تفاصيل العلاج الإشعاعي الموضعي للبروستاتا</a>).</li>'),
    ("<p>Si le PSA remonte après la chirurgie, une radiothérapie dite « de rattrapage » permet souvent de contrôler la "
     "maladie ; elle est guidée par l'imagerie (IRM, TEP-scanner). Le Dr Bentahila a consacré sa thèse de médecine, à "
     "l'Institut Curie, à ce sujet. Voir aussi <a href=\"radiotherapie-apres-chirurgie-casablanca\">la radiothérapie après "
     "chirurgie</a>.</p>",
     "<p>إذا عاد مؤشر PSA إلى الارتفاع بعد الجراحة، فإن علاجًا بالأشعة يُسمّى «استدراكيًا» يتيح غالبًا السيطرة على "
     "المرض؛ ويُوجَّه بفحوصات التصوير (الرنين المغناطيسي، والتصوير المقطعي بالإصدار البوزيتروني). وقد خصّصت الدكتورة "
     "بنتهيلة أطروحتها في الطب، بمعهد كوري، لهذا الموضوع. اطّلع أيضًا على <a "
     'href="radiotherapie-apres-chirurgie-casablanca">العلاج بالأشعة بعد الجراحة</a>.</p>'),
    ("<summary><span class=q>Ma vie sexuelle <span class=nw>sera-t-elle</span> touchée ?</span></summary>",
     "<summary>هل ستتأثر حياتي الجنسية؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> des fuites urinaires ?</span></summary>",
     "<summary>هل سأعاني من تسرّب البول؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre urologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب المسالك البولية والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa "
     "(Casablanca) et Hôpital Général de Casablanca (Sidi Bernoussi). La curiethérapie est réalisée à l'Hôpital Cheikh "
     "Khalifa, et dans une clinique partenaire pour les patients suivis à l'Hôpital Général.</li>",
     "<li><strong>أماكن الاستشارة والعلاج:</strong> المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام "
     "بالدار البيضاء (سيدي البرنوصي). ويُجرى العلاج الإشعاعي الموضعي في مستشفى الشيخ خليفة، وفي مصحة شريكة بالنسبة "
     "للمرضى المتابَعين في المستشفى العام.</li>"),
    ("<li><strong>À apporter :</strong> résultats de PSA (récents et anciens), compte-rendu d'IRM et de biopsies, imageries "
     "sur CD ou clé USB.</li>",
     "<li><strong>ما يجب إحضاره:</strong> نتائج PSA (الحديثة والقديمة)، وتقرير الرنين المغناطيسي والخزعات، وفحوصات "
     "التصوير على قرص مدمج أو مفتاح USB.</li>"),
    ("<summary><span class=q>Le cancer de la prostate <span class=nw>est-il</span> toujours grave ?</span></summary>",
     "<summary>هل سرطان البروستاتا خطير دائمًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la surveillance active ?</span></summary>",
     "<summary>ما هي المراقبة النشطة؟</summary>"),
    ("<summary><span class=q>Un PSA élevé <span class=nw>veut-il</span> dire que j'ai un cancer ?</span></summary>",
     "<summary>هل يعني ارتفاع PSA أنني مصاب بالسرطان؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EAU (European Association of Urology) — Guidelines on Prostate Cancer.</strong> Ce que ça change : "
     "encadre les indications de surveillance active, de chirurgie et de radiothérapie selon les groupes de risque, "
     "référence européenne.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): إرشادات سرطان البروستاتا.</strong> ما الذي تغيّره: تؤطّر "
     "دواعي المراقبة النشطة والجراحة والعلاج بالأشعة حسب مجموعات الخطر، وهي المرجع الأوروبي.</li>"),
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines.</strong> Ce que ça change : "
     "actualise les protocoles d'hormonothérapie et de chimiothérapie en situation métastatique.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية.</strong> ما الذي تغيّره: تحيّن "
     "بروتوكولات العلاج الهرموني والعلاج الكيميائي في المرحلة النقيلية.</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Prostate Cancer Guidelines.</strong> Ce que ça change : "
     "définit les seuils précis pour la SBRT prostatique, le boost par curiethérapie et les nouvelles "
     "hormonothérapies.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان البروستاتا.</strong> ما الذي تغيّره: تحدّد "
     "العتبات الدقيقة للعلاج بالأشعة التجسيمي للبروستاتا، والجرعة الإضافية بالعلاج الإشعاعي الموضعي، والعلاجات الهرمونية "
     "الجديدة.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — Prostate Consensus.</strong> Ce que ça change : "
     "encadre l'hypofractionnement modéré et la SBRT en plusieurs séances pour les profils sélectionnés.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول البروستاتا.</strong> ما الذي تغيّره: "
     "تؤطّر تقليص عدد الجلسات بشكل معتدل والعلاج بالأشعة التجسيمي على عدة جلسات للحالات المنتقاة.</li>"),
    ("<li><strong>OMS / WHO — Classification of Tumours of the Urinary System and Male Genital Organs.</strong> Ce que ça "
     "change : standardise la nomenclature anatomopathologique du compte-rendu de vos biopsies (grades ISUP).</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز البولي والأعضاء التناسلية الذكرية.</strong> ما الذي "
     "تغيّره: توحّد المصطلحات التشريحية المرضية في تقرير خزعاتك (درجات ISUP).</li>"),
]

D = {
    "Comprendre le cancer de la prostate": f"فهم {NOM}",
    "La prostate est une glande de l'homme, située sous la vessie. Le cancer de la prostate est le plus fréquent chez "
    "l'homme après 50 ans.":
        "البروستاتا غدة لدى الرجل، تقع تحت المثانة. وسرطان البروستاتا هو الأكثر شيوعًا لدى الرجل بعد سن الخمسين.",
    "Le PSA": "مؤشر PSA",
    "Le PSA est une protéine mesurée dans le sang. Un PSA élevé peut faire suspecter un cancer, mais il peut aussi être dû à "
    "une augmentation bénigne du volume de la prostate ou à une infection. Seule la biopsie confirme le diagnostic.":
        "مؤشر PSA بروتين يُقاس في الدم. وقد يثير ارتفاعه الشك في وجود سرطان، لكنه قد يكون ناتجًا أيضًا عن تضخّم حميد "
        "في حجم البروستاتا أو عن التهاب. والخزعة وحدها تؤكد التشخيص.",
    "L'agressivité du cancer": "عدوانية السرطان",
    "Les examens et à quoi ils servent": "الفحوصات وفائدتها",
    "Examen": "الفحص",
    AQ: "فائدته",
    "Dosage du PSA": "قياس مؤشر PSA",
    "Faire suspecter un cancer, puis suivre l'efficacité du traitement": "إثارة الشك في السرطان، ثم تتبّع فعالية العلاج",
    "IRM de la prostate": "الرنين المغناطيسي للبروستاتا",
    "Repérer les zones suspectes et guider les biopsies": "رصد المناطق المشتبه فيها وتوجيه الخزعات",
    "Biopsies de la prostate": "خزعات البروستاتا",
    "Confirmer le cancer et mesurer son agressivité": "تأكيد السرطان وقياس عدوانيته",
    "Scintigraphie osseuse ou TEP-scanner": "التصوير الومضاني للعظام أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte ailleurs, pour les risques intermédiaire et élevé":
        "التحقق من عدم وجود إصابة في مكان آخر، بالنسبة للخطر المتوسط والمرتفع",
    "Tous ces examens ne sont pas nécessaires pour chaque patient : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريض: فهي تُطلب حسب حالتك.",
    "Les traitements selon la situation": "العلاجات حسب الحالة",
    "Quand le cancer est peu agressif (risque faible)": "حين يكون السرطان قليل العدوانية (خطر منخفض)",
    "Quand un traitement est nécessaire": "حين يكون العلاج ضروريًا",
    "Plusieurs options ont une efficacité comparable. Le choix tient compte de votre âge, de votre état de santé, des "
    "effets secondaires possibles et de vos préférences :":
        "لعدة خيارات فعالية متقاربة. ويراعي الاختيار سنّك، وحالتك الصحية، والآثار الجانبية المحتملة، وتفضيلاتك:",
    "Quand le cancer s'est étendu": "حين يكون السرطان قد انتشر",
    "La radiothérapie de la prostate en pratique": "العلاج بالأشعة للبروستاتا عمليًا",
    "Combien de séances ?": "كم عدد الجلسات؟",
    "La préparation": "التحضير",
    "Pour que la prostate reste à la même place à chaque séance, on vous demande d'avoir la vessie remplie (boire un peu "
    "d'eau avant) et le rectum vide. Une image de contrôle vérifie la position avant chaque irradiation.":
        "لكي تبقى البروستاتا في المكان نفسه في كل جلسة، يُطلب منك أن تكون المثانة ممتلئة (شرب قليل من الماء قبلها) "
        "والمستقيم فارغًا. وتتحقق صورة مراقبة من الوضعية قبل كل تشعيع.",
    "Après une opération de la prostate": "بعد عملية جراحية للبروستاتا",
    "C'est possible, selon le traitement : la chirurgie et la radiothérapie peuvent diminuer les érections, et "
    "l'hormonothérapie diminue le désir (de façon généralement réversible à l'arrêt). Des solutions efficaces existent : "
    "n'hésitez pas à en parler.":
        "هذا ممكن، حسب العلاج: فالجراحة والعلاج بالأشعة قد يُضعفان الانتصاب، والعلاج الهرموني يُضعف الرغبة (بشكل قابل "
        "للتراجع عمومًا عند التوقف). وتوجد حلول فعالة: لا تتردد في الحديث عن ذلك.",
    "Après la chirurgie, des fuites sont fréquentes au début et s'améliorent le plus souvent en quelques mois, avec une "
    "rééducation. Après la radiothérapie, des envies plus fréquentes d'uriner sont possibles, en général passagères.":
        "بعد الجراحة، يكون التسرّب شائعًا في البداية ويتحسن في الغالب خلال بضعة أشهر، مع إعادة التأهيل. وبعد العلاج "
        "بالأشعة، قد تحدث رغبة أكثر تكرارًا في التبول، وهي عابرة عمومًا.",
    "Non. Les séances sont indolores. Une fatigue modérée et des troubles urinaires passagers peuvent apparaître.":
        "لا. فالجلسات غير مؤلمة. وقد يظهر تعب معتدل واضطرابات بولية عابرة.",
    "Le plus souvent oui, notamment pendant la radiothérapie, dont les séances sont courtes.":
        "في الغالب نعم، خاصة خلال العلاج بالأشعة، لأن جلساته قصيرة.",
    "Non. La plupart évoluent lentement et se guérissent très bien quand ils sont localisés. Certaines formes peu agressives "
    "sont simplement surveillées.":
        "لا. فمعظمها يتطور ببطء ويُشفى بشكل جيد جدًا حين يكون موضعيًا. وبعض الأشكال قليلة العدوانية يُكتفى بمراقبتها.",
    "Un suivi régulier par PSA, IRM et biopsies, sans traitement immédiat, pour les cancers peu agressifs. Un traitement est "
    "commencé seulement si le cancer évolue.":
        "متابعة منتظمة بتحاليل PSA والرنين المغناطيسي والخزعات، دون علاج فوري، للسرطانات قليلة العدوانية. ولا يُبدأ "
        "العلاج إلا إذا تطوّر السرطان.",
    "Chirurgie ou radiothérapie : que choisir ?": "الجراحة أم العلاج بالأشعة: ماذا أختار؟",
    "Pour les cancers localisés, les deux ont des résultats comparables. Le choix dépend de votre âge, de votre santé, des "
    "effets secondaires possibles et de vos préférences, après une information complète.":
        "بالنسبة للسرطانات الموضعية، للعلاجين نتائج متقاربة. ويتوقف الاختيار على سنّك وصحتك والآثار الجانبية المحتملة "
        "وتفضيلاتك، بعد إعلامك الكامل.",
    "Combien de séances de radiothérapie pour la prostate ?": "كم عدد جلسات العلاج بالأشعة للبروستاتا؟",
    "Cela dépend de la technique : environ 4 à 6 semaines (20 à 28 séances) de séances quotidiennes en radiothérapie externe, environ 5 "
    "séances en radiothérapie stéréotaxique, une ou deux séances en curiethérapie à haut débit.":
        "يتوقف ذلك على التقنية: نحو 4 إلى 6 أسابيع (من 20 إلى 28 جلسة) من الجلسات اليومية في العلاج بالأشعة الخارجية، ونحو 5 جلسات في "
        "العلاج بالأشعة التجسيمي، وجلسة أو جلستان في العلاج الإشعاعي الموضعي عالي الجرعة.",
    "Pourquoi une hormonothérapie avec la radiothérapie ?": "لماذا العلاج الهرموني مع العلاج بالأشعة؟",
    "Pour les cancers de risque intermédiaire ou élevé, elle renforce l'efficacité de la radiothérapie. Sa durée va de "
    "quelques mois à quelques années.":
        "بالنسبة للسرطانات ذات الخطر المتوسط أو المرتفع، يعزّز فعالية العلاج بالأشعة. وتتراوح مدته بين بضعة أشهر وبضع "
        "سنوات.",
    "Non. Le PSA peut augmenter pour d'autres raisons (prostate plus volumineuse, infection). Une IRM et, si besoin, des "
    "biopsies permettent de conclure.":
        "لا. فمؤشر PSA قد يرتفع لأسباب أخرى (بروستاتا أكبر حجمًا، التهاب). ويتيح الرنين المغناطيسي، والخزعات عند "
        "الحاجة، الحسم في الأمر.",
    "Sources scientifiques et ce qu'elles changent pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
    "Cancers urologiques": "سرطانات المسالك البولية",
    "Cancer de la vessie": "سرطان المثانة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS_TRAITES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للبروستاتا", "سرطان غدة البروستاتا"],
             possibleTreatment=["المراقبة النشطة", "الاستئصال الجذري للبروستاتا", "العلاج بالأشعة الخارجية (IMRT/VMAT)",
                                "العلاج بالأشعة التجسيمي (SBRT)", "العلاج الإشعاعي الموضعي للبروستاتا", "العلاج الهرموني",
                                "العلاج الكيميائي", "العلاجات الهرمونية من الجيل الجديد"],
             typicalTest=["قياس مؤشر PSA", "الفحص الشرجي بالإصبع", "الرنين المغناطيسي متعدد المعايير للبروستاتا",
                          "خزعات البروستاتا الموجَّهة", "التصوير الومضاني للعظام أو التصوير المقطعي بالإصدار البوزيتروني (PSMA)"])})
