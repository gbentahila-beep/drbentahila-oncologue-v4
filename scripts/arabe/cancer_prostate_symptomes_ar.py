#!/usr/bin/env python3
"""Page arabe « Symptômes du cancer de la prostate » (ar/cancer-prostate-symptomes-casablanca.html).

Usage : python3 scripts/arabe/cancer_prostate_symptomes_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancer-prostate-symptomes-casablanca"
DATE = "2026-12-05"
NOM = "أعراض سرطان البروستاتا"
TITRE = f"{NOM} والكشف بتحليل المستضد البروستاتي | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: اضطرابات التبول، والدم، والآلام. الكشف بتحليل المستضد البروستاتي النوعي، ومتى يُجرى، "
               "وما العمل إذا كان مرتفعًا. د. غيثة بنتهيلة.")
VS = "Votre situation"
QP = "Quand en parler avec votre médecin"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Symptômes du '
     "cancer de la prostate</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer de la prostate : quels sont les symptômes d\'alerte ?</h1>',
     '<h1 class="pg-h1">سرطان البروستاتا: ما هي أعراض الإنذار؟</h1>'),
    ('<p class="pg-lead"><strong>Le cancer de la prostate ne donne le plus souvent aucun symptôme au début.</strong> C\'est '
     "pourquoi un dépistage par prise de sang (PSA) est discuté avec le médecin à partir de 50 ans, ou plus tôt en cas de "
     "risque. Les troubles urinaires (jet faible, envies fréquentes la nuit) sont fréquents après 50 ans et sont le plus "
     "souvent dus à une augmentation bénigne du volume de la prostate.</p>",
     '<p class="pg-lead"><strong>لا يسبّب سرطان البروستاتا في الغالب أي عرض في بدايته.</strong> ولهذا يُناقَش مع الطبيب '
     "الكشفُ بتحليل الدم (المستضد البروستاتي النوعي PSA) ابتداءً من سن 50، أو قبل ذلك في حال وجود خطر. أما اضطرابات "
     "التبول (ضعف التدفق، والرغبة المتكررة في التبول ليلًا) فهي شائعة بعد سن 50، وتعود في الغالب إلى تضخّم حميد في حجم "
     "البروستاتا.</p>"),
    ('alt="Symptômes du cancer de la prostate"', f'alt="{NOM}"'),
    ("<strong>Consultez si vous avez :</strong>", "<strong>استشر الطبيب إذا كانت لديك:</strong>"),
    ("<p>Ces signes sont le plus souvent dus à une <strong>hypertrophie bénigne de la prostate</strong> (très fréquente "
     "après 60 ans) ou à une infection. Seul un bilan permet de faire la différence.</p>",
     "<p>تعود هذه العلامات في الغالب إلى <strong>تضخّم حميد في البروستاتا</strong> (شائع جدًا بعد سن 60) أو إلى التهاب. "
     "ولا يتيح التمييزَ إلا فحصٌ تقييمي.</p>"),
    ("<li><strong>Le PSA</strong> est mesuré par une simple prise de sang. Un taux élevé peut être dû à un cancer, mais "
     "aussi à une prostate augmentée de volume ou à une infection.</li>",
     "<li><strong>المستضد البروستاتي النوعي (PSA)</strong> يُقاس بتحليل دم بسيط. وقد يعود ارتفاعه إلى سرطان، لكن أيضًا "
     "إلى تضخّم حجم البروستاتا أو إلى التهاب.</li>"),
    ("<li><strong>Le toucher rectal</strong>, rapide, permet au médecin d'apprécier la prostate.</li>",
     "<li><strong>الفحص الشرجي بالإصبع</strong>، وهو سريع، يتيح للطبيب تقييم البروستاتا.</li>"),
    (f"<thead><tr><th>{VS}</th><th>{QP}</th></tr></thead>",
     "<thead><tr><th>حالتك</th><th>متى تتحدث في الأمر مع طبيبك</th></tr></thead>"),
    (f'data-label="{VS}"', 'data-label="حالتك"'),
    (f'data-label="{QP}"', 'data-label="متى تتحدث في الأمر مع طبيبك"'),
    ('<h2 id="anormal">Que se <span class=nw>passe-t-il</span> si le PSA est élevé ?</h2>',
     '<h2 id="anormal">ماذا يحدث إذا كان المستضد البروستاتي النوعي مرتفعًا؟</h2>'),
    ("<li><strong>Un nouveau dosage</strong> quelques semaines plus tard, pour écarter une cause passagère (infection, "
     "examen récent).</li>",
     "<li><strong>تحليل جديد</strong> بعد بضعة أسابيع، لاستبعاد سبب عابر (التهاب، أو فحص حديث).</li>"),
    ("<li><strong>Une IRM de la prostate</strong> pour repérer une éventuelle zone suspecte.</li>",
     "<li><strong>رنين مغناطيسي للبروستاتا</strong> لرصد منطقة مشبوهة محتملة.</li>"),
    ("<li><strong>Des biopsies</strong> si l'IRM le justifie : ce sont elles qui confirment ou non le cancer, et précisent "
     "son agressivité.</li>",
     "<li><strong>خزعات</strong> إذا برّرها الرنين المغناطيسي: فهي التي تؤكد السرطان أو تنفيه، وتحدّد درجة عدوانيته."
     "</li>"),
    ("<p>Si un cancer est confirmé, de nombreuses options existent, parfois une simple surveillance pour les formes peu "
     'agressives. Voir <a href="cancer-prostate-casablanca">le cancer de la prostate et ses traitements</a>.</p>',
     "<p>إذا تأكّد السرطان، فهناك خيارات عديدة، وأحيانًا مجرد مراقبة للأشكال قليلة العدوانية. اطّلع على "
     '<a href="cancer-prostate-casablanca">سرطان البروستاتا وعلاجاته</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer de la prostate est "
     "confirmé, elle vous explique les options en lien avec votre urologue, puis assure la radiothérapie, la curiethérapie "
     "ou l'hormonothérapie si elles sont proposées.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا تأكّد "
     "سرطان البروستاتا، تشرح لك الخيارات بالتنسيق مع طبيب المسالك البولية، ثم تتولّى العلاج بالأشعة، أو العلاج الإشعاعي "
     "الموضعي، أو العلاج الهرموني إذا اقتُرحت.</p>"),
    ("<summary><span class=q>Un PSA élevé <span class=nw>veut-il</span> dire cancer ?</span></summary>",
     "<summary>هل يعني ارتفاع المستضد البروستاتي النوعي الإصابة بالسرطان؟</summary>"),
    ("<summary><span class=q>Se lever la nuit pour uriner, <span class=nw>est-ce</span> grave ?</span></summary>",
     "<summary>هل الاستيقاظ ليلًا للتبول أمر خطير؟</summary>"),
    ("<summary><span class=q>Le cancer de la prostate se <span class=nw>soigne-t-il</span> bien ?</span></summary>",
     "<summary>هل يُعالَج سرطان البروستاتا جيدًا؟</summary>"),
    ("<li><strong>Association Française d'Urologie (AFU)</strong> — Recommandations sur le cancer de la prostate.</li>",
     "<li><strong>الجمعية الفرنسية لطب المسالك البولية (AFU)</strong>: توصيات حول سرطان البروستاتا.</li>"),
    ("<li><strong>EAU</strong> — European Association of Urology, Prostate cancer guidelines.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU)</strong>: إرشادات حول سرطان البروستاتا.</li>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Les cancers de la prostate.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: سرطانات البروستاتا.</li>"),
]

D = {
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "des difficultés à uriner, un jet faible ou qui s'interrompt ;": "صعوبات في التبول، أو تدفق ضعيف أو متقطع؛",
    "des envies fréquentes d'uriner, surtout la nuit, ou l'impression de ne pas vider la vessie ;":
        "رغبة متكررة في التبول، خاصة ليلًا، أو الإحساس بعدم إفراغ المثانة؛",
    "du sang dans les urines ou dans le sperme ;": "دم في البول أو في السائل المنوي؛",
    "des troubles de l'érection récents ;": "اضطرابات حديثة في الانتصاب؛",
    "des douleurs dans le bas du dos, le bassin ou les hanches qui persistent, avec fatigue ou perte de poids.":
        "آلام مستمرة في أسفل الظهر، أو الحوض، أو الوركين، مع تعب أو فقدان للوزن.",
    "Le dépistage : PSA et examen": "الكشف: المستضد البروستاتي النوعي والفحص",
    "Pas de facteur de risque particulier": "لا يوجد عامل خطر خاص",
    "À partir de 50 ans": "ابتداءً من سن 50",
    "Père ou frère atteint, origine africaine subsaharienne": "أب أو أخ مصاب، أو أصول إفريقية من جنوب الصحراء",
    "À partir de 45 ans": "ابتداءً من سن 45",
    "Plusieurs cas jeunes dans la famille ou anomalie génétique connue":
        "عدة حالات في سن مبكرة داخل العائلة، أو خلل جيني معروف",
    "Dès 40 ans": "منذ سن 40",
    "Que se passe-t-il si le PSA est élevé ?": "ماذا يحدث إذا كان المستضد البروستاتي النوعي مرتفعًا؟",
    "Les facteurs de risque": "عوامل الخطر",
    "l'âge : le risque augmente après 50 ans ;": "السن: يزداد الخطر بعد سن 50؛",
    "un père ou un frère atteint ;": "أب أو أخ مصاب؛",
    "une origine africaine subsaharienne ;": "أصول إفريقية من جنوب الصحراء؛",
    "certaines anomalies génétiques familiales ;": "بعض الاختلالات الجينية العائلية؛",
    "le surpoids et la sédentarité, sur lesquels on peut agir.": "زيادة الوزن وقلة الحركة، وهما عاملان يمكن التأثير فيهما.",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام بالدار البيضاء "
        "(سيدي البرنوصي).",
    "Un PSA élevé ou une biopsie positive ?": "مستضد بروستاتي نوعي مرتفع أو خزعة إيجابية؟",
    "Questions fréquentes sur les symptômes du cancer de la prostate": f"أسئلة شائعة حول {NOM}",
    "Quels sont les premiers symptômes du cancer de la prostate ?": "ما الأعراض الأولى لسرطان البروستاتا؟",
    "Souvent aucun. Quand ils apparaissent, ce sont surtout des troubles urinaires, qui ont le plus souvent une cause "
    "bénigne.":
        "غالبًا لا شيء. وحين تظهر، تكون في الغالب اضطرابات في التبول، يكون سببها حميدًا في أغلب الأحيان.",
    "Non. Le PSA augmente aussi avec une prostate augmentée de volume ou une infection. D'autres examens sont nécessaires.":
        "لا. فالمستضد البروستاتي النوعي يرتفع أيضًا مع تضخّم حجم البروستاتا أو مع الالتهاب. وتلزم فحوصات أخرى.",
    "À partir de quel âge faire un PSA ?": "ابتداءً من أي سن يُجرى تحليل المستضد البروستاتي النوعي؟",
    "Le dépistage est discuté avec votre médecin à partir de 50 ans, dès 45 ans en cas d'antécédent familial ou d'origine "
    "africaine subsaharienne.":
        "يُناقَش الكشف مع طبيبك ابتداءً من سن 50، ومنذ سن 45 في حال وجود سوابق عائلية أو أصول إفريقية من جنوب الصحراء.",
    "C'est fréquent après 50 ans et le plus souvent lié à une hypertrophie bénigne. Un avis médical permet de le vérifier.":
        "هو أمر شائع بعد سن 50، ويرتبط في الغالب بتضخّم حميد. ويتيح الرأي الطبي التحقق من ذلك.",
    "Découvert tôt, il se traite très bien. Certaines formes peu agressives sont seulement surveillées.":
        "إذا اكتُشف مبكرًا، فإنه يُعالَج جيدًا جدًا. وبعض الأشكال قليلة العدوانية تخضع للمراقبة فقط.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
