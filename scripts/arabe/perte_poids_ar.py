#!/usr/bin/env python3
"""Page arabe « Perte de poids inexpliquée » (ar/perte-poids-cancer-casablanca.html).

Usage : python3 scripts/arabe/perte_poids_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "perte-poids-cancer-casablanca"
DATE = "2026-12-05"
NOM = "فقدان الوزن غير المبرَّر"
TITRE = f"{NOM}: هل هو علامة على السرطان؟ | د. بنتهيلة"
DESCRIPTION = ("فقدان الوزن دون حمية: متى تستشير الطبيب، والأسباب الشائعة، والعلاقة بالسرطان، والفحوصات المفيدة. "
               "د. غيثة بنتهيلة، طبيبة الأورام بالدار البيضاء.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Perte de poids '
     "inexpliquée</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Perte de poids rapide : <span class=nw>peut-elle</span> être un signe de cancer ?</h1>',
     '<h1 class="pg-h1">فقدان الوزن السريع: هل يمكن أن يكون علامة على السرطان؟</h1>'),
    ('<p class="pg-lead"><strong>Une perte de poids sans régime a souvent une cause bénigne</strong> (stress, thyroïde, '
     "diabète, problème digestif, infection), mais elle peut aussi révéler un cancer. Perdre plus de <strong>5 % de son "
     "poids en quelques mois sans le vouloir</strong>, soit environ 3 à 4 kg pour une personne de 70 kg, doit faire "
     "consulter votre médecin.</p>",
     '<p class="pg-lead"><strong>لفقدان الوزن دون حمية سبب حميد في الغالب</strong> (التوتر، أو الغدة الدرقية، أو '
     "السكري، أو مشكلة هضمية، أو التهاب)، لكنه قد يكشف أيضًا عن سرطان. وفقدان أكثر من <strong>5% من الوزن في بضعة أشهر "
     "دون قصد</strong>، أي نحو 3 إلى 4 كيلوغرامات لشخص وزنه 70 كيلوغرامًا، يستوجب استشارة طبيبك.</p>"),
    ('alt="Perte de poids inexpliquée"', f'alt="{NOM}"'),
    ('<h2 id="quand">Quand <span class=nw>faut-il</span> consulter ?</h2>', '<h2 id="quand">متى يجب استشارة الطبيب؟</h2>'),
    ("<strong>Consultez si la perte de poids :</strong>", "<strong>استشر الطبيب إذا كان فقدان الوزن:</strong>"),
    ("<thead><tr><th>Cause</th><th>Exemples</th></tr></thead>", "<thead><tr><th>السبب</th><th>أمثلة</th></tr></thead>"),
    ('data-label="Cause"', 'data-label="السبب"'),
    ('data-label="Exemples"', 'data-label="أمثلة"'),
    ('<h2 id="cancer">Pourquoi un cancer <span class=nw>fait-il</span> maigrir ?</h2>',
     '<h2 id="cancer">لماذا يسبّب السرطان النحول؟</h2>'),
    ("<p>Pendant les traitements, garder son poids est important : cela aide à mieux les supporter. Voir "
     '<a href="radiotherapie-alimentation-casablanca">l\'alimentation pendant les traitements</a>.</p>',
     "<p>خلال العلاجات، من المهم الحفاظ على الوزن: فذلك يساعد على تحمّلها بشكل أفضل. اطّلع على "
     '<a href="radiotherapie-alimentation-casablanca">التغذية خلال العلاجات</a>.</p>'),
    ("<li><strong>Une consultation chez votre médecin</strong>, avec un examen complet et la courbe de votre poids.</li>",
     "<li><strong>استشارة لدى طبيبك</strong>، مع فحص سريري كامل ومنحنى تطوّر وزنك.</li>"),
    ("<li><strong>Une prise de sang</strong> : globules, sucre, thyroïde, inflammation, foie, reins.</li>",
     "<li><strong>تحليل دم</strong>: الكريات، والسكر، والغدة الدرقية، ومؤشرات الالتهاب، والكبد، والكلى.</li>"),
    ("<li><strong>Selon les signes</strong> : échographie ou scanner, fibroscopie de l'estomac, coloscopie, radiographie "
     "ou scanner du thorax.</li>",
     "<li><strong>حسب العلامات</strong>: تصوير بالصدى أو سكانير، وتنظير ليفي للمعدة، وتنظير القولون، وصورة بالأشعة "
     "السينية أو سكانير للصدر.</li>"),
    ('<p>Voir aussi <a href="ganglion-gonfle-cancer-casablanca">ganglion gonflé</a> et '
     '<a href="essoufflement-fatigue-cancer-casablanca">fatigue inexpliquée</a>.</p>',
     '<p>اطّلع أيضًا على <a href="ganglion-gonfle-cancer-casablanca">العقدة اللمفاوية المنتفخة</a> و'
     '<a href="essoufflement-fatigue-cancer-casablanca">التعب غير المبرَّر</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si le bilan oriente vers un "
     "cancer, elle peut organiser la suite des examens avec votre médecin, puis assurer le traitement. Pendant les "
     "traitements, elle veille à votre poids et à votre alimentation, avec l'aide d'un diététicien si besoin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا وجّهت "
     "الفحوصات نحو السرطان، يمكنها تنظيم بقية الفحوصات مع طبيبك، ثم تتولّى العلاج. وخلال العلاجات، تحرص على وزنك "
     "وتغذيتك، بمساعدة أخصائي تغذية عند الحاجة.</p>"),
    ("<summary><span class=q>À partir de combien de kilos <span class=nw>faut-il</span> s'inquiéter ?</span></summary>",
     "<summary>ابتداءً من كم كيلوغرامًا يجب القلق؟</summary>"),
    ("<summary><span class=q>Maigrir sans raison, <span class=nw>est-ce</span> forcément un cancer ?</span></summary>",
     "<summary>هل النحول دون سبب سرطان بالضرورة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> manger plus pendant un traitement du cancer ?</span></summary>",
     "<summary>هل يجب الإكثار من الأكل خلال علاج السرطان؟</summary>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral (perte de poids inexpliquée).</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة "
     "(فقدان الوزن غير المبرَّر).</li>"),
    ("<li><strong>Haute Autorité de Santé (HAS)</strong> — Diagnostic de la dénutrition chez l'adulte.</li>",
     "<li><strong>الهيئة العليا للصحة بفرنسا (HAS)</strong>: تشخيص سوء التغذية لدى البالغين.</li>"),
    ("<li><strong>ESPEN</strong> — Recommandations sur la nutrition du patient atteint de cancer.</li>",
     "<li><strong>الجمعية الأوروبية للتغذية السريرية والأيض (ESPEN)</strong>: توصيات حول تغذية مريض السرطان.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "Quand faut-il consulter ?": "متى يجب استشارة الطبيب؟",
    "survient sans régime ni changement de vos habitudes ;": "يحدث دون حمية ولا تغيير في عاداتك؛",
    "dépasse 5 % de votre poids en quelques mois, ou continue ;": "يتجاوز 5% من وزنك في بضعة أشهر، أو يستمر؛",
    "s'accompagne de fatigue, de fièvre, de sueurs la nuit, de douleurs, de troubles digestifs, d'un ganglion ou d'un "
    "saignement inhabituel.":
        "مصحوبًا بتعب، أو حمّى، أو تعرّق ليلي، أو آلام، أو اضطرابات هضمية، أو عقدة لمفاوية، أو نزيف غير معتاد.",
    "Hormonale": "هرموني",
    "Thyroïde trop active, diabète déséquilibré": "فرط نشاط الغدة الدرقية، وسكري غير متوازن",
    "Digestive": "هضمي",
    "Ulcère, maladie inflammatoire de l'intestin, intolérance au gluten":
        "القرحة، والمرض الالتهابي للأمعاء، وعدم تحمّل الغلوتين",
    "Infectieuse": "عدوى",
    "Tuberculose, parasites, autres infections chroniques": "السلّ، والطفيليات، والالتهابات المزمنة الأخرى",
    "Psychologique": "نفسي",
    "Stress, dépression, anxiété": "التوتر، والاكتئاب، والقلق",
    "Médicaments": "الأدوية",
    "Certains traitements diminuent l'appétit": "بعض العلاجات تقلّل الشهية",
    "Maladie d'un organe": "مرض أحد الأعضاء",
    "Cœur, reins, foie": "القلب، والكلى، والكبد",
    "Cancer": "السرطان",
    "Estomac, pancréas, œsophage, côlon, foie, poumon, lymphome, ovaire…":
        "المعدة، والبنكرياس، والمريء، والقولون، والكبد، والرئة، واللمفوما، والمبيض…",
    "Pourquoi un cancer fait-il maigrir ?": "لماذا يسبّب السرطان النحول؟",
    "Un cancer peut faire perdre du poids parce qu'il gêne l'alimentation (difficulté à avaler, estomac vite plein), parce "
    "qu'il perturbe la digestion, ou parce qu'il provoque une inflammation qui fait fondre les muscles, même quand on mange "
    "normalement.":
        "قد يسبّب السرطان فقدان الوزن لأنه يعيق الأكل (صعوبة في البلع، أو امتلاء المعدة بسرعة)، أو لأنه يخلّ بالهضم، أو "
        "لأنه يُحدث التهابًا يُذيب العضلات، حتى مع الأكل بشكل طبيعي.",
    "Questions fréquentes sur la perte de poids inexpliquée": f"أسئلة شائعة حول {NOM}",
    "Une perte de plus de 5 % du poids en quelques mois sans le vouloir, soit 3 à 4 kg pour 70 kg, doit faire consulter.":
        "فقدان أكثر من 5% من الوزن في بضعة أشهر دون قصد، أي 3 إلى 4 كيلوغرامات لوزن 70 كيلوغرامًا، يستوجب الاستشارة.",
    "Non. Les causes les plus fréquentes sont le stress, la thyroïde, le diabète, un problème digestif ou une infection.":
        "لا. فالأسباب الأكثر شيوعًا هي التوتر، والغدة الدرقية، والسكري، أو مشكلة هضمية، أو التهاب.",
    "Quels cancers font maigrir ?": "ما السرطانات التي تسبّب النحول؟",
    "Surtout les cancers digestifs (estomac, pancréas, œsophage), du poumon, les lymphomes et le cancer de l'ovaire, mais "
    "tous peuvent le faire.":
        "خاصة السرطانات الهضمية (المعدة، والبنكرياس، والمريء)، وسرطان الرئة، واللمفومات، وسرطان المبيض، لكن جميعها قد "
        "تسبّب ذلك.",
    "Votre médecin traitant d'abord. Il demandera les premiers examens et vous orientera si besoin.":
        "طبيبك المعالج أولًا. سيطلب الفحوصات الأولى ويوجّهك عند الحاجة.",
    "Il faut surtout éviter de perdre du poids : des repas plus fréquents et riches en protéines aident. Un diététicien "
    "peut vous conseiller.":
        "يجب خاصة تجنّب فقدان الوزن: فالوجبات الأكثر تكرارًا والغنية بالبروتينات تساعد. ويمكن لأخصائي تغذية أن ينصحك.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
