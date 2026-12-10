#!/usr/bin/env python3
"""Page arabe « Ramadan et traitement du cancer » (ar/ramadan-traitement-cancer-casablanca.html).

Usage : python3 scripts/arabe/ramadan_traitement_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "ramadan-traitement-cancer-casablanca"
DATE = "2026-12-10"
NOM = "رمضان وعلاج السرطان"
TITRE = "رمضان والسرطان: هل يمكن الصيام أثناء العلاج؟"
DESCRIPTION = ("رمضان والسرطان: الصيام أو عدمه حسب العلاج (الكيميائي، أو بالأشعة، أو الهرموني)، ومواعيد الأدوية، "
               "وعلامات الإنذار.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Ramadan et '
     "traitement du cancer</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Ramadan et traitement du cancer : jeûner ou pas ?</h1>',
     f'<h1 class="pg-h1">{NOM}: هل أصوم أم لا؟</h1>'),
    ('<p class="pg-lead"><strong>Le Ramadan approche et vous êtes en traitement : pouvez-vous jeûner ?</strong> La réponse '
     "dépend du traitement, de son calendrier et de votre état général. Voici ce qui est en général possible, ce qui est "
     "déconseillé, et comment en parler avec votre médecin avant le premier jour.</p>",
     '<p class="pg-lead"><strong>اقترب رمضان وأنت تتلقى العلاج: هل يمكنك الصيام؟</strong> يتوقف الجواب على نوع العلاج، '
     "وعلى مواعيده، وعلى حالتك العامة. إليك ما هو ممكن عادة، وما لا يُنصح به، وكيف تتحدث مع طبيبك في الأمر قبل اليوم "
     "الأول.</p>"),
    ('alt="Lanterne et croissant du Ramadan au coucher du soleil"', 'alt="فانوس وهلال رمضان عند غروب الشمس"'),
    # l'essentiel
    ("<li><strong>Parlez-en avant le Ramadan</strong> : la décision se prend avec votre médecin, selon votre traitement "
     "et votre état de santé.</li>",
     "<li><strong>تحدّث في الأمر قبل رمضان</strong>: يُتّخذ القرار مع طبيبك، حسب علاجك وحالتك الصحية.</li>"),
    ("<li><strong>Pendant une chimiothérapie</strong>, le jeûne est en général déconseillé, surtout les jours de cure et "
     "les jours qui suivent.</li>",
     "<li><strong>خلال العلاج الكيميائي</strong>، لا يُنصح بالصيام عادة، خاصة في أيام الحصص والأيام التي تليها.</li>"),
    ("<li><strong>Pendant une radiothérapie seule</strong>, il est parfois possible si vous mangez et buvez bien et si la "
     "zone traitée ne gêne pas l'alimentation.</li>",
     "<li><strong>خلال العلاج بالأشعة وحده</strong>، يكون ممكنًا أحيانًا إذا كنت تأكل وتشرب جيدًا ولم تكن المنطقة "
     "المعالَجة تعيق الأكل.</li>"),
    ("<li><strong>Une hormonothérapie en comprimés</strong> se prend le plus souvent sans difficulté au ftour ou au "
     "shour, toujours à la même heure.</li>",
     "<li><strong>العلاج الهرموني بالأقراص</strong> يؤخذ غالبًا دون صعوبة عند الإفطار أو السحور، في الساعة نفسها "
     "دائمًا.</li>"),
    ("<li><strong>N'arrêtez jamais un traitement et ne changez pas les horaires</strong> de vos médicaments sans avis "
     "médical.</li>",
     "<li><strong>لا توقف أي علاج أبدًا ولا تغيّر مواعيد</strong> أدويتك دون رأي طبي.</li>"),
    # selon le traitement
    ("<p>Il n'existe pas de réponse unique : la même personne peut parfois jeûner certains jours et pas d'autres. Voici les "
     "situations les plus fréquentes :</p>",
     "<p>لا يوجد جواب واحد: فقد يستطيع الشخص نفسه الصيام في بعض الأيام دون أخرى. إليك الحالات الأكثر شيوعًا:</p>"),
    ("<li><strong>Chimiothérapie par perfusion</strong> : le jeûne est en général déconseillé. Les nausées, la fatigue et "
     "le risque de déshydratation sont plus importants, certains médicaments demandent de bien boire pour protéger les "
     "reins, et les défenses contre les infections peuvent baisser. Voir <a "
     'href="effets-secondaires-chimiotherapie-casablanca">les effets secondaires de la chimiothérapie</a>.</li>',
     "<li><strong>العلاج الكيميائي بالتسريب الوريدي</strong>: لا يُنصح بالصيام عادة. فالغثيان والتعب وخطر الجفاف "
     "تكون أكبر، وبعض الأدوية تتطلب شرب كمية كافية من الماء لحماية الكليتين، وقد تنخفض مناعة الجسم ضد العدوى. اطّلع "
     'على <a href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية للعلاج الكيميائي</a>.</li>'),
    ("<li><strong>Chimiothérapie ou thérapie ciblée en comprimés</strong> : certains comprimés se prennent pendant un "
     "repas, d'autres à jeun, d'autres deux fois par jour à heures fixes. Le jeûne n'est envisageable que si votre "
     "médecin confirme que les prises peuvent être placées au ftour et au shour.</li>",
     "<li><strong>العلاج الكيميائي أو العلاج الموجّه بالأقراص</strong>: بعض الأقراص تؤخذ مع الوجبة، وبعضها على معدة "
     "فارغة، وبعضها مرتين في اليوم في ساعات محددة. ولا يمكن التفكير في الصيام إلا إذا أكّد طبيبك أن الجرعات يمكن أن "
     "تؤخذ عند الإفطار والسحور.</li>"),
    ("<li><strong>Radiothérapie seule</strong> : le jeûne est parfois possible si vous allez bien. Il est déconseillé quand "
     "la zone traitée gêne l'alimentation (bouche, gorge, œsophage), en cas de diarrhée lors d'une radiothérapie du ventre "
     "ou du bassin, ou quand une chimiothérapie est donnée en même temps. Voir <a "
     'href="radiotherapie-alimentation-casablanca">l\'alimentation pendant la radiothérapie</a>.</li>',
     "<li><strong>العلاج بالأشعة وحده</strong>: يكون الصيام ممكنًا أحيانًا إذا كانت حالتك جيدة. ولا يُنصح به عندما "
     "تعيق المنطقة المعالَجة الأكل (الفم، أو الحلق، أو المريء)، أو في حالة الإسهال أثناء علاج البطن أو الحوض "
     "بالأشعة، أو عندما يُعطى علاج كيميائي في الوقت نفسه. اطّلع على <a "
     'href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج بالأشعة</a>.</li>'),
    ("<li><strong>Hormonothérapie en comprimés</strong> (par exemple pour un cancer du sein ou de la prostate) : une prise "
     "par jour, le plus souvent compatible avec le jeûne, au ftour ou au shour. Voir <a "
     'href="hormonotherapie-casablanca">l\'hormonothérapie</a>.</li>',
     "<li><strong>العلاج الهرموني بالأقراص</strong> (مثلًا لسرطان الثدي أو البروستاتا): جرعة واحدة في اليوم، تتوافق "
     'غالبًا مع الصيام، عند الإفطار أو السحور. اطّلع على <a href="hormonotherapie-casablanca">العلاج '
     "الهرموني</a>.</li>"),
    ("<li><strong>Immunothérapie</strong> : à discuter au cas par cas, selon la date des perfusions et la façon dont vous "
     "les supportez.</li>",
     "<li><strong>العلاج المناعي</strong>: يُناقَش حالة بحالة، حسب مواعيد التسريب ومدى تحمّلك له.</li>"),
    ("<li><strong>Après les traitements, en surveillance</strong> : le jeûne est souvent possible si vous allez bien, après "
     "avis de votre médecin.</li>",
     "<li><strong>بعد انتهاء العلاجات، في مرحلة المراقبة</strong>: يكون الصيام ممكنًا غالبًا إذا كانت حالتك جيدة، بعد "
     "رأي طبيبك.</li>"),
    # quand ne pas jeûner
    ('<li>une perte de poids pendant le traitement, ou des difficultés à manger (voir <a '
     'href="perte-poids-cancer-casablanca">la perte de poids</a>) ;</li>',
     '<li>فقدان الوزن أثناء العلاج، أو صعوبة في الأكل (اطّلع على <a href="perte-poids-cancer-casablanca">فقدان '
     "الوزن</a>)؛</li>"),
    # préparer
    ("<li><strong>Faites le point avant le premier jour</strong> : apportez la liste de vos médicaments et décidez "
     "ensemble à quelle heure prendre chacun (au ftour ou au shour). Ne modifiez rien seul.</li>",
     "<li><strong>راجع وضعك مع طبيبك قبل اليوم الأول</strong>: أحضر قائمة أدويتك وحدّدا معًا موعد كل دواء (عند الإفطار أو "
     "السحور). ولا تغيّر شيئًا بمفردك.</li>"),
    ("<li><strong>Buvez régulièrement</strong> de l'eau entre le ftour et le shour, par petites quantités, plutôt que "
     "beaucoup d'un coup.</li>",
     "<li><strong>اشرب الماء بانتظام</strong> بين الإفطار والسحور، بكميات صغيرة، بدل كمية كبيرة دفعة واحدة.</li>"),
    ("<li><strong>Ne sautez pas le shour</strong> : un repas avec des protéines (œufs, lben, fromage, légumineuses) et des "
     "féculents aide à tenir la journée.</li>",
     "<li><strong>لا تُهمل السحور</strong>: وجبة فيها بروتينات (البيض، واللبن، والجبن، والقطاني) ونشويات تساعد على "
     "تحمّل اليوم.</li>"),
    ("<li><strong>Au ftour</strong>, commencez doucement (eau, dattes, harira), puis un repas équilibré. Limitez les "
     "fritures et les pâtisseries très sucrées, qui donnent soif et peuvent aggraver les nausées.</li>",
     "<li><strong>عند الإفطار</strong>، ابدأ بهدوء (الماء، والتمر، والحريرة)، ثم وجبة متوازنة. وقلّل من المقليات "
     "والحلويات الشديدة السكر، فهي تسبب العطش وقد تزيد الغثيان.</li>"),
    ("<li><strong>Surveillez votre poids</strong> : si vous en perdez, signalez-le, le jeûne n'est peut-être pas "
     "adapté.</li>",
     "<li><strong>راقب وزنك</strong>: إذا نقص، فأخبر طبيبك، فقد لا يكون الصيام مناسبًا لك.</li>"),
    ("<li><strong>Reposez-vous</strong> pendant les heures chaudes et évitez les efforts intenses en fin de journée.</li>",
     "<li><strong>استرح</strong> خلال ساعات الحر، وتجنّب المجهود الشديد في آخر النهار.</li>"),
    # prise en charge
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Avant le Ramadan, elle fait le "
     "point avec vous sur votre traitement, vos médicaments et votre état général, pour décider si le jeûne est possible et "
     "à quelles conditions.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. قبل رمضان، "
     "تراجع معك علاجك وأدويتك وحالتك العامة، لتقرّر إن كان الصيام ممكنًا وبأي شروط.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital "
     "Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Quand en parler :</strong> idéalement quelques semaines avant le Ramadan, ou lors de votre prochaine "
     "consultation.</li>",
     "<li><strong>متى تتحدث في الأمر:</strong> يُفضَّل قبل رمضان ببضعة أسابيع، أو خلال استشارتك القادمة.</li>"),
    ("<li><strong>À apporter :</strong> la liste de vos médicaments avec leurs horaires, et vos derniers résultats de "
     "prise de sang.</li>",
     "<li><strong>ما يجب إحضاره:</strong> قائمة أدويتك مع مواعيدها، وآخر نتائج تحاليل الدم.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Peut-on</span> jeûner pendant une chimiothérapie ?</span></summary>",
     "<summary>هل يمكن الصيام خلال العلاج الكيميائي؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> jeûner pendant une radiothérapie ?</span></summary>",
     "<summary>هل يمكن الصيام خلال العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> arrêter son traitement le temps du Ramadan ?</span></summary>",
     "<summary>هل يمكن إيقاف العلاج خلال شهر رمضان؟</summary>"),
    ("<summary><span class=q>Le jeûne <span class=nw>aide-t-il</span> à guérir le cancer ?</span></summary>",
     "<summary>هل يساعد الصيام على الشفاء من السرطان؟</summary>"),
    ("<summary><span class=q>Je suis en surveillance après mon cancer : <span class=nw>puis-je</span> jeûner "
     "?</span></summary>",
     "<summary>أنا في مرحلة المراقبة بعد السرطان: هل يمكنني الصيام؟</summary>"),
    # sources
    ("<li><strong>Zeeneldin AA et al. — Fasting among Muslim cancer patients during the holy month of Ramadan (Annals of "
     "Saudi Medicine, 2012).</strong> Ce qui change pour vous : beaucoup de patients jeûnent pendant leur traitement, mais "
     "un peu moins de la moitié en avaient parlé à leur cancérologue : abordez la question avant le Ramadan.</li>",
     "<li><strong>زين الدين وآخرون (<span class=nw><bdi>Zeeneldin AA et al.</bdi></span>): صيام مرضى السرطان المسلمين "
     "خلال شهر رمضان المبارك، مجلة حوليات الطب السعودي (2012).</strong> ما الذي تغيّره بالنسبة لك: كثير من المرضى "
     "يصومون أثناء علاجهم، لكن أقل من النصف بقليل تحدّثوا في الأمر مع طبيب الأورام: اطرح السؤال قبل رمضان.</li>"),
    ("<li><strong>Zeeneldin AA et al. — Does fasting during Ramadan trigger non-adherence to oral hormonal therapy in "
     "breast cancer patients? (Journal of the Egyptian National Cancer Institute, 2012).</strong> Ce qui change pour vous : "
     "le jeûne n'a pas diminué la prise régulière de l'hormonothérapie : l'important est de garder une heure fixe.</li>",
     "<li><strong>زين الدين وآخرون (<span class=nw><bdi>Zeeneldin AA et al.</bdi></span>): هل يؤدي صيام رمضان إلى عدم "
     "الالتزام بالعلاج الهرموني الفموي لدى مريضات سرطان الثدي؟ مجلة المعهد القومي للأورام بمصر (2012).</strong> ما الذي "
     "تغيّره بالنسبة لك: لم يقلّل الصيام من انتظام تناول العلاج الهرموني: المهم هو الحفاظ على ساعة ثابتة.</li>"),
    ("<li><strong>ESPEN — Practical guideline: Clinical Nutrition in cancer (2021).</strong> Ce qui change pour vous : "
     "rappelle qu'il faut éviter la perte de poids et la dénutrition pendant les traitements du cancer.</li>",
     "<li><strong>الجمعية الأوروبية للتغذية السريرية والأيض (<span class=nw><bdi>ESPEN</bdi></span>): الدليل العملي "
     "للتغذية السريرية في السرطان (2021).</strong> ما الذي تغيّره بالنسبة لك: يذكّر بضرورة تجنّب فقدان الوزن وسوء "
     "التغذية أثناء علاجات السرطان.</li>"),
]

D = {
    "Selon votre traitement": "حسب علاجك",
    "Quand ne pas jeûner": "متى لا تصوم",
    "Bien préparer le jeûne": "الاستعداد الجيد للصيام",
    "Quand rompre le jeûne": "متى تفطر",
    "Malade et jeûne": "المرض والصيام",
    "Jeûner ou non : cela dépend du traitement": "الصيام أو عدمه: يتوقف ذلك على العلاج",
    "Les situations où il vaut mieux ne pas jeûner": "الحالات التي يُستحسن فيها عدم الصيام",
    "une chimiothérapie en cours, surtout les jours de cure et la semaine qui suit ;":
        "علاج كيميائي جارٍ، خاصة في أيام الحصص والأسبوع الذي يليها؛",
    "des globules blancs bas, ou une fièvre récente ;": "انخفاض الكريات البيضاء، أو حمى حديثة؛",
    "des vomissements, une diarrhée ou des aphtes douloureux dans la bouche ;": "القيء، أو الإسهال، أو تقرحات مؤلمة في الفم؛",
    "des reins fragiles, un diabète (surtout sous insuline ou sous cortisone), une maladie du cœur ;":
        "ضعف الكليتين، أو داء السكري (خاصة مع الأنسولين أو الكورتيزون)، أو مرض في القلب؛",
    "des médicaments contre la douleur à prendre à heures fixes dans la journée ;":
        "أدوية ضد الألم يجب تناولها في ساعات محددة خلال النهار؛",
    "une opération récente ou une grande fatigue.": "عملية جراحية حديثة أو تعب شديد.",
    "Dans ces situations, le jeûne peut aggraver les effets du traitement et obliger à le décaler : protéger votre "
    "traitement passe d'abord.":
        "في هذه الحالات، قد يزيد الصيام من آثار العلاج ويفرض تأجيله: وحماية علاجك تأتي أولًا.",
    "Si votre médecin vous autorise à jeûner": "إذا سمح لك طبيبك بالصيام",
    "Les signes qui imposent de rompre le jeûne": "العلامات التي تستوجب الإفطار",
    "Arrêtez de jeûner et buvez si vous ressentez :": "أفطر واشرب الماء إذا شعرت بما يلي:",
    "des vertiges, un malaise ou une faiblesse inhabituelle ;": "دوار، أو توعك، أو ضعف غير معتاد؛",
    "une fièvre à 38 °C ou plus, ou des frissons : appelez sans attendre, surtout si vous recevez une "
    "chimiothérapie ;":
        "حمى بدرجة 38 مئوية أو أكثر، أو قشعريرة: اتصل دون انتظار، خاصة إذا كنت تتلقى علاجًا كيميائيًا؛",
    "des vomissements ou une diarrhée ;": "القيء أو الإسهال؛",
    "très peu d'urines, ou des urines très foncées ;": "قلة شديدة في البول، أو بول داكن جدًا؛",
    "une douleur qui n'est plus soulagée ;": "ألم لم يعد يهدأ؛",
    "chez une personne diabétique, une glycémie trop basse ou trop haute.":
        "لدى مريض السكري، انخفاض أو ارتفاع شديد في نسبة السكر في الدم.",
    "Un doute sur le jeûne pendant votre traitement ?": "هل لديك شك بشأن الصيام أثناء علاجك؟",
    "Ne pas jeûner quand on est malade": "عدم الصيام عند المرض",
    "Beaucoup de patients se sentent coupables de ne pas jeûner. L'islam dispense du jeûne les personnes malades : les "
    "jours manqués peuvent être rattrapés plus tard, quand la santé le permet, ou compensés si la maladie dure. Pour la "
    "question religieuse, un imam ou un ouléma peut vous conseiller ; votre médecin vous dit ce qui est prudent pour "
    "votre santé et pour l'efficacité de votre traitement.":
        "يشعر كثير من المرضى بالذنب لعدم الصيام. والإسلام يرخّص للمريض في الفطر: فالأيام الفائتة تُقضى لاحقًا متى سمحت "
        "الصحة، أو تُعوَّض بالفدية إذا طال المرض. وفي المسألة الدينية، يمكن لإمام أو عالم أن ينصحك؛ أما طبيبك فيقول لك "
        "ما هو آمن لصحتك ولفعالية علاجك.",
    "Ne pas jeûner n'empêche pas de vivre le Ramadan : partager le ftour en famille, la prière et les veillées restent "
    "possibles.":
        "عدم الصيام لا يمنع من عيش أجواء رمضان: فمشاركة الإفطار مع العائلة، والصلاة، والسهرات الرمضانية تبقى ممكنة.",
    # questions fréquentes
    "En général, c'est déconseillé, surtout les jours de cure et les jours qui suivent : le jeûne augmente le risque de "
    "déshydratation, de fatigue et de nausées. Votre médecin peut parfois autoriser certains jours, selon votre "
    "protocole.":
        "لا يُنصح به عادة، خاصة في أيام الحصص والأيام التي تليها: فالصيام يزيد من خطر الجفاف والتعب والغثيان. وقد "
        "يسمح طبيبك أحيانًا ببعض الأيام، حسب بروتوكول علاجك.",
    "C'est parfois possible si la radiothérapie est seule, que vous mangez et buvez bien et que la zone traitée ne gêne "
    "pas l'alimentation. Parlez-en avec votre médecin avant le Ramadan.":
        "يكون ممكنًا أحيانًا إذا كان العلاج بالأشعة وحده، وكنت تأكل وتشرب جيدًا، ولم تكن المنطقة المعالَجة تعيق الأكل. "
        "تحدّث في الأمر مع طبيبك قبل رمضان.",
    "Comment prendre mon hormonothérapie pendant le Ramadan ?": "كيف أتناول علاجي الهرموني خلال رمضان؟",
    "Le plus souvent au ftour ou au shour, toujours à la même heure. Ne sautez pas de prise : si vous hésitez sur "
    "l'horaire, demandez à votre médecin.":
        "غالبًا عند الإفطار أو السحور، في الساعة نفسها دائمًا. لا تُهمل أي جرعة: وإذا ترددت في الموعد، فاسأل طبيبك.",
    "Non, sans avis médical. Interrompre une radiothérapie ou décaler une chimiothérapie peut réduire l'efficacité du "
    "traitement. Si le jeûne n'est pas compatible, c'est le jeûne qui est reporté.":
        "لا، ليس دون رأي طبي. فإيقاف العلاج بالأشعة أو تأجيل العلاج الكيميائي قد يقلّل من فعالية العلاج. وإذا لم يكن الصيام "
        "متوافقًا مع العلاج، فالصيام هو الذي يُؤجَّل.",
    "Non. Aucun jeûne ni régime n'a montré qu'il guérissait le cancer. Pendant le traitement, perdre du poids et des "
    "muscles est au contraire nuisible.":
        "لا. لم يثبت أن أي صيام أو حمية يشفي من السرطان. بل إن فقدان الوزن والعضلات أثناء العلاج مضرّ.",
    "Le plus souvent oui, si vous allez bien et que vos traitements sont terminés. Demandez l'avis de votre médecin si "
    "vous prenez encore des médicaments à horaires fixes.":
        "غالبًا نعم، إذا كانت حالتك جيدة وانتهت علاجاتك. واطلب رأي طبيبك إذا كنت ما زلت تتناول أدوية في مواعيد محددة.",
    # lexique
    "Ftour": "الإفطار",
    "repas de rupture du jeûne, au coucher du soleil": "الوجبة التي يُفطر عليها الصائم عند غروب الشمس",
    "Shour": "السحور",
    "repas pris avant l'aube, avant le début du jeûne": "وجبة تؤخذ قبل الفجر، قبل بداية الصيام",
    "Cure": "الحصة",
    "jour où la chimiothérapie est administrée, suivi d'une période de repos":
        "اليوم الذي يُعطى فيه العلاج الكيميائي، وتليه فترة راحة",
    "Déshydratation": "الجفاف",
    "manque d'eau dans le corps, qui peut fatiguer les reins et provoquer des malaises":
        "نقص الماء في الجسم، قد يُتعب الكليتين ويسبب التوعك",
    "Globules blancs": "الكريات البيضاء",
    "cellules du sang qui défendent contre les infections, parfois abaissées par la chimiothérapie":
        "خلايا الدم التي تدافع ضد العدوى، وقد يخفّضها العلاج الكيميائي أحيانًا",
    "Dénutrition": "سوء التغذية",
    "perte de poids et de muscles due à une alimentation insuffisante": "فقدان الوزن والعضلات بسبب تغذية غير كافية",
    # précédent / suivant, pages liées
    "Alimentation pendant la radiothérapie": "التغذية خلال العلاج بالأشعة",
    "Lymphœdème du bras": "الوذمة اللمفية في الذراع",
    "Effets secondaires de la chimiothérapie": "الآثار الجانبية للعلاج الكيميائي",
    "Perte de poids et cancer": "فقدان الوزن والسرطان",
    "Chimiothérapie": "العلاج الكيميائي",
    "Guides patients": "أدلة المرضى",
    "Article": "مقال",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("علاج السرطان خلال رمضان", [NOM, "صيام رمضان أثناء علاج السرطان"])})
