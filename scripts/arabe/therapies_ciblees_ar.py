#!/usr/bin/env python3
"""Page arabe « Thérapies ciblées » (ar/therapies-ciblees-casablanca.html).

Usage : python3 scripts/arabe/therapies_ciblees_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "therapies-ciblees-casablanca"
DATE = "2026-12-05"
TITRE = "العلاجات الموجّهة بالدار البيضاء: دليل المريض | د. بنتهيلة"
DESCRIPTION = ("العلاجات الموجّهة بالدار البيضاء: كيف تعمل، ولأي سرطانات، ومراحلها، وآثارها الجانبية. د. غيثة بنتهيلة.")
EX = "أمثلة على الحالات"

T = [
    ('<a href="#comment">Comment ça marche</a>', '<a href="#comment">كيف تعمل</a>'),
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Thérapies ciblées</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاجات الموجّهة</nav>'),
    ('<h1 class="pg-h1">Thérapies ciblées à Casablanca : guide patient, indications et prise en charge</h1>',
     '<h1 class="pg-h1">العلاجات الموجّهة بالدار البيضاء: دليل المريض، والدواعي، والتكفّل</h1>'),
    ('<p class="pg-lead">Thérapies ciblées à Casablanca : comment elles agissent, pour quels cancers, déroulement et effets '
     'secondaires.</p>',
     '<p class="pg-lead">العلاجات الموجّهة بالدار البيضاء: كيف تعمل، ولأي سرطانات، ومراحلها، وآثارها الجانبية.</p>'),
    ('alt="Thérapies ciblées à Casablanca par Dr Rita Bentahila"', 'alt="العلاجات الموجّهة بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ("<strong>Pour qui ?</strong>", "<strong>لمن؟</strong>"),
    ("<p>Pour savoir si une thérapie ciblée est possible, des <strong>analyses de la tumeur</strong> sont réalisées sur la "
     "biopsie ou la pièce opérée. Elles prennent quelques jours à quelques semaines : ce délai permet de choisir le bon "
     "traitement.</p>",
     "<p>لمعرفة ما إذا كان العلاج الموجّه ممكنًا، تُجرى <strong>تحاليل للورم</strong> على الخزعة أو على العيّنة المستأصلة "
     "جراحيًا. وتستغرق من بضعة أيام إلى بضعة أسابيع، وهي مهلة تسمح باختيار العلاج المناسب.</p>"),
    ('data-label="Exemples de situations"', f'data-label="{EX}"'),
    ('<a href="cancer-sein-casablanca">Sein</a>', '<a href="cancer-sein-casablanca">الثدي</a>'),
    ('<a href="cancer-poumon-nsclc-casablanca">Poumon</a>', '<a href="cancer-poumon-nsclc-casablanca">الرئة</a>'),
    ('<a href="cancer-colon-casablanca">Côlon</a>, <a href="cancer-rectum-casablanca">rectum</a>',
     '<a href="cancer-colon-casablanca">القولون</a>، <a href="cancer-rectum-casablanca">المستقيم</a>'),
    ('<a href="cancer-rein-casablanca">Rein</a>, <a href="cancer-foie-casablanca">foie</a>',
     '<a href="cancer-rein-casablanca">الكلية</a>، <a href="cancer-foie-casablanca">الكبد</a>'),
    ('<a href="cancer-ovaire-casablanca">Ovaire</a>', '<a href="cancer-ovaire-casablanca">المبيض</a>'),
    ("<li><strong>Les comprimés</strong> se prennent à la maison, à heure fixe. Il est important de respecter la dose et de "
     "signaler tout autre médicament ou plante, car des interactions sont possibles.</li>",
     "<li><strong>الأقراص</strong> تؤخذ في المنزل، في ساعة محددة. ومن المهم احترام الجرعة والإبلاغ عن أي دواء آخر أو "
     "نبتة، لأن التداخلات ممكنة.</li>"),
    ("<li><strong>Les perfusions</strong> se font en hôpital de jour, parfois avec une chimiothérapie.</li>",
     "<li><strong>عمليات التسريب</strong> تتم في مستشفى النهار، أحيانًا مع علاج كيميائي.</li>"),
    ("<li><strong>Le suivi</strong> comprend des consultations, des prises de sang et des imageries régulières. Le "
     "traitement est poursuivi tant qu'il est efficace et bien toléré.</li>",
     "<li><strong>المتابعة</strong> تشمل استشارات، وتحاليل دم، وفحوصات تصوير منتظمة. ويُواصَل العلاج ما دام فعّالًا "
     "ويُتحمَّل جيدًا.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle demande les analyses de la "
     "tumeur, prescrit et suit les thérapies ciblées, et son secrétariat prépare les dossiers de prise en charge.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تطلب "
     "تحاليل الورم، وتصف العلاجات الموجّهة وتتابعها، وتُعدّ كتابتها ملفات التكفّل.</p>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une thérapie ciblée ?</span></summary>",
     "<summary>ما هو العلاج الموجّه؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-ce</span> une chimiothérapie ?</span></summary>",
     "<summary>هل هو علاج كيميائي؟</summary>"),
    ("<summary><span class=q>Les thérapies ciblées <span class=nw>font-elles</span> tomber les cheveux ?</span></summary>",
     "<summary>هل تسبّب العلاجات الموجّهة تساقط الشعر؟</summary>"),
    ("<summary><span class=q><span class=nw>Sont-elles</span> prises en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بها؟</summary>"),
    # sources
    ("<li><strong>ESMO — Clinical Practice Guidelines (référentiels par cancer).</strong> Ce qui change pour vous : cadrent "
     "les indications des thérapies ciblées selon le profil moléculaire.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية حسب نوع السرطان.</strong> ما الذي "
     "تغيّره بالنسبة لك: تؤطّر دواعي العلاجات الموجّهة حسب الخصائص الجزيئية للورم.</li>"),
    ("<li><strong>NCCN — Cancer Guidelines (sections thérapies ciblées).</strong> Ce qui change pour vous : actualisent les "
     "standards internationaux et les nouveaux marqueurs prédictifs.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): الإرشادات، أقسام العلاجات الموجّهة.</strong> ما الذي تغيّره "
     "بالنسبة لك: تحدّث المعايير الدولية والمؤشرات التنبؤية الجديدة.</li>"),
    ("<li><strong>ESMO — Recommandations sur le séquençage des tumeurs (NGS).</strong> Ce qui change pour vous : harmonisent "
     "les bonnes pratiques d'analyse moléculaire.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): توصيات حول التسلسل الجيني للأورام (NGS).</strong> ما الذي "
     "تغيّره بالنسبة لك: توحّد الممارسات الجيدة في التحليل الجزيئي.</li>"),
    ("<li><strong>ASCO — Society for Clinical Oncology — Précision en oncologie.</strong> Ce qui change pour vous : cadrent "
     "l'utilisation des analyses moléculaires pour orienter le traitement.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): الطب الدقيق في الأورام.</strong> ما الذي تغيّره بالنسبة "
     "لك: تؤطّر استعمال التحاليل الجزيئية لتوجيه العلاج.</li>"),
    ("<li><strong>WHO Classification of Tumours — éditions récentes.</strong> Ce qui change pour vous : intègrent les "
     "classifications moléculaires des tumeurs.</li>",
     "<li><strong>تصنيف منظمة الصحة العالمية للأورام (WHO): الطبعات الحديثة.</strong> ما الذي تغيّره بالنسبة لك: يدمج "
     "التصنيفات الجزيئية للأورام.</li>"),
]

D = {
    # l'essentiel
    "Des médicaments qui visent une anomalie précise des cellules cancéreuses, identifiée par l'analyse de la tumeur.":
        "أدوية تستهدف خللًا محددًا في الخلايا السرطانية، يكشفه تحليل الورم.",
    "Seulement les patients dont la tumeur présente cette anomalie : c'est un traitement « sur mesure ».":
        "فقط المرضى الذين يحمل ورمهم هذا الخلل: إنه علاج «على المقاس».",
    "Souvent des comprimés à la maison, parfois des perfusions en hôpital de jour.":
        "غالبًا أقراص في المنزل، وأحيانًا تسريب وريدي في مستشفى النهار.",
    "Différents de ceux de la chimiothérapie : peau, digestion, tension… Ils se gèrent avec un suivi régulier.":
        "تختلف عن آثار العلاج الكيميائي: الجلد، والهضم، وضغط الدم… ويُتحكَّم فيها بمتابعة منتظمة.",
    "Cela dépend du médicament : certaines thérapies ciblées sont couvertes après accord préalable, d'autres ne sont pas "
    "prises en charge. Votre médecin vous le précise avant de commencer.":
        "يتوقف ذلك على الدواء: بعض العلاجات الموجّهة مغطاة بعد الموافقة المسبقة، وبعضها الآخر غير مغطى. ويوضّح لك طبيبك "
        "ذلك قبل البدء.",
    # comment
    "Comment fonctionnent les thérapies ciblées": "كيف تعمل العلاجات الموجّهة",
    "Certaines tumeurs portent une anomalie particulière (une mutation, une protéine en excès) qui les fait grossir. Les "
    "thérapies ciblées bloquent spécifiquement cette anomalie. Elles épargnent davantage les cellules saines qu'une "
    "chimiothérapie classique.":
        "تحمل بعض الأورام خللًا خاصًا (طفرة جينية، أو بروتينًا زائدًا) يجعلها تكبر. وتعطّل العلاجات الموجّهة هذا الخلل "
        "تحديدًا، فتحافظ على الخلايا السليمة أكثر من العلاج الكيميائي التقليدي.",
    # tableau cancers
    "Exemples de situations": EX,
    "Tumeurs HER2 positives ; association à l'hormonothérapie au stade avancé":
        "الأورام الإيجابية لمستقبل HER2؛ والجمع مع العلاج الهرموني في المرحلة المتقدمة",
    "Tumeurs porteuses d'une anomalie particulière : souvent des comprimés très efficaces":
        "الأورام الحاملة لخلل خاص: غالبًا أقراص فعّالة جدًا",
    "Au stade avancé, selon le profil de la tumeur": "في المرحلة المتقدمة، حسب خصائص الورم",
    "Souvent associées à l'immunothérapie": "غالبًا مع العلاج المناعي",
    "Traitement d'entretien selon le test génétique": "علاج مداومة حسب الاختبار الجيني",
    # effets
    "Éruption de la peau, peau sèche": "طفح جلدي، جفاف الجلد",
    "Crème hydratante, protection solaire, traitement adapté": "كريم مرطّب، وحماية من الشمس، وعلاج ملائم",
    "Alimentation adaptée, médicament, hydratation": "تغذية ملائمة، ودواء، وشرب كمية كافية من الماء",
    "Activité physique douce, repos": "نشاط بدني خفيف، وراحة",
    "Hypertension": "ارتفاع ضغط الدم",
    "Mesure régulière de la tension, traitement si besoin": "قياس منتظم لضغط الدم، وعلاج عند الحاجة",
    "Plaies autour des ongles, mains et pieds sensibles": "جروح حول الأظافر، وحساسية اليدين والقدمين",
    "Soins locaux, chaussures confortables": "علاجات موضعية، وأحذية مريحة",
    "Les effets dépendent du médicament. La dose peut être ajustée pour améliorer la tolérance, sans perdre l'efficacité. "
    "Signalez rapidement tout effet gênant.":
        "تتوقف الآثار على الدواء. ويمكن تعديل الجرعة لتحسين التحمّل دون فقدان الفعالية. أبلغ بسرعة عن أي أثر مزعج.",
    "Une thérapie ciblée vous a été proposée ?": "هل اقتُرح عليك علاج موجّه؟",
    # questions fréquentes
    "Un médicament qui bloque une anomalie précise des cellules cancéreuses, identifiée par l'analyse de la tumeur.":
        "دواء يعطّل خللًا محددًا في الخلايا السرطانية، يكشفه تحليل الورم.",
    "Non. Elle agit de façon plus ciblée et ses effets secondaires sont différents. Elle peut être associée à une "
    "chimiothérapie.":
        "لا. فهو يعمل بشكل أكثر استهدافًا، وآثاره الجانبية مختلفة. ويمكن الجمع بينه وبين العلاج الكيميائي.",
    "Pourquoi attendre les analyses de la tumeur ?": "لماذا يجب انتظار تحاليل الورم؟",
    "Parce qu'une thérapie ciblée n'est efficace que si la tumeur présente l'anomalie visée. Ces analyses permettent de "
    "choisir le bon traitement.":
        "لأن العلاج الموجّه لا يكون فعّالًا إلا إذا كان الورم يحمل الخلل المستهدف. وتسمح هذه التحاليل باختيار العلاج "
        "المناسب.",
    "Rarement. Certaines peuvent modifier les cheveux ou la peau.": "نادرًا. وقد يغيّر بعضها الشعر أو الجلد.",
    "Tant qu'il est efficace et bien toléré : souvent plusieurs mois, parfois plusieurs années.":
        "ما دام فعّالًا ويُتحمَّل جيدًا: غالبًا عدة أشهر، وأحيانًا عدة سنوات.",
    # lexique
    "Thérapie ciblée": "العلاج الموجّه",
    "Traitement qui agit sur une anomalie moléculaire précise de la tumeur": "علاج يؤثر في خلل جزيئي محدد في الورم",
    "Mutation": "الطفرة الجينية",
    "Changement dans la séquence d'un gène qui active anormalement une protéine":
        "تغيّر في تسلسل جين يؤدي إلى تنشيط غير طبيعي لبروتين",
    "Agence Nationale de l'Assurance Maladie — étudie les demandes pour certains traitements non couverts":
        "هيئة تدرس طلبات التكفّل ببعض العلاجات غير المغطاة",
    # navigation
    "Immunothérapie": "العلاج المناعي",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاجات الموجّهة"],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("العلاجات الموجّهة", ["العلاجات الجزيئية"])})
