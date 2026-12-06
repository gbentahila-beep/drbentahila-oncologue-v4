#!/usr/bin/env python3
"""Page arabe « Dépistage du cancer du sein » (ar/depistage-cancer-sein-casablanca.html).

Usage : python3 scripts/arabe/depistage_cancer_sein_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "depistage-cancer-sein-casablanca"
DATE = "2026-12-05"
NOM = "الكشف عن سرطان الثدي"
TITRE = f"{NOM} في المغرب: أين، وفي أي سن؟ | د. بنتهيلة"
DESCRIPTION = (f"{NOM} في المغرب: فحص مجاني ابتداءً من سن 40 في المركز الصحي، والتصوير الشعاعي للثدي، وأين يُجرى، "
               "وشرح نتائج تصنيف ACR. د. غيثة بنتهيلة.")
VS, DC = "Votre situation", "Dépistage conseillé"
RA, CV = "Résultat (classification ACR)", "Ce que cela veut dire"
AR_VS, AR_DC = "حالتك", "الكشف الموصى به"
AR_RA, AR_CV = "النتيجة (تصنيف ACR)", "ما معناها"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Dépistage du '
     "cancer du sein</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Dépistage du cancer du sein au Maroc : où, à quel âge et avec quels examens ?</h1>',
     f'<h1 class="pg-h1">{NOM} في المغرب: أين، وفي أي سن، وبأي فحوصات؟</h1>'),
    ('<p class="pg-lead"><strong>Au Maroc, toute femme de 40 à 69 ans peut faire examiner ses seins gratuitement tous les 2 '
     "ans dans un centre de santé</strong>, dans le cadre du programme national. La mammographie complète cet examen, en "
     "particulier à partir de 50 ans, et plus tôt en cas d'antécédents familiaux. Découvert tôt, le cancer du sein se "
     "guérit dans la grande majorité des cas, avec des traitements plus légers.</p>",
     '<p class="pg-lead"><strong>في المغرب، يمكن لكل امرأة بين 40 و69 سنة أن تُجري فحصًا مجانيًا لثدييها كل سنتين في '
     "مركز صحي</strong>، في إطار البرنامج الوطني. ويُكمل التصوير الشعاعي للثدي هذا الفحص، خاصة ابتداءً من سن 50، وقبل "
     "ذلك في حال وجود سوابق عائلية. وإذا اكتُشف سرطان الثدي مبكرًا، فإنه يُشفى في الغالبية العظمى من الحالات، بعلاجات "
     "أخف.</p>"),
    ('alt="Dépistage du cancer du sein"', f'alt="{NOM}"'),
    (f"<thead><tr><th>{VS}</th><th>{DC}</th></tr></thead>", f"<thead><tr><th>{AR_VS}</th><th>{AR_DC}</th></tr></thead>"),
    (f'data-label="{VS}"', f'data-label="{AR_VS}"'),
    (f'data-label="{DC}"', f'data-label="{AR_DC}"'),
    (f"<thead><tr><th>{RA}</th><th>{CV}</th></tr></thead>", f"<thead><tr><th>{AR_RA}</th><th>{AR_CV}</th></tr></thead>"),
    (f'data-label="{RA}">ACR 0<', f'data-label="{AR_RA}">ACR 0<'),
    (f'data-label="{RA}">ACR 1 ou 2<', f'data-label="{AR_RA}">ACR 1 أو 2<'),
    (f'data-label="{RA}">ACR 3<', f'data-label="{AR_RA}">ACR 3<'),
    (f'data-label="{RA}">ACR 4 ou 5<', f'data-label="{AR_RA}">ACR 4 أو 5<'),
    (f'data-label="{CV}"', f'data-label="{AR_CV}"'),
    ("<li><strong>La mammographie</strong> : une radiographie des seins, l'examen de référence.</li>",
     "<li><strong>التصوير الشعاعي للثدي (الماموغرافيا)</strong>: صورة بالأشعة السينية للثديين، وهو الفحص المرجعي.</li>"),
    ("<li><strong>L'échographie</strong> : souvent ajoutée quand les seins sont denses, ce qui est fréquent chez les femmes "
     "jeunes, ou pour préciser une image.</li>",
     "<li><strong>التصوير بالصدى</strong>: يُضاف غالبًا حين يكون الثديان كثيفين، وهو أمر شائع لدى النساء الشابات، أو "
     "لتوضيح صورة.</li>"),
    ("<li><strong>L'IRM</strong> : réservée aux femmes à haut risque ou à certaines images difficiles à interpréter.</li>",
     "<li><strong>الرنين المغناطيسي</strong>: يُخصَّص للنساء المعرّضات لخطر مرتفع أو لبعض الصور التي يصعب تفسيرها.</li>"),
    ("<li><strong>L'examen par le médecin</strong> : palpation des seins et des aisselles.</li>",
     "<li><strong>الفحص لدى الطبيب</strong>: جسّ الثديين والإبطين.</li>"),
    ("<li><strong>L'autopalpation</strong> : utile pour bien connaître vos seins et repérer un changement, mais elle ne "
     "remplace pas la mammographie.</li>",
     "<li><strong>الفحص الذاتي بالجسّ</strong>: مفيد لمعرفة ثدييك جيدًا ورصد أي تغيّر، لكنه لا يعوّض التصوير الشعاعي "
     "للثدي.</li>"),
    ("<li><strong>Au centre de santé de votre quartier</strong> : de 40 à 69 ans, un médecin, une infirmière ou une "
     "sage-femme formés examinent vos seins, tous les 2 ans. L'examen et les explorations qui suivent sont gratuits.</li>",
     "<li><strong>في المركز الصحي لحيّك</strong>: من 40 إلى 69 سنة، يفحص ثدييك كل سنتين طبيب، أو ممرضة، أو قابلة "
     "مكوَّنون لذلك. والفحص والاستكشافات التي تليه مجانية.</li>"),
    ("<li><strong>Si l'examen montre une anomalie</strong>, vous êtes orientée vers un centre de détection précoce du "
     "cancer (il en existe dans toutes les régions) : un médecin vous réexamine et demande si besoin une mammographie, une "
     "échographie ou une biopsie.</li>",
     "<li><strong>إذا أظهر الفحص شذوذًا</strong>، تُوجَّهين إلى مركز للكشف المبكر عن السرطان (توجد في جميع الجهات): "
     "يعيد طبيب فحصك ويطلب عند الحاجة تصويرًا شعاعيًا للثدي، أو تصويرًا بالصدى، أو خزعة.</li>"),
    ("<p><strong>Un symptôme n'attend pas le dépistage :</strong> une boule, un écoulement ou un changement de la peau du "
     "sein doivent faire consulter rapidement.</p>",
     "<p><strong>العرض لا ينتظر موعد الكشف:</strong> فالكتلة، أو الإفراز، أو تغيّر جلد الثدي، تستوجب استشارة سريعة.</p>"),
    ("<p>Si vous sentez une boule ou remarquez un changement, n'attendez pas la prochaine date de dépistage : consultez. "
     "Les examens seront alors faits pour diagnostiquer, pas seulement pour dépister. Voir "
     '<a href="symptomes-cancer-sein-casablanca">les symptômes du cancer du sein</a>.</p>',
     "<p>إذا أحسستِ بكتلة أو لاحظتِ تغيّرًا، فلا تنتظري موعد الكشف القادم: استشيري الطبيب. وستُجرى الفحوصات حينئذ "
     'للتشخيص، لا للكشف فقط. اطّلعي على <a href="symptomes-cancer-sein-casablanca">أعراض سرطان الثدي</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si une mammographie ou une "
     "biopsie montre une anomalie, elle peut relire vos résultats, vous expliquer la suite et, si un cancer est confirmé, "
     'assurer les traitements médicaux et la radiothérapie. Voir <a href="cancer-sein-casablanca">le cancer du sein</a>.'
     "</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا أظهر تصوير "
     "شعاعي للثدي أو خزعة شذوذًا، يمكنها إعادة قراءة نتائجك، وشرح الخطوات التالية، وإذا تأكّد السرطان، تتولّى العلاجات "
     'الدوائية والعلاج بالأشعة. اطّلعي على <a href="cancer-sein-casablanca">سرطان الثدي</a>.</p>'),
    ("<summary><span class=q>La mammographie <span class=nw>fait-elle</span> mal ?</span></summary>",
     "<summary>هل التصوير الشعاعي للثدي مؤلم؟</summary>"),
    ("<summary><span class=q>L'autopalpation <span class=nw>suffit-elle</span> ?</span></summary>",
     "<summary>هل يكفي الفحص الذاتي بالجسّ؟</summary>"),
    ("<summary><span class=q>Une biopsie <span class=nw>veut-elle</span> dire cancer ?</span></summary>",
     "<summary>هل تعني الخزعة الإصابة بالسرطان؟</summary>"),
    ("<summary><span class=q>Les rayons de la mammographie <span class=nw>sont-ils</span> dangereux ?</span></summary>",
     "<summary>هل أشعة التصوير الشعاعي للثدي خطيرة؟</summary>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Dépistage du cancer du sein.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: الكشف عن سرطان الثدي.</li>"),
    ("<li><strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.</li>",
     "<li><strong>وزارة الصحة المغربية</strong>: المخطط الوطني للوقاية من السرطان ومكافحته.</li>"),
    ("<li><strong>Basu P. et al., <em>International Journal of Cancer</em>, 2018</strong> — Breast Cancer Screening "
     "Program in Morocco: status of implementation, organization and performance (évaluation du programme national par le "
     'CIRC et le ministère de la Santé). <a href="https://doi.org/10.1002/ijc.31749" rel="noopener" target="_blank">'
     "doi:10.1002/ijc.31749</a></li>",
     "<li><strong><span class=nw><bdi>Basu P. et al., International Journal of Cancer</bdi></span>، 2018</strong>: "
     "برنامج الكشف عن سرطان الثدي في المغرب، وضعية التنفيذ والتنظيم والأداء (تقييم البرنامج الوطني من قِبل الوكالة "
     'الدولية لأبحاث السرطان ووزارة الصحة). <a href="https://doi.org/10.1002/ijc.31749" rel="noopener" target="_blank">'
     "<bdi>doi:10.1002/ijc.31749</bdi></a></li>"),
    ("<li><strong>ACR</strong> — American College of Radiology, classification BI-RADS.</li>",
     "<li><strong>الكلية الأمريكية للأشعة (ACR)</strong>: تصنيف <span class=nw><bdi>BI-RADS</bdi></span>.</li>"),
]

D = {
    "À quel âge et à quel rythme ?": "في أي سن وبأي وتيرة؟",
    "Pas de facteur de risque particulier": "لا يوجد عامل خطر خاص",
    "Examen clinique des seins tous les 2 ans de 40 à 69 ans (gratuit en centre de santé) ; mammographie tous les 2 ans "
    "de 50 à 74 ans, comme le recommandent la plupart des sociétés savantes":
        "فحص سريري للثديين كل سنتين من 40 إلى 69 سنة (مجاني في المركز الصحي)؛ وتصوير شعاعي للثدي كل سنتين من 50 إلى 74 "
        "سنة، كما توصي بذلك أغلب الجمعيات العلمية",
    "Antécédent familial (mère, sœur) ou lésion à risque": "سوابق عائلية (الأم، أو الأخت) أو آفة خطرة",
    "Mammographie plus tôt, souvent dès 40 ans, parfois chaque année, avec échographie si besoin":
        "تصوير شعاعي للثدي في سن أبكر، غالبًا منذ 40 سنة، وأحيانًا كل سنة، مع تصوير بالصدى عند الحاجة",
    "Anomalie génétique connue (BRCA par exemple)": "خلل جيني معروف (BRCA مثلًا)",
    "Surveillance renforcée dès 30 ans, avec IRM, et consultation de génétique":
        "مراقبة معزَّزة منذ سن 30، بالرنين المغناطيسي، واستشارة في علم الوراثة",
    "Votre médecin adapte le rythme à votre situation : antécédents, densité des seins, examens précédents.":
        "يكيّف طبيبك الوتيرة حسب حالتك: السوابق، وكثافة الثديين، والفحوصات السابقة.",
    "Les examens du dépistage": "فحوصات الكشف",
    "Comment se passe une mammographie ?": "كيف يجري التصوير الشعاعي للثدي؟",
    "L'examen dure 10 à 15 minutes. Chaque sein est comprimé quelques secondes entre deux plaques : c'est parfois "
    "inconfortable mais bref. Évitez déodorant, crème et talc le jour de l'examen. Une échographie peut être faite dans "
    "la foulée.":
        "يدوم الفحص من 10 إلى 15 دقيقة. ويُضغط كل ثدي بضع ثوانٍ بين صفيحتين: وهو أمر مزعج أحيانًا لكنه قصير. وتجنّبي "
        "مزيل العرق والكريم والبودرة يوم الفحص. ويمكن إجراء تصوير بالصدى مباشرة بعده.",
    "Examen à compléter (autres clichés, échographie)": "فحص يجب استكماله (صور أخرى، أو تصوير بالصدى)",
    "Normal ou anomalie bénigne : dépistage habituel": "سليم أو شذوذ حميد: كشف اعتيادي",
    "Image très probablement bénigne : contrôle à quelques mois": "صورة حميدة على الأرجح: مراقبة بعد بضعة أشهر",
    "Image suspecte : une biopsie est nécessaire pour savoir": "صورة مشبوهة: الخزعة ضرورية للتأكد",
    "Une biopsie ne veut pas dire cancer : beaucoup reviennent bénignes.":
        "الخزعة لا تعني السرطان: فكثير منها تأتي نتيجته حميدة.",
    "Où faire le dépistage au Maroc ?": "أين يُجرى الكشف في المغرب؟",
    "Dans le cadre du programme national (gratuit)": "في إطار البرنامج الوطني (مجانًا)",
    "Chaque année en octobre, la campagne nationale « Octobre rose » rappelle ce dépistage : c'est un bon moment pour s'y "
    "rendre.":
        "كل سنة في أكتوبر، تذكّر الحملة الوطنية «أكتوبر الوردي» بهذا الكشف: وهي فرصة مناسبة للقيام به.",
    "En dehors du programme": "خارج البرنامج",
    "Votre médecin traitant ou votre gynécologue peut vous prescrire une mammographie, à faire dans un centre de "
    "radiologie, à Casablanca comme ailleurs. Elle est prise en charge selon votre couverture (CNSS-AMO, CNOPS, mutuelle).":
        "يمكن لطبيبك المعالج أو لطبيبك المختص في أمراض النساء أن يصف لك تصويرًا شعاعيًا للثدي، يُجرى في مركز للأشعة، "
        "بالدار البيضاء كما في غيرها. ويُتكفَّل به حسب تغطيتك (الضمان الاجتماعي والتأمين الإجباري، أو الصندوق الوطني "
        "لمنظمات الاحتياط الاجتماعي، أو التعاضدية).",
    "Et si vous avez un symptôme ?": "وماذا لو كان لديك عرض؟",
    "Un résultat de mammographie vous inquiète ?": "تقلقك نتيجة تصوير شعاعي للثدي؟",
    "Questions fréquentes sur le dépistage du cancer du sein": f"أسئلة شائعة حول {NOM}",
    "À partir de quel âge se faire dépister ?": "ابتداءً من أي سن يجب إجراء الكشف؟",
    "Au Maroc, le programme national propose un examen clinique des seins gratuit tous les 2 ans de 40 à 69 ans. La "
    "mammographie est recommandée tous les 2 ans à partir de 50 ans sans risque particulier, plus tôt en cas "
    "d'antécédents familiaux.":
        "في المغرب، يقترح البرنامج الوطني فحصًا سريريًا مجانيًا للثديين كل سنتين من 40 إلى 69 سنة. ويوصى بالتصوير "
        "الشعاعي للثدي كل سنتين ابتداءً من سن 50 في غياب خطر خاص، وقبل ذلك في حال وجود سوابق عائلية.",
    "Où faire le dépistage gratuitement au Maroc ?": "أين يُجرى الكشف مجانًا في المغرب؟",
    "Dans le centre de santé de votre quartier, de 40 à 69 ans. En cas d'anomalie, vous êtes orientée vers un centre de "
    "détection précoce du cancer pour une mammographie, une échographie ou une biopsie, également gratuites dans le cadre "
    "du programme.":
        "في المركز الصحي لحيّك، من 40 إلى 69 سنة. وفي حال وجود شذوذ، تُوجَّهين إلى مركز للكشف المبكر عن السرطان لإجراء "
        "تصوير شعاعي للثدي، أو تصوير بالصدى، أو خزعة، وهي أيضًا مجانية في إطار البرنامج.",
    "Elle peut être inconfortable quelques secondes, le temps de la compression, mais elle est rapide.":
        "قد يكون مزعجًا لبضع ثوانٍ، وقت الضغط، لكنه سريع.",
    "Non. Elle aide à repérer un changement, mais ne remplace pas la mammographie, qui voit des lésions trop petites pour "
    "être senties.":
        "لا. فهو يساعد على رصد التغيّر، لكنه لا يعوّض التصوير الشعاعي للثدي، الذي يرى آفات أصغر من أن تُحسّ.",
    "Que veut dire ACR 3 ?": "ماذا يعني تصنيف ACR 3؟",
    "Une image très probablement bénigne, simplement contrôlée quelques mois plus tard.":
        "صورة حميدة على الأرجح، تُراقَب ببساطة بعد بضعة أشهر.",
    "Non. Elle sert à savoir ; beaucoup de biopsies montrent une lésion bénigne.":
        "لا. فهي تُجرى للتأكد؛ وكثير من الخزعات تُظهر آفة حميدة.",
    "La dose est très faible. Le bénéfice du dépistage est largement supérieur au risque.":
        "الجرعة ضعيفة جدًا. وفائدة الكشف تفوق الخطر بكثير.",
    "Prévention des cancers": "الوقاية من السرطانات",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
