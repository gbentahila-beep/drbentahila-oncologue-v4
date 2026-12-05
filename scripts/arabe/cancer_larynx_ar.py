#!/usr/bin/env python3
"""Page arabe « Cancer du larynx » (ar/cancer-larynx-casablanca.html).

Usage : python3 scripts/arabe/cancer_larynx_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ORL, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_orl, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-larynx-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الحنجرة"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: بحّة الصوت، والفحوصات، والعلاج بالأشعة، والجراحة والحفاظ على الصوت. التكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_orl("Cancer du larynx", NOM),
    ('<h1 class="pg-h1">Cancer du larynx à Casablanca : guide patient, préservation de la voix et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى، والحفاظ على الصوت وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du larynx à Casablanca : voix enrouée, examens, radiothérapie, chirurgie et préservation de '
     "la voix. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: بحّة الصوت، والفحوصات، والعلاج بالأشعة، والجراحة والحفاظ على الصوت. '
     "التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du larynx à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Découvert tôt, notamment grâce à une voix enrouée, il se guérit très bien en "
     "préservant la voix.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، خاصة بفضل بحّة الصوت، يُشفى بشكل جيد جدًا مع الحفاظ على "
     "الصوت.</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie ou une chirurgie par les voies naturelles pour les formes "
     "débutantes ; radiothérapie et chimiothérapie associées, ou chirurgie, pour les formes plus étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج بالأشعة أو جراحة عبر المسالك الطبيعية للأشكال المبكرة؛ والعلاج بالأشعة "
     "مقرونًا بالعلاج الكيميائي، أو الجراحة، للأشكال الأكثر امتدادًا.</li>"),
    ("<li><strong>Vais-je perdre ma voix ?</strong> Préserver la voix est un objectif central. Le retrait complet du larynx "
     "n'est nécessaire que dans certains cas.</li>",
     "<li><strong>هل سأفقد صوتي؟</strong> الحفاظ على الصوت هدف محوري. ولا يكون الاستئصال الكامل للحنجرة ضروريًا إلا في "
     "بعض الحالات.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (examen ORL, biopsie, scanner) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (فحص الأنف والأذن والحنجرة، والخزعة، والسكانير) بالدار "
     "البيضاء.</li>"),
    ("<p>Une <strong>voix enrouée qui dure plus de trois semaines</strong>, surtout chez un fumeur, doit faire consulter un "
     "ORL. Selon la partie du larynx touchée, d'autres signes peuvent apparaître : gêne pour avaler, sensation de corps "
     "étranger, douleur d'oreille, ganglion dans le cou, ou difficulté à respirer.</p>",
     "<p><strong>بحّة في الصوت تدوم أكثر من ثلاثة أسابيع</strong>، خاصة لدى المدخّن، تستوجب استشارة طبيب الأنف والأذن "
     "والحنجرة. وحسب الجزء المصاب من الحنجرة، قد تظهر علامات أخرى: صعوبة في البلع، أو إحساس بجسم غريب، أو ألم في الأذن، "
     "أو عقدة لمفاوية في العنق، أو صعوبة في التنفس.</p>"),
    ('<li>une <a href="radiotherapie-externe-casablanca">radiothérapie</a> seule, en séances quotidiennes pendant quelques '
     "semaines ;</li>",
     '<li><a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> وحده، في جلسات يومية لبضعة أسابيع؛</li>'),
    ('<p>Le traitement associe le plus souvent une radiothérapie et une <a href="chimiotherapie-casablanca">chimiothérapie'
     "</a>, avec l'objectif de conserver le larynx. Quand la tumeur est très étendue ou en cas de récidive, une chirurgie qui "
     "retire le larynx peut être nécessaire, souvent suivie d'une radiothérapie.</p>",
     '<p>يجمع العلاج في الغالب بين العلاج بالأشعة و<a href="chimiotherapie-casablanca">العلاج الكيميائي</a>، بهدف الحفاظ '
     "على الحنجرة. وحين يكون الورم ممتدًا جدًا أو في حالة الانتكاس، قد تكون جراحة تستأصل الحنجرة ضرورية، يليها غالبًا "
     "علاج بالأشعة.</p>"),
    ('<p>Les traitements médicaux, dont l\'<a href="immunotherapie-casablanca">immunothérapie</a>, visent à contrôler la '
     "maladie et à préserver la qualité de vie.</p>",
     '<p>تهدف العلاجات الدوائية، ومنها <a href="immunotherapie-casablanca">العلاج المناعي</a>، إلى السيطرة على المرض '
     "والحفاظ على جودة الحياة.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre ma voix ?</span></summary>",
     "<summary>هل سأفقد صوتي؟</summary>"),
    ("<summary><span class=q>La radiothérapie de la gorge <span class=nw>est-elle</span> difficile ?</span></summary>",
     "<summary>هل العلاج بالأشعة للحلق صعب؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien ORL, votre "
     "orthophoniste et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأنف والأذن والحنجرة، وأخصائي النطق، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> garder sa voix ?</span></summary>",
     "<summary>هل يمكن الحفاظ على الصوت؟</summary>"),
    ("<summary><span class=q>Le cancer du larynx <span class=nw>peut-il</span> être évité ?</span></summary>",
     "<summary>هل يمكن تجنّب سرطان الحنجرة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Squamous Cell Carcinoma of the Head and Neck Clinical Practice Guidelines.</strong> Ce que ça "
     "change : encadre la radio-chimiothérapie concomitante en préservation laryngée et les indications de la laryngectomie "
     "totale.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للسرطانة الحرشفية للرأس والعنق."
     "</strong> ما الذي تغيّره: تؤطّر العلاج الإشعاعي الكيميائي المتزامن للحفاظ على الحنجرة ودواعي الاستئصال الكلي "
     "للحنجرة.</li>"),
    ("<li><strong>NCCN — Head and Neck Cancers Guidelines.</strong> Ce que ça change : actualise les critères de haut risque "
     "post-opératoires (marges atteintes, rupture capsulaire) imposant la radio-chimiothérapie adjuvante, et les "
     "indications de l'immunothérapie en situation avancée.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الرأس والعنق.</strong> ما الذي تغيّره: تحيّن "
     "معايير الخطر المرتفع بعد الجراحة (هوامش مصابة، وتمزّق محفظة العقدة) التي تفرض العلاج الإشعاعي الكيميائي المساعد، "
     "ودواعي العلاج المناعي في المرحلة المتقدمة.</li>"),
    ("<li><strong>ASCO — Recommendations on larynx preservation.</strong> Ce que ça change : précise les indications et "
     "critères de sélection pour les protocoles de préservation laryngée, et la place du rattrapage chirurgical.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول الحفاظ على الحنجرة.</strong> ما الذي تغيّره: "
     "تحدّد دواعي بروتوكولات الحفاظ على الحنجرة ومعايير اختيار المرضى لها، ومكانة الجراحة الاستدراكية.</li>"),
    ("<li><strong>ESTRO — ACROP guidelines on target volume delineation for laryngeal cancers.</strong> Ce que ça change : "
     "encadre les volumes cibles selon le sous-site (glotte, sus-glotte, sous-glotte) et les contraintes dosimétriques pour "
     "les organes à risque.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): إرشادات تحديد الأحجام المستهدفة "
     "لسرطانات الحنجرة.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة حسب الموضع (المزمار، وفوق المزمار، وتحت "
     "المزمار) وحدود الجرعة للأعضاء المعرّضة للخطر.</li>"),
    ("<li><strong>OMS / WHO Classification of Head and Neck Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique intégrée dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرأس والعنق (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du larynx": f"فهم {NOM}",
    "Le larynx est l'organe de la voix, situé dans la gorge, au-dessus de la trachée. Il contient les cordes vocales et "
    "protège les voies respiratoires quand on avale.":
        "الحنجرة هي عضو الصوت، وتقع في الحلق، فوق القصبة الهوائية. وتحتوي على الحبال الصوتية وتحمي المسالك التنفسية عند "
        "البلع.",
    "Les causes": "الأسباب",
    "Le tabac et l'alcool sont de loin les principaux facteurs de risque.":
        "التدخين والكحول هما إلى حد بعيد أهم عوامل الخطر.",
    "Le signe qui doit alerter": "العلامة التي يجب أن تُنبّه",
    "Quand la tumeur touche les cordes vocales, elle est souvent découverte tôt, car la voix change rapidement.":
        "حين يصيب الورم الحبال الصوتية، يُكتشف غالبًا مبكرًا، لأن الصوت يتغيّر بسرعة.",
    "Examen ORL avec une petite caméra (laryngoscopie)": "فحص الأنف والأذن والحنجرة بكاميرا صغيرة (تنظير الحنجرة)",
    "Voir la tumeur et la mobilité des cordes vocales": "رؤية الورم وحركة الحبال الصوتية",
    "Endoscopie sous anesthésie et biopsie": "التنظير تحت التخدير والخزعة",
    "Mesurer précisément la tumeur et confirmer le cancer": "قياس الورم بدقة وتأكيد السرطان",
    "Scanner ou IRM du cou": "سكانير العنق أو الرنين المغناطيسي",
    "Voir l'étendue de la tumeur et l'atteinte des ganglions": "رؤية امتداد الورم وإصابة العقد اللمفاوية",
    "Scanner du thorax ou TEP-scanner": "سكانير الصدر أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte ailleurs": "التحقق من عدم وجود إصابة في مكان آخر",
    "Quand le cancer est débutant": "حين يكون السرطان في بدايته",
    "Deux options d'efficacité comparable, qui préservent la voix :": "خياران بفعالية متقاربة، يحافظان على الصوت:",
    "une chirurgie au laser par la bouche, sans cicatrice sur le cou.": "جراحة بالليزر عبر الفم، دون ندبة على العنق.",
    "Le choix dépend de la position de la tumeur, de la qualité de voix attendue et de votre préférence.":
        "يتوقف الاختيار على موضع الورم، وجودة الصوت المنتظرة، وتفضيلك.",
    "Quand le cancer est plus étendu": "حين يكون السرطان أكثر امتدادًا",
    "Quand le cancer s'est étendu à distance": "حين يكون السرطان قد انتشر إلى أماكن بعيدة",
    "Pour les formes débutantes, la voix est préservée, parfois légèrement modifiée. Pour les formes plus étendues, la "
    "radiothérapie associée à la chimiothérapie permet souvent de conserver le larynx.":
        "بالنسبة للأشكال المبكرة، يُحفظ الصوت، مع تغيّر طفيف أحيانًا. وبالنسبة للأشكال الأكثر امتدادًا، يتيح العلاج بالأشعة "
        "المقرون بالعلاج الكيميائي غالبًا الحفاظ على الحنجرة.",
    "Et si le larynx doit être retiré ?": "وإذا وجب استئصال الحنجرة؟",
    "On respire alors par une ouverture à la base du cou. Des solutions permettent de retrouver une voix (prothèse vocale, "
    "rééducation). Un orthophoniste et une équipe spécialisée vous accompagnent.":
        "يتم التنفس حينها عبر فتحة في أسفل العنق. وتوجد حلول تتيح استعادة الصوت (صمام صوتي، وإعادة التأهيل). ويرافقك "
        "أخصائي نطق وفريق متخصص.",
    "Elle peut provoquer en cours de traitement une irritation de la gorge, une gêne pour avaler et une sécheresse de la "
    "bouche. Ces effets sont traités et diminuent après la fin du traitement.":
        "قد يُسبّب خلال العلاج تهيّجًا في الحلق، وصعوبة في البلع، وجفافًا في الفم. وتُعالَج هذه الآثار وتتراجع بعد نهاية "
        "العلاج.",
    "Oui. L'arrêt du tabac et de l'alcool améliore l'efficacité du traitement et réduit le risque d'un nouveau cancer. Un "
    "accompagnement vous est proposé.":
        "نعم. فالتوقف عن التدخين والكحول يحسّن فعالية العلاج ويقلّل خطر ظهور سرطان جديد. وتُقترح عليك مرافقة.",
    "Quels sont les premiers signes du cancer du larynx ?": "ما العلامات الأولى لسرطان الحنجرة؟",
    "Le plus fréquent est une voix enrouée qui dure plus de trois semaines. Une gêne pour avaler, une douleur d'oreille ou "
    "un ganglion dans le cou doivent aussi faire consulter un ORL.":
        "الأكثر شيوعًا هو بحّة في الصوت تدوم أكثر من ثلاثة أسابيع. كما أن صعوبة البلع، أو ألم الأذن أو عقدة لمفاوية في "
        "العنق تستوجب أيضًا استشارة طبيب الأنف والأذن والحنجرة.",
    "Oui, dans la grande majorité des formes débutantes. Pour les formes plus étendues, l'association radiothérapie et "
    "chimiothérapie permet souvent de conserver le larynx.":
        "نعم، في أغلب الأشكال المبكرة. وبالنسبة للأشكال الأكثر امتدادًا، يتيح الجمع بين العلاج بالأشعة والعلاج الكيميائي "
        "غالبًا الحفاظ على الحنجرة.",
    "Radiothérapie ou laser pour une forme débutante ?": "العلاج بالأشعة أم الليزر لشكل مبكر؟",
    "Les deux ont une efficacité comparable. Le choix se fait selon la position de la tumeur, la qualité de voix attendue "
    "et votre préférence.":
        "لكليهما فعالية متقاربة. ويتم الاختيار حسب موضع الورم، وجودة الصوت المنتظرة، وتفضيلك.",
    "Combien de temps dure la radiothérapie ?": "كم يدوم العلاج بالأشعة؟",
    "De quelques semaines pour une forme débutante à environ 7 semaines quand elle est associée à une chimiothérapie.":
        "من بضعة أسابيع لشكل مبكر إلى نحو 7 أسابيع حين يُقرن بعلاج كيميائي.",
    "En grande partie : il est surtout lié au tabac et à l'alcool. L'arrêt réduit fortement le risque.":
        "إلى حد كبير: فهو مرتبط خاصة بالتدخين والكحول. والتوقف عنهما يقلّل الخطر بشدة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", ORL, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحرشفية للحنجرة", "سرطان الحبال الصوتية"],
             possibleTreatment=["العلاج بالأشعة الحصري للعنق والحنجرة (IMRT/VMAT)",
                                "الجراحة المجهرية بالليزر عبر الفم (استئصال الحبل الصوتي بالمنظار)",
                                "بروتوكول الحفاظ على الحنجرة (علاج إشعاعي كيميائي متزامن)",
                                "الاستئصال الكلي أو الجزئي للحنجرة مع تجريف العنق", "العلاج الكيميائي الجهازي",
                                "العلاج المناعي في المرحلة المتقدمة", "العلاج الموجّه"],
             typicalTest=["تنظير الحنجرة غير المباشر وتنظير الأنف بالألياف", "خزعة الحنجرة",
                          "سكانير العنق والصدر بالحقن", "الرنين المغناطيسي للعنق عند الاشتباه في امتداد غضروفي",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG) في المرحلة المتقدمة",
                          "فحص الأسنان قبل العلاج مع صورة بانورامية"])})
