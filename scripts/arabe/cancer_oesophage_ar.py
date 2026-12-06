#!/usr/bin/env python3
"""Page arabe « Cancer de l'œsophage » (ar/cancer-oesophage-casablanca.html).

Usage : python3 scripts/arabe/cancer_oesophage_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (DIGESTIFS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_digestif, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-oesophage-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المريء"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والعلاجات (العلاج بالأشعة، والعلاج الكيميائي، والجراحة) "
               "والتغذية. التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_digestif("Cancer de l'œsophage", NOM),
    ('<h1 class="pg-h1">Cancer de l\'œsophage à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de l\'œsophage à Casablanca : signes, examens, traitements (radiothérapie, chimiothérapie, '
     "chirurgie) et nutrition. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والعلاجات (العلاج بالأشعة، والعلاج الكيميائي، '
     "والجراحة) والتغذية. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de l\'œsophage à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, qui se soigne d'autant mieux qu'il est découvert "
     "tôt.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، ويكون علاجه أنجع كلما اكتُشف مبكرًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> Le plus souvent une radiothérapie associée à une chimiothérapie, suivie ou "
     "non d'une chirurgie selon la position de la tumeur et votre état de santé.</li>",
     "<li><strong>ما العلاجات؟</strong> في الغالب علاج بالأشعة مقرون بعلاج كيميائي، تليه جراحة أحيانًا، حسب موضع الورم "
     "وحالتك الصحية.</li>"),
    ("<li><strong>Pourrai-je manger ?</strong> La nutrition est une priorité dès le début : des solutions existent pour "
     "garder un apport suffisant pendant le traitement.</li>",
     "<li><strong>هل سأتمكن من الأكل؟</strong> التغذية أولوية منذ البداية: توجد حلول للحفاظ على مدخول كافٍ طوال "
     "العلاج.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (endoscopie, biopsies, scanner) "
     "à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (التنظير، والخزعات، والسكانير) بالدار البيضاء.</li>"),
    ("<p>L'œsophage est le tube qui conduit les aliments de la bouche à l'estomac. Le premier signe du cancer de l'œsophage "
     "est souvent une <strong>gêne pour avaler</strong>, d'abord les aliments solides, puis parfois les liquides. Il est "
     "favorisé par le tabac, l'alcool et un reflux ancien.</p>",
     "<p>المريء هو الأنبوب الذي ينقل الطعام من الفم إلى المعدة. وكثيرًا ما تكون العلامة الأولى لسرطان المريء "
     "<strong>صعوبةً في البلع</strong>، للأطعمة الصلبة أولًا، ثم أحيانًا للسوائل. ويُسهم في ظهوره التدخين، والكحول، "
     "والارتجاع المعدي المريئي القديم.</p>"),
    ('<p>Le traitement associe le plus souvent une <a href="radiotherapie-externe-casablanca">radiothérapie</a> et une <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a> données en même temps, pendant quelques semaines.</p>',
     '<p>يجمع العلاج في الغالب بين <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> و<a '
     'href="chimiotherapie-casablanca">العلاج الكيميائي</a> في الوقت نفسه، لبضعة أسابيع.</p>'),
    ("<li>Pour les tumeurs de la partie haute, ce traitement est souvent <strong>suffisant seul</strong>, sans "
     "chirurgie.</li>",
     "<li>بالنسبة لأورام الجزء العلوي، يكون هذا العلاج غالبًا <strong>كافيًا وحده</strong>، دون جراحة.</li>"),
    ("<li>Pour les tumeurs de la partie moyenne ou basse, il est souvent suivi d'une <strong>chirurgie</strong> qui retire "
     'l\'œsophage. Après l\'opération, une <a href="immunotherapie-casablanca">immunothérapie</a> peut être proposée dans '
     "certains cas.</li>",
     "<li>بالنسبة لأورام الجزء الأوسط أو السفلي، تليه غالبًا <strong>جراحة</strong> تستأصل المريء. وبعد العملية، يمكن "
     'اقتراح <a href="immunotherapie-casablanca">علاج مناعي</a> في بعض الحالات.</li>'),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à manger ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة الأكل؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> mal en avalant ?</span></summary>",
     "<summary>هل يُسبّب العلاج بالأشعة ألمًا عند البلع؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer et de boire de l'alcool ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين وشرب الكحول؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gastro-entérologue, "
     "votre chirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الجهاز الهضمي، وجرّاحك، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus d'endoscopie et de biopsie, scanner ou TEP-scanner sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير التنظير والخزعة، والسكانير أو التصوير المقطعي بالإصدار البوزيتروني "
     "على قرص مدمج أو مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours opérer ?</span></summary>",
     "<summary>هل يجب إجراء الجراحة دائمًا؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Oesophageal Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre les "
     "indications de la radio-chimiothérapie selon la localisation et le type histologique.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان المريء.</strong> ما الذي "
     "تغيّره: تؤطّر دواعي العلاج الإشعاعي الكيميائي حسب موضع الورم ونوعه النسيجي.</li>"),
    ("<li><strong>NCCN — Esophageal and Esophagogastric Junction Cancers Guidelines.</strong> Ce que ça change : actualise "
     "les schémas de chimiothérapie et la place de l'immunothérapie selon les indications validées.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات المريء والملتقى المريئي المعدي.</strong> ما "
     "الذي تغيّره: تحيّن بروتوكولات العلاج الكيميائي ومكانة العلاج المناعي حسب الدواعي المعتمدة.</li>"),
    ("<li><strong>ESTRO — Recommendations on target volume delineation for oesophageal cancer.</strong> Ce que ça change : "
     "encadre les volumes cibles et les contraintes dosimétriques pour les organes à risque (cœur, poumons, moelle), et "
     "l'optimisation IMRT/VMAT.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول تحديد الأحجام المستهدفة لسرطان "
     "المريء.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة وحدود الجرعة للأعضاء المعرّضة للخطر (القلب، والرئتان، "
     "والنخاع الشوكي)، وتحسين تقنيات العلاج بالأشعة المعدَّلة الشدة (<bdi>IMRT/VMAT</bdi>).</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Digestive System (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (carcinome épidermoïde, adénocarcinome, leurs variantes) intégrée "
     "dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز الهضمي (الطبعة الخامسة).</strong> ما الذي تغيّره: "
     "توحّد المصطلحات التشريحية المرضية (السرطانة الحرشفية، والسرطانة الغدية، وأشكالهما) المدرجة في تقريرك.</li>"),
    ("<li><strong>ASPEN / ESPEN — Recommandations nutritionnelles en oncologie digestive.</strong> Ce que ça change : "
     "encadre l'évaluation et le soutien nutritionnel (suppléments oraux, jéjunostomie) qui est un pilier du parcours.</li>",
     "<li><strong>الجمعيتان الأمريكية والأوروبية للتغذية السريرية (<span class=nw><bdi>ASPEN / ESPEN</bdi></span>): توصيات التغذية في أورام "
     "الجهاز الهضمي.</strong> ما الذي تغيّره: تؤطّر التقييم والدعم الغذائي (المكمّلات الفموية، وفغر الصائم للتغذية)، "
     "وهو ركيزة من ركائز المسار العلاجي.</li>"),
]

D = {
    "Comprendre le cancer de l'œsophage": f"فهم {NOM}",
    "La position de la tumeur compte": "موضع الورم مهمّ",
    "Selon que la tumeur se trouve dans la partie haute, moyenne ou basse de l'œsophage, le traitement n'est pas le même. "
    "Les tumeurs hautes sont plutôt traitées sans chirurgie ; les tumeurs basses sont plus souvent opérées après un premier "
    "traitement.":
        "يختلف العلاج حسب وجود الورم في الجزء العلوي أو الأوسط أو السفلي من المريء. فالأورام العلوية تُعالَج في الغالب "
        "دون جراحة؛ أما الأورام السفلية فتُعالَج بالجراحة في الغالب بعد علاج أولي.",
    "L'état nutritionnel": "الحالة الغذائية",
    "La difficulté à avaler entraîne souvent une perte de poids. Préserver la nutrition est essentiel pour bien supporter "
    "les traitements.":
        "كثيرًا ما تؤدي صعوبة البلع إلى فقدان الوزن. والحفاظ على التغذية أساسي لتحمّل العلاجات جيدًا.",
    "Endoscopie et biopsies": "التنظير والخزعات",
    "Voir la tumeur, la prélever et confirmer le cancer": "رؤية الورم وأخذ عيّنة منه وتأكيد السرطان",
    "Scanner ou TEP-scanner": "السكانير أو التصوير المقطعي بالإصدار البوزيتروني",
    "Préciser l'étendue de la maladie": "تحديد امتداد المرض",
    "Écho-endoscopie": "التنظير بالصدى",
    "Mesurer la profondeur de la tumeur et l'atteinte des ganglions voisins":
        "قياس عمق الورم وإصابة العقد اللمفاوية المجاورة",
    "Bilan nutritionnel": "التقييم الغذائي",
    "Évaluer la perte de poids et adapter l'alimentation": "تقييم فقدان الوزن وتكييف التغذية",
    "Les formes très débutantes": "الأشكال المبكرة جدًا",
    "Une tumeur très superficielle peut parfois être retirée pendant une endoscopie, sans opération classique.":
        "يمكن أحيانًا استئصال ورم سطحي جدًا خلال التنظير، دون عملية جراحية تقليدية.",
    "Les formes plus étendues": "الأشكال الأكثر امتدادًا",
    "Les traitements médicaux visent à contrôler la maladie. La radiothérapie ou la pose d'une prothèse peuvent soulager "
    "la gêne pour avaler.":
        "تهدف العلاجات الدوائية إلى السيطرة على المرض. ويمكن للعلاج بالأشعة أو تركيب دعامة أن يخفّفا صعوبة البلع.",
    "Des solutions existent pour garder un apport suffisant : alimentation adaptée, compléments nutritionnels, et parfois "
    "une petite sonde d'alimentation temporaire. L'important est d'éviter de perdre du poids.":
        "توجد حلول للحفاظ على مدخول كافٍ: تغذية ملائمة، ومكمّلات غذائية، وأحيانًا أنبوب تغذية صغير مؤقت. والمهم هو "
        "تجنّب فقدان الوزن.",
    "En cours de traitement, l'œsophage peut s'irriter et rendre la déglutition douloureuse. Des médicaments et une "
    "alimentation adaptée (mixée, tiède) soulagent cette gêne passagère.":
        "خلال العلاج، قد يتهيّج المريء فيصبح البلع مؤلمًا. وتخفّف الأدوية والتغذية الملائمة (مهروسة، فاترة) هذا "
        "الانزعاج العابر.",
    "Oui. L'arrêt améliore la tolérance et l'efficacité des traitements. Un accompagnement peut vous être proposé.":
        "نعم. فالتوقف يحسّن تحمّل العلاجات وفعاليتها. ويمكن أن تُقترح عليك مرافقة.",
    "Non avec la radiothérapie du thorax. La chimiothérapie utilisée avec la radiothérapie les fait rarement tomber.":
        "لا مع العلاج بالأشعة للصدر. ونادرًا ما يُسقط العلاج الكيميائي المستعمل مع العلاج بالأشعة الشعر.",
    "Quels sont les signes du cancer de l'œsophage ?": "ما علامات سرطان المريء؟",
    "Une gêne ou une douleur pour avaler, une sensation de blocage des aliments, une perte de poids, parfois une toux ou une "
    "voix enrouée. Ces signes doivent faire consulter rapidement.":
        "صعوبة أو ألم عند البلع، وإحساس بانحباس الطعام، وفقدان الوزن، وأحيانًا سعال أو بحّة في الصوت. وتستوجب هذه "
        "العلامات الاستشارة بسرعة.",
    "Non. Pour les tumeurs de la partie haute de l'œsophage, la radiothérapie associée à la chimiothérapie est souvent le "
    "traitement complet, sans chirurgie.":
        "لا. بالنسبة لأورام الجزء العلوي من المريء، يكون العلاج بالأشعة المقرون بالعلاج الكيميائي غالبًا العلاج الكامل، "
        "دون جراحة.",
    "Combien de temps dure la radiothérapie ?": "كم يدوم العلاج بالأشعة؟",
    "Généralement 5 à 6 semaines, avec des séances du lundi au vendredi, associées à une chimiothérapie.":
        "عادة من 5 إلى 6 أسابيع، بجلسات من الاثنين إلى الجمعة، مقرونة بعلاج كيميائي.",
    "Quelles sont les causes ?": "ما الأسباب؟",
    "Surtout le tabac et l'alcool pour certaines formes, le reflux ancien et le surpoids pour d'autres.":
        "خاصة التدخين والكحول بالنسبة لبعض الأشكال، والارتجاع القديم والوزن الزائد بالنسبة لأشكال أخرى.",
    "Comment garder du poids pendant le traitement ?": "كيف أحافظ على وزني خلال العلاج؟",
    "Par une alimentation enrichie et fractionnée, des compléments nutritionnels, et si besoin une sonde d'alimentation "
    "temporaire. Un suivi diététique est proposé dès le début.":
        "بتغذية غنية ومتفرقة، ومكمّلات غذائية، وعند الحاجة أنبوب تغذية مؤقت. وتُقترح متابعة غذائية منذ البداية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحرشفية للمريء", "السرطانة الغدية للمريء"],
             possibleTreatment=["جراحة استئصال المريء", "العلاج بالأشعة المعدَّل الشدة للصدر (IMRT/VMAT)",
                                "العلاج الإشعاعي الكيميائي قبل الجراحة (المُمهِّد)",
                                "العلاج الإشعاعي الكيميائي الحصري (دون جراحة)",
                                "العلاج الكيميائي في المرحلة النقيلية", "العلاج المناعي",
                                "الرعاية الداعمة والدعم الغذائي"],
             typicalTest=["التنظير العلوي مع الخزعات", "سكانير الصدر والبطن",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG)", "التنظير بالصدى للمريء", "التقييم الغذائي",
                          "تقييم القلب والرئتين قبل الجراحة"])})
