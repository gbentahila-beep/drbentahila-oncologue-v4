#!/usr/bin/env python3
"""Page arabe « Cancer du foie » (ar/cancer-foie-casablanca.html).

Usage : python3 scripts/arabe/cancer_foie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (DIGESTIFS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_digestif, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-foie-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الكبد"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: الأسباب، والفحوصات، والعلاجات (الجراحة، والعلاجات الموضعية، والعلاج بالأشعة "
               "التجسيمي). التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_digestif("Cancer du foie", NOM),
    ('<h1 class="pg-h1">Cancer du foie à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du foie à Casablanca : causes, examens et traitements (chirurgie, traitements locaux, '
     "radiothérapie stéréotaxique). Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: الأسباب، والفحوصات، والعلاجات (الجراحة، والعلاجات الموضعية، والعلاج '
     "بالأشعة التجسيمي). التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du foie à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, qui se traite d'autant mieux qu'il est découvert "
     "tôt.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، ويكون علاجه أنجع كلما اكتُشف مبكرًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> Chirurgie, destruction locale de la tumeur, radiothérapie de haute précision "
     "ou greffe pour les formes limitées ; traitements médicaux pour les formes étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة، أو الإتلاف الموضعي للورم، أو العلاج بالأشعة عالي الدقة، أو زراعة "
     "الكبد للأشكال المحدودة؛ والعلاجات الدوائية للأشكال الممتدة.</li>"),
    ("<li><strong>Pourquoi chaque patient est différent ?</strong> Le choix dépend de la taille et du nombre de tumeurs, "
     "mais aussi de l'état du reste du foie.</li>",
     "<li><strong>لماذا يختلف كل مريض عن الآخر؟</strong> يتوقف الاختيار على حجم الأورام وعددها، وأيضًا على حالة بقية "
     "الكبد.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner ou IRM du foie, bilan "
     "sanguin) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (سكانير الكبد أو الرنين المغناطيسي، وتحاليل الدم) بالدار "
     "البيضاء.</li>"),
    ("<li><strong>La tumeur</strong> : sa taille, le nombre de nodules, leur position.</li>",
     "<li><strong>الورم</strong>: حجمه، وعدد العقيدات، وموضعها.</li>"),
    ("<li><strong>Le reste du foie</strong> : s'il fonctionne bien, plus de traitements sont possibles. Le foie a une "
     "capacité unique à se régénérer après une opération, à condition d'être en assez bon état.</li>",
     "<li><strong>بقية الكبد</strong>: إذا كانت تعمل جيدًا، تتاح خيارات علاجية أكثر. وللكبد قدرة فريدة على التجدّد بعد "
     "العملية، شريطة أن يكون في حالة جيدة بما يكفي.</li>"),
    ("<li><strong>La chirurgie</strong> retire la partie du foie atteinte, si le reste du foie le permet.</li>",
     "<li><strong>الجراحة</strong> تستأصل الجزء المصاب من الكبد، إذا سمحت بذلك بقية الكبد.</li>"),
    ("<li><strong>La destruction locale</strong> de la tumeur par la chaleur (radiofréquence, micro-ondes), à travers la "
     "peau, pour les petites tumeurs.</li>",
     "<li><strong>الإتلاف الموضعي</strong> للورم بالحرارة (الترددات الراديوية، والموجات الدقيقة)، عبر الجلد، للأورام "
     "الصغيرة.</li>"),
    ('<li><strong>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a></strong> : des '
     "rayons très précis en quelques séances, quand la chirurgie n'est pas possible.</li>",
     '<li><strong><a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a></strong>: أشعة دقيقة '
     "جدًا في بضع جلسات، حين لا تكون الجراحة ممكنة.</li>"),
    ("<li><strong>La greffe du foie</strong>, dans des situations bien sélectionnées : elle traite à la fois le cancer et "
     "la maladie du foie.</li>",
     "<li><strong>زراعة الكبد</strong>، في حالات مختارة بعناية: فهي تعالج السرطان ومرض الكبد في آن واحد.</li>"),
    ('<p>Le traitement associe le plus souvent une <a href="immunotherapie-casablanca">immunothérapie</a> et une <a '
     'href="therapies-ciblees-casablanca">thérapie ciblée</a>, pour contrôler la maladie le plus longtemps possible.</p>',
     '<p>يجمع العلاج في الغالب بين <a href="immunotherapie-casablanca">العلاج المناعي</a> و<a '
     'href="therapies-ciblees-casablanca">العلاج الموجّه</a>، للسيطرة على المرض أطول مدة ممكنة.</p>'),
    ("<summary><span class=q>Le foie <span class=nw>peut-il</span> repousser après l'opération ?</span></summary>",
     "<summary>هل يمكن أن ينمو الكبد من جديد بعد العملية؟</summary>"),
    ("<summary><span class=q>La radiothérapie du foie <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج بالأشعة للكبد مؤلم؟</summary>"),
    ("<summary><span class=q>Que <span class=nw>puis-je</span> faire pour mon foie ?</span></summary>",
     "<summary>ماذا يمكنني أن أفعل من أجل كبدي؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre hépatologue, votre "
     "chirurgien et votre radiologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الكبد، وجرّاحك، وطبيب الأشعة.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de scanner ou d'IRM du foie (et les images sur CD ou clé USB), "
     "derniers bilans sanguins, compte-rendu de biopsie si elle a été faite.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير سكانير الكبد أو الرنين المغناطيسي (والصور على قرص مدمج أو مفتاح USB)، "
     "وآخر تحاليل الدم، وتقرير الخزعة إن أُجريت.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours une biopsie ?</span></summary>",
     "<summary>هل تلزم الخزعة دائمًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la radiothérapie stéréotaxique du foie ?</span></summary>",
     "<summary>ما هو العلاج بالأشعة التجسيمي للكبد؟</summary>"),
    ("<summary><span class=q>Une greffe <span class=nw>est-elle</span> possible ?</span></summary>",
     "<summary>هل زراعة الكبد ممكنة؟</summary>"),
    ("<summary><span class=q>Le cancer du foie <span class=nw>est-il</span> lié à l'hépatite ?</span></summary>",
     "<summary>هل سرطان الكبد مرتبط بالتهاب الكبد الفيروسي؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EASL — Clinical Practice Guidelines on the Management of Hepatocellular Carcinoma.</strong> Ce que ça "
     "change : encadre les indications de chaque traitement (résection, ablation, embolisation, SBRT, greffe, systémique) "
     "selon la classification BCLC et la fonction hépatique.</li>",
     "<li><strong>الجمعية الأوروبية لدراسة الكبد (EASL): إرشادات الممارسة السريرية للتكفّل بسرطانة الخلايا "
     "الكبدية.</strong> ما الذي تغيّره: تؤطّر دواعي كل علاج (الاستئصال، والإتلاف الموضعي، والانصمام، والعلاج بالأشعة "
     "التجسيمي، والزراعة، والعلاج الجهازي) حسب تصنيف برشلونة (BCLC) ووظيفة الكبد.</li>"),
    ("<li><strong>ESMO — Hepatocellular Carcinoma Clinical Practice Guidelines.</strong> Ce que ça change : actualise les "
     "indications du traitement systémique (immunothérapie + thérapie ciblée) en première ligne.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطانة الخلايا الكبدية.</strong> ما "
     "الذي تغيّره: تحيّن دواعي العلاج الجهازي (العلاج المناعي مع العلاج الموجّه) في الخط الأول.</li>"),
    ("<li><strong>NCCN — Hepatobiliary Cancers Guidelines.</strong> Ce que ça change : structure la démarche "
     "multidisciplinaire et la place de la radiothérapie stéréotaxique SBRT pour les tumeurs non opérables.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الكبد والقنوات الصفراوية.</strong> ما الذي "
     "تغيّره: تنظّم المقاربة متعددة التخصصات ومكانة العلاج بالأشعة التجسيمي (SBRT) للأورام غير القابلة للجراحة.</li>"),
    ("<li><strong>EASL — Clinical Practice Guidelines on Intrahepatic Cholangiocarcinoma.</strong> Ce que ça change : "
     "encadre la stratégie spécifique du cholangiocarcinome intrahépatique et la place des thérapies ciblées selon le "
     "profil moléculaire.</li>",
     "<li><strong>الجمعية الأوروبية لدراسة الكبد (EASL): إرشادات الممارسة السريرية لسرطانة القنوات الصفراوية داخل "
     "الكبد.</strong> ما الذي تغيّره: تؤطّر الاستراتيجية الخاصة بسرطانة القنوات الصفراوية داخل الكبد ومكانة العلاجات "
     "الموجّهة حسب النمط الجزيئي.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Digestive System (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (carcinome hépatocellulaire, cholangiocarcinome) intégrée dans votre "
     "compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز الهضمي (الطبعة الخامسة).</strong> ما الذي تغيّره: "
     "توحّد المصطلحات التشريحية المرضية (سرطانة الخلايا الكبدية، وسرطانة القنوات الصفراوية) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du foie": f"فهم {NOM}",
    "Le cancer qui naît dans le foie (cancer « primitif ») est différent des métastases au foie, qui viennent d'un autre "
    "cancer. Cette page concerne le cancer primitif du foie.":
        "السرطان الذي ينشأ في الكبد (السرطان «الأولي») يختلف عن نقائل الكبد، التي تأتي من سرطان آخر. وتتعلق هذه الصفحة "
        "بسرطان الكبد الأولي.",
    "Un cancer souvent lié à une maladie du foie": "سرطان مرتبط غالبًا بمرض في الكبد",
    "Le plus fréquent se développe sur un foie déjà abîmé : hépatite B ou C chronique, cirrhose liée à l'alcool, ou "
    "surcharge du foie en graisse. Les personnes ayant une maladie chronique du foie doivent donc avoir une échographie de "
    "surveillance régulière.":
        "النوع الأكثر شيوعًا يتطور على كبد متضرر أصلًا: التهاب الكبد الفيروسي B أو C المزمن، أو تشمّع الكبد المرتبط "
        "بالكحول، أو تراكم الدهون في الكبد. لذلك يجب على المصابين بمرض مزمن في الكبد إجراء فحص بالصدى للمراقبة بانتظام.",
    "Deux éléments guident le traitement": "عنصران يوجّهان العلاج",
    "Échographie du foie": "الفحص بالصدى للكبد",
    "Repérer une lésion, surveiller un foie malade": "اكتشاف آفة، ومراقبة كبد مريض",
    "Scanner ou IRM du foie": "سكانير الكبد أو الرنين المغناطيسي",
    "Caractériser la lésion, souvent suffisant pour poser le diagnostic": "تحديد طبيعة الآفة، وغالبًا ما يكفي للتشخيص",
    "Prise de sang (alpha-fœtoprotéine, bilan du foie)": "تحليل الدم (ألفا فيتوبروتين، ووظائف الكبد)",
    "Aider au diagnostic et évaluer le fonctionnement du foie": "المساعدة على التشخيص وتقييم عمل الكبد",
    "Biopsie": "الخزعة",
    "Pas toujours nécessaire ; utile en cas de doute": "ليست ضرورية دائمًا؛ مفيدة في حالة الشك",
    "Quand la tumeur est limitée": "حين يكون الورم محدودًا",
    "Quand il y a plusieurs tumeurs dans le foie": "حين توجد عدة أورام في الكبد",
    "Des traitements injectés directement dans les artères du foie, par un radiologue, permettent de traiter les tumeurs "
    "de l'intérieur. La radiothérapie peut aussi être utilisée.":
        "تتيح علاجات يحقنها طبيب الأشعة مباشرة في شرايين الكبد معالجة الأورام من الداخل. ويمكن أيضًا استعمال العلاج "
        "بالأشعة.",
    "Oui, le foie a une capacité unique de régénération, à condition que la partie restante soit en assez bon état. C'est "
    "pourquoi le fonctionnement du foie est évalué avant toute décision.":
        "نعم، للكبد قدرة فريدة على التجدّد، شريطة أن يكون الجزء المتبقي في حالة جيدة بما يكفي. لهذا يُقيَّم عمل الكبد قبل "
        "أي قرار.",
    "Non. Les séances sont courtes et indolores. Une fatigue passagère ou des nausées sont possibles.":
        "لا. فالجلسات قصيرة وغير مؤلمة. وقد يحدث تعب عابر أو غثيان.",
    "Arrêter complètement l'alcool, traiter une hépatite B ou C, et suivre une alimentation équilibrée. Ces mesures "
    "améliorent aussi la tolérance des traitements.":
        "التوقف التام عن الكحول، وعلاج التهاب الكبد الفيروسي B أو C، واتباع تغذية متوازنة. وتحسّن هذه التدابير أيضًا "
        "تحمّل العلاجات.",
    "Souvent oui, en adaptant le rythme. La fatigue dépend du traitement et de l'état du foie.":
        "غالبًا نعم، مع تكييف الوتيرة. ويتوقف التعب على العلاج وعلى حالة الكبد.",
    "Quels sont les signes du cancer du foie ?": "ما علامات سرطان الكبد؟",
    "Il est souvent silencieux au début. Plus tard peuvent apparaître une douleur sous les côtes à droite, une perte de "
    "poids, une fatigue, une jaunisse ou un ventre gonflé. D'où l'intérêt d'une surveillance en cas de maladie du foie.":
        "غالبًا ما يكون صامتًا في البداية. وقد تظهر لاحقًا آلام تحت الأضلاع على اليمين، وفقدان الوزن، والتعب، واليرقان "
        "أو انتفاخ البطن. ومن هنا أهمية المراقبة في حالة مرض الكبد.",
    "Non. Chez une personne atteinte de cirrhose, l'aspect au scanner ou à l'IRM suffit souvent à poser le diagnostic. La "
    "biopsie est réalisée en cas de doute.":
        "لا. لدى الشخص المصاب بتشمّع الكبد، يكفي غالبًا مظهر الآفة في السكانير أو الرنين المغناطيسي للتشخيص. وتُجرى "
        "الخزعة في حالة الشك.",
    "C'est une radiothérapie très précise, en quelques séances, qui traite la tumeur en épargnant le foie sain. Elle est "
    "utile quand la chirurgie n'est pas possible.":
        "هو علاج بالأشعة دقيق جدًا، في بضع جلسات، يعالج الورم مع تجنيب الكبد السليم. وهو مفيد حين لا تكون الجراحة ممكنة.",
    "Oui, dans certains cas bien sélectionnés, selon la taille et le nombre de tumeurs. L'évaluation se fait dans un centre "
    "de transplantation.":
        "نعم، في بعض الحالات المختارة بعناية، حسب حجم الأورام وعددها. ويُجرى التقييم في مركز لزراعة الأعضاء.",
    "Souvent, oui. L'hépatite B ou C chronique, comme la cirrhose liée à l'alcool, augmente le risque. La vaccination contre "
    "l'hépatite B et le traitement des hépatites le réduisent.":
        "غالبًا، نعم. فالتهاب الكبد الفيروسي B أو C المزمن، وكذلك تشمّع الكبد المرتبط بالكحول، يزيدان الخطر. ويقلّله "
        "التلقيح ضد التهاب الكبد B وعلاج التهابات الكبد.",
    "cirrhose": "تشمّع الكبد",
    "maladie chronique avec cicatrisation du foie qui altère sa fonction": "مرض مزمن يُحدث تندّبًا في الكبد يُضعف وظيفته",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانة الخلايا الكبدية", "سرطانة القنوات الصفراوية داخل الكبد"],
             possibleTreatment=["جراحة استئصال جزء من الكبد", "زراعة الكبد",
                                "الإتلاف الموضعي عبر الجلد (الترددات الراديوية أو الموجات الدقيقة)",
                                "الانصمام الكيميائي للكبد (TACE)", "الانصمام الإشعاعي (SIRT)",
                                "العلاج بالأشعة التجسيمي (SBRT)", "العلاج الجهازي (علاج مناعي مع علاج موجّه)",
                                "الرعاية الداعمة الخاصة بأورام الكبد"],
             typicalTest=["الفحص بالصدى للبطن", "سكانير البطن ثلاثي المراحل", "الرنين المغناطيسي للكبد",
                          "ألفا فيتوبروتين", "تقييم Child-Pugh", "الفحوصات المصلية لالتهاب الكبد الفيروسي (B، C)"])})
