#!/usr/bin/env python3
"""Page arabe « Toux persistante » (ar/toux-persistante-cancer-casablanca.html).

Usage : python3 scripts/arabe/toux_persistante_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "toux-persistante-cancer-casablanca"
DATE = "2026-12-13"
NOM = "السعال المستمر"
TITRE = f"{NOM} أو الليلي: هل هو علامة على السرطان؟ | د. بنتهيلة"
DESCRIPTION = (f"سعال يدوم أكثر من 3 أسابيع، ليلًا، جافًّا أو مصحوبًا بالبلغم: هل هو سرطان؟ الأسباب الشائعة، وعلامات "
               "الإنذار، والفحوصات. د. غيثة بنتهيلة، الدار البيضاء.")
QF = "Que faire ?"

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Toux '
     "persistante</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Toux persistante ou la nuit : <span class=nw>est-ce</span> un signe de cancer ?</h1>',
     f'<h1 class="pg-h1">{NOM} أو الليلي: هل هو علامة على السرطان؟</h1>'),
    # toux la nuit ; toux sèche ou grasse (p62)
    ('<section class="blk"><h2 id="nuit">Toux la nuit : faut-il penser à un cancer ?</h2>'
     "<p>Une toux qui réveille la nuit inquiète, mais elle est <strong>rarement due à un cancer</strong>. En position "
     "couchée, plusieurs causes bénignes s'aggravent :</p><ul>"
     "<li><strong>L'asthme</strong> : toux sèche en deuxième partie de nuit ou au petit matin, parfois avec des "
     "sifflements ou une gêne pour respirer.</li>"
     "<li><strong>Le reflux gastrique</strong> : toux au coucher ou après un repas copieux ou tardif, parfois avec des "
     "brûlures ou un goût acide dans la bouche.</li>"
     "<li><strong>Le nez qui coule dans la gorge</strong> : en cas de rhinite ou de sinusite, les sécrétions descendent "
     "dans la gorge quand on est allongé.</li>"
     "<li><strong>Une maladie du cœur</strong> : toux ou essoufflement en position allongée, besoin de dormir avec "
     "plusieurs oreillers, jambes qui gonflent. Ces signes demandent un avis médical rapide.</li></ul>"
     "<p>Une toux nocturne n'est pas un signe typique de cancer du poumon. Ce qui doit faire consulter, la nuit comme le "
     "jour, c'est une toux qui <strong>dure plus de 3 semaines</strong>, qui <strong>change</strong> chez un fumeur, ou "
     "qui s'accompagne d'un <a href=\"#alerte\">signe d'alerte</a>. Noter à quel moment la toux survient (au coucher, en "
     "fin de nuit, après les repas) aide votre médecin à en trouver la cause.</p></section>",
     '<section class="blk"><h2 id="nuit">السعال الليلي: هل يجب التفكير في السرطان؟</h2>'
     "<p>السعال الذي يوقظ من النوم مقلق، لكنه <strong>نادرًا ما يكون سببه السرطان</strong>. فعند الاستلقاء، تشتدّ "
     "عدة أسباب حميدة:</p><ul>"
     "<li><strong>الربو</strong>: سعال جاف في النصف الثاني من الليل أو في الصباح الباكر، وأحيانًا مع صفير أو ضيق "
     "في التنفس.</li>"
     "<li><strong>الارتجاع المعدي</strong>: سعال عند النوم أو بعد وجبة دسمة أو متأخرة، وأحيانًا مع حرقة أو طعم حامض "
     "في الفم.</li>"
     "<li><strong>سيلان الأنف نحو الحلق</strong>: في حالة التهاب الأنف أو التهاب الجيوب الأنفية، تنزل الإفرازات إلى "
     "الحلق عند الاستلقاء.</li>"
     "<li><strong>مرض في القلب</strong>: سعال أو ضيق في التنفس عند الاستلقاء، والحاجة إلى النوم على عدة وسائد، وتورّم "
     "الساقين. وتستدعي هذه العلامات استشارة طبية سريعة.</li></ul>"
     "<p>السعال الليلي ليس علامة نموذجية لسرطان الرئة. وما يستدعي الاستشارة، ليلًا كان أو نهارًا، هو سعال <strong>يدوم "
     "أكثر من 3 أسابيع</strong>، أو <strong>يتغيّر</strong> لدى المدخّن، أو تصاحبه <a href=\"#alerte\">علامة إنذار</a>. "
     "ويساعد تدوين وقت ظهور السعال (عند النوم، أو في آخر الليل، أو بعد الوجبات) طبيبك على معرفة سببه.</p></section>"),
    ('<section class="blk"><h2 id="seche-grasse">Toux sèche ou toux grasse persistante : ce que cela change</h2><ul>'
     "<li><strong>Toux sèche persistante</strong> (sans crachats) : elle évoque d'abord un asthme, un reflux, une toux "
     "qui traîne après une infection, ou un médicament contre la tension artérielle (de la famille des IEC).</li>"
     "<li><strong>Toux grasse persistante</strong> (avec des crachats) : elle évoque plutôt une bronchite chronique, "
     "surtout chez le fumeur, une sinusite, une dilatation des bronches ou une tuberculose.</li></ul>"
     "<p>Le type de toux ne suffit pas à écarter un cancer : un cancer du poumon peut donner une toux sèche comme une "
     "toux grasse. Ce sont la durée, le tabac et les signes associés qui comptent. Des crachats avec du sang, même en "
     "petite quantité, doivent toujours faire consulter rapidement.</p></section>",
     '<section class="blk"><h2 id="seche-grasse">السعال المستمر الجاف أو المصحوب بالبلغم: ما الفرق؟</h2><ul>'
     "<li><strong>السعال الجاف المستمر</strong> (دون بلغم): يوحي أولًا بالربو، أو الارتجاع، أو سعال يطول بعد "
     "التهاب، أو دواء لضغط الدم (من فئة مثبّطات الإنزيم المحوِّل للأنجيوتنسين).</li>"
     "<li><strong>السعال المستمر المصحوب بالبلغم</strong>: يوحي بالأحرى بالتهاب القصبات المزمن، خاصة لدى المدخّن، "
     "أو التهاب الجيوب الأنفية، أو توسّع القصبات، أو السلّ.</li></ul>"
     "<p>نوع السعال وحده لا يكفي لاستبعاد السرطان: فقد يسبّب سرطان الرئة سعالًا جافًا أو سعالًا مصحوبًا بالبلغم. "
     "والمهم هو المدة، والتدخين، والعلامات المصاحبة. ويجب دائمًا استشارة الطبيب بسرعة عند وجود دم في البصاق، ولو "
     "بكمية قليلة.</p></section>"),
    ('<p class="pg-lead"><strong>Une toux qui dure est très rarement un cancer.</strong> Dans la grande majorité des cas, '
     "elle est due à une infection qui traîne, à un asthme, à un reflux, à une allergie ou à un médicament. En revanche, "
     "une toux de <strong>plus de 3 semaines</strong>, surtout chez un fumeur ou en présence de signes d'alerte, doit être "
     "vérifiée par un médecin.</p>",
     '<p class="pg-lead"><strong>نادرًا جدًا ما يكون السعال الذي يدوم سرطانًا.</strong> ففي الغالبية العظمى من الحالات، '
     "يعود إلى التهاب يطول، أو ربو، أو ارتجاع، أو حساسية، أو دواء. في المقابل، يجب أن يتحقق الطبيب من كل سعال يدوم "
     "<strong>أكثر من 3 أسابيع</strong>، خاصة لدى المدخّن أو عند وجود علامات إنذار.</p>"),
    ('alt="Toux persistante : est-ce un signe de cancer ? Casablanca"',
     f'alt="{NOM}: هل هو علامة على السرطان؟ الدار البيضاء"'),
    (f"<thead><tr><th>Durée</th><th>Causes habituelles</th><th>{QF}</th></tr></thead>",
     "<thead><tr><th>المدة</th><th>الأسباب المعتادة</th><th>ما العمل؟</th></tr></thead>"),
    ('data-label="Durée"', 'data-label="المدة"'),
    ('data-label="Causes habituelles"', 'data-label="الأسباب المعتادة"'),
    (f'data-label="{QF}"', 'data-label="ما العمل؟"'),
    ("<li><strong>Une infection qui traîne</strong> : après un rhume ou une bronchite, la toux peut durer plusieurs "
     "semaines.</li>",
     "<li><strong>التهاب يطول</strong>: بعد الزكام أو التهاب القصبات، قد يدوم السعال عدة أسابيع.</li>"),
    ("<li><strong>L'asthme</strong> : toux souvent sèche, la nuit ou à l'effort.</li>",
     "<li><strong>الربو</strong>: سعال جاف غالبًا، ليلًا أو عند المجهود.</li>"),
    ("<li><strong>Le reflux gastrique</strong> : toux sèche, surtout en position couchée, parfois avec des brûlures.</li>",
     "<li><strong>الارتجاع المعدي</strong>: سعال جاف، خاصة عند الاستلقاء، وأحيانًا مع حرقة.</li>"),
    ("<li><strong>Le nez qui coule dans la gorge</strong> : rhinite allergique ou sinusite.</li>",
     "<li><strong>سيلان الأنف نحو الحلق</strong>: التهاب الأنف التحسسي أو التهاب الجيوب الأنفية.</li>"),
    ("<li><strong>Certains médicaments</strong>, notamment contre la tension artérielle.</li>",
     "<li><strong>بعض الأدوية</strong>، لا سيما أدوية ضغط الدم.</li>"),
    ("<li><strong>La bronchite chronique du fumeur.</strong></li>",
     "<li><strong>التهاب القصبات المزمن لدى المدخّن.</strong></li>"),
    ("<p>Des causes plus sérieuses existent aussi : la <strong>tuberculose</strong>, encore présente au Maroc (toux avec "
     "fièvre, sueurs la nuit et amaigrissement), une maladie du cœur, ou plus rarement un "
     '<a href="cancer-poumon-casablanca">cancer du poumon</a>, surtout chez les fumeurs et après 50 ans.</p>',
     "<p>وتوجد أيضًا أسباب أكثر جدية: <strong>السلّ</strong>، الذي لا يزال حاضرًا في المغرب (سعال مع حمّى، وتعرّق ليلي، "
     'ونحول)، أو مرض في القلب، أو بشكل أندر <a href="cancer-poumon-casablanca">سرطان الرئة</a>، خاصة لدى المدخّنين وبعد '
     "سن 50.</p>"),
    ('<h2 id="alerte">Quand <span class=nw>faut-il</span> s\'inquiéter ?</h2>', '<h2 id="alerte">متى يجب القلق؟</h2>'),
    ("<strong>Consultez rapidement si la toux s'accompagne de :</strong>",
     "<strong>استشر الطبيب بسرعة إذا كان السعال مصحوبًا بإحدى العلامات التالية:</strong>"),
    ("<p>Chez un <strong>fumeur ou ancien fumeur</strong>, toute toux nouvelle de plus de 3 semaines, ou une toux "
     "habituelle qui change, justifie aussi un avis médical.</p>",
     "<p>لدى <strong>المدخّن أو المدخّن السابق</strong>، يستوجب أيضًا كلُّ سعال جديد يدوم أكثر من 3 أسابيع، أو سعال "
     "معتاد يتغيّر، رأيًا طبيًا.</p>"),
    ("<li><strong>Consultez votre médecin traitant ou un pneumologue</strong>, sans paniquer : il vous examinera et "
     "cherchera la cause la plus probable.</li>",
     "<li><strong>استشر طبيبك المعالج أو طبيبًا مختصًا في أمراض الرئة</strong>، دون ذعر: سيفحصك ويبحث عن السبب الأرجح."
     "</li>"),
    ("<li><strong>Une radiographie des poumons</strong> est souvent le premier examen. Attention : une radio normale "
     "n'exclut pas toujours une petite lésion.</li>",
     "<li><strong>صورة الأشعة السينية للرئتين</strong> هي غالبًا الفحص الأول. انتبه: فالصورة السليمة لا تستبعد دائمًا "
     "وجود آفة صغيرة.</li>"),
    ("<li><strong>Un scanner du thorax</strong> est demandé en cas de doute, de signes d'alerte ou de tabagisme. C'est "
     "l'examen le plus précis.</li>",
     "<li><strong>يُطلب سكانير الصدر</strong> في حال الشك، أو وجود علامات إنذار، أو التدخين. وهو الفحص الأدق.</li>"),
    ("<li><strong>D'autres examens</strong> peuvent être utiles selon la situation : tests du souffle, analyse des "
     "crachats, fibroscopie des bronches si une anomalie est vue au scanner.</li>",
     "<li><strong>قد تفيد فحوصات أخرى</strong> حسب الحالة: اختبارات وظائف التنفس، وتحليل البصاق، والتنظير الليفي "
     "للقصبات إذا ظهر شذوذ في السكانير.</li>"),
    ("<p>Si un cancer est suspecté ou confirmé, une consultation d'oncologie est organisée rapidement. Pour en savoir plus "
     ': <a href="symptomes-cancer-poumon-casablanca">symptômes du cancer du poumon</a>.</p>',
     "<p>إذا اشتُبه في السرطان أو تأكّد، تُنظَّم استشارة في طب الأورام بسرعة. لمعرفة المزيد: "
     '<a href="symptomes-cancer-poumon-casablanca">أعراض سرطان الرئة</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Si un cancer du poumon est "
     "suspecté, elle peut vous aider à organiser le bilan, en lien avec votre pneumologue, puis assurer le traitement si le "
     "diagnostic est confirmé.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. إذا اشتُبه في "
     "سرطان الرئة، يمكنها مساعدتك في تنظيم الفحوصات التقييمية، بالتنسيق مع طبيبك المختص في أمراض الرئة، ثم تتولّى العلاج "
     "إذا تأكّد التشخيص.</p>"),
    ("<summary><span class=q>À partir de quand une toux <span class=nw>est-elle</span> persistante ?</span></summary>",
     "<summary>متى يُعدّ السعال مستمرًا؟</summary>"),
    ("<summary><span class=q>Une toux qui dure <span class=nw>est-elle</span> forcément grave ?</span></summary>",
     "<summary>هل السعال الذي يدوم خطير بالضرورة؟</summary>"),
    ("<summary><span class=q>Ma toux persiste malgré les traitements : <span class=nw>est-ce</span> un cancer ?</span>"
     "</summary>",
     "<summary>سعالي مستمر رغم العلاج: هل هو سرطان؟</summary>"),
    ("<summary><span class=q>Toux sèche ou toux grasse : <span class=nw>qu'est-ce</span> que ça change ?</span></summary>",
     "<summary>سعال جاف أم سعال مصحوب بالبلغم: ما الفرق؟</summary>"),
    ("<summary><span class=q>Une toux la nuit <span class=nw>est-elle</span> un signe de cancer ?</span></summary>",
     "<summary>هل السعال الليلي علامة على السرطان؟</summary>"),
    ("<summary><span class=q>Des bronchites à répétition <span class=nw>peuvent-elles</span> cacher un cancer ?</span>"
     "</summary>",
     "<summary>هل يمكن أن يخفي التهاب القصبات المتكرر سرطانًا؟</summary>"),
    ("<summary><span class=q>Une radio des poumons normale <span class=nw>suffit-elle</span> à me rassurer ?</span>"
     "</summary>",
     "<summary>هل تكفي صورة أشعة سليمة للرئتين لطمأنتي؟</summary>"),
    ("<li><strong>Société de Pneumologie de Langue Française (SPLF)</strong> — Recommandations pour la prise en charge de "
     "la toux chronique de l'adulte.</li>",
     "<li><strong>جمعية طب الرئة الناطقة بالفرنسية (SPLF)</strong>: توصيات للتكفّل بالسعال المزمن لدى البالغين.</li>"),
    ("<li><strong>European Respiratory Society (ERS)</strong> — Guidelines on the diagnosis and treatment of chronic cough "
     "in adults.</li>",
     "<li><strong>الجمعية الأوروبية لأمراض الجهاز التنفسي (ERS)</strong>: إرشادات تشخيص السعال المزمن وعلاجه لدى "
     "البالغين.</li>"),
    ("<li><strong>NICE</strong> — Suspected cancer: recognition and referral (signes d'alerte du cancer du poumon).</li>",
     "<li><strong>المعهد الوطني البريطاني للصحة والرعاية (NICE)</strong>: السرطان المشتبه فيه، التعرّف والإحالة "
     "(علامات الإنذار لسرطان الرئة).</li>"),
]

D = {
    "Toux aiguë, persistante ou chronique : quelle différence ?": "سعال حادّ، أو مستمر، أو مزمن: ما الفرق؟",
    "Moins de 3 semaines (toux aiguë)": "أقل من 3 أسابيع (سعال حادّ)",
    "Rhume, grippe, bronchite": "الزكام، والإنفلونزا، والتهاب القصبات",
    "Elle guérit en général seule": "يزول عمومًا من تلقاء نفسه",
    "De 3 à 8 semaines (toux persistante)": "من 3 إلى 8 أسابيع (سعال مستمر)",
    "Toux après une infection, sinusite, reflux": "سعال بعد التهاب، والتهاب الجيوب الأنفية، والارتجاع",
    "Consulter votre médecin": "استشارة طبيبك",
    "Plus de 8 semaines (toux chronique)": "أكثر من 8 أسابيع (سعال مزمن)",
    "Asthme, bronchite chronique du fumeur, reflux…": "الربو، والتهاب القصبات المزمن لدى المدخّن، والارتجاع…",
    "Un bilan est nécessaire": "يلزم إجراء فحوصات تقييمية",
    "Les causes possibles d'une toux qui dure": "الأسباب المحتملة للسعال الذي يدوم",
    "Les causes les plus fréquentes sont bénignes :": "الأسباب الأكثر شيوعًا حميدة:",
    "Quand faut-il s'inquiéter ?": "متى يجب القلق؟",
    "Toux la nuit : faut-il penser à un cancer ?": "السعال الليلي: هل يجب التفكير في السرطان؟",
    "Toux sèche ou toux grasse persistante : ce que cela change": "السعال المستمر الجاف أو المصحوب بالبلغم: ما الفرق؟",
    "Le plus souvent non. Après une infection, une toux peut durer jusqu'à 8 semaines, et un sirop ou un antibiotique ne "
    "la raccourcit pas toujours. Si elle dépasse 3 semaines sans s'améliorer, reparlez-en à votre médecin pour en "
    "chercher la cause "
    "(asthme, reflux, tuberculose…) : une radiographie des poumons est souvent le premier examen.":
        "في أغلب الأحيان لا. فبعد الالتهاب، قد يدوم السعال حتى 8 أسابيع، ولا يقصّره الشراب أو المضاد الحيوي دائمًا. "
        "وإذا تجاوز 3 أسابيع دون تحسّن، راجع طبيبك لمعرفة سببه (ربو، أو ارتجاع، أو سلّ…): وغالبًا ما تكون صورة "
        "الأشعة للرئتين أول فحص.",
    "crachats avec du sang, même en petite quantité ;": "بصاق مصحوب بالدم، ولو بكمية قليلة؛",
    "essoufflement inhabituel ou qui s'aggrave ;": "ضيق تنفس غير معتاد أو يزداد سوءًا؛",
    "douleur dans la poitrine qui persiste ;": "ألم مستمر في الصدر؛",
    "voix enrouée depuis plusieurs semaines ;": "بحّة في الصوت منذ عدة أسابيع؛",
    "perte de poids sans raison, grande fatigue ;": "فقدان للوزن دون سبب، وتعب شديد؛",
    "fièvre ou sueurs la nuit qui durent.": "حمّى أو تعرّق ليلي يدومان.",
    "Que faire et quels examens ?": "ما العمل وما الفحوصات؟",
    "Un examen a montré une anomalie au poumon ?": "أظهر فحص شذوذًا في الرئة؟",
    "Questions fréquentes sur la toux persistante": f"أسئلة شائعة حول {NOM}",
    "On parle de toux persistante au-delà de 3 semaines, et de toux chronique au-delà de 8 semaines chez l'adulte. Avant "
    "3 semaines, elle est presque toujours due à une infection banale.":
        "نتحدث عن سعال مستمر إذا تجاوز 3 أسابيع، وعن سعال مزمن إذا تجاوز 8 أسابيع لدى البالغ. وقبل 3 أسابيع، يعود دائمًا "
        "تقريبًا إلى التهاب عادي.",
    "Non. La grande majorité des toux qui durent ont une cause bénigne : infection qui traîne, asthme, reflux, allergie ou "
    "médicament. Elles méritent néanmoins un avis médical pour trouver la cause et la traiter.":
        "لا. فالغالبية العظمى من حالات السعال الذي يدوم لها سبب حميد: التهاب يطول، أو ربو، أو ارتجاع، أو حساسية، أو "
        "دواء. ومع ذلك تستحق رأيًا طبيًا لمعرفة السبب وعلاجه.",
    "La toux sèche évoque plutôt un asthme, un reflux ou un médicament. La toux grasse, avec des crachats, évoque plutôt "
    "une bronchite. Des crachats contenant du sang doivent toujours faire consulter rapidement.":
        "يوحي السعال الجاف بالأحرى بالربو، أو الارتجاع، أو أثر دواء. أما السعال المصحوب بالبلغم فيوحي بالأحرى بالتهاب "
        "القصبات. والبصاق الذي يحتوي على دم يستوجب دائمًا استشارة سريعة.",
    "Rarement. Une toux qui survient surtout la nuit évoque d'abord un asthme, un reflux gastrique ou un nez qui coule "
    "dans la gorge en position couchée. Comme toute toux, elle doit faire consulter si elle dure plus de 3 semaines ou "
    "s'accompagne d'un signe d'alerte (sang dans les crachats, essoufflement, perte de poids).":
        "نادرًا. فالسعال الذي يظهر خاصة ليلًا يوحي أولًا بالربو، أو الارتجاع المعدي، أو سيلان الأنف نحو الحلق عند "
        "الاستلقاء. وككل سعال، يستوجب الاستشارة إذا دام أكثر من 3 أسابيع أو صاحبته علامة إنذار (دم في البصاق، أو ضيق "
        "في التنفس، أو فقدان للوزن).",
    "Le plus souvent non : chez le fumeur, il s'agit en général d'une bronchite chronique, et chez le non-fumeur d'un "
    "asthme ou d'une infection qui traîne. En revanche, des infections pulmonaires qui reviennent ou ne guérissent pas, "
    "surtout après 40 ans ou chez un fumeur, justifient au moins une radiographie du thorax.":
        "في الغالب لا: فلدى المدخّن، يتعلق الأمر عمومًا بالتهاب مزمن في القصبات، ولدى غير المدخّن بربو أو التهاب يطول. "
        "في المقابل، فإن الالتهابات الرئوية التي تتكرر أو لا تُشفى، خاصة بعد سن 40 أو لدى المدخّن، تبرّر على الأقل صورة "
        "بالأشعة السينية للصدر.",
    "Pas toujours. Une radio normale est rassurante, mais elle peut manquer une petite lésion. En cas de signes d'alerte "
    "ou de tabagisme, votre médecin peut demander un scanner du thorax.":
        "ليس دائمًا. فالصورة السليمة مطمئنة، لكنها قد لا تُظهر آفة صغيرة. وفي حال وجود علامات إنذار أو تدخين، قد يطلب "
        "طبيبك سكانير للصدر.",
    "Quel médecin consulter pour une toux qui dure ?": "أيّ طبيب أستشير لسعال يدوم؟",
    "Commencez par votre médecin traitant ou un pneumologue. Un oncologue intervient seulement si un cancer est suspecté "
    "ou confirmé.":
        "ابدأ بطبيبك المعالج أو بطبيب مختص في أمراض الرئة. ولا يتدخل طبيب الأورام إلا إذا اشتُبه في السرطان أو تأكّد.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
