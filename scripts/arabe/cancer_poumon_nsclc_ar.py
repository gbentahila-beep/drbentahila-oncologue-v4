#!/usr/bin/env python3
"""Page arabe « Cancer du poumon non à petites cellules » (ar/cancer-poumon-nsclc-casablanca.html).

Usage : python3 scripts/arabe/cancer_poumon_nsclc_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-poumon-nsclc-casablanca"
DATE = "2026-12-05"
POUMON = "سرطان الرئة"
COURT = "غير صغير الخلايا"
NOM = f"{POUMON} {COURT}"
TITRE = f"{NOM} بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: المراحل، والفحوصات، والجراحة، والعلاج بالأشعة، والعلاج المناعي، والعلاجات "
               "الموجّهة. التكفّل في إطار الأمراض طويلة الأمد.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancer-poumon-casablanca">Cancer du poumon</a> › Non à '
     "petites cellules</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancer-poumon-casablanca">{POUMON}</a> › {COURT}</nav>'),
    ('<h1 class="pg-h1">Cancer du poumon non à petites cellules (CBNPC) à Casablanca : guide patient et options de '
     "traitement</h1>",
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du poumon non à petites cellules à Casablanca : stades, examens, chirurgie, radiothérapie, '
     "immunothérapie, thérapies ciblées. Prise en charge ALD.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: المراحل، والفحوصات، والجراحة، والعلاج بالأشعة، والعلاج المناعي، '
     "والعلاجات الموجّهة. التكفّل في إطار الأمراض طويلة الأمد.</p>"),
    ('alt="Cancer du poumon CBNPC à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Cela dépend du stade. Découvert tôt, il peut être guéri par la chirurgie ou une "
     "radiothérapie très précise. Aux stades avancés, les traitements récents permettent souvent un contrôle "
     "prolongé.</li>",
     "<li><strong>هل هو خطير؟</strong> يتوقف ذلك على المرحلة. فإذا اكتُشف مبكرًا، يمكن شفاؤه بالجراحة أو بعلاج بالأشعة "
     "دقيق جدًا. وفي المراحل المتقدمة، تتيح العلاجات الحديثة غالبًا سيطرة طويلة على المرض.</li>"),
    ("<li><strong>Quels traitements ?</strong> Chirurgie, radiothérapie, chimiothérapie, immunothérapie et thérapies "
     "ciblées, seuls ou associés selon le stade.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة، والعلاج بالأشعة، والعلاج الكيميائي، والعلاج المناعي، والعلاجات "
     "الموجّهة، وحدها أو مجتمعة حسب المرحلة.</li>"),
    ("<li><strong>Pourquoi chaque patient est différent ?</strong> Le profil de la tumeur, analysé sur la biopsie, permet "
     "souvent de choisir un traitement « sur mesure ».</li>",
     "<li><strong>لماذا يختلف كل مريض عن الآخر؟</strong> يتيح نمط الورم، الذي يُحلَّل في الخزعة، غالبًا اختيار علاج «على "
     "المقاس».</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner, biopsie, analyses de la "
     "tumeur) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (السكانير، والخزعة، وتحاليل الورم) بالدار البيضاء.</li>"),
    ('<p>La <strong>chirurgie</strong>, qui retire la partie du poumon atteinte, est le traitement de référence. Quand elle '
     'n\'est pas possible, la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>, en '
     'quelques séances, offre un très bon contrôle. Après l\'opération, une <a href="chimiotherapie-casablanca">'
     'chimiothérapie</a>, une <a href="immunotherapie-casablanca">immunothérapie</a> ou une <a '
     'href="therapies-ciblees-casablanca">thérapie ciblée</a> peuvent être proposées selon le risque et le profil de la '
     "tumeur.</p>",
     "<p><strong>الجراحة</strong>، التي تستأصل الجزء المصاب من الرئة، هي العلاج المرجعي. وحين لا تكون ممكنة، يوفّر <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>، في بضع جلسات، سيطرة جيدة جدًا. وبعد '
     'العملية، يمكن اقتراح <a href="chimiotherapie-casablanca">علاج كيميائي</a> أو <a href="immunotherapie-casablanca">علاج '
     'مناعي</a> أو <a href="therapies-ciblees-casablanca">علاج موجّه</a> حسب الخطر ونمط الورم.</p>'),
    ('<p>Le traitement associe le plus souvent une <a href="radiotherapie-externe-casablanca">radiothérapie</a> du thorax et '
     "une chimiothérapie, pendant environ 6 semaines, suivies d'une immunothérapie pendant plusieurs mois. Pour certaines "
     "tumeurs, une chirurgie est intégrée au traitement.</p>",
     '<p>يجمع العلاج في الغالب بين <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> للصدر والعلاج الكيميائي، '
     "لمدة 6 أسابيع تقريبًا، يليهما علاج مناعي لعدة أشهر. وبالنسبة لبعض الأورام، تُدمج الجراحة في العلاج.</p>"),
    ("<p>Selon le profil de la tumeur : une thérapie ciblée, souvent en comprimés, ou une immunothérapie, seule ou avec une "
     "chimiothérapie. L'objectif est de contrôler la maladie le plus longtemps possible. La radiothérapie peut traiter "
     'quelques <a href="metastases-casablanca">métastases</a> ou soulager un symptôme.</p>',
     "<p>حسب نمط الورم: علاج موجّه، غالبًا على شكل أقراص، أو علاج مناعي، وحده أو مع علاج كيميائي. والهدف هو السيطرة على "
     'المرض أطول مدة ممكنة. ويمكن للعلاج بالأشعة علاج بعض <a href="metastases-casablanca">النقائل</a> أو تخفيف بعض الأعراض.</p>'),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> respirer normalement après le traitement ?</span></summary>",
     "<summary>هل سأتمكن من التنفس بشكل طبيعي بعد العلاج؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer maintenant ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين الآن؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre pneumologue, votre "
     "chirurgien thoracique et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأمراض التنفسية، وجرّاح الصدر، والأطباء الآخرين "
     "الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de scanner, de TEP-scanner, de biopsie et des analyses de la tumeur "
     "(avec les images sur CD ou clé USB), derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير السكانير، والتصوير المقطعي بالإصدار البوزيتروني، والخزعة، وتحاليل الورم "
     "(مع الصور على قرص مدمج أو مفتاح USB)، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le cancer du poumon <span class=nw>est-il</span> toujours grave ?</span></summary>",
     "<summary>هل سرطان الرئة خطير دائمًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la radiothérapie stéréotaxique du poumon ?</span>"
     "</summary>",
     "<summary>ما هو العلاج بالأشعة التجسيمي للرئة؟</summary>"),
    ("<div class=\"acc-body\">Une toux qui dure, du sang dans les crachats, un essoufflement, une douleur thoracique, une "
     'perte de poids. Voir aussi <a href="symptomes-cancer-poumon-casablanca">les symptômes du cancer du poumon</a>.</div>',
     "<div class=\"acc-body\">سعال يستمر، أو دم في البلغم، أو ضيق في التنفس، أو ألم في الصدر، أو فقدان الوزن. انظر أيضًا <a "
     'href="symptomes-cancer-poumon-casablanca">أعراض سرطان الرئة</a>.</div>'),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Non-Small Cell Lung "
     "Cancer.</strong> Ce que ça change : encadre les indications de SBRT, du protocole PACIFIC (immunothérapie) et le "
     "séquençage des thérapies ciblées en métastatique.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الرئة غير صغير الخلايا."
     "</strong> ما الذي تغيّره: تؤطّر دواعي العلاج بالأشعة التجسيمي (SBRT)، وبروتوكول PACIFIC (العلاج المناعي)، وتسلسل "
     "العلاجات الموجّهة في المرحلة النقيلية.</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — NSCLC Guidelines.</strong> Ce que ça change : actualise "
     "les indications des thérapies ciblées de nouvelle génération et de l'immunothérapie.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الرئة غير صغير الخلايا.</strong> ما الذي تغيّره: "
     "تحيّن دواعي العلاجات الموجّهة من الجيل الجديد والعلاج المناعي.</li>"),
    ("<li><strong>ASCO (American Society of Clinical Oncology) — Recommendations.</strong> Ce que ça change : précise les "
     "indications de l'thérapie ciblée adjuvante après chirurgie d'un EGFR muté et l'immunothérapie péri-opératoire.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات.</strong> ما الذي تغيّره: تحدّد دواعي العلاج "
     "الموجّه المساعد بعد جراحة ورم يحمل طفرة EGFR، والعلاج المناعي المحيط بالجراحة.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — Lung Cancer Consensus.</strong> Ce que ça "
     "change : encadre les schémas SBRT (plusieurs séances), les contraintes dosimétriques et la gestion respiratoire "
     "(scanner 4D).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول سرطان الرئة.</strong> ما الذي تغيّره: تؤطّر "
     "بروتوكولات العلاج بالأشعة التجسيمي (عدة جلسات)، وحدود الجرعة، والتحكّم في حركة التنفس (سكانير رباعي الأبعاد).</li>"),
    ("<li><strong>OMS / WHO Classification of Tumors of the Lung (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique et la classification moléculaire utilisées dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرئة (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية والتصنيف الجزيئي المستعملين في تقريرك.</li>"),
]

D = {
    "Cancer du poumon": POUMON,
    "Comprendre le cancer du poumon non à petites cellules": f"فهم {NOM}",
    "C'est la forme la plus fréquente de cancer du poumon (environ 85 % des cas). Le tabac en est la principale cause, mais "
    "il peut aussi toucher des personnes qui n'ont jamais fumé.":
        "هو الشكل الأكثر شيوعًا لسرطان الرئة (نحو 85 % من الحالات). والتدخين سببه الرئيسي، لكنه قد يصيب أيضًا أشخاصًا لم "
        "يدخّنوا قط.",
    "Il décrit l'étendue de la maladie : limitée au poumon (stades I et II), étendue aux ganglions du thorax (stade III) "
    "ou à d'autres organes (stade IV). C'est lui qui oriente le traitement.":
        "تصف امتداد المرض: محصور في الرئة (المرحلتان الأولى والثانية)، أو ممتد إلى العقد اللمفاوية في الصدر (المرحلة "
        "الثالثة) أو إلى أعضاء أخرى (المرحلة الرابعة). وهي التي توجّه العلاج.",
    "Des analyses de la biopsie recherchent des anomalies particulières de la tumeur. Quand l'une d'elles est trouvée, un "
    "traitement ciblé, souvent en comprimés, peut être très efficace. Ces analyses demandent quelques jours à quelques "
    "semaines : ce délai est normal et permet de choisir le meilleur traitement.":
        "تبحث تحاليل الخزعة عن خلل خاص في الورم. وحين يُعثر على أحدها، قد يكون علاج موجّه، غالبًا على شكل أقراص، فعّالًا "
        "جدًا. وتتطلب هذه التحاليل من بضعة أيام إلى بضعة أسابيع: وهذا الأجل طبيعي ويتيح اختيار أفضل علاج.",
    "Scanner du thorax": "سكانير الصدر",
    "Repérer et mesurer la tumeur": "تحديد الورم وقياسه",
    "Biopsie (par fibroscopie ou à travers la peau)": "الخزعة (بالتنظير الليفي أو عبر الجلد)",
    "Confirmer le cancer et préciser son type": "تأكيد السرطان وتحديد نوعه",
    "Analyses de la tumeur": "تحاليل الورم",
    "Rechercher les anomalies qui permettent un traitement ciblé": "البحث عن الخلل الذي يتيح علاجًا موجّهًا",
    "TEP-scanner et IRM du cerveau": "التصوير المقطعي بالإصدار البوزيتروني والرنين المغناطيسي للدماغ",
    "Vérifier l'étendue de la maladie": "التحقق من امتداد المرض",
    "Tests du souffle": "اختبارات التنفس",
    "Évaluer si une chirurgie est possible": "تقييم ما إذا كانت الجراحة ممكنة",
    "Stades I et II": "المرحلتان الأولى والثانية",
    "Stade III": "المرحلة الثالثة",
    "Stade IV": "المرحلة الرابعة",
    "Votre souffle est évalué avant tout traitement. Les techniques modernes préservent au maximum le poumon sain, et une "
    "kinésithérapie respiratoire aide à récupérer après une chirurgie.":
        "يُقيَّم تنفسك قبل أي علاج. وتحافظ التقنيات الحديثة على الرئة السليمة إلى أقصى حد، ويساعد العلاج الطبيعي التنفسي على "
        "التعافي بعد الجراحة.",
    "Pas avec la radiothérapie stéréotaxique, l'immunothérapie ou la plupart des thérapies ciblées. Certaines "
    "chimiothérapies, oui, de façon temporaire.":
        "لا مع العلاج بالأشعة التجسيمي، أو العلاج المناعي أو أغلب العلاجات الموجّهة. أما بعض أدوية العلاج الكيميائي، فنعم، "
        "بشكل مؤقت.",
    "Oui. Même après le diagnostic, l'arrêt améliore la tolérance et l'efficacité des traitements. Un accompagnement vous "
    "est proposé.":
        "نعم. فحتى بعد التشخيص، يحسّن التوقف تحمّل العلاجات وفعاليتها. وتُقترح عليك مرافقة.",
    "Souvent oui, en adaptant le rythme. De nombreux traitements se prennent à domicile ou en hôpital de jour.":
        "غالبًا نعم، مع تكييف الوتيرة. فكثير من العلاجات تؤخذ في المنزل أو في مستشفى النهار.",
    "Non. Découvert tôt, il peut être guéri. Aux stades avancés, les traitements récents permettent souvent de le "
    "contrôler longtemps.":
        "لا. فإذا اكتُشف مبكرًا، يمكن شفاؤه. وفي المراحل المتقدمة، تتيح العلاجات الحديثة غالبًا السيطرة عليه لمدة طويلة.",
    "Pourquoi attendre les analyses de la tumeur ?": "لماذا انتظار تحاليل الورم؟",
    "Parce qu'elles permettent de savoir si un traitement ciblé, souvent très efficace, est possible. Ce délai fait partie "
    "d'une prise en charge de qualité.":
        "لأنها تتيح معرفة ما إذا كان علاج موجّه، غالبًا فعّال جدًا، ممكنًا. وهذا الأجل جزء من تكفّل جيد.",
    "Une radiothérapie très précise en quelques séances, sans ouverture, qui offre un très bon contrôle des petites tumeurs "
    "quand la chirurgie n'est pas possible.":
        "علاج بالأشعة دقيق جدًا في بضع جلسات، دون فتح جراحي، يوفّر سيطرة جيدة جدًا على الأورام الصغيرة حين لا تكون الجراحة "
        "ممكنة.",
    "Thérapie ciblée ou immunothérapie : comment choisir ?": "علاج موجّه أم علاج مناعي: كيف نختار؟",
    "Le choix dépend du profil de la tumeur : si une anomalie particulière est trouvée, une thérapie ciblée est "
    "privilégiée ; sinon, une immunothérapie est souvent proposée.":
        "يتوقف الاختيار على نمط الورم: إذا وُجد خلل خاص، يُفضَّل العلاج الموجّه؛ وإلا يُقترح غالبًا علاج مناعي.",
    "Quels sont les signes du cancer du poumon ?": "ما علامات سرطان الرئة؟",
    "CBPC": "سرطان الرئة صغير الخلايا",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", POUMON, COURT],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانة الرئة غير صغيرة الخلايا"])})
