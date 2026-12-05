#!/usr/bin/env python3
"""Page arabe « Immunothérapie » (ar/immunotherapie-casablanca.html).

Usage : python3 scripts/arabe/immunotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "immunotherapie-casablanca"
DATE = "2026-12-05"
TITRE = "العلاج المناعي بالدار البيضاء: دليل المريض | د. بنتهيلة"
DESCRIPTION = ("العلاج المناعي بالدار البيضاء: كيف يعمل، ولأي سرطانات، ومراحله، وآثاره الجانبية، وطلب التكفّل لدى "
               "الوكالة الوطنية للتأمين الصحي. د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Immunothérapie</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج المناعي</nav>'),
    ('<h1 class="pg-h1">Immunothérapie à Casablanca : guide patient, indications et démarches ANAM</h1>',
     '<h1 class="pg-h1">العلاج المناعي بالدار البيضاء: دليل المريض، والدواعي، وإجراءات الوكالة الوطنية للتأمين '
     'الصحي</h1>'),
    ('<p class="pg-lead">Immunothérapie à Casablanca : comment elle agit, pour quels cancers, déroulement, effets secondaires '
     'et démarche ANAM.</p>',
     '<p class="pg-lead">العلاج المناعي بالدار البيضاء: كيف يعمل، ولأي سرطانات، ومراحله، وآثاره الجانبية، وطلب '
     'التكفّل لدى الوكالة الوطنية للتأمين الصحي (ANAM).</p>'),
    ('alt="Immunothérapie à Casablanca par Dr Rita Bentahila"', 'alt="العلاج المناعي بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ('<p>L\'immunothérapie est aujourd\'hui utilisée dans de nombreux cancers, notamment le <a '
     'href="cancer-poumon-casablanca">poumon</a>, le <a href="cancer-rein-casablanca">rein</a>, la <a '
     'href="cancer-vessie-casablanca">vessie</a>, les <a href="cancers-orl-casablanca">cancers ORL</a>, certains cancers '
     'digestifs, du <a href="cancer-sein-casablanca">sein</a> ou de l\'utérus. Selon la situation, elle est donnée :</p>',
     '<p>يُستعمل العلاج المناعي اليوم في سرطانات عديدة، منها سرطان <a href="cancer-poumon-casablanca">الرئة</a>، '
     'و<a href="cancer-rein-casablanca">الكلية</a>، و<a href="cancer-vessie-casablanca">المثانة</a>، و<a '
     'href="cancers-orl-casablanca">سرطانات الأنف والأذن والحنجرة</a>، وبعض السرطانات الهضمية، وسرطان <a '
     'href="cancer-sein-casablanca">الثدي</a> أو الرحم. وحسب الحالة، يُعطى:</p>'),
    ('<li>seule ou associée à une <a href="chimiotherapie-casablanca">chimiothérapie</a> ;</li>',
     '<li>وحده أو مع <a href="chimiotherapie-casablanca">العلاج الكيميائي</a>؛</li>'),
    ("<li><strong>Le bilan de départ</strong> : prise de sang (dont le fonctionnement de la thyroïde, du foie et des reins) "
     "et imagerie de référence.</li>",
     "<li><strong>الفحوصات الأولية</strong>: تحليل دم (يشمل وظائف الغدة الدرقية والكبد والكليتين) وتصوير مرجعي.</li>"),
    ("<li><strong>Les perfusions</strong> : en hôpital de jour, d'une durée de 30 à 60 minutes, toutes les 3 à 6 "
     "semaines.</li>",
     "<li><strong>عمليات التسريب</strong>: في مستشفى النهار، لمدة 30 إلى 60 دقيقة، كل 3 إلى 6 أسابيع.</li>"),
    ("<li><strong>Le suivi</strong> : une prise de sang avant chaque perfusion et une imagerie tous les 2 à 3 mois.</li>",
     "<li><strong>المتابعة</strong>: تحليل دم قبل كل تسريب، وتصوير كل شهرين إلى ثلاثة أشهر.</li>"),
    ('data-label="Organe"', 'data-label="العضو"'),
    ('data-label="Signes à signaler"', 'data-label="علامات يجب الإبلاغ عنها"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit "
     "l'immunothérapie, l'associe si besoin à la radiothérapie, et son secrétariat prépare la demande auprès de "
     "l'ANAM.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تصف "
     "العلاج المناعي وتتابعه، وتجمع بينه وبين العلاج بالأشعة عند الحاجة، وتُعدّ كتابتها الطلب الموجَّه إلى الوكالة "
     "الوطنية للتأمين الصحي.</p>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que l'immunothérapie contre le cancer ?</span></summary>",
     "<summary>ما هو العلاج المناعي للسرطان؟</summary>"),
    ("<summary><span class=q>L'immunothérapie <span class=nw>fait-elle</span> tomber les cheveux ?</span></summary>",
     "<summary>هل يسبّب العلاج المناعي تساقط الشعر؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> efficace pour tous les cancers ?</span></summary>",
     "<summary>هل هو فعّال في جميع السرطانات؟</summary>"),
    ("<summary><span class=q>L'immunothérapie <span class=nw>est-elle</span> remboursée au Maroc ?</span></summary>",
     "<summary>هل تُسترجع مصاريف العلاج المناعي في المغرب؟</summary>"),
    ('<div class="acc-body">Non, elle n\'est pas prise en charge par les caisses. Une demande peut être faite auprès de '
     "l'ANAM, dont la réponse peut prendre plusieurs mois. Voir <a href=\"prix-chimiotherapie-casablanca-maroc\">la prise "
     "en charge des traitements</a>.</div>",
     '<div class="acc-body">لا، فالصناديق لا تتكفّل به. ويمكن تقديم طلب إلى الوكالة الوطنية للتأمين الصحي، وقد يستغرق '
     'ردّها عدة أشهر. اطّلع على <a href="prix-chimiotherapie-casablanca-maroc">التكفّل بالعلاجات</a>.</div>'),
    # sources
    ("<li><strong>ESMO — Clinical Practice Guidelines (référentiels par cancer).</strong> Ce qui change pour vous : cadrent "
     "les indications et les associations d'immunothérapie selon le cancer.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية حسب نوع السرطان.</strong> ما الذي "
     "تغيّره بالنسبة لك: تؤطّر دواعي العلاج المناعي وتركيباته حسب نوع السرطان.</li>"),
    ("<li><strong>NCCN — Cancer Guidelines (sections immunothérapie).</strong> Ce qui change pour vous : actualisent les "
     "standards internationaux et les marqueurs prédictifs.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): الإرشادات، أقسام العلاج المناعي.</strong> ما الذي تغيّره "
     "بالنسبة لك: تحدّث المعايير الدولية والمؤشرات التنبؤية.</li>"),
    ("<li><strong>ESMO — Management of Toxicities from Immunotherapy.</strong> Ce qui change pour vous : encadrent la "
     "prévention et la gestion des effets immunomédiés.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): تدبير الآثار السامة للعلاج المناعي.</strong> ما الذي تغيّره "
     "بالنسبة لك: تؤطّر الوقاية من الآثار المناعية وعلاجها.</li>"),
    ("<li><strong>ASCO — Society for Immunotherapy of Cancer (SITC) guidelines.</strong> Ce qui change pour vous : "
     "harmonisent les protocoles et la surveillance.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO) وجمعية العلاج المناعي للسرطان (SITC): "
     "الإرشادات.</strong> ما الذي تغيّره بالنسبة لك: توحّد البروتوكولات والمراقبة.</li>"),
    ("<li><strong>WHO — Cadre de remboursement des traitements anticancéreux innovants dans les systèmes de santé "
     "émergents.</strong> Ce qui change pour vous : éclaire le contexte de la prise en charge ANAM au Maroc.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): إطار تعويض علاجات السرطان المبتكرة في الأنظمة الصحية الناشئة.</strong> "
     "ما الذي تغيّره بالنسبة لك: يوضّح سياق تكفّل الوكالة الوطنية للتأمين الصحي في المغرب.</li>"),
]

D = {
    # l'essentiel
    "Un traitement qui aide votre propre système immunitaire à reconnaître et à attaquer les cellules cancéreuses.":
        "علاج يساعد جهازك المناعي على التعرّف على الخلايا السرطانية ومهاجمتها.",
    "De plus en plus nombreux : poumon, rein, vessie, mélanome, ORL, certains cancers digestifs, du sein ou de l'utérus…":
        "عددها في تزايد: الرئة، والكلية، والمثانة، والورم الميلانيني، والأنف والأذن والحنجرة، وبعض السرطانات الهضمية، "
        "والثدي أو الرحم…",
    "Des perfusions en hôpital de jour, toutes les 3 à 6 semaines.": "تسريب وريدي في مستشفى النهار، كل 3 إلى 6 أسابيع.",
    "Souvent bien tolérée, mais elle peut provoquer des inflammations de différents organes, à signaler rapidement.":
        "يُتحمَّل جيدًا في الغالب، لكنه قد يسبّب التهابات في أعضاء مختلفة، يجب الإبلاغ عنها بسرعة.",
    "Non, l'immunothérapie n'est pas prise en charge par les caisses. Une demande peut être faite auprès de l'ANAM (Agence "
    "nationale de l'assurance maladie).":
        "لا، فالصناديق لا تتكفّل بالعلاج المناعي. ويمكن تقديم طلب إلى الوكالة الوطنية للتأمين الصحي (ANAM).",
    # comment
    "Comment fonctionne l'immunothérapie": "كيف يعمل العلاج المناعي",
    "Les cellules cancéreuses savent souvent « se cacher » du système immunitaire, en activant des freins naturels de nos "
    "défenses. L'immunothérapie lève ces freins : les globules blancs peuvent alors reconnaître et attaquer la tumeur.":
        "غالبًا ما «تختبئ» الخلايا السرطانية من الجهاز المناعي، بتفعيل مكابح طبيعية في دفاعاتنا. والعلاج المناعي يرفع "
        "هذه المكابح، فتتمكن الكريات البيضاء من التعرّف على الورم ومهاجمته.",
    "Contrairement à la chimiothérapie, elle n'attaque pas directement les cellules cancéreuses. Son effet peut être plus "
    "lent à apparaître, mais aussi durable chez certains patients.":
        "وعلى عكس العلاج الكيميائي، لا يهاجم الخلايا السرطانية مباشرة. وقد يتأخر ظهور مفعوله، لكنه قد يدوم طويلًا لدى "
        "بعض المرضى.",
    # pourquoi
    "après une radiothérapie associée à une chimiothérapie (par exemple dans le cancer du poumon) ;":
        "بعد علاج بالأشعة مقرون بعلاج كيميائي (مثلًا في سرطان الرئة)؛",
    "avant ou après une chirurgie, dans certains cancers.": "قبل الجراحة أو بعدها، في بعض السرطانات.",
    "Des analyses de la tumeur aident à prévoir son efficacité. Elle n'est pas efficace pour tous les patients ni pour tous "
    "les cancers.":
        "وتساعد تحاليل الورم على توقّع فعاليته. فهو ليس فعّالًا لدى جميع المرضى ولا في جميع السرطانات.",
    # déroulement
    "Le traitement est souvent poursuivi plusieurs mois, parfois jusqu'à deux ans, tant qu'il est efficace et bien toléré.":
        "ويُواصَل العلاج غالبًا عدة أشهر، وأحيانًا حتى سنتين، ما دام فعّالًا ويُتحمَّل جيدًا.",
    # effets
    "L'immunothérapie est souvent mieux tolérée qu'une chimiothérapie. Mais en stimulant le système immunitaire, elle peut "
    "provoquer une inflammation de certains organes, parfois des mois après le début du traitement :":
        "يُتحمَّل العلاج المناعي غالبًا أفضل من العلاج الكيميائي. لكنه، بتحفيزه للجهاز المناعي، قد يسبّب التهابًا في "
        "بعض الأعضاء، أحيانًا بعد أشهر من بدء العلاج:",
    "Organe": "العضو",
    "Signes à signaler": "علامات يجب الإبلاغ عنها",
    "Peau": "الجلد",
    "Démangeaisons, éruption": "حكّة، طفح جلدي",
    "Intestin": "الأمعاء",
    "Diarrhée qui dure, sang dans les selles, douleurs du ventre": "إسهال يدوم، دم في البراز، آلام في البطن",
    "Thyroïde": "الغدة الدرقية",
    "Fatigue inhabituelle, palpitations, frilosité ou bouffées de chaleur":
        "تعب غير معتاد، خفقان، حساسية للبرد أو هبّات حرارة",
    "Poumons": "الرئتان",
    "Toux ou essoufflement nouveaux": "سعال أو ضيق تنفس جديد",
    "Foie": "الكبد",
    "Jaunisse, urines foncées": "يرقان، بول داكن",
    "Ces effets se traitent bien s'ils sont pris en charge tôt. Signalez rapidement tout symptôme nouveau, même des mois "
    "après le début du traitement, et dites à tout médecin consulté que vous recevez une immunothérapie.":
        "تُعالَج هذه الآثار جيدًا إذا تم التكفّل بها مبكرًا. أبلغ بسرعة عن أي عرض جديد، حتى بعد أشهر من بدء العلاج، "
        "وأخبر أي طبيب تستشيره بأنك تتلقى علاجًا مناعيًا.",
    "Une immunothérapie vous a été proposée ?": "هل اقتُرح عليك علاج مناعي؟",
    # questions fréquentes
    "Un traitement qui aide le système immunitaire à reconnaître et à attaquer les cellules cancéreuses.":
        "علاج يساعد الجهاز المناعي على التعرّف على الخلايا السرطانية ومهاجمتها.",
    "Non, en général. Si elle est associée à une chimiothérapie, c'est cette dernière qui peut les faire tomber.":
        "لا، في العموم. وإذا كان مقرونًا بعلاج كيميائي، فهذا الأخير هو الذي قد يسبّب التساقط.",
    "Non. Elle est efficace dans de nombreux cancers, mais pas chez tous les patients. Des analyses de la tumeur aident à "
    "prévoir son intérêt.":
        "لا. فهو فعّال في سرطانات عديدة، لكن ليس لدى جميع المرضى. وتساعد تحاليل الورم على توقّع جدواه.",
    "Quels effets doivent me faire consulter ?": "ما هي الآثار التي تستدعي استشارة الطبيب؟",
    "Une diarrhée qui dure, une toux ou un essoufflement nouveaux, une fatigue inhabituelle, une jaunisse ou une éruption "
    "étendue. Signalez-les rapidement.":
        "إسهال يدوم، أو سعال أو ضيق تنفس جديد، أو تعب غير معتاد، أو يرقان، أو طفح جلدي واسع. أبلغ عنها بسرعة.",
    "Souvent plusieurs mois, parfois jusqu'à deux ans, tant qu'il est efficace et bien toléré.":
        "غالبًا عدة أشهر، وأحيانًا حتى سنتين، ما دام فعّالًا ويُتحمَّل جيدًا.",
    # lexique
    "Immunothérapie": "العلاج المناعي",
    "Traitement qui réactive le système immunitaire pour qu'il détruise les cellules tumorales":
        "علاج يعيد تنشيط الجهاز المناعي ليدمّر الخلايا الورمية",
    "Agence Nationale de l'Assurance Maladie — étudie les demandes pour des traitements non couverts, comme "
    "l'immunothérapie":
        "الوكالة الوطنية للتأمين الصحي: تدرس طلبات العلاجات غير المغطاة، مثل العلاج المناعي",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج المناعي"],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("العلاج المناعي", ["مثبطات نقاط التفتيش المناعية"])})
