#!/usr/bin/env python3
"""Page arabe « Cancer du vagin » (ar/cancer-vagin-casablanca.html).

Usage : python3 scripts/arabe/cancer_vagin_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, GYNECO, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_gyneco, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-vagin-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المهبل"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات والعلاجات (العلاج الإشعاعي الموضعي، والعلاج بالأشعة، والعلاج "
               "الكيميائي). التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_gyneco("Cancer du vagin", NOM),
    ('<h1 class="pg-h1">Cancer du vagin à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du vagin à Casablanca : signes, examens et traitements (curiethérapie, radiothérapie, '
     "chimiothérapie). Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات والعلاجات (العلاج الإشعاعي الموضعي، والعلاج بالأشعة، '
     "والعلاج الكيميائي). التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du vagin à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer rare. Découvert tôt, il est très bien contrôlé par la "
     "radiothérapie.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان نادر. وإذا اكتُشف مبكرًا، يُسيطَر عليه جيدًا جدًا بالعلاج بالأشعة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie est le traitement principal : curiethérapie seule pour les "
     "petites lésions, associée à une radiothérapie externe et souvent à une chimiothérapie pour les formes plus "
     "étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج بالأشعة هو العلاج الرئيسي: علاج إشعاعي موضعي وحده للآفات الصغيرة، ومقرون "
     "بعلاج بالأشعة الخارجية وغالبًا بعلاج كيميائي للأشكال الأكثر امتدادًا.</li>"),
    ("<li><strong>Faudra-t-il une grosse opération ?</strong> Rarement : la radiothérapie permet le plus souvent d'éviter "
     "une chirurgie lourde.</li>",
     "<li><strong>هل ستلزم عملية كبيرة؟</strong> نادرًا: فالعلاج بالأشعة يتيح في الغالب تجنّب جراحة ثقيلة.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي) بالدار البيضاء.</li>"),
    ('<p>Une <a href="curietherapie-gynecologique-casablanca">curiethérapie</a> seule peut suffire : la source de rayons '
     "est placée dans le vagin, au contact de la lésion, en quelques séances courtes, sans hospitalisation.</p>",
     '<p>قد يكفي <a href="curietherapie-gynecologique-casablanca">العلاج الإشعاعي الموضعي</a> وحده: يوضع مصدر الأشعة '
     "داخل المهبل، ملامسًا للآفة، في بضع جلسات قصيرة، دون مبيت في المستشفى.</p>"),
    ('<p>Le traitement associe une <a href="radiotherapie-externe-casablanca">radiothérapie externe</a> du bassin, souvent '
     'une <a href="chimiotherapie-casablanca">chimiothérapie</a> donnée en même temps pour la rendre plus efficace, puis '
     "une curiethérapie pour renforcer le traitement de la lésion. Pour certaines lésions épaisses, la curiethérapie se "
     "fait par de fines aiguilles placées sous anesthésie.</p>",
     '<p>يجمع العلاج بين <a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a> للحوض، وغالبًا <a '
     'href="chimiotherapie-casablanca">علاج كيميائي</a> يُعطى في الوقت نفسه لجعله أكثر فعالية، ثم علاج إشعاعي موضعي '
     "لتعزيز علاج الآفة. وبالنسبة لبعض الآفات السميكة، يُجرى العلاج الإشعاعي الموضعي بإبر دقيقة توضع تحت التخدير.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> devoir subir une grosse opération ?</span></summary>",
     "<summary>هل سأضطر إلى الخضوع لعملية كبيرة؟</summary>"),
    ("<summary><span class=q>Ma vie intime <span class=nw>sera-t-elle</span> changée ?</span></summary>",
     "<summary>هل ستتغير حياتي الحميمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gynécologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب النساء والأطباء الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    faq_pec(feminin=True),
    # sources
    ("<li><strong>ESGO / ESTRO / ESP — Guidelines for the management of patients with vaginal cancer (2023).</strong> Ce que "
     "ça change : encadre la place de la curiethérapie endovaginale exclusive en stade I et l'association "
     "radio-chimiothérapie + curiethérapie en stades II-III.</li>",
     "<li><strong>الجمعيات الأوروبية لأورام النساء والعلاج بالأشعة وعلم الأمراض (<span class=nw><bdi>ESGO / ESTRO / ESP</bdi></span>): إرشادات "
     "التكفّل بمريضات سرطان المهبل (2023).</strong> ما الذي تغيّره: تؤطّر مكانة العلاج الإشعاعي الموضعي المهبلي الحصري "
     "في المرحلة الأولى، والجمع بين العلاج الإشعاعي الكيميائي والعلاج الإشعاعي الموضعي في المرحلتين الثانية "
     "والثالثة.</li>"),
    ("<li><strong>ESMO — Vulvar and Vaginal Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre "
     "l'utilisation de la radio-chimiothérapie concomitante et l'introduction de l'immunothérapie en situation "
     "avancée.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الفرج والمهبل.</strong> ما الذي "
     "تغيّره: تؤطّر استعمال العلاج الإشعاعي الكيميائي المتزامن وإدخال العلاج المناعي في المرحلة المتقدمة.</li>"),
    ("<li><strong>NCCN — Vaginal Cancer Guidelines.</strong> Ce que ça change : actualise les schémas de radiothérapie "
     "pelvienne modulée (IMRT/VMAT) et de curiethérapie interstitielle pour les lésions épaisses.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان المهبل.</strong> ما الذي تغيّره: تحيّن بروتوكولات "
     "العلاج بالأشعة المعدَّل الشدة للحوض (<bdi>IMRT/VMAT</bdi>) والعلاج الإشعاعي الموضعي الخِلالي للآفات السميكة.</li>"),
    ("<li><strong>ABS / GEC-ESTRO — Recommendations on vaginal brachytherapy.</strong> Ce que ça change : précise les "
     "indications, applicateurs et techniques de curiethérapie endovaginale ou interstitielle, planification "
     "IRM-guidée.</li>",
     "<li><strong>الجمعية الأمريكية للعلاج الإشعاعي الموضعي (ABS) ومجموعة <span class=nw><bdi>GEC-ESTRO</bdi></span>: "
     "توصيات حول العلاج الإشعاعي الموضعي المهبلي.</strong> ما الذي تغيّره: تحدّد الدواعي، والمطابيق، وتقنيات العلاج "
     "الإشعاعي الموضعي داخل المهبل أو الخِلالي، والتخطيط الموجَّه بالرنين المغناطيسي.</li>"),
    ("<li><strong>OMS / WHO Classification of Female Genital Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique (carcinome épidermoïde HPV-associé vs HPV-indépendant, adénocarcinome, mélanome) "
     "intégrée dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز التناسلي الأنثوي (الطبعة الخامسة).</strong> ما الذي "
     "تغيّره: توحّد المصطلحات التشريحية المرضية (السرطانة الحرشفية المرتبطة بفيروس HPV أو غير المرتبطة به، والسرطانة "
     "الغدية، والورم الميلانيني) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du vagin": f"فهم {NOM}",
    "Le cancer du vagin est rare. Il est souvent lié, comme le cancer du col, à une infection persistante par certains "
    "papillomavirus (HPV). Il se manifeste le plus souvent par des saignements ou des pertes inhabituelles.":
        "سرطان المهبل نادر. ويرتبط غالبًا، مثل سرطان عنق الرحم، بعدوى مستمرة ببعض فيروسات الورم الحليمي البشري (HPV). "
        "ويظهر في الغالب بنزيف أو إفرازات غير معتادة.",
    "Un vrai cancer du vagin, ou l'extension d'un autre cancer ?": "سرطان مهبل حقيقي، أم امتداد لسرطان آخر؟",
    "Il est important de vérifier qu'il ne s'agit pas de l'extension au vagin d'un autre cancer (col de l'utérus, vulve), "
    "car le traitement serait alors celui du cancer d'origine. Vos antécédents médicaux sont donc essentiels.":
        "من المهم التحقق من أن الأمر لا يتعلق بامتداد سرطان آخر إلى المهبل (عنق الرحم، أو الفرج)، لأن العلاج سيكون حينها "
        "علاج السرطان الأصلي. لذلك فسوابقك الطبية أساسية.",
    "Examen gynécologique et colposcopie": "الفحص النسائي وتنظير عنق الرحم",
    "Repérer précisément la lésion": "تحديد الآفة بدقة",
    "Biopsie": "الخزعة",
    "Confirmer le cancer et préciser son type": "تأكيد السرطان وتحديد نوعه",
    "IRM du bassin": "الرنين المغناطيسي للحوض",
    "Mesurer la lésion et voir si elle s'étend aux organes voisins": "قياس الآفة ومعرفة ما إذا كانت تمتد إلى الأعضاء المجاورة",
    "Scanner ou TEP-scanner": "السكانير أو التصوير المقطعي بالإصدار البوزيتروني",
    "Rechercher une atteinte des ganglions ou d'autres organes": "البحث عن إصابة العقد اللمفاوية أو أعضاء أخرى",
    "Les petites lésions": "الآفات الصغيرة",
    "Les lésions plus étendues": "الآفات الأكثر امتدادًا",
    "La chirurgie": "الجراحة",
    "Elle est réservée à des situations particulières. Une chirurgie lourde n'est presque jamais proposée en premier.":
        "تُخصَّص لحالات خاصة. ولا تُقترح جراحة ثقيلة أولًا في جميع الحالات تقريبًا.",
    "Rarement. Dans la grande majorité des cas, la radiothérapie traite la maladie en préservant l'anatomie.":
        "نادرًا. ففي أغلب الحالات، يعالج العلاج بالأشعة المرض مع الحفاظ على التشريح.",
    "La radiothérapie peut rendre le vagin plus sec et moins souple. Une rééducation précoce (dilatateurs, soins locaux) et "
    "un accompagnement sont proposés pour préserver votre vie intime.":
        "قد يجعل العلاج بالأشعة المهبل أكثر جفافًا وأقل مرونة. وتُقترح إعادة تأهيل مبكرة (الموسِّعات، والعناية الموضعية) "
        "ومرافقة للحفاظ على حياتك الحميمة.",
    "Non avec la radiothérapie. La chimiothérapie utilisée en même temps fait rarement tomber les cheveux.":
        "لا مع العلاج بالأشعة. ونادرًا ما يُسقط العلاج الكيميائي المستعمل في الوقت نفسه الشعر.",
    "Souvent oui, en adaptant votre rythme. La fatigue augmente en fin de traitement puis diminue.":
        "غالبًا نعم، مع تكييف وتيرتك. ويزداد التعب في نهاية العلاج ثم يتراجع.",
    "Quels sont les premiers signes du cancer du vagin ?": "ما العلامات الأولى لسرطان المهبل؟",
    "Des saignements anormaux (après les rapports ou après la ménopause), des pertes inhabituelles ou une gêne. Tout "
    "symptôme qui persiste doit faire consulter un gynécologue.":
        "نزيف غير طبيعي (بعد العلاقة الزوجية أو بعد سن اليأس)، أو إفرازات غير معتادة أو انزعاج. وكل عرض يستمر يستوجب "
        "استشارة طبيب النساء.",
    "Quelles en sont les causes ?": "ما أسبابه؟",
    "Le plus souvent une infection persistante par certains papillomavirus (HPV). Le tabac et les antécédents de lésions "
    "du col augmentent aussi le risque.":
        "في الغالب عدوى مستمرة ببعض فيروسات الورم الحليمي البشري (HPV). ويزيد التدخين وسوابق آفات عنق الرحم الخطر أيضًا.",
    "Quel est le traitement principal ?": "ما العلاج الرئيسي؟",
    "La radiothérapie : curiethérapie seule pour les petites lésions, associée à une radiothérapie externe et souvent à "
    "une chimiothérapie pour les formes plus étendues.":
        "العلاج بالأشعة: علاج إشعاعي موضعي وحده للآفات الصغيرة، ومقرون بعلاج بالأشعة الخارجية وغالبًا بعلاج كيميائي "
        "للأشكال الأكثر امتدادًا.",
    "Combien de temps dure le traitement ?": "كم يدوم العلاج؟",
    "Quelques séances pour une curiethérapie seule ; environ 6 à 8 semaines quand la radiothérapie externe et la "
    "curiethérapie sont associées.":
        "بضع جلسات للعلاج الإشعاعي الموضعي وحده؛ ونحو 6 إلى 8 أسابيع حين يُجمع بين العلاج بالأشعة الخارجية والعلاج "
        "الإشعاعي الموضعي.",
    "Pourquoi vérifier qu'il ne s'agit pas d'un autre cancer ?": "لماذا التحقق من أن الأمر لا يتعلق بسرطان آخر؟",
    "Parce qu'un cancer du col ou de la vulve qui s'étend au vagin se traite selon le protocole de son cancer d'origine.":
        "لأن سرطان عنق الرحم أو الفرج الذي يمتد إلى المهبل يُعالَج حسب بروتوكول سرطانه الأصلي.",
    "colposcopie": "تنظير عنق الرحم",
    "examen détaillé du col de l'utérus avec une loupe": "فحص مفصّل لعنق الرحم بعدسة مكبّرة",
    "Curiethérapie endovaginale": "العلاج الإشعاعي الموضعي داخل المهبل",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", GYNECO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحرشفية للمهبل", "سرطان المهبل الأولي"],
             possibleTreatment=["العلاج الإشعاعي الموضعي داخل المهبل (HDR)", "العلاج الإشعاعي الموضعي الخِلالي",
                                "العلاج بالأشعة الخارجية للحوض (IMRT/VMAT)", "العلاج الإشعاعي الكيميائي المتزامن",
                                "الجراحة الجزئية أو جراحة الاستئصال الحوضي (حالات مختارة)",
                                "العلاج المناعي في المرحلة المتقدمة"],
             typicalTest=["الفحص بالمنظار المهبلي وتنظير عنق الرحم", "خزعة مهبلية",
                          "البحث عن فيروس HPV (التنميط الجيني)", "الرنين المغناطيسي للحوض",
                          "سكانير الصدر والبطن والحوض",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG) في المرحلة المتقدمة"])})
