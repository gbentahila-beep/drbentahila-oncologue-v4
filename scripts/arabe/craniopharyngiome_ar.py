#!/usr/bin/env python3
"""Page arabe « Craniopharyngiome » (ar/craniopharyngiome-casablanca.html).

Usage : python3 scripts/arabe/craniopharyngiome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "craniopharyngiome-casablanca"
DATE = "2026-12-05"
NOM = "الورم القحفي البلعومي"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: ورم حميد قرب الغدة النخامية. الجراحة، والعلاج الدقيق بالأشعة، وحماية البصر "
               "والهرمونات.")
CHANGE = "ما الذي تغيّره:"
BRAF = "<span class=nw><bdi>BRAF V600E</bdi></span>"

T = [
    redige(mois(DATE)),
    fil_cerveau("Craniopharyngiome", NOM),
    ('<h1 class="pg-h1">Craniopharyngiome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Craniopharyngiome à Casablanca : tumeur bénigne près de l\'hypophyse. Chirurgie, radiothérapie de '
     "précision, protection de la vision et des hormones.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: ورم حميد قرب الغدة النخامية. الجراحة، والعلاج الدقيق بالأشعة، وحماية '
     "البصر والهرمونات.</p>"),
    ('alt="Craniopharyngiome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne, mais située dans une zone délicate, près des "
     "nerfs de la vision et de l'hypophyse.</li>",
     "<li><strong>هل هو سرطان؟</strong> لا. إنه ورم حميد، لكنه يقع في منطقة حساسة، قرب أعصاب البصر والغدة النخامية.</li>"),
    ("<li><strong>Qui est concerné ?</strong> Les enfants comme les adultes.</li>",
     "<li><strong>من المعنيّ به؟</strong> الأطفال كما البالغون.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie, souvent suivie d'une radiothérapie de précision ; l'objectif "
     "est de contrôler la tumeur en protégeant la vision et les hormones.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة، يليها غالبًا علاج دقيق بالأشعة؛ والهدف هو السيطرة على الورم مع حماية "
     "البصر والهرمونات.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos IRM, bilans hormonaux et examen de la vision.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات الرنين المغناطيسي، والتحاليل الهرمونية، وفحص البصر.</li>"),
    ("<li><strong>Troubles de la vision</strong> : baisse de la vue, perte d'une partie du champ visuel.</li>",
     "<li><strong>اضطرابات البصر</strong>: ضعف النظر، أو فقدان جزء من مجال الرؤية.</li>"),
    ("<li><strong>Troubles hormonaux</strong> : fatigue, soif intense, retard de croissance chez l'enfant, troubles des "
     "règles.</li>",
     "<li><strong>اضطرابات هرمونية</strong>: تعب، أو عطش شديد، أو تأخر في النمو لدى الطفل، أو اضطرابات في الحيض.</li>"),
    ("<li><strong>Maux de tête</strong>, parfois avec nausées.</li>",
     "<li><strong>الصداع</strong>، أحيانًا مع الغثيان.</li>"),
    ('<p>Après une ablation partielle, une <a href="radiotherapie-externe-casablanca">radiothérapie de précision</a> permet '
     "de contrôler durablement ce qui reste de la tumeur, en protégeant au maximum les nerfs optiques et l'hypothalamus. "
     'Pour un petit reste bien délimité, une <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     "stéréotaxique</a> peut être utilisée.</p>",
     '<p>بعد استئصال جزئي، يتيح <a href="radiotherapie-externe-casablanca">العلاج الدقيق بالأشعة</a> السيطرة الدائمة على ما '
     "تبقّى من الورم، مع حماية الأعصاب البصرية وتحت المهاد إلى أقصى حد. وبالنسبة لبقايا صغيرة محددة جيدًا، يمكن استعمال "
     '<a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>.</p>'),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre la vue ?</span></summary>",
     "<summary>هل سأفقد البصر؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> un traitement hormonal à vie ?</span></summary>",
     "<summary>هل سأتناول علاجًا هرمونيًا مدى الحياة؟</summary>"),
    ("<summary><span class=q>La tumeur <span class=nw>peut-elle</span> revenir ?</span></summary>",
     "<summary>هل يمكن أن يعود الورم؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre neurochirurgien, "
     "votre endocrinologue et votre ophtalmologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأعصاب، وطبيب الغدد الصماء، وطبيب العيون.</p>"),
    ("<li><strong>À apporter :</strong> IRM (avec les images sur CD ou clé USB), examen de la vision, bilans hormonaux, "
     "compte-rendu d'opération et d'analyse si elle a eu lieu.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات الرنين المغناطيسي (مع الصور على قرص مدمج أو مفتاح USB)، وفحص البصر، "
     "والتحاليل الهرمونية، وتقرير العملية والتحليل إن أُجريت.</li>"),
    ("<summary><span class=q>Le craniopharyngiome <span class=nw>est-il</span> un cancer ?</span></summary>",
     f"<summary>هل {NOM} سرطان؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines on craniopharyngiomas.</strong> Ce que ça "
     "change : encadre les indications chirurgicales, radiothérapeutiques et la place émergente de la thérapie "
     "ciblée.</li>",
     "<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات حول الأورام القحفية البلعومية.</strong> "
     f"{CHANGE} تؤطّر دواعي الجراحة والعلاج بالأشعة، والمكانة الناشئة للعلاج الموجّه.</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (craniopharyngiomes).</strong> Ce que ça change : "
     "actualise la stratégie multimodale et l'apport des thérapies ciblées pour les formes papillaires BRAF-mutées.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (الأورام القحفية "
     f"البلعومية).</strong> {CHANGE} تحيّن الاستراتيجية متعددة الوسائل وإسهام العلاجات الموجّهة في الأشكال الحليمية "
     "الحاملة لطفرة BRAF.</li>"),
    ("<li><strong>ESTRO — Recommendations on radiotherapy for craniopharyngiomas.</strong> Ce que ça change : encadre les "
     "volumes cibles et les contraintes dosimétriques pour épargner le chiasma optique, l'hypophyse et "
     "l'hypothalamus.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة للأورام القحفية البلعومية."
     f"</strong> {CHANGE} تؤطّر الأحجام المستهدفة وحدود الجرعة لتجنيب التصالب البصري، والغدة النخامية، وتحت المهاد.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Central Nervous System (5e édition, 2021).</strong> Ce que "
     "ça change : distingue formellement les deux formes (adamantineuse et papillaire) et intègre la mutation BRAF V600E "
     "comme marqueur clé de la forme papillaire.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (الطبعة الخامسة، 2021).</strong> "
     f"{CHANGE} تميّز رسميًا بين الشكلين (المينائي والحليمي) وتُدمج طفرة {BRAF} واسمًا أساسيًا للشكل الحليمي.</li>"),
    ("<li><strong>Endocrine Society / ESPE — Clinical practice guidelines on hypopituitarism and craniopharyngioma "
     "follow-up.</strong> Ce que ça change : encadre la supplémentation hormonale, le suivi endocrinien et la prise en "
     "charge du diabète insipide.</li>",
     "<li><strong>جمعية الغدد الصماء الأمريكية (<span class=nw><bdi>Endocrine Society</bdi></span>) والجمعية الأوروبية "
     "لطب الغدد الصماء لدى الأطفال (ESPE): إرشادات الممارسة السريرية حول قصور الغدة النخامية ومتابعة الورم القحفي "
     f"البلعومي.</strong> {CHANGE} تؤطّر التعويض الهرموني، ومتابعة الغدد الصماء، والتكفّل بالسكري الكاذب.</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre le craniopharyngiome": f"فهم {NOM}",
    "Le craniopharyngiome se développe à partir de restes de cellules présents depuis la naissance, près de l'hypophyse, "
    "à la base du cerveau. Il est bénin, mais sa position, au contact des nerfs de la vision, de l'hypophyse et de "
    "l'hypothalamus, rend son traitement délicat.":
        f"يتطور {NOM} انطلاقًا من بقايا خلايا موجودة منذ الولادة، قرب الغدة النخامية، في قاعدة الدماغ. وهو حميد، لكن موضعه، "
        "الملاصق لأعصاب البصر والغدة النخامية وتحت المهاد، يجعل علاجه دقيقًا.",
    "Les signes": "العلامات",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Voir la tumeur et ses rapports avec les nerfs optiques et l'hypophyse":
        "رؤية الورم وعلاقته بالأعصاب البصرية والغدة النخامية",
    "Examen de la vision": "فحص البصر",
    "Mesurer la vue et le champ visuel avant le traitement": "قياس النظر ومجال الرؤية قبل العلاج",
    "Bilan hormonal": "التحليل الهرموني",
    "Rechercher un manque d'hormones à corriger": "البحث عن نقص في الهرمونات يجب تصحيحه",
    "Analyse de la tumeur": "تحليل الورم",
    "Après une opération, confirmer le diagnostic": "بعد العملية، تأكيد التشخيص",
    "Ces examens servent aussi de référence pour le suivi après le traitement.":
        "تُستعمل هذه الفحوصات أيضًا مرجعًا للمتابعة بعد العلاج.",
    "La chirurgie": "الجراحة",
    "Elle vise à libérer les nerfs de la vision et à retirer la tumeur autant que possible, sans abîmer les structures "
    "voisines. Elle se fait par le nez ou par une ouverture du crâne, selon la position de la tumeur. Une ablation "
    "partielle est souvent préférée à une ablation complète trop risquée.":
        "تهدف إلى تحرير أعصاب البصر واستئصال الورم قدر الإمكان، دون الإضرار بالبُنى المجاورة. وتُجرى عبر الأنف أو بفتح "
        "الجمجمة، حسب موضع الورم. وغالبًا ما يُفضَّل الاستئصال الجزئي على استئصال كامل شديد الخطورة.",
    "La radiothérapie": "العلاج بالأشعة",
    "Les hormones": "الهرمونات",
    "Si l'hypophyse ne produit plus assez d'hormones, un traitement de remplacement est mis en place et suivi par un "
    "endocrinologue.":
        "إذا لم تعد الغدة النخامية تُنتج ما يكفي من الهرمونات، يُوضع علاج تعويضي يتابعه طبيب الغدد الصماء.",
    "On vous a annoncé un craniopharyngiome ?": f"أُعلن لك عن إصابتك بـ{NOM}؟",
    "Protéger la vision est un objectif central. La chirurgie libère souvent les nerfs optiques, et la radiothérapie est "
    "planifiée pour les épargner. La vision est surveillée régulièrement.":
        "حماية البصر هدف أساسي. فالجراحة تحرّر غالبًا الأعصاب البصرية، والعلاج بالأشعة يُخطَّط لتجنيبها. ويُراقَب البصر "
        "بانتظام.",
    "Souvent oui, car l'hypophyse est fréquemment touchée. Ce traitement de remplacement est simple et adapté par votre "
    "endocrinologue.":
        "غالبًا نعم، لأن الغدة النخامية تُصاب كثيرًا. وهذا العلاج التعويضي بسيط ويكيّفه طبيب الغدد الصماء.",
    "Et pour un enfant ?": "وماذا عن الطفل؟",
    "Les enfants sont pris en charge dans des centres pédiatriques spécialisés, qui tiennent compte de la croissance et "
    "de la scolarité. Le Dr Bentahila reçoit les adultes.":
        "يُتكفَّل بالأطفال في مراكز متخصصة في طب الأطفال، تراعي النمو والتمدرس. أما الدكتورة بنتهيلة فتستقبل البالغين.",
    "C'est possible, surtout après une ablation partielle sans radiothérapie. C'est pourquoi une surveillance par IRM est "
    "faite pendant de nombreuses années.":
        "هذا ممكن، خاصة بعد استئصال جزئي دون علاج بالأشعة. لذلك تُجرى مراقبة بالرنين المغناطيسي لسنوات عديدة.",
    "Non. C'est une tumeur bénigne, mais sa position près de la vision et des hormones rend son traitement délicat.":
        "لا. إنه ورم حميد، لكن موضعه قرب مراكز البصر والهرمونات يجعل علاجه دقيقًا.",
    "Quels sont les symptômes ?": "ما الأعراض؟",
    "Des troubles de la vision, des maux de tête, une soif intense, une fatigue ou un retard de croissance chez "
    "l'enfant.":
        "اضطرابات في البصر، أو صداع، أو عطش شديد، أو تعب، أو تأخر في النمو لدى الطفل.",
    "Pourquoi ne pas tout retirer pendant l'opération ?": "لماذا لا يُستأصل الورم كله أثناء العملية؟",
    "Parce qu'une ablation complète peut abîmer la vision ou l'hypothalamus. Une ablation partielle suivie d'une "
    "radiothérapie donne souvent d'aussi bons résultats, avec moins de séquelles.":
        "لأن الاستئصال الكامل قد يضرّ بالبصر أو بتحت المهاد. والاستئصال الجزئي متبوعًا بعلاج بالأشعة يعطي غالبًا نتائج "
        "جيدة مماثلة، مع آثار دائمة أقل.",
    "Combien de temps dure la radiothérapie ?": "كم تدوم مدة العلاج بالأشعة؟",
    "En général 5 à 6 semaines de séances quotidiennes ; parfois quelques séances seulement en stéréotaxie pour un petit "
    "reste de tumeur.":
        "عمومًا من 5 إلى 6 أسابيع من الجلسات اليومية؛ وأحيانًا بضع جلسات فقط بالأشعة التجسيمية لبقايا صغيرة من الورم.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des IRM régulières, des examens de la vision et des bilans hormonaux, pendant de nombreuses années.":
        "بفحوصات منتظمة بالرنين المغناطيسي، وفحوصات البصر، والتحاليل الهرمونية، لسنوات عديدة.",
    "hypophyse": "الغدة النخامية",
    "glande située à la base du cerveau qui contrôle plusieurs hormones": "غدة توجد في قاعدة الدماغ تتحكم في عدة هرمونات",
    "hypothalamus": "تحت المهاد",
    "région du cerveau qui régule la faim, le sommeil, la température, l'hypophyse":
        "منطقة في الدماغ تنظّم الجوع، والنوم، والحرارة، والغدة النخامية",
    "Adénome hypophysaire": "الورم الغدي النخامي",
    "Thérapies ciblées": "العلاجات الموجّهة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الورم البلعومي القحفي", "ورم السرج التركي وفوق السرج", "الورم القحفي البلعومي المينائي",
                   "الورم القحفي البلعومي الحليمي"],
             possibleTreatment=["الجراحة عبر الجمجمة",
                                "الجراحة بالتنظير الداخلي عبر الوتدي",
                                "العلاج بالأشعة المعدَّل الشدة للدماغ",
                                "العلاج بالأشعة التجسيمي (الجراحة الإشعاعية)",
                                "العلاج الموجّه (الشكل الحليمي)",
                                "التعويض الهرموني مدى الحياة",
                                "علاج السكري الكاذب"],
             typicalTest=["الرنين المغناطيسي للدماغ مركّزًا على منطقة السرج التركي",
                          "سكانير الدماغ (البحث عن التكلّسات)",
                          "فحص شامل للعيون",
                          "تقييم شامل لهرمونات الغدة النخامية",
                          "التقييم المعرفي",
                          "البحث عن طفرة BRAF V600E (الشكل الحليمي)"])})
