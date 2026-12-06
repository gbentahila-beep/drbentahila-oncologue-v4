#!/usr/bin/env python3
"""Page arabe « Essoufflement et fatigue inexpliqués » (ar/essoufflement-fatigue-cancer-casablanca.html).

Usage : python3 scripts/arabe/essoufflement_fatigue_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "essoufflement-fatigue-cancer-casablanca"
DATE = "2026-12-05"
NOM = "ضيق التنفس والتعب غير المبرَّرين"
TITRE = f"{NOM}: متى تستشير الطبيب؟ | د. بنتهيلة"
DESCRIPTION = ("ضيق التنفس والتعب اللذان يدومان: الأسباب الشائعة، والعلامات التي تستوجب الانتباه، ومتى يجب التفكير في "
               "السرطان، وما الفحوصات اللازمة. د. غيثة بنتهيلة.")
SO = "Signes qui peuvent orienter"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Essoufflement '
     "et fatigue inexpliqués</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Essoufflement et fatigue inexpliqués : que faire au Maroc ?</h1>',
     f'<h1 class="pg-h1">{NOM}: ما العمل في المغرب؟</h1>'),
    ('<p class="pg-lead"><strong>Une fatigue ou un essoufflement qui dure a le plus souvent une cause courante</strong> : '
     "anémie, problème de thyroïde, maladie du cœur ou des poumons, manque de sommeil, stress. Le cancer est une cause plus "
     "rare. Si ces symptômes durent plus de 3 à 4 semaines, s'aggravent ou s'accompagnent d'autres signes, un bilan simple "
     "chez votre médecin permet le plus souvent de trouver la cause.</p>",
     '<p class="pg-lead"><strong>للتعب أو ضيق التنفس الذي يدوم سبب شائع في أغلب الأحيان</strong>: فقر الدم، أو مشكلة في '
     "الغدة الدرقية، أو مرض في القلب أو الرئتين، أو قلة النوم، أو التوتر. والسرطان سبب أندر. وإذا دامت هذه الأعراض أكثر "
     "من 3 إلى 4 أسابيع، أو ازدادت سوءًا، أو صاحبتها علامات أخرى، فإن فحوصات بسيطة لدى طبيبك تتيح في الغالب معرفة "
     "السبب.</p>"),
    ('alt="Essoufflement et fatigue inexpliqués"', f'alt="{NOM}"'),
    ("<strong>Allez aux urgences si l'essoufflement est brutal</strong>, avec une douleur dans la poitrine, des crachats de "
     "sang, des lèvres bleutées ou un malaise.",
     "<strong>توجّه إلى المستعجلات إذا كان ضيق التنفس مفاجئًا</strong>، مع ألم في الصدر، أو بصاق مصحوب بالدم، أو زرقة "
     "في الشفتين، أو إغماء."),
    ("<strong>Consultez rapidement votre médecin si :</strong>", "<strong>استشر طبيبك بسرعة إذا:</strong>"),
    (f"<thead><tr><th>Cause</th><th>{SO}</th></tr></thead>",
     "<thead><tr><th>السبب</th><th>علامات قد توجّه التشخيص</th></tr></thead>"),
    ('data-label="Cause"', 'data-label="السبب"'),
    (f'data-label="{SO}"', 'data-label="علامات قد توجّه التشخيص"'),
    ("<p>Une fatigue ou un essoufflement peut révéler un cancer surtout quand ils s'accompagnent d'autres signes : "
     '<a href="perte-poids-cancer-casablanca">perte de poids inexpliquée</a>, <a href="ganglion-gonfle-cancer-casablanca">'
     'ganglion qui grossit</a>, sueurs la nuit, <a href="toux-persistante-cancer-casablanca">toux qui dure</a> ou anémie '
     "sans explication. Les cancers concernés sont notamment les lymphomes et leucémies, le cancer du poumon ou certains "
     "cancers digestifs.</p>",
     "<p>قد يكشف التعب أو ضيق التنفس عن سرطان خاصة حين تصاحبهما علامات أخرى: "
     '<a href="perte-poids-cancer-casablanca">فقدان الوزن غير المبرَّر</a>، و<a href="ganglion-gonfle-cancer-casablanca">'
     'عقدة لمفاوية تكبر</a>، والتعرّق الليلي، و<a href="toux-persistante-cancer-casablanca">السعال الذي يدوم</a>، أو فقر '
     "دم دون تفسير. ومن السرطانات المعنية خاصة اللمفومات وسرطانات الدم، وسرطان الرئة، وبعض السرطانات الهضمية.</p>"),
    ("<li><strong>Une consultation chez votre médecin traitant</strong>, avec un examen complet.</li>",
     "<li><strong>استشارة لدى طبيبك المعالج</strong>، مع فحص سريري كامل.</li>"),
    ("<li><strong>Une prise de sang</strong> : numération des globules, fer, thyroïde, sucre, fonction des reins et du "
     "foie, inflammation.</li>",
     "<li><strong>تحليل دم</strong>: تعداد الكريات، والحديد، والغدة الدرقية، والسكر، ووظائف الكلى والكبد، ومؤشرات "
     "الالتهاب.</li>"),
    ("<li><strong>Selon les résultats</strong> : électrocardiogramme, échographie du cœur, radiographie ou scanner du "
     "thorax, tests du souffle.</li>",
     "<li><strong>حسب النتائج</strong>: تخطيط كهربائي للقلب، وتصوير القلب بالصدى، وصورة بالأشعة السينية أو سكانير "
     "للصدر، واختبارات وظائف التنفس.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si le bilan montre une anomalie "
     "évocatrice d'un cancer, elle peut organiser la suite des examens avec votre médecin, puis assurer le traitement si "
     "le diagnostic est confirmé.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا أظهرت "
     "الفحوصات شذوذًا يوحي بالسرطان، يمكنها تنظيم بقية الفحوصات مع طبيبك، ثم تتولّى العلاج إذا تأكّد التشخيص.</p>"),
    ("<summary><span class=q>Une fatigue qui dure <span class=nw>peut-elle</span> être un cancer ?</span></summary>",
     "<summary>هل يمكن أن يكون التعب الذي يدوم سرطانًا؟</summary>"),
    ("<summary><span class=q>À partir de quand une fatigue <span class=nw>est-elle</span> anormale ?</span></summary>",
     "<summary>متى يُعدّ التعب غير طبيعي؟</summary>"),
    ("<summary><span class=q>Être essoufflé en montant les escaliers, <span class=nw>est-ce</span> grave ?</span>"
     "</summary>",
     "<summary>هل ضيق التنفس عند صعود الدرج خطير؟</summary>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral (symptômes non spécifiques).</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة "
     "(الأعراض غير النوعية).</li>"),
    ("<li><strong>Haute Autorité de Santé (HAS)</strong> — Fatigue chez l'adulte : démarche diagnostique.</li>",
     "<li><strong>الهيئة العليا للصحة بفرنسا (HAS)</strong>: التعب لدى البالغين، المقاربة التشخيصية.</li>"),
]

D = {
    "Quand consulter sans attendre ?": "متى تستشير الطبيب دون انتظار؟",
    "vous êtes essoufflé pour des efforts habituels, ou la nuit en position couchée ;":
        "كنت تشعر بضيق التنفس عند المجهودات المعتادة، أو ليلًا عند الاستلقاء؛",
    "la fatigue dure plus de 3 à 4 semaines et ne passe pas avec le repos ;":
        "دام التعب أكثر من 3 إلى 4 أسابيع ولم يزُل بالراحة؛",
    "s'y ajoutent une perte de poids, de la fièvre, des sueurs la nuit, des ganglions, une toux qui dure ou des douleurs.":
        "أُضيف إلى ذلك فقدان للوزن، أو حمّى، أو تعرّق ليلي، أو عقد لمفاوية، أو سعال يدوم، أو آلام.",
    "Les causes possibles": "الأسباب المحتملة",
    "Anémie (manque de globules rouges)": "فقر الدم (نقص الكريات الحمراء)",
    "Pâleur, essoufflement à l'effort, palpitations": "الشحوب، وضيق التنفس عند المجهود، والخفقان",
    "Thyroïde qui fonctionne au ralenti": "قصور الغدة الدرقية",
    "Fatigue, frilosité, prise de poids": "التعب، والحساسية للبرد، وزيادة الوزن",
    "Maladie du cœur": "مرض القلب",
    "Jambes gonflées, palpitations, essoufflement couché": "انتفاخ الساقين، والخفقان، وضيق التنفس عند الاستلقاء",
    "Maladie des poumons (asthme, bronchite chronique)": "مرض الرئتين (الربو، والتهاب القصبات المزمن)",
    "Toux, sifflements, tabac": "السعال، والصفير، والتدخين",
    "Infection qui traîne, dont la tuberculose": "التهاب يطول، ومنه السلّ",
    "Fièvre, sueurs, toux": "الحمّى، والتعرّق، والسعال",
    "Diabète déséquilibré, manque de sommeil, dépression, médicaments":
        "سكري غير متوازن، وقلة النوم، والاكتئاب، والأدوية",
    "Selon le contexte": "حسب السياق",
    "Plus rarement, un cancer": "بشكل أندر، السرطان",
    "Perte de poids, ganglions, sueurs la nuit, toux qui dure": "فقدان الوزن، والعقد اللمفاوية، والتعرّق الليلي، والسعال الذي يدوم",
    "Quand penser à un cancer ?": "متى يجب التفكير في السرطان؟",
    "Quel bilan ?": "ما الفحوصات التقييمية؟",
    "L'oncologue intervient si le bilan oriente vers un cancer.": "يتدخل طبيب الأورام إذا وجّهت الفحوصات نحو السرطان.",
    "Un examen a montré une anomalie ?": "أظهر فحص شذوذًا؟",
    "Questions fréquentes sur l'essoufflement et la fatigue": "أسئلة شائعة حول ضيق التنفس والتعب",
    "C'est possible mais rare. Les causes les plus fréquentes sont l'anémie, la thyroïde, le manque de sommeil, le stress "
    "ou une infection.":
        "هذا ممكن لكنه نادر. فالأسباب الأكثر شيوعًا هي فقر الدم، والغدة الدرقية، وقلة النوم، والتوتر، أو التهاب.",
    "Quand elle dure plus de 3 à 4 semaines, ne passe pas avec le repos et gêne vos activités habituelles.":
        "حين يدوم أكثر من 3 إلى 4 أسابيع، ولا يزول بالراحة، ويعيق أنشطتك المعتادة.",
    "Quelle prise de sang faire ?": "أيّ تحليل دم يجب إجراؤه؟",
    "Votre médecin demande en général les globules, le fer, la thyroïde, le sucre, les reins, le foie et l'inflammation.":
        "يطلب طبيبك عمومًا تعداد الكريات، والحديد، والغدة الدرقية، والسكر، ووظائف الكلى والكبد، ومؤشرات الالتهاب.",
    "Cela peut venir d'un manque d'activité, mais un essoufflement nouveau ou qui s'aggrave doit être vérifié.":
        "قد يعود ذلك إلى قلة النشاط، لكن يجب التحقق من كل ضيق تنفس جديد أو يزداد سوءًا.",
    "Quand aller aux urgences ?": "متى أتوجّه إلى المستعجلات؟",
    "En cas d'essoufflement brutal, de douleur dans la poitrine, de crachats de sang ou de malaise.":
        "في حال ضيق تنفس مفاجئ، أو ألم في الصدر، أو بصاق مصحوب بالدم، أو إغماء.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
