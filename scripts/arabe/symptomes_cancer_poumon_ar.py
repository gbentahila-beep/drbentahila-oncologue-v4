#!/usr/bin/env python3
"""Page arabe « Symptômes du cancer du poumon » (ar/symptomes-cancer-poumon-casablanca.html).

Usage : python3 scripts/arabe/symptomes_cancer_poumon_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "symptomes-cancer-poumon-casablanca"
DATE = "2026-12-05"
NOM = "أعراض سرطان الرئة"
TITRE = f"{NOM}: متى تستشير الطبيب؟ | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: سعال يدوم، وبصاق مصحوب بالدم، وضيق في التنفس. من هم الأكثر عرضة، وما الفحوصات، ومتى "
               "تستشير الطبيب. د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Symptômes du '
     "cancer du poumon</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Symptômes du cancer du poumon : quand consulter à Casablanca ?</h1>',
     f'<h1 class="pg-h1">{NOM}: متى تستشير الطبيب بالدار البيضاء؟</h1>'),
    ('<p class="pg-lead"><strong>Le cancer du poumon ne donne souvent aucun signe au début.</strong> Quand des symptômes '
     "apparaissent, les plus fréquents sont une toux qui dure plus de 3 semaines ou qui change, des crachats avec du sang, "
     "un essoufflement inhabituel, une douleur dans la poitrine et une perte de poids sans raison. Ces signes ont le plus "
     "souvent une autre cause, mais s'ils persistent, surtout chez un fumeur, ils doivent être vérifiés par un médecin.</p>",
     '<p class="pg-lead"><strong>لا يسبّب سرطان الرئة غالبًا أي علامة في بدايته.</strong> وحين تظهر الأعراض، يكون '
     "أكثرها شيوعًا سعالًا يدوم أكثر من 3 أسابيع أو يتغيّر، وبصاقًا مصحوبًا بالدم، وضيقًا غير معتاد في التنفس، وألمًا في "
     "الصدر، وفقدانًا للوزن دون سبب. ولهذه العلامات في الغالب سبب آخر، لكن إذا استمرت، خاصة لدى المدخّن، يجب أن يتحقق "
     "منها الطبيب.</p>"),
    ('alt="Symptômes du cancer du poumon"', f'alt="{NOM}"'),
    ('<p>Pour en savoir plus sur la toux : <a href="toux-persistante-cancer-casablanca">toux qui dure, quand s\'inquiéter ?'
     "</a></p>",
     '<p>لمعرفة المزيد عن السعال: <a href="toux-persistante-cancer-casablanca">السعال المستمر: متى يجب القلق؟</a></p>'),
    ("<li><strong>Les fumeurs et anciens fumeurs</strong> : le tabac est de loin la première cause. Le risque diminue "
     "après l'arrêt, mais reste plus élevé pendant des années.</li>",
     "<li><strong>المدخّنون والمدخّنون السابقون</strong>: التبغ هو السبب الأول بفارق كبير. ويتراجع الخطر بعد الإقلاع، "
     "لكنه يبقى أعلى لسنوات.</li>"),
    ('<p>Découvert à un stade précoce, le cancer du poumon peut souvent être traité dans le but de guérir, par chirurgie ou '
     'par <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> en quelques séances. Plus '
     "il est découvert tard, plus les options se réduisent. Pour tout savoir sur les traitements : "
     '<a href="cancer-poumon-casablanca">le cancer du poumon</a>.</p>',
     "<p>إذا اكتُشف سرطان الرئة في مرحلة مبكرة، فغالبًا ما يمكن علاجه بهدف الشفاء، بالجراحة أو "
     '<a href="radiotherapie-stereotaxique-sbrt-casablanca">بالعلاج بالأشعة التجسيمي</a> في بضع جلسات. وكلما تأخر '
     'اكتشافه، تقلّصت الخيارات. ولمعرفة كل شيء عن العلاجات: <a href="cancer-poumon-casablanca">سرطان الرئة</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer du poumon est "
     "suspecté, elle peut vous aider à organiser le bilan, en lien avec votre pneumologue, puis assurer le traitement si le "
     "diagnostic est confirmé.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا اشتُبه في "
     "سرطان الرئة، يمكنها مساعدتك في تنظيم الفحوصات التقييمية، بالتنسيق مع طبيبك المختص في أمراض الرئة، ثم تتولّى العلاج "
     "إذا تأكّد التشخيص.</p>"),
    ("<summary><span class=q>Une toux qui dure <span class=nw>est-elle</span> un cancer ?</span></summary>",
     "<summary>هل السعال الذي يدوم سرطان؟</summary>"),
    ("<summary><span class=q>Une radio des poumons <span class=nw>suffit-elle</span> ?</span></summary>",
     "<summary>هل تكفي صورة الأشعة السينية للرئتين؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> avoir un cancer du poumon sans avoir fumé ?</span></summary>",
     "<summary>هل يمكن الإصابة بسرطان الرئة دون تدخين؟</summary>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral (cancer du poumon).</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة "
     "(سرطان الرئة).</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients : cancer du poumon.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى، سرطان الرئة.</li>"),
]

D = {
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "une toux de plus de 3 semaines, ou une toux habituelle de fumeur qui change ;":
        "سعال يدوم أكثر من 3 أسابيع، أو سعال المدخّن المعتاد حين يتغيّر؛",
    "des crachats avec du sang, même en petite quantité ;": "بصاق مصحوب بالدم، ولو بكمية قليلة؛",
    "un essoufflement nouveau ou qui s'aggrave ;": "ضيق تنفس جديد أو يزداد سوءًا؛",
    "une douleur dans la poitrine ou le dos qui persiste ;": "ألم مستمر في الصدر أو الظهر؛",
    "une voix enrouée depuis plusieurs semaines ;": "بحّة في الصوت منذ عدة أسابيع؛",
    "des bronchites ou pneumonies qui reviennent ;": "التهابات القصبات أو الرئة المتكررة؛",
    "une fatigue inhabituelle et une perte de poids sans raison.": "تعب غير معتاد وفقدان للوزن دون سبب.",
    "Qui est le plus concerné ?": "من هم الأكثر عرضة؟",
    "Le tabagisme passif et le cannabis.": "التدخين السلبي والقنب الهندي.",
    "Certaines expositions au travail : amiante, silice, fumées de soudure, hydrocarbures.":
        "بعض حالات التعرّض في العمل: الأميانت، والسيليكا، وأدخنة اللحام، والمحروقات.",
    "Des antécédents familiaux de cancer du poumon.": "سوابق عائلية للإصابة بسرطان الرئة.",
    "Le cancer du poumon touche aussi des personnes qui n'ont jamais fumé : un signe qui persiste doit être vérifié quel "
    "que soit votre profil.":
        "يصيب سرطان الرئة أيضًا أشخاصًا لم يدخّنوا قط: لذلك يجب التحقق من كل علامة مستمرة مهما كان وضعك.",
    "Quels examens ?": "ما الفحوصات؟",
    "L'examen le plus précis. Une radiographie normale n'exclut pas toujours une petite lésion":
        "هو الفحص الأدق. فصورة الأشعة السينية السليمة لا تستبعد دائمًا وجود آفة صغيرة",
    "Fibroscopie des bronches ou biopsie sous scanner": "التنظير الليفي للقصبات أو الخزعة الموجَّهة بالسكانير",
    "Prélever un fragment pour confirmer le diagnostic": "أخذ عيّنة لتأكيد التشخيص",
    "TEP-scanner, IRM du cerveau": "التصوير المقطعي بالإصدار البوزيتروني، والرنين المغناطيسي للدماغ",
    "Faire le bilan d'extension si un cancer est confirmé": "تقييم امتداد المرض إذا تأكّد السرطان",
    "Analyses de la tumeur": "تحاليل الورم",
    "Choisir le traitement le plus adapté": "اختيار العلاج الأنسب",
    "Commencez par votre médecin traitant ou un pneumologue. Si un cancer est suspecté ou confirmé, une consultation "
    "d'oncologie est organisée rapidement.":
        "ابدأ بطبيبك المعالج أو بطبيب مختص في أمراض الرئة. وإذا اشتُبه في السرطان أو تأكّد، تُنظَّم استشارة في طب "
        "الأورام بسرعة.",
    "Pourquoi consulter tôt change tout": "لماذا تغيّر الاستشارة المبكرة كل شيء",
    "Un scanner a montré une anomalie au poumon ?": "أظهر السكانير شذوذًا في الرئة؟",
    "Questions fréquentes sur les symptômes du cancer du poumon": f"أسئلة شائعة حول {NOM}",
    "Quels sont les premiers signes du cancer du poumon ?": "ما العلامات الأولى لسرطان الرئة؟",
    "Souvent aucun au début. Ensuite, une toux qui dure ou qui change, des crachats avec du sang, un essoufflement, une "
    "douleur dans la poitrine ou une perte de poids.":
        "غالبًا لا شيء في البداية. ثم سعال يدوم أو يتغيّر، وبصاق مصحوب بالدم، وضيق في التنفس، وألم في الصدر، أو فقدان "
        "للوزن.",
    "Très rarement. Elle a le plus souvent une cause bénigne, mais au-delà de 3 semaines, surtout chez un fumeur, elle "
    "doit être vérifiée.":
        "نادرًا جدًا. فسببه في الغالب حميد، لكن إذا تجاوز 3 أسابيع، خاصة لدى المدخّن، وجب التحقق منه.",
    "Pas toujours. Le scanner du thorax est plus précis et peut montrer une petite lésion invisible à la radio.":
        "ليس دائمًا. فسكانير الصدر أدق، ويمكن أن يُظهر آفة صغيرة لا تُرى في صورة الأشعة السينية.",
    "Oui. Le tabac est la première cause, mais le cancer du poumon touche aussi des non-fumeurs.":
        "نعم. التبغ هو السبب الأول، لكن سرطان الرئة يصيب أيضًا غير المدخّنين.",
    "Votre médecin traitant ou un pneumologue d'abord. L'oncologue intervient si un cancer est suspecté ou confirmé.":
        "طبيبك المعالج أو طبيب مختص في أمراض الرئة أولًا. ويتدخل طبيب الأورام إذا اشتُبه في السرطان أو تأكّد.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
