#!/usr/bin/env python3
"""Page arabe « Symptômes du cancer du sein » (ar/symptomes-cancer-sein-casablanca.html).

Usage : python3 scripts/arabe/symptomes_cancer_sein_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "symptomes-cancer-sein-casablanca"
DATE = "2026-12-05"
NOM = "أعراض سرطان الثدي"
TITRE = f"{NOM}: علامات ينبغي معرفتها | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: الكتلة، والجلد، والحلمة، وشكل الثدي. أفكار شائعة خاطئة، وعوامل الخطر، والفحوصات. "
               "د. غيثة بنتهيلة، الدار البيضاء.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Symptômes du '
     "cancer du sein</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Symptômes du cancer du sein : les signes à ne pas ignorer</h1>',
     f'<h1 class="pg-h1">{NOM}: علامات لا ينبغي تجاهلها</h1>'),
    ('<p class="pg-lead"><strong>Le signe le plus fréquent est une boule dans le sein ou sous le bras, souvent '
     "indolore.</strong> D'autres changements doivent aussi faire consulter : peau rouge ou en « peau d'orange », mamelon "
     "qui se rétracte ou qui coule, sein qui change de forme. La plupart des boules ne sont pas des cancers, mais tout "
     "changement qui persiste doit être examiné par un médecin.</p>",
     '<p class="pg-lead"><strong>العلامة الأكثر شيوعًا هي كتلة في الثدي أو تحت الإبط، غالبًا دون ألم.</strong> وهناك '
     "تغيّرات أخرى تستوجب أيضًا الاستشارة: جلد أحمر أو بمظهر «قشرة البرتقال»، وحلمة تنكمش إلى الداخل أو يسيل منها إفراز، "
     "وثدي يتغيّر شكله. ومعظم الكتل ليست سرطانات، لكن يجب أن يفحص الطبيب كل تغيّر مستمر.</p>"),
    ('alt="Symptômes du cancer du sein"', f'alt="{NOM}"'),
    ("<strong>Consultez si vous remarquez :</strong>", "<strong>استشيري الطبيب إذا لاحظتِ:</strong>"),
    ("<li><strong>La plupart des boules sont bénignes</strong> : kystes ou fibroadénomes. Seuls l'examen, l'imagerie et "
     "parfois une biopsie permettent de trancher.</li>",
     "<li><strong>معظم الكتل حميدة</strong>: أكياس أو أورام غدية ليفية. ولا يتيح الحسم إلا الفحص السريري، والتصوير، "
     "وأحيانًا الخزعة.</li>"),
    ("<li><strong>Un cancer débutant fait rarement mal.</strong> À l'inverse, une douleur des seins liée aux règles est "
     "fréquente et bénigne.</li>",
     "<li><strong>نادرًا ما يسبّب السرطان في بدايته ألمًا.</strong> وعلى العكس، فإن ألم الثديين المرتبط بالدورة الشهرية "
     "شائع وحميد.</li>"),
    ("<li><strong>Il peut survenir avant 50 ans</strong>, surtout en cas d'antécédents familiaux.</li>",
     "<li><strong>يمكن أن يظهر قبل سن 50</strong>، خاصة في حال وجود سوابق عائلية.</li>"),
    ("<li><strong>Une mammographie normale ne suffit pas</strong> si vous sentez une anomalie : d'autres examens peuvent "
     "être nécessaires.</li>",
     "<li><strong>لا يكفي تصوير الثدي الشعاعي السليم</strong> إذا أحسستِ بشيء غير طبيعي: فقد تلزم فحوصات أخرى.</li>"),
    ('<li><strong>Il peut ne donner aucun signe</strong> : c\'est tout l\'intérêt du <a href="depistage-cancer-sein-'
     'casablanca">dépistage</a>.</li>',
     '<li><strong>قد لا يسبّب أي علامة</strong>: وهنا تكمن أهمية <a href="depistage-cancer-sein-casablanca">الكشف</a>.'
     "</li>"),
    ("<li><strong>Consultez votre médecin ou votre gynécologue</strong>, sans paniquer.</li>",
     "<li><strong>استشيري طبيبك أو طبيبك المختص في أمراض النساء</strong>، دون ذعر.</li>"),
    ("<li><strong>Une mammographie et une échographie</strong> sont demandées selon votre âge ; parfois une IRM.</li>",
     "<li><strong>يُطلب تصوير الثدي الشعاعي والتصوير بالصدى</strong> حسب سنّك؛ وأحيانًا رنين مغناطيسي.</li>"),
    ("<li><strong>Une biopsie</strong> est faite si une image est suspecte : c'est elle qui confirme ou non le "
     "diagnostic.</li>",
     "<li><strong>تُجرى خزعة</strong> إذا كانت إحدى الصور مشبوهة: فهي التي تؤكد التشخيص أو تنفيه.</li>"),
    ("<li><strong>Si un cancer est confirmé</strong>, une consultation d'oncologie est organisée rapidement. Voir "
     '<a href="cancer-sein-casablanca">le cancer du sein et ses traitements</a>.</li>',
     "<li><strong>إذا تأكّد السرطان</strong>، تُنظَّم استشارة في طب الأورام بسرعة. اطّلعي على "
     '<a href="cancer-sein-casablanca">سرطان الثدي وعلاجاته</a>.</li>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer du sein est "
     "suspecté ou confirmé, elle vous aide à organiser le bilan avec votre gynécologue ou votre chirurgien, puis assure "
     "les traitements médicaux et la radiothérapie.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا اشتُبه في "
     "سرطان الثدي أو تأكّد، تساعدك في تنظيم الفحوصات التقييمية مع طبيبك المختص في أمراض النساء أو جرّاحك، ثم تتولّى "
     "العلاجات الدوائية والعلاج بالأشعة.</p>"),
    ("<summary><span class=q>Une boule dans le sein <span class=nw>est-elle</span> forcément un cancer ?</span></summary>",
     "<summary>هل الكتلة في الثدي سرطان بالضرورة؟</summary>"),
    ("<summary><span class=q>Le cancer du sein <span class=nw>fait-il</span> mal ?</span></summary>",
     "<summary>هل سرطان الثدي مؤلم؟</summary>"),
    ("<summary><span class=q>Un écoulement du mamelon <span class=nw>est-il</span> grave ?</span></summary>",
     "<summary>هل الإفراز من الحلمة خطير؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> avoir un cancer du sein avant 40 ans ?</span></summary>",
     "<summary>هل يمكن الإصابة بسرطان الثدي قبل سن 40؟</summary>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Les cancers du sein.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: سرطانات الثدي.</li>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral (cancer du sein).</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة "
     "(سرطان الثدي).</li>"),
    ("<li><strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.</li>",
     "<li><strong>وزارة الصحة المغربية</strong>: المخطط الوطني للوقاية من السرطان ومكافحته.</li>"),
]

D = {
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "une boule nouvelle dans le sein ou sous le bras, qui persiste après les règles ;":
        "كتلة جديدة في الثدي أو تحت الإبط، تستمر بعد الدورة الشهرية؛",
    "un sein qui change de forme ou de volume, une peau qui se creuse ;": "ثدي يتغيّر شكله أو حجمه، أو جلد ينخسف؛",
    "une peau rouge, chaude, épaissie ou en « peau d'orange » ;": "جلد أحمر، أو ساخن، أو سميك، أو بمظهر «قشرة البرتقال»؛",
    "un mamelon qui se rétracte, qui coule (surtout du sang) ou qui reste irrité ;":
        "حلمة تنكمش إلى الداخل، أو يسيل منها إفراز (خاصة الدم)، أو تبقى متهيّجة؛",
    "une douleur localisée qui dure plusieurs semaines, sans lien avec les règles.":
        "ألم موضعي يدوم عدة أسابيع، دون علاقة بالدورة الشهرية.",
    "Ce qu'il faut savoir pour ne pas s'inquiéter à tort, ni trop tard": "ما يجب معرفته حتى لا تقلقي دون داعٍ، ولا بعد فوات الأوان",
    "Ils ne veulent pas dire qu'un cancer surviendra, mais justifient une surveillance plus attentive :":
        "لا تعني أن السرطان سيظهر حتمًا، لكنها تبرّر مراقبة أكثر انتباهًا:",
    "l'âge, surtout après 50 ans ;": "السن، خاصة بعد 50 سنة؛",
    "un cancer du sein ou de l'ovaire chez une proche (mère, sœur, fille), surtout jeune : une consultation de génétique "
    "peut être proposée ;":
        "سرطان الثدي أو المبيض لدى قريبة (الأم، أو الأخت، أو البنت)، خاصة في سن مبكرة: وقد تُقترح استشارة في علم الوراثة؛",
    "un antécédent personnel de cancer ou de lésion à risque du sein ;": "سوابق شخصية لسرطان الثدي أو لآفة ثديية خطرة؛",
    "un traitement hormonal de la ménopause prolongé ;": "علاج هرموني مطوَّل لسن اليأس؛",
    "le surpoids, la sédentarité, l'alcool et le tabac, sur lesquels on peut agir.":
        "زيادة الوزن، وقلة الحركة، والكحول، والتبغ، وهي عوامل يمكن التأثير فيها.",
    "Que faire et quels examens ?": "ما العمل وما الفحوصات؟",
    "Une mammographie ou une biopsie vous inquiète ?": "يقلقك تصوير شعاعي للثدي أو خزعة؟",
    "Questions fréquentes sur les symptômes du cancer du sein": f"أسئلة شائعة حول {NOM}",
    "Quel est le premier signe du cancer du sein ?": "ما العلامة الأولى لسرطان الثدي؟",
    "Le plus souvent une boule dans le sein ou sous le bras, généralement indolore. Il peut aussi n'y avoir aucun signe, "
    "d'où l'intérêt du dépistage.":
        "في الغالب كتلة في الثدي أو تحت الإبط، عادة دون ألم. وقد لا توجد أي علامة، ومن هنا أهمية الكشف.",
    "Non. La plupart des boules sont bénignes (kyste, fibroadénome). Mais toute boule nouvelle qui persiste doit être "
    "examinée.":
        "لا. فمعظم الكتل حميدة (كيس، أو ورم غدي ليفي). لكن يجب فحص كل كتلة جديدة تستمر.",
    "Rarement au début. Une douleur liée aux règles est fréquente et bénigne ; une douleur localisée qui dure doit être "
    "vérifiée.":
        "نادرًا في البداية. فالألم المرتبط بالدورة الشهرية شائع وحميد؛ أما الألم الموضعي الذي يدوم فيجب التحقق منه.",
    "Souvent non, mais un écoulement spontané d'un seul sein, surtout avec du sang, doit faire consulter.":
        "غالبًا لا، لكن الإفراز التلقائي من ثدي واحد، خاصة إذا كان مصحوبًا بالدم، يستوجب الاستشارة.",
    "Oui, c'est moins fréquent mais possible, surtout en cas d'antécédents familiaux.":
        "نعم، هذا أقل شيوعًا لكنه ممكن، خاصة في حال وجود سوابق عائلية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
