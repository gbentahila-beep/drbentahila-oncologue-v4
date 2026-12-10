#!/usr/bin/env python3
"""Page arabe « Cancer de la vessie » (ar/cancer-vessie-casablanca.html).

Usage : python3 scripts/arabe/cancer_vessie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-vessie-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المثانة"
URO = "سرطانات المسالك البولية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = ("سرطان المثانة بالدار البيضاء: الدم في البول، والفحوصات، والعلاجات مع الحفاظ على المثانة أو دونه. التكفّل عبر CNSS وCNOPS والتعاضديات.")
CH = "ما الذي تغيّره بالنسبة لك:"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-urologiques-casablanca">Cancers urologiques</a> › '
     "Cancer de la vessie</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-urologiques-casablanca">{URO}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer de la vessie à Casablanca : guide patient et options thérapeutiques</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى والخيارات العلاجية</h1>'),
    ('<p class="pg-lead">Cancer de la vessie à Casablanca : sang dans les urines, examens, traitements avec ou sans '
     "conservation de la vessie. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: الدم في البول، والفحوصات، والعلاجات مع الحفاظ على المثانة أو دونه. '
     "التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de la vessie à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Dans la majorité des cas, la tumeur reste superficielle et la vessie est "
     "conservée. Les formes plus profondes demandent un traitement plus important.</li>",
     "<li><strong>هل هو خطير؟</strong> في أغلب الحالات، يبقى الورم سطحيًا وتُحفظ المثانة. أما الأشكال الأعمق فتتطلب علاجًا "
     "أكبر.</li>"),
    ("<li><strong>Le signe d'alerte</strong> : du sang dans les urines, même sans douleur et même une seule fois.</li>",
     "<li><strong>علامة الإنذار</strong>: الدم في البول، حتى دون ألم وحتى لمرة واحدة.</li>"),
    ("<li><strong>Quels traitements ?</strong> Le retrait de la tumeur par les voies naturelles, parfois suivi de "
     "traitements injectés dans la vessie ; pour les formes profondes, chirurgie ou radiothérapie associée à une "
     "chimiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> استئصال الورم عبر المسالك الطبيعية، تليه أحيانًا علاجات تُحقن في المثانة؛ وبالنسبة "
     "للأشكال العميقة، الجراحة أو العلاج بالأشعة المقرون بالعلاج الكيميائي.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (comptes-rendus de cystoscopie "
     "et de résection, scanner) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (تقارير تنظير المثانة والاستئصال، والسكانير) بالدار "
     "البيضاء.</li>"),
    ("<li><strong>La tumeur superficielle</strong> (la plus fréquente) ne touche pas le muscle de la vessie. La vessie est "
     "conservée ; le risque principal est la récidive, d'où une surveillance régulière.</li>",
     "<li><strong>الورم السطحي</strong> (الأكثر شيوعًا) لا يمسّ عضلة المثانة. وتُحفظ المثانة؛ والخطر الرئيسي هو "
     "الانتكاس، ومن هنا المراقبة المنتظمة.</li>"),
    ("<li><strong>La tumeur profonde</strong> a atteint le muscle. Elle demande un traitement plus important.</li>",
     "<li><strong>الورم العميق</strong> بلغ العضلة. وهو يتطلب علاجًا أكبر.</li>"),
    ("<p>La tumeur est retirée par les voies naturelles, sans cicatrice. Selon le risque de récidive, des <strong>traitements "
     "sont ensuite injectés directement dans la vessie</strong> par une petite sonde, en consultation (immunothérapie locale "
     "ou chimiothérapie locale). Une surveillance par cystoscopie est faite régulièrement.</p>",
     "<p>يُستأصل الورم عبر المسالك الطبيعية، دون ندبة. وحسب خطر الانتكاس، <strong>تُحقن بعد ذلك علاجات مباشرة في "
     "المثانة</strong> بقثطار صغير، خلال الاستشارة (علاج مناعي موضعي أو علاج كيميائي موضعي). وتُجرى مراقبة بتنظير المثانة "
     "بانتظام.</p>"),
    ('<li><strong>la chirurgie</strong>, qui retire la vessie, souvent après une <a href="chimiotherapie-casablanca">'
     "chimiothérapie</a>. L'urine est ensuite évacuée par une poche ou par une nouvelle vessie fabriquée avec un morceau "
     "d'intestin ;</li>",
     '<li><strong>الجراحة</strong>، التي تستأصل المثانة، غالبًا بعد <a href="chimiotherapie-casablanca">علاج كيميائي</a>. '
     "ثم يُصرَّف البول عبر كيس أو عبر مثانة جديدة تُصنع من قطعة من الأمعاء؛</li>"),
    ("<li><strong>la conservation de la vessie</strong> : retrait le plus complet possible de la tumeur, puis <a "
     'href="radiotherapie-externe-casablanca">radiothérapie</a> associée à une chimiothérapie. Elle convient à certains '
     "patients, après une évaluation attentive.</li>",
     "<li><strong>الحفاظ على المثانة</strong>: استئصال الورم بأشمل ما يمكن، ثم <a "
     'href="radiotherapie-externe-casablanca">علاج بالأشعة</a> مقرون بعلاج كيميائي. ويناسب بعض المرضى، بعد تقييم '
     "دقيق.</li>"),
    ('<p>La chimiothérapie, l\'<a href="immunotherapie-casablanca">immunothérapie</a> et des traitements plus récents '
     "permettent de contrôler la maladie. La radiothérapie peut soulager un saignement ou une douleur.</p>",
     '<p>يتيح العلاج الكيميائي و<a href="immunotherapie-casablanca">العلاج المناعي</a> وعلاجات أحدث السيطرة على المرض. '
     "ويمكن للعلاج بالأشعة تخفيف نزيف أو ألم.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> devoir porter une poche ?</span></summary>",
     "<summary>هل سأضطر إلى حمل كيس؟</summary>"),
    ("<summary><span class=q>Les traitements dans la vessie <span class=nw>sont-ils</span> douloureux ?</span></summary>",
     "<summary>هل العلاجات داخل المثانة مؤلمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre urologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب المسالك البولية والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de cystoscopie, de résection et d'analyse, uro-scanner sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير تنظير المثانة والاستئصال والتحليل، وسكانير المسالك البولية على قرص مدمج "
     "أو مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> retirer la vessie ?</span></summary>",
     "<summary>هل يجب استئصال المثانة؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que les instillations dans la vessie ?</span></summary>",
     "<summary>ما هي الحقن داخل المثانة؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>peut-elle</span> remplacer l'opération ?</span></summary>",
     "<summary>هل يمكن للعلاج بالأشعة أن يعوّض العملية؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EAU — European Association of Urology Guidelines on Non-Muscle-Invasive Bladder Cancer (TVNIM).</strong> "
     "Ce qui change pour vous : encadre les indications des instillations endo-vésicales et le rythme de la surveillance "
     "endoscopique.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): إرشادات سرطان المثانة غير الغازي للعضلة.</strong> "
     f"{CH} تؤطّر دواعي الحقن داخل المثانة ووتيرة المراقبة بالتنظير.</li>"),
    ("<li><strong>EAU — Guidelines on Muscle-Invasive and Metastatic Bladder Cancer (TVIM).</strong> Ce qui change pour "
     "vous : positionne la cystectomie totale et la préservation vésicale comme alternatives validées chez les patients "
     "sélectionnés.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): إرشادات سرطان المثانة الغازي للعضلة والنقيلي.</strong> "
     f"{CH} تعتبر الاستئصال الكلي للمثانة والحفاظ عليها بديلين معتمدين لدى المرضى المختارين.</li>"),
    ("<li><strong>ESMO — Bladder Cancer Clinical Practice Guidelines.</strong> Ce qui change pour vous : actualise les "
     "stratégies systémiques péri-opératoires et métastatiques.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان المثانة.</strong> "
     f"{CH} تحيّن الاستراتيجيات الجهازية المحيطة بالجراحة وفي المرحلة النقيلية.</li>"),
    ("<li><strong>NCCN — Bladder Cancer Guidelines.</strong> Ce qui change pour vous : cadre la séquence diagnostique et "
     "thérapeutique, y compris la place de la radio-chimiothérapie de préservation.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان المثانة.</strong> "
     f"{CH} تؤطّر التسلسل التشخيصي والعلاجي، بما في ذلك مكانة العلاج الإشعاعي الكيميائي للحفاظ على المثانة.</li>"),
    ("<li><strong>AUA / ASCO / SUO — Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer (mise à jour 2024).</strong> Ce qui change pour vous : "
     "cadre les indications, les volumes et la chimiothérapie concomitante pour la préservation vésicale.</li>",
     "<li><strong>الجمعيات الأمريكية لجراحة المسالك البولية وطب الأورام وأورام المسالك البولية (AUA / ASCO / SUO): علاج سرطان المثانة الغازي للعضلة غير المنتشر (تحديث 2024).</strong>"
     f" {CH} تؤطّر الدواعي، والأحجام المستهدفة، والعلاج الكيميائي المتزامن للحفاظ على المثانة.</li>"),
    ("<li><strong>WHO Classification of Tumours of the Urinary System (5e édition, 2022).</strong> Ce qui change pour vous : "
     "harmonise la classification anatomopathologique et les grades des carcinomes urothéliaux.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز البولي (الطبعة الخامسة، 2022).</strong> "
     f"{CH} توحّد التصنيف التشريحي المرضي ودرجات السرطانات الظهارية البولية.</li>"),
]

D = {
    "Comprendre le cancer de la vessie": f"فهم {NOM}",
    "La vessie est le réservoir qui recueille l'urine. Son cancer naît le plus souvent de la muqueuse qui tapisse son "
    "intérieur. Le tabac en est la principale cause.":
        "المثانة هي الخزان الذي يجمع البول. وينشأ سرطانها في الغالب من الغشاء المخاطي الذي يكسو داخلها. والتدخين هو "
        "سببه الرئيسي.",
    "Superficiel ou profond : la question clé": "سطحي أم عميق: السؤال المحوري",
    "C'est l'analyse de la tumeur retirée par les voies naturelles qui permet de faire la différence.":
        "تحليل الورم المستأصل عبر المسالك الطبيعية هو ما يتيح التمييز بينهما.",
    "Cystoscopie": "تنظير المثانة",
    "Regarder l'intérieur de la vessie avec une petite caméra, en consultation":
        "رؤية داخل المثانة بكاميرا صغيرة، خلال الاستشارة",
    "Résection par les voies naturelles": "الاستئصال عبر المسالك الطبيعية",
    "Retirer la tumeur et l'analyser : superficielle ou profonde": "استئصال الورم وتحليله: سطحي أم عميق",
    "Uro-scanner": "سكانير المسالك البولية",
    "Examiner les reins et les uretères, qui peuvent aussi être touchés": "فحص الكليتين والحالبين، اللذين قد يُصابان أيضًا",
    "Scanner du thorax et de l'abdomen": "سكانير الصدر والبطن",
    "Vérifier l'absence d'atteinte ailleurs, pour les formes profondes":
        "التحقق من عدم وجود إصابة في مكان آخر، بالنسبة للأشكال العميقة",
    "Quand la tumeur est superficielle": "حين يكون الورم سطحيًا",
    "Quand la tumeur est profonde": "حين يكون الورم عميقًا",
    "Deux options existent :": "يوجد خياران:",
    "Pas forcément. Pour les tumeurs superficielles, la vessie est conservée. Pour les tumeurs profondes, une nouvelle "
    "vessie peut parfois être reconstruite, ou la vessie conservée grâce à la radiothérapie.":
        "ليس بالضرورة. بالنسبة للأورام السطحية، تُحفظ المثانة. وبالنسبة للأورام العميقة، يمكن أحيانًا إعادة بناء مثانة "
        "جديدة، أو الحفاظ على المثانة بفضل العلاج بالأشعة.",
    "Ils se font en consultation, par une fine sonde. Des brûlures en urinant ou des envies fréquentes sont possibles "
    "pendant un ou deux jours.":
        "تُجرى خلال الاستشارة، بقثطار رفيع. وقد تحدث حرقة عند التبول أو رغبة متكررة فيه لمدة يوم أو يومين.",
    "Pourquoi autant de cystoscopies ?": "لماذا كل هذه التنظيرات للمثانة؟",
    "Parce que ce cancer a tendance à récidiver dans la vessie. Une surveillance régulière permet de traiter rapidement une "
    "récidive, souvent simplement.":
        "لأن هذا السرطان يميل إلى الانتكاس داخل المثانة. وتتيح المراقبة المنتظمة معالجة الانتكاس بسرعة، وغالبًا ببساطة.",
    "Oui : le tabac est la première cause de ce cancer, et l'arrêt réduit le risque de récidive.":
        "نعم: التدخين هو السبب الأول لهذا السرطان، والتوقف عنه يقلّل خطر الانتكاس.",
    "Quel est le premier signe du cancer de la vessie ?": "ما العلامة الأولى لسرطان المثانة؟",
    "Du sang dans les urines, souvent sans douleur et parfois une seule fois. Il doit toujours faire consulter.":
        "الدم في البول، غالبًا دون ألم وأحيانًا لمرة واحدة. ويستوجب دائمًا الاستشارة.",
    "Non dans la grande majorité des cas : les tumeurs superficielles se traitent en conservant la vessie. Pour les tumeurs "
    "profondes, la chirurgie ou la conservation par radiothérapie sont discutées.":
        "لا في أغلب الحالات: فالأورام السطحية تُعالَج مع الحفاظ على المثانة. وبالنسبة للأورام العميقة، تُناقش الجراحة أو "
        "الحفاظ على المثانة بالعلاج بالأشعة.",
    "Ce sont des traitements injectés directement dans la vessie par une sonde, en consultation, pour réduire le risque de "
    "récidive après le retrait d'une tumeur superficielle.":
        "هي علاجات تُحقن مباشرة في المثانة بقثطار، خلال الاستشارة، لتقليل خطر الانتكاس بعد استئصال ورم سطحي.",
    "Pour certains patients, oui : associée à une chimiothérapie, elle permet de conserver la vessie, avec une surveillance "
    "régulière.":
        "بالنسبة لبعض المرضى، نعم: فهو، مقرونًا بعلاج كيميائي، يتيح الحفاظ على المثانة، مع مراقبة منتظمة.",
    "Quels sont les facteurs de risque ?": "ما عوامل الخطر؟",
    "Surtout le tabac, mais aussi certaines expositions professionnelles à des produits chimiques.":
        "خاصة التدخين، وأيضًا بعض حالات التعرّض المهني لمواد كيميائية.",
    "examen de l'intérieur de la vessie avec une petite caméra": "فحص داخل المثانة بكاميرا صغيرة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", URO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الظهارية البولية", "ورم المثانة"],
             possibleTreatment=["استئصال ورم المثانة عبر الإحليل", "الحقن داخل المثانة (للأورام غير الغازية للعضلة)",
                                "الاستئصال الكلي للمثانة مع تحويل مسار البول",
                                "الحفاظ على المثانة بالعلاج الإشعاعي الكيميائي", "العلاج الجهازي"],
             typicalTest=["تنظير المثانة التشخيصي", "الاستئصال عبر الإحليل مع التحليل التشريحي المرضي",
                          "سكانير المسالك البولية أو الرنين المغناطيسي للمسالك البولية", "الفحص الخلوي للبول"])})
