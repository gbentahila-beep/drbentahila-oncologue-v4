#!/usr/bin/env python3
"""Page arabe « Cancers les plus fréquents au Maroc » (ar/cancers-plus-frequents-maroc.html).

Les nombres gardent la présentation de la page française (10 410 ; 21,7 %), y compris dans les tableaux.

Usage : python3 scripts/arabe/cancers_plus_frequents_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, maladie, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancers-plus-frequents-maroc"
DATE = "2026-12-05"
NOM = "السرطانات الأكثر شيوعًا في المغرب"
TITRE = f"{NOM}: أرقام 2024 | د. بنتهيلة"
DESCRIPTION = (f"{NOM} والأكثر فتكًا حسب الوكالة الدولية لأبحاث السرطان (GLOBOCAN 2024): الثدي، والرئة، والقولون "
               "والمستقيم، والبروستاتا. الأرقام والوقاية.")
CHANGE = "ما الذي يتغيّر بالنسبة لك:"
SRC = "Source : CIRC (OMS), GLOBOCAN 2024 — estimations pour le Maroc."
AR_SRC = "المصدر: الوكالة الدولية لأبحاث السرطان (منظمة الصحة العالمية)، GLOBOCAN 2024، تقديرات خاصة بالمغرب."
LIBELLES = {
    "Rang": "الرتبة", "Cancer": "السرطان", "Nouveaux cas": "الحالات الجديدة", "Part des cas": "النسبة من الحالات",
    "Décès": "الوفيات", "Part chez l'homme": "النسبة لدى الرجل", "Part chez la femme": "النسبة لدى المرأة",
    "Part des décès": "النسبة من الوفيات",
}
LIENS = [
    ("cancer-sein-casablanca", "Sein", "الثدي"), ("cancer-poumon-casablanca", "Poumon", "الرئة"),
    ("cancer-prostate-casablanca", "Prostate", "البروستاتا"), ("cancer-thyroide-casablanca", "Thyroïde", "الغدة الدرقية"),
    ("cancer-col-uterus-casablanca", "Col de l'utérus", "عنق الرحم"), ("cancer-vessie-casablanca", "Vessie", "المثانة"),
    ("cancer-estomac-casablanca", "Estomac", "المعدة"), ("cancer-pancreas-casablanca", "Pancréas", "البنكرياس"),
]

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Cancers les '
     "plus fréquents au Maroc</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Les cancers les plus fréquents au Maroc : les chiffres 2024</h1>',
     f'<h1 class="pg-h1">{NOM}: أرقام 2024</h1>'),
    ('<p class="pg-lead"><strong>Au Maroc, le cancer du sein est le plus fréquent et le cancer du poumon le plus '
     "mortel.</strong> Selon les estimations 2024 du Centre international de recherche sur le cancer (CIRC, OMS), 47 944 "
     "nouveaux cas de cancer et 26 459 décès sont survenus dans l'année. Voici ce que disent ces chiffres, et ce qu'ils "
     "changent pour vous.</p>",
     '<p class="pg-lead"><strong>في المغرب، سرطان الثدي هو الأكثر شيوعًا وسرطان الرئة هو الأكثر فتكًا.</strong> فحسب '
     "تقديرات 2024 للوكالة الدولية لأبحاث السرطان (IARC، التابعة لمنظمة الصحة العالمية)، سُجّلت خلال السنة 47 944 حالة "
     "جديدة من السرطان و26 459 وفاة. إليك ما تقوله هذه الأرقام، وما تغيّره بالنسبة لك.</p>"),
    ('alt="Graphique : les 5 cancers les plus fréquents au Maroc en 2024 (sein, poumon, côlon-rectum, prostate, '
     'thyroïde), source CIRC GLOBOCAN 2024"',
     'alt="رسم بياني: السرطانات الخمسة الأكثر شيوعًا في المغرب سنة 2024 (الثدي، والرئة، والقولون والمستقيم، والبروستاتا، '
     'والغدة الدرقية)، المصدر: الوكالة الدولية لأبحاث السرطان، GLOBOCAN 2024"'),
    ("<li><strong>47 944 nouveaux cas</strong> de cancer estimés au Maroc en 2024, et <strong>26 459 décès</strong>.</li>",
     "<li><strong>47 944 حالة جديدة</strong> من السرطان مقدَّرة في المغرب سنة 2024، و<strong>26 459 وفاة</strong>.</li>"),
    ("<li><strong>Le plus fréquent</strong> : le cancer du sein, avec 10 410 cas, soit 21,7 % de tous les cancers.</li>",
     "<li><strong>الأكثر شيوعًا</strong>: سرطان الثدي، بـ10 410 حالة، أي 21,7% من مجموع السرطانات.</li>"),
    ("<li><strong>Le plus mortel</strong> : le cancer du poumon, avec 5 763 décès, soit 21,8 % des décès par cancer.</li>",
     "<li><strong>الأكثر فتكًا</strong>: سرطان الرئة، بـ5 763 وفاة، أي 21,8% من الوفيات بسبب السرطان.</li>"),
    ("<li><strong>Chez l'homme</strong> : poumon, prostate, côlon-rectum. <strong>Chez la femme</strong> : sein, thyroïde, "
     "col de l'utérus.</li>",
     "<li><strong>لدى الرجل</strong>: الرئة، والبروستاتا، والقولون والمستقيم. <strong>لدى المرأة</strong>: الثدي، والغدة "
     "الدرقية، وعنق الرحم.</li>"),
    ("<li><strong>Avant 75 ans</strong>, le risque d'avoir un cancer est estimé à 12,0 %, soit environ une personne sur "
     "huit.</li>",
     "<li><strong>قبل سن 75</strong>، يُقدَّر خطر الإصابة بالسرطان بـ12,0%، أي نحو شخص واحد من كل ثمانية.</li>"),
    ('data-label="Cancer"><a href="cancer-colon-casablanca">Côlon</a> et <a href="cancer-rectum-casablanca">rectum</a>',
     'data-label="السرطان"><a href="cancer-colon-casablanca">القولون</a> و<a href="cancer-rectum-casablanca">المستقيم</a>'),
    *[(f'data-label="Cancer"><a href="{h}">{fr}</a>', f'data-label="السرطان"><a href="{h}">{ar}</a>')
      for h, fr, ar in LIENS],
    ("<dfn>CIRC</dfn>", "<dfn><bdi>IARC</bdi></dfn>"),
    ("<dfn>GLOBOCAN</dfn>", "<dfn><bdi>GLOBOCAN</bdi></dfn>"),
    *[(f'data-label="{fr}"', f'data-label="{ar}"') for fr, ar in LIBELLES.items()],
    (f"<p><small>{SRC} Les pourcentages se rapportent aux 47 944 nouveaux cas de l'année.</small></p>",
     f"<p><small>{AR_SRC} وتُحسب النسب المئوية من مجموع 47 944 حالة جديدة خلال السنة.</small></p>"),
    (f"<p><small>{SRC}</small></p>", f"<p><small>{AR_SRC}</small></p>"),
    (f"<p><small>{SRC} Les pourcentages se rapportent aux 26 459 décès par cancer de l'année.</small></p>",
     f"<p><small>{AR_SRC} وتُحسب النسب المئوية من مجموع 26 459 وفاة بسبب السرطان خلال السنة.</small></p>"),
    ("<p>Le cancer du poumon représente à lui seul un quart des cancers masculins. La prostate vient ensuite : "
     '<a href="cancer-prostate-symptomes-casablanca">ses signes</a> sont discrets au début, d\'où l\'intérêt d\'en parler à '
     "son médecin à partir de 50 ans.</p>",
     "<p>يمثّل سرطان الرئة وحده ربع سرطانات الرجال. وتأتي البروستاتا بعده: "
     '<a href="cancer-prostate-symptomes-casablanca">علاماتها</a> خفيّة في البداية، ومن هنا أهمية الحديث مع الطبيب '
     "ابتداءً من سن 50.</p>"),
    ("<p>C'est le <strong>cancer du poumon</strong> : 5 763 décès estimés en 2024, pour 6 101 nouveaux cas. Il est souvent "
     "découvert tard, quand les signes apparaissent. Chez l'homme, les cancers les plus mortels sont le poumon, la prostate "
     "et le côlon-rectum ; chez la femme, le sein, le côlon-rectum et le col de l'utérus.</p>",
     "<p>إنه <strong>سرطان الرئة</strong>: 5 763 وفاة مقدَّرة سنة 2024، مقابل 6 101 حالة جديدة. وغالبًا ما يُكتشف متأخرًا، "
     "حين تظهر العلامات. ولدى الرجل، السرطانات الأكثر فتكًا هي الرئة، والبروستاتا، والقولون والمستقيم؛ ولدى المرأة، "
     "الثدي، والقولون والمستقيم، وعنق الرحم.</p>"),
    ("<li><strong>Arrêter de fumer</strong> : le tabac est la première cause du cancer du poumon, et favorise aussi les "
     'cancers de la vessie, de la gorge et de la bouche. Voir <a href="prevention-cancer-casablanca">la prévention</a>.</li>',
     "<li><strong>الإقلاع عن التدخين</strong>: التبغ هو السبب الأول لسرطان الرئة، ويساهم أيضًا في سرطانات المثانة، "
     'والحلق، والفم. اطّلع على <a href="prevention-cancer-casablanca">الوقاية</a>.</li>'),
    ('<li><strong>Le sein</strong> : un <a href="depistage-cancer-sein-casablanca">dépistage</a> est proposé aux femmes '
     "de 40 à 69 ans dans le cadre du programme national. Une boule, une rétraction du mamelon ou un écoulement doivent "
     'faire consulter sans attendre (<a href="symptomes-cancer-sein-casablanca">les signes</a>).</li>',
     '<li><strong>الثدي</strong>: يُقترح <a href="depistage-cancer-sein-casablanca">الكشف</a> على النساء من 40 إلى 69 '
     "سنة في إطار البرنامج الوطني. والكتلة، أو انكماش الحلمة، أو الإفراز، تستوجب الاستشارة دون انتظار "
     '(<a href="symptomes-cancer-sein-casablanca">العلامات</a>).</li>'),
    ("<li><strong>Le col de l'utérus</strong> : la vaccination contre le HPV des jeunes filles et le dépistage par frottis "
     "ou test HPV.</li>",
     "<li><strong>عنق الرحم</strong>: تلقيح الفتيات ضد فيروس الورم الحليمي البشري (HPV) والكشف بلطاخة عنق الرحم أو "
     "باختبار الفيروس.</li>"),
    ("<li><strong>Le côlon-rectum</strong> : du sang dans les selles ou un changement durable du transit, surtout après "
     "50 ans, doivent faire consulter.</li>",
     "<li><strong>القولون والمستقيم</strong>: الدم في البراز أو التغيّر المستمر في العبور المعوي، خاصة بعد سن 50، "
     "يستوجبان الاستشارة.</li>"),
    ('<li><strong>Le poumon</strong> : une <a href="toux-persistante-cancer-casablanca">toux qui dure plus de trois '
     "semaines</a>, surtout chez un fumeur, mérite un avis médical (<a href=\"symptomes-cancer-poumon-casablanca\">les "
     "signes</a>).</li>",
     '<li><strong>الرئة</strong>: <a href="toux-persistante-cancer-casablanca">السعال الذي يدوم أكثر من ثلاثة أسابيع</a>، '
     'خاصة لدى المدخّن، يستحق رأيًا طبيًا (<a href="symptomes-cancer-poumon-casablanca">العلامات</a>).</li>'),
    ("<li><strong>Ce sont des estimations.</strong> Le Maroc ne dispose pas d'un registre couvrant tout le pays : le CIRC "
     "applique à la population marocaine de 2024 les taux observés dans les registres régionaux des cancers. Les nombres "
     "donnent des ordres de grandeur, pas un décompte exact.</li>",
     "<li><strong>هذه تقديرات.</strong> لا يتوفر المغرب على سجلّ يغطي البلد كله: لذلك تطبّق الوكالة الدولية لأبحاث "
     "السرطان على سكان المغرب سنة 2024 المعدلاتِ المرصودة في السجلات الجهوية للسرطان. فالأرقام تعطي رتبًا تقريبية، لا "
     "إحصاءً دقيقًا.</li>"),
    ("<li><strong>Nombre de cas et risque ne sont pas la même chose.</strong> Un cancer fréquent n'est pas forcément le "
     "plus grave : 3 209 cancers de la thyroïde sont estimés pour 455 décès, alors que le poumon compte presque autant de "
     "décès que de cas.</li>",
     "<li><strong>عدد الحالات والخطر ليسا الشيء نفسه.</strong> فالسرطان الشائع ليس بالضرورة الأخطر: إذ تُقدَّر 3 209 حالة "
     "من سرطان الغدة الدرقية مقابل 455 وفاة، بينما يسجّل سرطان الرئة عدد وفيات يكاد يساوي عدد الحالات.</li>"),
    ("<li><strong>Un classement ne dit rien de votre situation.</strong> Le pronostic dépend du type de cancer, de son "
     "stade et du traitement. Seul votre médecin peut l'évaluer.</li>",
     "<li><strong>الترتيب لا يقول شيئًا عن حالتك.</strong> فالتوقعات تتوقف على نوع السرطان، ومرحلته، والعلاج. ولا يمكن "
     "أن يقيّمها إلا طبيبك.</li>"),
    ("<li><strong>Plus de 113 000 personnes</strong> (113 159) vivent au Maroc avec un cancer diagnostiqué dans les cinq "
     "dernières années.</li>",
     "<li><strong>أكثر من 113 000 شخص</strong> (113 159) يعيشون في المغرب مع سرطان شُخّص خلال السنوات الخمس الأخيرة.</li>"),
    ("<p><small>Le total de 47 944 cas inclut les cancers de la peau autres que le mélanome ; sans eux, il est de "
     "47 550.</small></p>",
     "<p><small>يشمل مجموع 47 944 حالة سرطانات الجلد غير الميلانوما؛ ودونها يبلغ 47 550 حالة.</small></p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prend en charge la plupart "
     "des cancers de ce classement : sein, poumon, côlon-rectum, prostate, col de l'utérus, vessie, estomac, par "
     '<a href="radiotherapie-cancer-casablanca">radiothérapie</a>, <a href="curietherapie-casablanca">curiethérapie</a> et '
     '<a href="traitements-medicaux-cancer-casablanca">traitements médicaux</a>, en lien avec les chirurgiens et vos '
     "autres médecins.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تتكفّل بأغلب "
     "سرطانات هذا الترتيب: الثدي، والرئة، والقولون والمستقيم، والبروستاتا، وعنق الرحم، والمثانة، والمعدة، "
     '<a href="radiotherapie-cancer-casablanca">بالعلاج بالأشعة</a>، و<a href="curietherapie-casablanca">العلاج '
     'الإشعاعي الموضعي</a>، و<a href="traitements-medicaux-cancer-casablanca">العلاجات الدوائية</a>، بالتنسيق مع '
     "الجرّاحين وأطبائك الآخرين.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital "
     "Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) والمستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Prise en charge :</strong> pour la radiothérapie et la chimiothérapie, une demande d'accord préalable "
     "est envoyée à votre caisse (CNSS qui gère l'AMO, CNOPS, FAR, mutuelle ou assurance privée) avant de commencer. La "
     "reconnaissance en affection de longue durée (ALD) réduit fortement la part restant à votre charge.</li>",
     "<li><strong>التكفّل:</strong> بالنسبة للعلاج بالأشعة والعلاج الكيميائي، يُرسَل طلب موافقة مسبقة إلى صندوقك "
     "(الصندوق الوطني للضمان الاجتماعي الذي يدبّر التأمين الإجباري عن المرض، أو الصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، أو القوات المسلحة الملكية، أو التعاضدية، أو التأمين الخاص) قبل البدء. والاعتراف بالمرض كمرض مزمن "
     "طويل الأمد يقلّل بشكل كبير الجزء المتبقي على عاتقك.</li>"),
    ('<li><strong>Un traitement vous a été proposé ?</strong> Un <a href="second-avis-cancer-maroc">deuxième avis</a> est '
     "possible en consultation.</li>",
     '<li><strong>اقتُرح عليك علاج؟</strong> يمكن الحصول على <a href="second-avis-cancer-maroc">رأي طبي ثانٍ</a> في '
     "الاستشارة.</li>"),
    ("<li><strong>Ervik M, Laversanne M, Lam F, Colombet M, Ferlay J, Filho AM, Bray F (2026). Global Cancer Observatory "
     ": Cancer Today (estimations 2024, version 1.0), fiche Maroc. Centre international de recherche sur le cancer, "
     "Lyon.</strong> Ce qui change pour vous : tous les chiffres de cette page en sont issus, sans arrondi ni "
     "recalcul.</li>",
     "<li><strong><span class=nw><bdi>Ervik M, Laversanne M, Lam F, Colombet M, Ferlay J, Filho AM, Bray F</bdi></span> "
     "(2026). المرصد العالمي للسرطان: <span class=nw><bdi>Cancer Today</bdi></span> (تقديرات 2024، النسخة 1.0)، بطاقة "
     f"المغرب. الوكالة الدولية لأبحاث السرطان، ليون.</strong> {CHANGE} جميع أرقام هذه الصفحة مأخوذة منه، دون تقريب "
     "ولا إعادة حساب.</li>"),
    ("<li><strong>Sung H, Filho AM, Laversanne M et al. (2026). Global cancer statistics 2024 : GLOBOCAN estimates of "
     "incidence and mortality worldwide for 34 cancers in 186 countries. CA Cancer J Clin. doi:10.3322/caac.70090."
     "</strong> Ce qui change pour vous : situe le Maroc parmi les autres pays.</li>",
     "<li><strong><span class=nw><bdi>Sung H, Filho AM, Laversanne M et al.</bdi></span> (2026). إحصاءات السرطان العالمية "
     "2024: تقديرات GLOBOCAN للإصابة والوفيات عبر العالم لـ34 سرطانًا في 186 بلدًا. "
     "<span class=nw><bdi>CA Cancer J Clin. doi:10.3322/caac.70090</bdi></span>.</strong> "
     f"{CHANGE} تحدّد موقع المغرب بين البلدان الأخرى.</li>"),
    ("<li><strong>Filho AM, Laversanne M, Ferlay J et al. (2025). The GLOBOCAN 2022 cancer estimates : data sources, "
     "methods, and a snapshot of the cancer burden worldwide. Int J Cancer 156(7):1336-46. doi:10.1002/ijc.35278."
     "</strong> Ce qui change pour vous : explique comment les estimations sont construites, et leurs limites.</li>",
     "<li><strong><span class=nw><bdi>Filho AM, Laversanne M, Ferlay J et al.</bdi></span> (2025). تقديرات GLOBOCAN "
     "2022 للسرطان: مصادر البيانات، والمناهج، ولمحة عن عبء السرطان عبر العالم. "
     "<span class=nw><bdi>Int J Cancer 156(7):1336-46. doi:10.1002/ijc.35278</bdi></span>.</strong> "
     f"{CHANGE} تشرح كيف تُبنى التقديرات، وحدودها.</li>"),
]

D = {
    **LIBELLES,
    "Le classement des 10 cancers": "ترتيب السرطانات العشرة",
    "Les cancers les plus mortels": "السرطانات الأكثر فتكًا",
    "Comment lire ces chiffres": "كيف تُقرأ هذه الأرقام",
    "Chiffres du cancer": "أرقام السرطان",
    "Les 10 cancers les plus fréquents au Maroc": "السرطانات العشرة الأكثر شيوعًا في المغرب",
    "Hommes et femmes confondus, cinq cancers représentent plus de la moitié des nouveaux cas : le sein, le poumon, le "
    "côlon-rectum, la prostate et la thyroïde.":
        "بالنسبة للرجال والنساء معًا، تمثّل خمسة سرطانات أكثر من نصف الحالات الجديدة: الثدي، والرئة، والقولون والمستقيم، "
        "والبروستاتا، والغدة الدرقية.",
    "Lymphome non hodgkinien": "اللمفوما اللاهودجكينية",
    "Chez l'homme et chez la femme": "لدى الرجل ولدى المرأة",
    "Les femmes sont plus nombreuses à avoir un cancer (26 689 nouveaux cas, contre 21 255 chez les hommes), surtout à "
    "cause des cancers du sein et de la thyroïde. Les hommes en meurent pourtant davantage : 14 001 décès, contre 12 458 "
    "chez les femmes.":
        "النساء أكثر إصابة بالسرطان (26 689 حالة جديدة، مقابل 21 255 لدى الرجال)، خاصة بسبب سرطانات الثدي والغدة الدرقية. "
        "ومع ذلك يموت الرجال بسببه أكثر: 14 001 وفاة، مقابل 12 458 لدى النساء.",
    "Chez l'homme": "لدى الرجل",
    "Chez la femme": "لدى المرأة",
    "Poumon": "الرئة",
    "Prostate": "البروستاتا",
    "Côlon-rectum": "القولون والمستقيم",
    "Vessie": "المثانة",
    "Sein": "الثدي",
    "Thyroïde": "الغدة الدرقية",
    "Col de l'utérus": "عنق الرحم",
    "Ovaire": "المبيض",
    "Estomac": "المعدة",
    "Près de quatre cancers sur dix chez la femme sont des cancers du sein. Le cancer du col de l'utérus, troisième, est "
    "l'un des rares cancers que l'on peut prévenir par la vaccination et le dépistage.":
        "قرابة أربعة سرطانات من كل عشرة لدى المرأة هي سرطانات الثدي. وسرطان عنق الرحم، الثالث في الترتيب، من السرطانات "
        "النادرة التي يمكن الوقاية منها بالتلقيح والكشف.",
    "Quel est le cancer le plus mortel au Maroc ?": "ما السرطان الأكثر فتكًا في المغرب؟",
    "Ce que vous pouvez faire": "ما يمكنك فعله",
    "Plusieurs de ces cancers peuvent être évités ou découverts tôt, quand ils se soignent le mieux :":
        "يمكن تجنّب عدد من هذه السرطانات أو اكتشافها مبكرًا، حين يكون علاجها أنجع:",
    "Un symptôme vous inquiète ou un examen est anormal ?": "يقلقك عرض أو كان أحد الفحوصات غير طبيعي؟",
    "Comment lire ces chiffres ?": "كيف تُقرأ هذه الأرقام؟",
    "Quel est le cancer le plus fréquent au Maroc ?": "ما السرطان الأكثر شيوعًا في المغرب؟",
    "Le cancer du sein : 10 410 nouveaux cas estimés en 2024, soit 21,7 % de tous les cancers, selon le CIRC (GLOBOCAN "
    "2024). Viennent ensuite le poumon, le côlon-rectum, la prostate et la thyroïde.":
        "سرطان الثدي: 10 410 حالة جديدة مقدَّرة سنة 2024، أي 21,7% من مجموع السرطانات، حسب الوكالة الدولية لأبحاث السرطان "
        "(GLOBOCAN 2024). وتليه الرئة، والقولون والمستقيم، والبروستاتا، والغدة الدرقية.",
    "Le cancer du poumon : 5 763 décès estimés en 2024, soit 21,8 % des décès par cancer. Il est suivi par les cancers du "
    "sein et du côlon-rectum.":
        "سرطان الرئة: 5 763 وفاة مقدَّرة سنة 2024، أي 21,8% من الوفيات بسبب السرطان. وتليه سرطانات الثدي والقولون "
        "والمستقيم.",
    "Quel est le cancer le plus fréquent chez l'homme au Maroc ?": "ما السرطان الأكثر شيوعًا لدى الرجل في المغرب؟",
    "Le cancer du poumon, avec 5 326 nouveaux cas estimés en 2024 (25,1 % des cancers de l'homme), devant la prostate et "
    "le côlon-rectum.":
        "سرطان الرئة، بـ5 326 حالة جديدة مقدَّرة سنة 2024 (25,1% من سرطانات الرجل)، متقدّمًا على البروستاتا والقولون "
        "والمستقيم.",
    "Quel est le cancer le plus fréquent chez la femme au Maroc ?": "ما السرطان الأكثر شيوعًا لدى المرأة في المغرب؟",
    "Le cancer du sein, avec 10 410 nouveaux cas estimés en 2024 (39,0 % des cancers de la femme), devant la thyroïde et "
    "le col de l'utérus.":
        "سرطان الثدي، بـ10 410 حالة جديدة مقدَّرة سنة 2024 (39,0% من سرطانات المرأة)، متقدّمًا على الغدة الدرقية وعنق "
        "الرحم.",
    "Combien de nouveaux cas de cancer chaque année au Maroc ?": "كم حالة جديدة من السرطان كل سنة في المغرب؟",
    "Le CIRC estime à 47 944 le nombre de nouveaux cas en 2024, et à 26 459 le nombre de décès par cancer.":
        "تقدّر الوكالة الدولية لأبحاث السرطان عدد الحالات الجديدة سنة 2024 بـ47 944، وعدد الوفيات بسبب السرطان بـ26 459.",
    "D'où viennent ces chiffres ?": "من أين تأتي هذه الأرقام؟",
    "Des estimations GLOBOCAN 2024 du Centre international de recherche sur le cancer (CIRC), l'agence de l'OMS "
    "spécialisée dans le cancer. Pour le Maroc, elles s'appuient sur les registres régionaux des cancers.":
        "من تقديرات GLOBOCAN 2024 للوكالة الدولية لأبحاث السرطان (IARC)، وكالة منظمة الصحة العالمية المتخصصة في "
        "السرطان. وبالنسبة للمغرب، تستند إلى السجلات الجهوية للسرطان.",
    "Lexique : les mots techniques expliqués": "معجم: شرح المصطلحات التقنية",
    "Incidence": "معدل الإصابة",
    "nombre de nouveaux cas de cancer diagnostiqués pendant une année": "عدد الحالات الجديدة من السرطان المشخَّصة خلال سنة",
    "Mortalité": "معدل الوفيات",
    "nombre de décès dus au cancer pendant une année": "عدد الوفيات بسبب السرطان خلال سنة",
    "Prévalence à 5 ans": "معدل الانتشار على 5 سنوات",
    "nombre de personnes vivantes chez qui un cancer a été diagnostiqué au cours des cinq dernières années":
        "عدد الأشخاص الأحياء الذين شُخّص لديهم سرطان خلال السنوات الخمس الأخيرة",
    "Taux standardisé": "المعدل المعياري",
    "taux calculé comme si la population avait la même répartition par âge partout, pour comparer des pays":
        "معدل يُحسب كما لو كان للسكان التوزيع العمري نفسه في كل مكان، لمقارنة البلدان",
    "Centre international de recherche sur le cancer, agence de l'OMS basée à Lyon":
        "الوكالة الدولية لأبحاث السرطان، وكالة منظمة الصحة العالمية ومقرها ليون",
    "estimations mondiales du CIRC sur le nombre de cancers et de décès, pays par pays":
        "تقديرات عالمية للوكالة الدولية لأبحاث السرطان حول عدد السرطانات والوفيات، بلدًا بلدًا",
    "Sources scientifiques et ce qui change pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
    "Voir les références scientifiques": "عرض المراجع العلمية",
    "Cancer du sein": "سرطان الثدي",
    "Cancer du poumon": "سرطان الرئة",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Prévention du cancer": "الوقاية من السرطان",
    "Consultation d'oncologie": "استشارة طب الأورام",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             "السرطان", ["الورم الخبيث"],
             epidemiologie="في المغرب، قُدّرت سنة 2024 47 944 حالة جديدة و26 459 وفاة بسبب السرطان (الوكالة الدولية "
                           "لأبحاث السرطان، GLOBOCAN 2024). السرطانات الأكثر شيوعًا: الثدي، والرئة، والقولون والمستقيم، "
                           "والبروستاتا، والغدة الدرقية. السرطان الأكثر فتكًا: الرئة.")})
