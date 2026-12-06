#!/usr/bin/env python3
"""Page arabe « Cancer de la vulve » (ar/cancer-vulve-casablanca.html).

Usage : python3 scripts/arabe/cancer_vulve_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, GYNECO, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_gyneco, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-vulve-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الفرج"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعقدة الحارسة والعلاج بالأشعة. التكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_gyneco("Cancer de la vulve", NOM),
    ('<h1 class="pg-h1">Cancer de la vulve à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de la vulve à Casablanca : signes, examens, chirurgie, ganglion sentinelle et '
     "radiothérapie. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعقدة الحارسة والعلاج بالأشعة. التكفّل '
     "عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، "
     "والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de la vulve à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer rare, souvent découvert tôt grâce à une lésion visible ou des "
     "démangeaisons qui persistent. À ce stade, il se guérit très bien.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان نادر، يُكتشف غالبًا مبكرًا بفضل آفة مرئية أو حكّة مستمرة. وفي هذه "
     "المرحلة، يُشفى بشكل جيد جدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie pour les formes débutantes ; la radiothérapie, souvent avec une "
     "chimiothérapie, pour les formes plus étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة للأشكال المبكرة؛ والعلاج بالأشعة، غالبًا مع علاج كيميائي، للأشكال الأكثر "
     "امتدادًا.</li>"),
    ("<li><strong>Faudra-t-il tout enlever ?</strong> Non, dans la grande majorité des cas : la chirurgie moderne préserve "
     "au maximum l'anatomie.</li>",
     "<li><strong>هل يجب استئصال كل شيء؟</strong> لا، في أغلب الحالات: فالجراحة الحديثة تحافظ على التشريح إلى أقصى حد."
     "</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, imageries) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، وفحوصات التصوير) بالدار البيضاء.</li>"),
    ("<li><strong>Chez la femme âgée</strong>, il apparaît souvent sur une maladie de peau chronique de la vulve (lichen "
     "scléreux), qui provoque des démangeaisons.</li>",
     "<li><strong>لدى المرأة المسنّة</strong>، يظهر غالبًا على مرض جلدي مزمن في الفرج (الحزاز المتصلّب)، يُسبّب "
     "الحكّة.</li>"),
    ("<li><strong>Chez la femme plus jeune</strong>, il est plutôt lié à une infection persistante par certains "
     "papillomavirus (HPV).</li>",
     "<li><strong>لدى المرأة الأصغر سنًا</strong>، يرتبط في الغالب بعدوى مستمرة ببعض فيروسات الورم الحليمي البشري "
     "(HPV).</li>"),
    ("<p>La <strong>chirurgie</strong> retire la lésion avec une marge de tissu sain, en préservant au maximum l'anatomie "
     "et les fonctions (vie intime, continence). Les ganglions de l'aine sont explorés par la technique du <strong>ganglion "
     "sentinelle</strong> : on ne retire que le ou les premiers ganglions, ce qui évite le plus souvent un curage complet "
     "et le gonflement des jambes qu'il peut provoquer.</p>",
     "<p><strong>الجراحة</strong> تستأصل الآفة مع هامش من النسيج السليم، مع الحفاظ إلى أقصى حد على التشريح والوظائف "
     "(الحياة الحميمة، والتحكّم في البول). وتُستكشف العقد اللمفاوية في الأُربية بتقنية <strong>العقدة الحارسة</strong>: "
     "لا تُستأصل إلا العقدة أو العقد الأولى، مما يجنّب في الغالب تجريفًا كاملًا وما قد يُسبّبه من تورّم في الساقين.</p>"),
    ('<p>Une <a href="radiotherapie-apres-chirurgie-casablanca">radiothérapie après la chirurgie</a> peut être ajoutée si '
     "les marges sont insuffisantes ou si les ganglions sont touchés.</p>",
     '<p>يمكن إضافة <a href="radiotherapie-apres-chirurgie-casablanca">علاج بالأشعة بعد الجراحة</a> إذا كانت الهوامش غير '
     "كافية أو كانت العقد اللمفاوية مصابة.</p>"),
    ('<p>Si l\'opération devait être trop mutilante, une <a href="radiotherapie-externe-casablanca">radiothérapie</a> '
     'associée à une <a href="chimiotherapie-casablanca">chimiothérapie</a> est proposée, seule ou avant une chirurgie plus '
     "limitée.</p>",
     '<p>إذا كانت العملية ستُحدث تشويهًا كبيرًا، يُقترح <a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> '
     'مقرون ب<a href="chimiotherapie-casablanca">علاج كيميائي</a>، وحده أو قبل جراحة أكثر محدودية.</p>'),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre toute ma vulve ?</span></summary>",
     "<summary>هل سأفقد الفرج كله؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> avoir les jambes gonflées ?</span></summary>",
     "<summary>هل ستتورّم ساقاي؟</summary>"),
    ("<summary><span class=q>Ma vie intime <span class=nw>sera-t-elle</span> changée ?</span></summary>",
     "<summary>هل ستتغير حياتي الحميمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gynécologue, votre "
     "chirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب النساء، وجرّاحك، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que le ganglion sentinelle ?</span></summary>",
     "<summary>ما هي العقدة الحارسة؟</summary>"),
    ("<summary><span class=q>Quand la radiothérapie <span class=nw>est-elle</span> utile ?</span></summary>",
     "<summary>متى يكون العلاج بالأشعة مفيدًا؟</summary>"),
    ("<summary><span class=q>Le suivi <span class=nw>est-il</span> important après le traitement ?</span></summary>",
     "<summary>هل المتابعة مهمة بعد العلاج؟</summary>"),
    faq_pec(feminin=True),
    # sources
    ("<li><strong>ESGO / ESTRO / ESP — Vulvar Cancer Guidelines (2023).</strong> Ce que ça change : encadre la place du "
     "ganglion sentinelle inguinal, les indications de chirurgie conservatrice et le rôle de la radio-chimiothérapie "
     "adjuvante ou exclusive.</li>",
     "<li><strong>الجمعيات الأوروبية لأورام النساء والعلاج بالأشعة وعلم الأمراض (<span class=nw><bdi>ESGO / ESTRO / ESP</bdi></span>): إرشادات "
     "سرطان الفرج (2023).</strong> ما الذي تغيّره: تؤطّر مكانة العقدة الحارسة الأُربية، ودواعي الجراحة المحافِظة، ودور "
     "العلاج الإشعاعي الكيميائي المساعد أو الحصري.</li>"),
    ("<li><strong>ESMO — Vulvar Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre l'utilisation de la "
     "radio-chimiothérapie concomitante, les stratégies en stade avancé et l'introduction de l'immunothérapie en situation "
     "métastatique.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الفرج.</strong> ما الذي تغيّره: "
     "تؤطّر استعمال العلاج الإشعاعي الكيميائي المتزامن، والاستراتيجيات في المرحلة المتقدمة، وإدخال العلاج المناعي في "
     "المرحلة النقيلية.</li>"),
    ("<li><strong>NCCN — Vulvar Cancer Guidelines.</strong> Ce que ça change : actualise les schémas de radiothérapie "
     "pelvienne et inguinale modulée (IMRT/VMAT) et les indications de chimiothérapie radiosensibilisante.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الفرج.</strong> ما الذي تغيّره: تحيّن بروتوكولات "
     "العلاج بالأشعة المعدَّل الشدة للحوض والأُربية (<bdi>IMRT/VMAT</bdi>) ودواعي العلاج الكيميائي المحسِّس للأشعة.</li>"),
    ("<li><strong>ASCO — Recommendations on management of vulvar cancer.</strong> Ce que ça change : précise les "
     "indications du ganglion sentinelle, du curage et de la séquence chirurgie-radiothérapie.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول التكفّل بسرطان الفرج.</strong> ما الذي تغيّره: "
     "تحدّد دواعي العقدة الحارسة، والتجريف، وتسلسل الجراحة ثم العلاج بالأشعة.</li>"),
    ("<li><strong>OMS / WHO Classification of Female Genital Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique (carcinome épidermoïde HPV-associé vs HPV-indépendant, VIN) intégrée dans votre "
     "compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز التناسلي الأنثوي (الطبعة الخامسة).</strong> ما الذي "
     "تغيّره: توحّد المصطلحات التشريحية المرضية (السرطانة الحرشفية المرتبطة بفيروس HPV أو غير المرتبطة به، والأورام "
     "داخل الظهارة الفرجية VIN) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de la vulve": f"فهم {NOM}",
    "La vulve correspond aux organes génitaux externes de la femme. Le cancer de la vulve est rare et touche surtout les "
    "femmes âgées, mais il peut aussi survenir plus jeune.":
        "الفرج هو الأعضاء التناسلية الخارجية للمرأة. وسرطان الفرج نادر ويصيب خاصة النساء المسنّات، لكنه قد يظهر أيضًا في "
        "سن أصغر.",
    "Deux situations différentes": "حالتان مختلفتان",
    "Une démangeaison qui persiste, une plaie qui ne guérit pas, une petite boule ou une zone de couleur inhabituelle "
    "doivent faire consulter.":
        "حكّة تستمر، أو جرح لا يلتئم، أو كتلة صغيرة أو منطقة بلون غير معتاد: كلها تستوجب الاستشارة.",
    "Examen de la vulve à la loupe": "فحص الفرج بعدسة مكبّرة",
    "Repérer et cartographier les zones suspectes": "تحديد المناطق المشبوهة ورسم خريطتها",
    "Biopsie sous anesthésie locale": "خزعة تحت التخدير الموضعي",
    "Confirmer le cancer et préciser son type": "تأكيد السرطان وتحديد نوعه",
    "Échographie de l'aine": "الفحص بالصدى للأُربية",
    "Rechercher une atteinte des ganglions": "البحث عن إصابة العقد اللمفاوية",
    "IRM du bassin, scanner ou TEP-scanner": "الرنين المغناطيسي للحوض، أو السكانير، أو التصوير المقطعي بالإصدار البوزيتروني",
    "Préciser l'étendue de la maladie, selon la situation": "تحديد امتداد المرض، حسب الحالة",
    "Quand le cancer est débutant": "حين يكون السرطان في بدايته",
    "Quand le cancer est plus étendu": "حين يكون السرطان أكثر امتدادًا",
    "Non, dans la grande majorité des cas. La chirurgie moderne retire seulement la lésion avec une marge de sécurité, en "
    "préservant autant que possible l'anatomie.":
        "لا، في أغلب الحالات. فالجراحة الحديثة تستأصل الآفة فقط مع هامش أمان، مع الحفاظ قدر الإمكان على التشريح.",
    "Ce risque existe surtout après un curage complet des ganglions. La technique du ganglion sentinelle permet de "
    "l'éviter dans la plupart des cas.":
        "يوجد هذا الخطر خاصة بعد تجريف كامل للعقد اللمفاوية. وتتيح تقنية العقدة الحارسة تجنّبه في أغلب الحالات.",
    "Elle peut l'être, mais des solutions existent : soins locaux, rééducation, accompagnement. N'hésitez pas à en parler.":
        "قد تتغير، لكن توجد حلول: العناية الموضعية، وإعادة التأهيل، والمرافقة. لا تتردّدي في الحديث عن ذلك.",
    "Souvent oui après la cicatrisation, en adaptant votre rythme si une radiothérapie est nécessaire.":
        "غالبًا نعم بعد التئام الجرح، مع تكييف وتيرتك إذا كان العلاج بالأشعة ضروريًا.",
    "Quels sont les premiers signes du cancer de la vulve ?": "ما العلامات الأولى لسرطان الفرج؟",
    "Des démangeaisons qui persistent, une plaie qui ne guérit pas, une petite boule, une zone blanche ou rouge, un "
    "saignement. Tout symptôme persistant doit faire consulter un gynécologue.":
        "حكّة تستمر، أو جرح لا يلتئم، أو كتلة صغيرة، أو منطقة بيضاء أو حمراء، أو نزيف. وكل عرض مستمر يستوجب استشارة "
        "طبيب النساء.",
    "Quels sont les facteurs de risque ?": "ما عوامل الخطر؟",
    "Une maladie chronique de la peau de la vulve (lichen scléreux), une infection persistante par certains "
    "papillomavirus, le tabac et une baisse des défenses immunitaires.":
        "مرض جلدي مزمن في الفرج (الحزاز المتصلّب)، وعدوى مستمرة ببعض فيروسات الورم الحليمي، والتدخين وضعف المناعة.",
    "C'est une technique qui repère et retire seulement le premier ganglion de l'aine. S'il est sain, on évite un curage "
    "complet et ses effets secondaires.":
        "هي تقنية تحدّد وتستأصل فقط أول عقدة لمفاوية في الأُربية. فإذا كانت سليمة، يُتجنّب التجريف الكامل وآثاره الجانبية.",
    "Après la chirurgie si le risque de récidive est élevé, ou à la place de la chirurgie, avec une chimiothérapie, quand "
    "le cancer est plus étendu.":
        "بعد الجراحة إذا كان خطر الانتكاس مرتفعًا، أو بدلًا من الجراحة، مع علاج كيميائي، حين يكون السرطان أكثر امتدادًا.",
    "Oui. Des consultations régulières permettent de surveiller la cicatrice et de traiter rapidement une éventuelle "
    "récidive ou une maladie de peau associée.":
        "نعم. فالاستشارات المنتظمة تتيح مراقبة الندبة ومعالجة أي انتكاس محتمل أو مرض جلدي مرافق بسرعة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", GYNECO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحرشفية للفرج"],
             possibleTreatment=["الاستئصال الجزئي الواسع للفرج", "العقدة الحارسة الأُربية",
                                "التجريف الأُربي الفخذي من الجهتين", "العلاج بالأشعة للحوض والأُربية (IMRT)",
                                "العلاج الإشعاعي الكيميائي المتزامن", "العلاج المناعي في المرحلة المتقدمة"],
             typicalTest=["الفحص السريري للفرج وتنظير الفرج", "خزعة جلدية مخاطية من الفرج",
                          "البحث عن فيروس HPV (التنميط الجيني)", "الرنين المغناطيسي للحوض",
                          "الفحص بالصدى للعقد اللمفاوية الأُربية",
                          "سكانير الصدر والبطن والحوض والتصوير المقطعي بالإصدار البوزيتروني (FDG) في المرحلة المتقدمة"])})
