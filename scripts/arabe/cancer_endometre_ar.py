#!/usr/bin/env python3
"""Page arabe « Cancer de l'endomètre » (ar/cancer-endometre-casablanca.html).

Usage : python3 scripts/arabe/cancer_endometre_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, GYNECO, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_gyneco, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-endometre-casablanca"
DATE = "2026-12-05"
NOM = "سرطان بطانة الرحم"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات | د. بنتهيلة"
DESCRIPTION = ("سرطان بطانة الرحم بالدار البيضاء: علامات الإنذار، والفحوصات، والجراحة، والعلاج الإشعاعي الموضعي وعلاجات أخرى. التكفّل عبر CNSS وCNOPS والتعاضديات.")

T = [
    redige(mois(DATE)),
    fil_gyneco("Cancer de l'endomètre", NOM),
    ('<h1 class="pg-h1">Cancer de l\'endomètre à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de l\'endomètre à Casablanca : signes d\'alerte, examens, chirurgie, curiethérapie et autres '
     "traitements. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: علامات الإنذار، والفحوصات، والجراحة، والعلاج الإشعاعي الموضعي وعلاجات '
     "أخرى. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de l\'endomètre à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Le plus souvent, il est découvert tôt grâce à un signe d'alerte clair : des "
     "saignements après la ménopause. À ce stade, il se guérit très bien.</li>",
     "<li><strong>هل هو خطير؟</strong> في الغالب، يُكتشف مبكرًا بفضل علامة إنذار واضحة: نزيف بعد سن اليأس. وفي هذه "
     "المرحلة، يُشفى بشكل جيد جدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie d'abord, parfois complétée par une curiethérapie, une "
     "radiothérapie ou un traitement médical selon le risque de récidive.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة أولًا، وتُكمَّل أحيانًا بعلاج إشعاعي موضعي، أو علاج بالأشعة، أو علاج "
     "دوائي حسب خطر الانتكاس.</li>"),
    ("<li><strong>Pourquoi chaque patiente est différente ?</strong> Le traitement dépend du stade et du « profil » de la "
     "tumeur, connu grâce à la biopsie.</li>",
     "<li><strong>لماذا تختلف كل مريضة عن الأخرى؟</strong> يتوقف العلاج على المرحلة وعلى «نمط» الورم، الذي يُعرف "
     "بفضل الخزعة.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي) بالدار البيضاء.</li>"),
    ("<p>Tout <strong>saignement après la ménopause</strong> doit faire consulter. Avant la ménopause, des règles très "
     "abondantes ou des saignements entre les règles doivent aussi être signalés. Ces signes ont souvent une cause bénigne, "
     "mais ils permettent de découvrir ce cancer tôt.</p>",
     "<p>كل <strong>نزيف بعد سن اليأس</strong> يستوجب الاستشارة. وقبل سن اليأس، يجب أيضًا الإبلاغ عن حيض غزير جدًا أو "
     "نزيف بين فترات الحيض. ولهذه العلامات غالبًا سبب حميد، لكنها تتيح اكتشاف هذا السرطان مبكرًا.</p>"),
    ("<li><strong>Aucun</strong> pour les formes débutantes à faible risque : une simple surveillance suffit.</li>",
     "<li><strong>لا شيء</strong> بالنسبة للأشكال المبكرة ذات الخطر المنخفض: تكفي مراقبة بسيطة.</li>"),
    ('<li><strong>Une <a href="curietherapie-gynecologique-casablanca">curiethérapie</a> vaginale</strong> : quelques séances '
     "courtes, sans hospitalisation, pour réduire le risque de récidive au fond du vagin.</li>",
     '<li><strong><a href="curietherapie-gynecologique-casablanca">علاج إشعاعي موضعي</a> مهبلي</strong>: بضع جلسات قصيرة، '
     "دون مبيت في المستشفى، لتقليل خطر الانتكاس في قاع المهبل.</li>"),
    ('<li><strong>Une <a href="radiotherapie-externe-casablanca">radiothérapie externe</a> du bassin</strong>, sur quelques '
     "semaines, si les ganglions sont touchés ou si le risque est plus élevé.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">علاج بالأشعة الخارجية</a> للحوض</strong>، على مدى بضعة '
     "أسابيع، إذا كانت العقد اللمفاوية مصابة أو كان الخطر أعلى.</li>"),
    ('<li><strong>Une <a href="chimiotherapie-casablanca">chimiothérapie</a></strong> pour certaines formes plus agressives '
     "ou plus étendues.</li>",
     '<li><strong><a href="chimiotherapie-casablanca">علاج كيميائي</a></strong> لبعض الأشكال الأكثر عدوانية أو '
     "امتدادًا.</li>"),
    ("<p>L'objectif est de contrôler la maladie le plus longtemps possible. Selon le profil de la tumeur, le traitement "
     'associe chimiothérapie, <a href="immunotherapie-casablanca">immunothérapie</a> ou <a '
     'href="hormonotherapie-casablanca">hormonothérapie</a>. La radiothérapie peut soulager un symptôme.</p>',
     "<p>الهدف هو السيطرة على المرض أطول مدة ممكنة. وحسب نمط الورم، يجمع العلاج بين العلاج الكيميائي و<a "
     'href="immunotherapie-casablanca">العلاج المناعي</a> أو <a href="hormonotherapie-casablanca">العلاج الهرموني</a>. '
     "ويمكن للعلاج بالأشعة تخفيف بعض الأعراض.</p>"),
    ("<summary><span class=q>La curiethérapie vaginale <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج الإشعاعي الموضعي المهبلي مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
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
    ("<summary><span class=q>Comment <span class=nw>confirme-t-on</span> le diagnostic ?</span></summary>",
     "<summary>كيف يُؤكَّد التشخيص؟</summary>"),
    ("<summary><span class=q>La chirurgie <span class=nw>suffit-elle</span> toujours ?</span></summary>",
     "<summary>هل تكفي الجراحة دائمًا؟</summary>"),
    faq_pec(feminin=True),
    # sources
    ("<li><strong>ESGO / ESTRO / ESP — Guidelines for the management of patients with endometrial carcinoma "
     "(2020-2023).</strong> Ce que ça change : introduction officielle de la <strong>classification moléculaire</strong> "
     "(POLEmut, MMRd, NSMP, p53abn) qui guide les indications adjuvantes (désescalade ou escalade).</li>",
     "<li><strong>الجمعيات الأوروبية لأورام النساء والعلاج بالأشعة وعلم الأمراض (<span class=nw><bdi>ESGO / ESTRO / ESP</bdi></span>): إرشادات "
     "التكفّل بمريضات سرطانة بطانة الرحم (2020-2023).</strong> ما الذي تغيّره: الإدراج الرسمي ل<strong>لتصنيف "
     "الجزيئي</strong> (<bdi>POLEmut, MMRd, NSMP, p53abn</bdi>) الذي يوجّه دواعي العلاج المساعد (تخفيفه أو "
     "تكثيفه).</li>"),
    ("<li><strong>ESMO — Endometrial Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre l'utilisation "
     "de l'immunothérapie en situation avancée / récidive, notamment pour les profils MMRd.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان بطانة الرحم.</strong> ما الذي "
     "تغيّره: تؤطّر استعمال العلاج المناعي في المرحلة المتقدمة أو عند الانتكاس، خاصة للأنماط ذات القصور في إصلاح "
     "الحمض النووي (MMRd).</li>"),
    ("<li><strong>NCCN — Uterine Neoplasms Guidelines.</strong> Ce que ça change : actualise les indications de "
     "chimiothérapie, de radiothérapie pelvienne et de curiethérapie vaginale selon le risque.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات أورام الرحم.</strong> ما الذي تغيّره: تحيّن دواعي "
     "العلاج الكيميائي، والعلاج بالأشعة للحوض، والعلاج الإشعاعي الموضعي المهبلي حسب الخطر.</li>"),
    ("<li><strong>ESGO / ESTRO / ESP — Guidelines for the management of patients with endometrial carcinoma, update 2025.</strong> Ce que ça change : précise les "
     "indications de la séquence chimio-radiothérapie en stade III et le rôle de l'immunothérapie en stade avancé "
     "MMRd.</li>",
     "<li><strong>الجمعية الأوروبية لأورام النساء والجمعية الأوروبية للعلاج بالأشعة والأورام والجمعية الأوروبية لعلم الأمراض (ESGO / ESTRO / ESP): إرشادات التكفّل بمريضات سرطان بطانة الرحم، تحديث 2025.</strong> "
     "ما الذي تغيّره: تحدّد دواعي تسلسل العلاج الكيميائي ثم العلاج بالأشعة في المرحلة الثالثة، ودور العلاج المناعي في "
     "المرحلة المتقدمة ذات النمط MMRd.</li>"),
    ("<li><strong>OMS / WHO Classification of Female Genital Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique et l'intégration des biomarqueurs moléculaires dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز التناسلي الأنثوي (الطبعة الخامسة).</strong> ما الذي "
     "تغيّره: توحّد المصطلحات التشريحية المرضية وإدراج الواسمات الجزيئية في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de l'endomètre": f"فهم {NOM}",
    "L'endomètre est la muqueuse qui tapisse l'intérieur de l'utérus. Le cancer de l'endomètre (aussi appelé cancer du "
    "corps de l'utérus) touche surtout les femmes après la ménopause. C'est le cancer gynécologique le plus fréquent dans "
    "de nombreux pays.":
        "بطانة الرحم هي الغشاء المخاطي الذي يكسو داخل الرحم. ويصيب سرطان بطانة الرحم (الذي يُسمّى أيضًا سرطان جسم الرحم) "
        "خاصة النساء بعد سن اليأس. وهو السرطان النسائي الأكثر شيوعًا في كثير من البلدان.",
    "Le signe qui doit alerter": "العلامة التي يجب أن تُنبّه",
    "Depuis quelques années, l'analyse de la biopsie permet de classer les cancers de l'endomètre en plusieurs groupes. "
    "Certains ont un très bon pronostic et peuvent être traités de façon plus légère ; d'autres demandent un traitement "
    "plus complet. Votre médecin vous explique ce que signifie le profil de votre tumeur.":
        "منذ بضع سنوات، يتيح تحليل الخزعة تصنيف سرطانات بطانة الرحم إلى عدة مجموعات. لبعضها مآل جيد جدًا ويمكن علاجها "
        "بشكل أخف؛ وأخرى تتطلب علاجًا أشمل. ويشرح لك طبيبك ما يعنيه نمط ورمك.",
    "Échographie par voie vaginale": "الفحص بالصدى عبر المهبل",
    "Mesurer l'épaisseur de l'endomètre": "قياس سمك بطانة الرحم",
    "Biopsie de l'endomètre": "خزعة بطانة الرحم",
    "Confirmer le cancer et connaître son type et son profil": "تأكيد السرطان ومعرفة نوعه ونمطه",
    "IRM du bassin": "الرنين المغناطيسي للحوض",
    "Voir jusqu'où la tumeur s'étend dans l'utérus et vers les ganglions":
        "معرفة مدى امتداد الورم في الرحم ونحو العقد اللمفاوية",
    "Scanner": "السكانير",
    "Vérifier l'absence d'atteinte ailleurs dans le corps": "التحقق من عدم وجود إصابة في مكان آخر من الجسم",
    "La chirurgie, première étape": "الجراحة، الخطوة الأولى",
    "Elle retire l'utérus et les ovaires, le plus souvent par cœlioscopie (petites incisions), avec un prélèvement des "
    "ganglions les plus proches. L'hospitalisation est courte. L'analyse de ce qui a été retiré permet de décider si un "
    "traitement complémentaire est utile.":
        "تستأصل الرحم والمبيضين، في الغالب بالمنظار (شقوق صغيرة)، مع أخذ عيّنة من أقرب العقد اللمفاوية. والمبيت في "
        "المستشفى قصير. ويتيح تحليل ما استؤصل تقرير ما إذا كان علاج تكميلي مفيدًا.",
    "Les traitements complémentaires, selon le risque": "العلاجات التكميلية، حسب الخطر",
    "La mise en place de l'applicateur peut être un peu inconfortable, mais les séances sont courtes et se font sans "
    "hospitalisation.":
        "قد يكون وضع المِطباق مزعجًا قليلًا، لكن الجلسات قصيرة وتُجرى دون مبيت في المستشفى.",
    "Non avec la chirurgie, la curiethérapie ou la radiothérapie. Seule la chimiothérapie, quand elle est nécessaire, peut "
    "faire tomber les cheveux, de façon temporaire.":
        "لا مع الجراحة أو العلاج الإشعاعي الموضعي أو العلاج بالأشعة. فالعلاج الكيميائي وحده، حين يكون ضروريًا، قد يُسقط "
        "الشعر، بشكل مؤقت.",
    "La radiothérapie peut rendre le vagin plus sec et moins souple. Des soins locaux et des exercices simples aident à "
    "préserver une vie intime de qualité. N'hésitez pas à en parler.":
        "قد يجعل العلاج بالأشعة المهبل أكثر جفافًا وأقل مرونة. وتساعد العناية الموضعية وتمارين بسيطة على الحفاظ على حياة "
        "حميمة جيدة. لا تتردّدي في الحديث عن ذلك.",
    "Souvent oui après la convalescence de la chirurgie. La curiethérapie se fait sans hospitalisation ; une radiothérapie "
    "ou une chimiothérapie demandent d'adapter votre rythme quelques semaines ou quelques mois.":
        "غالبًا نعم بعد فترة النقاهة من الجراحة. فالعلاج الإشعاعي الموضعي يُجرى دون مبيت في المستشفى؛ أما العلاج بالأشعة "
        "أو العلاج الكيميائي فيتطلبان تكييف وتيرتك لبضعة أسابيع أو بضعة أشهر.",
    "Quels sont les premiers signes du cancer de l'endomètre ?": "ما العلامات الأولى لسرطان بطانة الرحم؟",
    "Le plus fréquent est un saignement après la ménopause. Avant la ménopause, des règles très abondantes ou des "
    "saignements entre les règles doivent faire consulter.":
        "الأكثر شيوعًا هو النزيف بعد سن اليأس. وقبل سن اليأس، يستوجب الحيض الغزير جدًا أو النزيف بين فترات الحيض "
        "الاستشارة.",
    "Par une échographie par voie vaginale, puis une biopsie de l'endomètre, souvent réalisée en consultation.":
        "بفحص بالصدى عبر المهبل، ثم خزعة من بطانة الرحم، تُجرى غالبًا خلال الاستشارة.",
    "Pour les formes débutantes à faible risque, oui. Dans les autres cas, une curiethérapie vaginale, une radiothérapie du "
    "bassin ou une chimiothérapie peuvent être ajoutées.":
        "بالنسبة للأشكال المبكرة ذات الخطر المنخفض، نعم. وفي الحالات الأخرى، يمكن إضافة علاج إشعاعي موضعي مهبلي، أو علاج "
        "بالأشعة للحوض، أو علاج كيميائي.",
    "Combien de temps dure le traitement ?": "كم يدوم العلاج؟",
    "La chirurgie demande une hospitalisation courte. La curiethérapie se fait en quelques séances sans hospitalisation. "
    "Une radiothérapie du bassin dure quelques semaines, une chimiothérapie quelques mois.":
        "تتطلب الجراحة مبيتًا قصيرًا في المستشفى. ويُجرى العلاج الإشعاعي الموضعي في بضع جلسات دون مبيت. ويدوم العلاج "
        "بالأشعة للحوض بضعة أسابيع، والعلاج الكيميائي بضعة أشهر.",
    "Que veut dire le « profil moléculaire » de la tumeur ?": "ماذا يعني «النمط الجزيئي» للورم؟",
    "C'est une analyse de la biopsie qui classe la tumeur dans un groupe. Ce groupe aide à savoir si un traitement "
    "complémentaire est utile ou non, et lequel.":
        "هو تحليل للخزعة يصنّف الورم ضمن مجموعة. وتساعد هذه المجموعة على معرفة ما إذا كان علاج تكميلي مفيدًا أم لا، وأي "
        "علاج.",
    "Curiethérapie vaginale": "العلاج الإشعاعي الموضعي المهبلي",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", GYNECO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطان جسم الرحم", "السرطانة الغدية لبطانة الرحم"],
             possibleTreatment=["الاستئصال الكلي للرحم مع استئصال الملحقات من الجهتين",
                                "تحديد مرحلة العقد اللمفاوية (العقدة الحارسة)", "العلاج الإشعاعي الموضعي المهبلي",
                                "العلاج بالأشعة الخارجية للحوض (IMRT)", "العلاج الكيميائي", "العلاج الهرموني",
                                "العلاج المناعي (النمط MMRd/dMMR)"],
             typicalTest=["الفحص بالصدى عبر المهبل", "خزعة بطانة الرحم (بالماصّة أو بتنظير الرحم)",
                          "الرنين المغناطيسي للحوض", "سكانير الصدر والبطن والحوض",
                          "التصنيف الجزيئي (POLEmut، MMRd، NSMP، p53abn)"])})
