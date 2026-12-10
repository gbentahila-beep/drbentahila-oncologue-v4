#!/usr/bin/env python3
"""Page arabe « Douleur thoracique » (ar/douleur-thoracique-oncologue-casablanca.html).

Usage : python3 scripts/arabe/douleur_thoracique_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "douleur-thoracique-oncologue-casablanca"
DATE = "2026-12-05"
NOM = "ألم الصدر"
TITRE = f"{NOM}: حالة مستعجلة أم سرطان؟ | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: التعرّف على الحالة المستعجلة، والأسباب الشائعة، ومتى يجب التفكير في السرطان، وما الفحوصات "
               "اللازمة. د. غيثة بنتهيلة، الدار البيضاء.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Douleur '
     "thoracique</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Douleur thoracique : <span class=nw>faut-il</span> consulter un oncologue à Casablanca ?</h1>',
     f'<h1 class="pg-h1">{NOM}: هل يجب استشارة طبيب الأورام بالدار البيضاء؟</h1>'),
    ('<p class="pg-lead"><strong>Une douleur dans la poitrine est rarement due à un cancer.</strong> Elle vient le plus '
     "souvent des muscles, des côtes, de l'estomac ou du stress. Mais une douleur brutale, qui serre ou qui s'accompagne "
     "d'un essoufflement peut être une urgence cardiaque : <strong>rendez-vous immédiatement aux urgences</strong>. Une "
     "douleur qui dure des semaines, surtout chez un fumeur, mérite un bilan.</p>",
     '<p class="pg-lead"><strong>نادرًا ما يعود الألم في الصدر إلى السرطان.</strong> فمصدره في الغالب العضلات، أو '
     "الأضلاع، أو المعدة، أو التوتر. لكن الألم المفاجئ، أو الضاغط، أو المصحوب بضيق في التنفس قد يكون حالة قلبية "
     "مستعجلة: <strong>توجّه فورًا إلى قسم المستعجلات</strong>. أما الألم الذي يدوم أسابيع، خاصة لدى المدخّن، فيستحق "
     "فحوصات تقييمية.</p>"),
    ('alt="Douleur thoracique"', f'alt="{NOM}"'),
    ("<strong>Allez aux urgences sans attendre si la douleur :</strong>",
     "<strong>توجّه إلى المستعجلات دون انتظار إذا كان الألم:</strong>"),
    ("<thead><tr><th>Origine</th><th>Exemples</th></tr></thead>",
     "<thead><tr><th>المصدر</th><th>أمثلة</th></tr></thead>"),
    ('data-label="Origine"', 'data-label="المصدر"'),
    ('data-label="Exemples"', 'data-label="أمثلة"'),
    ('<p>Voir aussi <a href="symptomes-cancer-poumon-casablanca">les symptômes du cancer du poumon</a> et '
     '<a href="metastases-osseuses-casablanca">les métastases osseuses</a>.</p>',
     '<p>اطّلع أيضًا على <a href="symptomes-cancer-poumon-casablanca">أعراض سرطان الرئة</a> و'
     '<a href="metastases-osseuses-casablanca">النقائل العظمية</a>.</p>'),
    ("<li><strong>Un examen par votre médecin</strong>, un électrocardiogramme et une prise de sang pour écarter une cause "
     "cardiaque.</li>",
     "<li><strong>فحص لدى طبيبك</strong>، وتخطيط كهربائي للقلب، وتحليل دم لاستبعاد سبب قلبي.</li>"),
    ("<li><strong>Un scanner du thorax</strong> si la douleur persiste, surtout chez un fumeur.</li>",
     "<li><strong>سكانير الصدر</strong> إذا استمر الألم، خاصة لدى المدخّن.</li>"),
    ("<li><strong>D'autres examens</strong> selon les résultats : imagerie des os, TEP-scanner, biopsie.</li>",
     "<li><strong>فحوصات أخرى</strong> حسب النتائج: تصوير العظام، والتصوير المقطعي بالإصدار البوزيتروني، والخزعة.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un examen montre une anomalie "
     "suspecte, elle peut organiser la suite du bilan avec votre médecin, puis assurer le traitement si un cancer est "
     "confirmé. La radiothérapie peut aussi soulager efficacement une douleur liée à une atteinte osseuse.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا أظهر فحص "
     "شذوذًا مشبوهًا، يمكنها تنظيم بقية الفحوصات التقييمية مع طبيبك، ثم تتولّى العلاج إذا تأكّد السرطان. كما يمكن للعلاج "
     "بالأشعة أن يخفّف بفعالية الألم المرتبط بإصابة العظام.</p>"),
    ("<summary><span class=q>Une douleur dans la poitrine <span class=nw>peut-elle</span> être un cancer ?</span></summary>",
     "<summary>هل يمكن أن يكون الألم في الصدر سرطانًا؟</summary>"),
    ("<summary><span class=q>Quand <span class=nw>faut-il</span> aller aux urgences ?</span></summary>",
     "<summary>متى يجب التوجّه إلى المستعجلات؟</summary>"),
    ("<summary><span class=q>Une douleur quand j'appuie sur une côte, <span class=nw>est-ce</span> grave ?</span>"
     "</summary>",
     "<summary>هل الألم عند الضغط على أحد الأضلاع خطير؟</summary>"),
    ("<li><strong>ESC</strong> — European Society of Cardiology, recommandations sur la douleur thoracique.</li>",
     "<li><strong>الجمعية الأوروبية لطب القلب (ESC)</strong>: توصيات حول ألم الصدر.</li>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral.</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "D'abord : reconnaître une urgence": "أولًا: التعرّف على الحالة المستعجلة",
    "serre ou écrase la poitrine et dure plus de quelques minutes ;": "يضغط على الصدر أو يعصره ويدوم أكثر من بضع دقائق؛",
    "s'étend au bras, à la mâchoire, au dos ou à l'épaule ;": "يمتد إلى الذراع، أو الفك، أو الظهر، أو الكتف؛",
    "s'accompagne d'essoufflement, de sueurs, de nausées ou d'un malaise ;":
        "يصاحبه ضيق في التنفس، أو تعرّق، أو غثيان، أو إغماء؛",
    "apparaît brutalement avec un essoufflement important ou des crachats de sang.":
        "يظهر فجأة مع ضيق شديد في التنفس أو بصاق مصحوب بالدم.",
    "Ces signes peuvent correspondre à un problème du cœur, à un caillot dans le poumon (embolie pulmonaire) ou à un "
    "autre problème urgent. Ne prenez pas la route seul : faites-vous accompagner ou appelez les secours.":
        "قد تدل هذه العلامات على مشكلة في القلب، أو جلطة في الرئة (انصمام رئوي)، أو مشكلة مستعجلة أخرى. لا تقُد السيارة "
        "وحدك: اطلب من أحد مرافقتك أو اتصل بالإسعاف.",
    "Les causes les plus fréquentes": "الأسباب الأكثر شيوعًا",
    "Muscles et côtes": "العضلات والأضلاع",
    "Contracture, douleur d'un cartilage, choc ; la douleur est réveillée quand on appuie":
        "تشنّج عضلي، أو ألم في غضروف، أو صدمة؛ ويظهر الألم عند الضغط",
    "Digestive": "هضمي",
    "Reflux avec brûlures derrière le sternum": "ارتجاع مع حرقة خلف عظم القص",
    "Nerfs": "الأعصاب",
    "Névralgie, zona (douleur en bande d'un côté avec des boutons)":
        "ألم عصبي، أو الحزام الناري (ألم على شكل شريط في جانب واحد مع بثور)",
    "Poumons": "الرئتان",
    "Infection, inflammation de la plèvre": "التهاب، أو التهاب غشاء الجنب",
    "Stress et anxiété": "التوتر والقلق",
    "Après avoir écarté les autres causes": "بعد استبعاد الأسباب الأخرى",
    "Cancer (plus rarement)": "السرطان (بشكل أندر)",
    "Poumon, atteinte de la plèvre ou d'un os, œsophage": "الرئة، أو إصابة غشاء الجنب أو أحد العظام، أو المريء",
    "Quand penser à un cancer ?": "متى يجب التفكير في السرطان؟",
    "Une douleur thoracique doit faire chercher un cancer surtout si elle :":
        "يستوجب ألم الصدر البحث عن سرطان خاصة إذا كان:",
    "dure depuis plusieurs semaines et ne s'améliore pas ;": "يدوم منذ عدة أسابيع ولا يتحسّن؛",
    "est localisée sur une côte, le sternum ou la colonne et réveille la nuit ;":
        "متمركزًا في أحد الأضلاع، أو عظم القص، أو العمود الفقري، ويوقظ من النوم ليلًا؛",
    "s'accompagne d'une toux qui dure, de crachats de sang, d'un essoufflement, d'une voix enrouée ou d'une perte de "
    "poids ;":
        "مصحوبًا بسعال يدوم، أو بصاق مصحوب بالدم، أو ضيق في التنفس، أو بحّة في الصوت، أو فقدان للوزن؛",
    "survient chez un fumeur, une personne exposée à l'amiante ou ayant déjà eu un cancer.":
        "يظهر لدى مدخّن، أو شخص تعرّض للأميانت، أو سبق أن أُصيب بالسرطان.",
    "Quel bilan ?": "ما الفحوصات التقييمية؟",
    "L'oncologue intervient si le bilan montre une anomalie évocatrice d'un cancer.":
        "يتدخل طبيب الأورام إذا أظهرت الفحوصات شذوذًا يوحي بالسرطان.",
    "Un scanner a montré une anomalie ?": "أظهر السكانير شذوذًا؟",
    "Questions fréquentes sur la douleur thoracique": f"أسئلة شائعة حول {NOM}",
    "Rarement. Elle vient le plus souvent des muscles, des côtes, de l'estomac ou du stress. Une douleur qui dure des "
    "semaines, surtout chez un fumeur, doit être vérifiée.":
        "نادرًا. فمصدره في الغالب العضلات، أو الأضلاع، أو المعدة، أو التوتر. أما الألم الذي يدوم أسابيع، خاصة لدى "
        "المدخّن، فيجب التحقق منه.",
    "Si la douleur serre la poitrine, s'étend au bras ou à la mâchoire, ou s'accompagne d'essoufflement, de sueurs ou "
    "d'un malaise.":
        "إذا كان الألم يضغط على الصدر، أو يمتد إلى الذراع أو الفك، أو يصاحبه ضيق في التنفس، أو تعرّق، أو إغماء.",
    "Le plus souvent, c'est une douleur musculaire ou d'un cartilage. Si elle persiste ou réveille la nuit, consultez.":
        "في الغالب، هو ألم عضلي أو غضروفي. وإذا استمر أو أيقظك ليلًا، فاستشر الطبيب.",
    "Quel examen faire ?": "أيّ فحص يجب إجراؤه؟",
    "Votre médecin commence par écarter une cause cardiaque. Un scanner du thorax est demandé si la douleur persiste ou "
    "s'il existe des signes associés.":
        "يبدأ طبيبك باستبعاد سبب قلبي. ويُطلب سكانير الصدر إذا استمر الألم أو وُجدت علامات مصاحبة.",
    "Votre médecin traitant d'abord, ou les urgences en cas de signe d'alerte. L'oncologue intervient si un cancer est "
    "suspecté.":
        "طبيبك المعالج أولًا، أو المستعجلات في حال وجود علامة إنذار. ويتدخل طبيب الأورام إذا اشتُبه في السرطان.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
