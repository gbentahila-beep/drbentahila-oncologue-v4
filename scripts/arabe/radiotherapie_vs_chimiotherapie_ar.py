#!/usr/bin/env python3
"""Page arabe « Radiothérapie ou chimiothérapie » (ar/radiotherapie-vs-chimiotherapie-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_vs_chimiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-vs-chimiotherapie-casablanca"
DATE = "2026-12-12"
NOM = "العلاج بالأشعة أم العلاج الكيميائي"
TITRE = f"{NOM}: ما الفرق؟"
DESCRIPTION = (f"{NOM}: الأول يعالج منطقة محددة، والثاني الجسم كله. لماذا أحدهما بدل الآخر، ومتى يُجمع بينهما، "
               "والآثار. د. غيثة بنتهيلة، الدار البيضاء.")

T = [
    ("<p>Dans certains cancers, la chimiothérapie est donnée pendant la radiothérapie. Elle rend les cellules cancéreuses "
     "plus sensibles aux rayons, ce qui augmente l'efficacité du traitement. On parle de <strong>radio-chimiothérapie "
     "concomitante</strong> : la chimiothérapie est alors donnée à dose adaptée, le plus souvent une fois par semaine ou "
     "toutes les trois semaines, ou en comprimés les jours de séance.</p>",
     "<p>في بعض السرطانات، يُعطى العلاج الكيميائي خلال العلاج بالأشعة. فهو يجعل الخلايا السرطانية أكثر حساسية للأشعة، "
     "مما يزيد من فعالية العلاج. ويُسمّى ذلك <strong>العلاج الإشعاعي الكيميائي المتزامن</strong>: يُعطى العلاج الكيميائي "
     "حينها بجرعة مكيَّفة، في الغالب مرة في الأسبوع أو كل ثلاثة أسابيع، أو على شكل أقراص في أيام الجلسات.</p>"),
    ('<a href="#ordre">Dans quel ordre ? Exemples selon le cancer</a>',
     '<a href="#ordre">بأي ترتيب؟ أمثلة حسب نوع السرطان</a>'),
    ('<h2 id="ordre">Dans quel ordre ? Exemples selon le cancer</h2>',
     '<h2 id="ordre">بأي ترتيب؟ أمثلة حسب نوع السرطان</h2>'),
    ('data-label="Cancer"', 'data-label="السرطان"'),
    ('data-label="Déroulement habituel"', 'data-label="المسار المعتاد"'),
    ('<a href="cancer-sein-casablanca">Sein</a></td>', '<a href="cancer-sein-casablanca">سرطان الثدي</a></td>'),
    ('<a href="cancer-rectum-casablanca">Rectum</a></td>', '<a href="cancer-rectum-casablanca">سرطان المستقيم</a></td>'),
    ('<a href="cancer-col-uterus-casablanca">Col de l\'utérus</a></td>',
     '<a href="cancer-col-uterus-casablanca">سرطان عنق الرحم</a></td>'),
    ('<a href="cancers-orl-casablanca">Cancers ORL</a></td>',
     '<a href="cancers-orl-casablanca">سرطانات الأنف والأذن والحنجرة</a></td>'),
    ('<a href="cancer-poumon-casablanca">Poumon non opérable</a></td>',
     '<a href="cancer-poumon-casablanca">سرطان الرئة غير القابل للجراحة</a></td>'),
    ('<a href="glioblastome-casablanca">Glioblastome</a></td>',
     '<a href="glioblastome-casablanca">الورم الأرومي الدبقي</a></td>'),
    ("Radio-chimiothérapie en même temps, suivie d'une <a href=\"curietherapie-casablanca\">curiethérapie</a>",
     'علاج إشعاعي كيميائي في الوقت نفسه، يليه <a href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a>'),
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Radiothérapie '
     "ou chimiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Radiothérapie ou chimiothérapie : quelle différence ?</h1>',
     f'<h1 class="pg-h1">{NOM}: ما الفرق؟</h1>'),
    ('<p class="pg-lead"><strong>La radiothérapie est un traitement local, la chimiothérapie un traitement '
     "général.</strong> La radiothérapie utilise des rayons (« les rayons », comme disent souvent les patients) dirigés sur "
     "une zone précise du corps. La chimiothérapie utilise des médicaments, en perfusion ou en comprimés, qui circulent "
     "dans tout le corps. Les deux sont souvent complémentaires et peuvent être associées.</p>",
     '<p class="pg-lead"><strong>العلاج بالأشعة علاج موضعي، والعلاج الكيميائي علاج عام.</strong> يستعمل العلاج بالأشعة '
     "أشعة (أو «الراديو» كما يقول المرضى غالبًا) موجَّهة إلى منطقة محددة من الجسم. أما العلاج الكيميائي فيستعمل أدوية، "
     "بالتسريب الوريدي أو على شكل أقراص، تنتشر في الجسم كله. والعلاجان متكاملان في الغالب ويمكن الجمع بينهما.</p>"),
    ('alt="Différence entre radiothérapie et chimiothérapie"', 'alt="الفرق بين العلاج بالأشعة والعلاج الكيميائي"'),
    ('<a href="#quand">Quand propose-t-on l\'une, l\'autre ou les deux ?</a><a href="#pourquoi">Pourquoi l\'une plutôt que '
     "l'autre ?</a>",
     '<a href="#quand">متى يُقترح أحدهما أو الآخر أو كلاهما؟</a><a href="#pourquoi">لماذا أحدهما بدل الآخر؟</a>'),
    ("<h2 id=\"quand\">Quand <span class=nw>propose-t-on</span> l'une, l'autre ou les deux ?</h2>",
     '<h2 id="quand">متى يُقترح أحدهما أو الآخر أو كلاهما؟</h2>'),
    ('data-label="Radiothérapie"', 'data-label="العلاج بالأشعة"'),
    ('data-label="Chimiothérapie"', 'data-label="العلاج الكيميائي"'),
    ("<p>À côté de la chimiothérapie, il existe d'autres traitements généraux : l'<a href=\"immunotherapie-casablanca\">"
     'immunothérapie</a>, les <a href="therapies-ciblees-casablanca">thérapies ciblées</a> et l\'<a '
     'href="hormonotherapie-casablanca">hormonothérapie</a>. Comme la chimiothérapie, ils agissent dans tout le corps.</p>',
     '<p>إلى جانب العلاج الكيميائي، توجد علاجات عامة أخرى: <a href="immunotherapie-casablanca">العلاج المناعي</a>، و<a '
     'href="therapies-ciblees-casablanca">العلاجات الموجّهة</a>، و<a href="hormonotherapie-casablanca">العلاج '
     "الهرموني</a>. ومثل العلاج الكيميائي، تعمل هذه العلاجات في الجسم كله.</p>"),
    ('<li><strong>La radiothérapie</strong> est souvent proposée quand le cancer est limité à une zone : après une chirurgie '
     'du <a href="cancer-sein-casablanca">sein</a>, pour un <a href="cancer-prostate-casablanca">cancer de la prostate</a> '
     'localisé, ou pour soulager une <a href="metastases-osseuses-casablanca">métastase osseuse</a> douloureuse.</li>',
     "<li><strong>العلاج بالأشعة</strong> يُقترح غالبًا حين يكون السرطان محصورًا في منطقة واحدة: بعد جراحة <a "
     'href="cancer-sein-casablanca">الثدي</a>، أو لعلاج <a href="cancer-prostate-casablanca">سرطان البروستاتا</a> '
     'الموضعي، أو لتخفيف <a href="metastases-osseuses-casablanca">نقيلة عظمية</a> مؤلمة.</li>'),
    ("<li><strong>La chimiothérapie</strong> est proposée quand des cellules cancéreuses risquent d'être présentes ailleurs "
     "dans le corps, ou quand le cancer s'est déjà étendu. Elle peut aussi réduire une tumeur avant une chirurgie.</li>",
     "<li><strong>العلاج الكيميائي</strong> يُقترح حين يُحتمل وجود خلايا سرطانية في أماكن أخرى من الجسم، أو حين يكون "
     "السرطان قد انتشر فعلًا. ويمكنه أيضًا تقليص ورم قبل الجراحة.</li>"),
    ('<li><strong>Les deux</strong> sont souvent associées : cancer du sein, du <a href="cancer-col-uterus-casablanca">col '
     'de l\'utérus</a>, du <a href="cancer-rectum-casablanca">rectum</a>, les <a href="cancers-orl-casablanca">cancers '
     'ORL</a> ou le <a href="cancer-poumon-casablanca">cancer du poumon</a>.</li>',
     "<li><strong>العلاجان معًا</strong> يُجمع بينهما في الغالب: سرطان الثدي، وسرطان <a "
     'href="cancer-col-uterus-casablanca">عنق الرحم</a>، وسرطان <a href="cancer-rectum-casablanca">المستقيم</a>، و<a '
     'href="cancers-orl-casablanca">سرطانات الأنف والأذن والحنجرة</a>، أو <a href="cancer-poumon-casablanca">سرطان '
     "الرئة</a>.</li>"),
    ("<p>Le médecin ne choisit pas « le traitement le plus fort », mais celui qui agit là où se trouve la maladie. La "
     "radiothérapie est préférée dans ces situations :</p>",
     "<p>لا يختار الطبيب «العلاج الأقوى»، بل العلاج الذي يعمل حيث يوجد المرض. ويُفضَّل العلاج بالأشعة في هذه "
     "الحالات:</p>"),
    ("<li><strong>Le cancer est limité à une zone.</strong> Les rayons traitent cette zone avec précision sans exposer le "
     'reste du corps : par exemple un <a href="cancer-prostate-casablanca">cancer de la prostate</a> localisé, ou après '
     "l'ablation d'une tumeur du sein.</li>",
     "<li><strong>السرطان محصور في منطقة واحدة.</strong> تعالج الأشعة هذه المنطقة بدقة دون تعريض بقية الجسم: مثلًا <a "
     'href="cancer-prostate-casablanca">سرطان البروستاتا</a> الموضعي، أو بعد استئصال ورم في الثدي.</li>'),
    ("<li><strong>Le type de cancer y est particulièrement sensible.</strong> C'est le cas de nombreux cancers ORL et du <a "
     'href="cancer-col-uterus-casablanca">cancer du col de l\'utérus</a>, souvent traités par rayons, parfois associés à '
     "une chimiothérapie.</li>",
     "<li><strong>نوع السرطان حساس للأشعة بشكل خاص.</strong> وهذا حال كثير من سرطانات الأنف والأذن والحنجرة و<a "
     'href="cancer-col-uterus-casablanca">سرطان عنق الرحم</a>، التي تُعالج غالبًا بالأشعة، مع علاج كيميائي '
     "أحيانًا.</li>"),
    ("<p>À l'inverse, la <strong>chimiothérapie</strong> est préférée quand des cellules cancéreuses peuvent se trouver "
     "ailleurs dans le corps : elle agit partout, là où les rayons ne vont pas. Votre état général, vos autres maladies et "
     "vos souhaits comptent aussi : le choix vous est expliqué en consultation.</p>",
     "<p>وفي المقابل، يُفضَّل <strong>العلاج الكيميائي</strong> حين يُحتمل وجود خلايا سرطانية في أماكن أخرى من الجسم: "
     "فهو يعمل في كل مكان، حيث لا تصل الأشعة. كما أن حالتك العامة وأمراضك الأخرى ورغباتك مهمة أيضًا: يُشرح لك الاختيار "
     "خلال الاستشارة.</p>"),
    ("<p>Ces effets sont connus à l'avance, surveillés et traités. Pour en savoir plus : <a "
     'href="effets-secondaires-radiotherapie-casablanca">effets secondaires de la radiothérapie</a> et <a '
     'href="effets-secondaires-chimiotherapie-casablanca">effets secondaires de la chimiothérapie</a>.</p>',
     "<p>هذه الآثار معروفة مسبقًا، وتُراقَب وتُعالَج. لمعرفة المزيد: <a "
     'href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a> و<a '
     'href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية للعلاج الكيميائي</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit à la fois "
     "la radiothérapie et les traitements médicaux (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie), ce "
     "qui permet un parcours cohérent avec un même médecin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تصف وتتابع في "
     "آن واحد العلاج بالأشعة والعلاجات الدوائية (العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، والعلاج "
     "الهرموني)، مما يتيح مسارًا متناسقًا مع طبيب واحد.</p>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> faire les deux en même temps ?</span></summary>",
     "<summary>هل يمكن إجراء العلاجين في الوقت نفسه؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> tomber les cheveux comme la chimiothérapie ?"
     "</span></summary>",
     "<summary>هل يُسقط العلاج بالأشعة الشعر مثل العلاج الكيميائي؟</summary>"),
    ("<summary><span class=q><span class=nw>Sont-ils</span> pris en charge au Maroc ?</span></summary>",
     "<summary>هل يُتكفَّل بهما بالمغرب؟</summary>"),
    ('<div class="acc-body">Oui, selon votre couverture, après accord préalable de votre caisse et sans avance de frais ; la '
     "reconnaissance en ALD réduit le reste à charge. Certains médicaments, comme l'immunothérapie, ne sont pas couverts. "
     'Voir les pages sur la <a href="radiotherapie-prix-maroc-casablanca">prise en charge de la radiothérapie</a> et de la '
     '<a href="prix-chimiotherapie-casablanca-maroc">chimiothérapie</a>.</div>',
     '<div class="acc-body">نعم، حسب تغطيتك، بعد الموافقة المسبقة لصندوقك ودون تسبيق المصاريف؛ والاعتراف بالمرض المزمن '
     "طويل الأمد يقلّص المبلغ الباقي على عاتقك. بعض الأدوية، مثل العلاج المناعي، غير مغطّاة. اطّلع على صفحتي <a "
     'href="radiotherapie-prix-maroc-casablanca">التكفّل بالعلاج بالأشعة</a> و<a '
     'href="prix-chimiotherapie-casablanca-maroc">التكفّل بالعلاج الكيميائي</a>.</div>'),
]

D = {
    "Radiothérapie et chimiothérapie en un coup d'œil": "العلاج بالأشعة والعلاج الكيميائي في لمحة",
    "Pourquoi la radiothérapie plutôt que la chimiothérapie, ou l'inverse ?":
        "لماذا العلاج بالأشعة بدل العلاج الكيميائي، أو العكس؟",
    "Les deux en même temps : la radio-chimiothérapie": "العلاجان في الوقت نفسه: العلاج الإشعاعي الكيميائي",
    "Les effets secondaires comparés": "مقارنة الآثار الجانبية",
    "Questions fréquentes sur radiothérapie et chimiothérapie": "أسئلة شائعة حول العلاج بالأشعة والعلاج الكيميائي",
    "Principe": "المبدأ",
    "Des rayons détruisent les cellules cancéreuses": "أشعة تدمّر الخلايا السرطانية",
    "Des médicaments détruisent les cellules qui se multiplient vite": "أدوية تدمّر الخلايا التي تتكاثر بسرعة",
    "Zone traitée": "المنطقة المعالَجة",
    "Seulement la zone visée": "المنطقة المستهدفة فقط",
    "Tout le corps": "الجسم كله",
    "Comment ?": "كيف؟",
    "Séances courtes et indolores, en général chaque jour de la semaine":
        "جلسات قصيرة وغير مؤلمة، عادة كل يوم من أيام الأسبوع",
    "Perfusions en hôpital de jour ou comprimés, par cures espacées":
        "تسريب وريدي في مستشفى النهار أو أقراص، على شكل دورات متباعدة",
    "Durée habituelle": "المدة المعتادة",
    "Quelques jours à quelques semaines": "من بضعة أيام إلى بضعة أسابيع",
    "Quelques mois": "بضعة أشهر",
    "Chute des cheveux": "تساقط الشعر",
    "Seulement si la tête est traitée": "فقط إذا كان الرأس معالَجًا",
    "Fréquente, selon les médicaments": "شائع، حسب الأدوية",
    "Surtout dans la zone traitée": "أساسًا في المنطقة المعالَجة",
    "Dans tout le corps": "في الجسم كله",
    "Le choix dépend du type de cancer, de son étendue et de votre état de santé. Quelques exemples :":
        "يتوقف الاختيار على نوع السرطان ومدى انتشاره وحالتك الصحية. بعض الأمثلة:",
    "Ces traitements ne sont pas en concurrence : chacun a son rôle, et l'ordre dans lequel ils sont donnés suit les "
    "recommandations internationales, adaptées à chaque patient.":
        "هذه العلاجات ليست متنافسة: لكل منها دوره، وترتيب إعطائها يتبع التوصيات الدولية، مع تكييفها لكل مريض.",
    "Un organe peut être préservé.": "يمكن الحفاظ على عضو.",
    "Pour certains cancers du larynx ou du rectum, la radiothérapie, souvent associée à la chimiothérapie, permet parfois "
    "d'éviter ou de réduire une chirurgie lourde.":
        "في بعض سرطانات الحنجرة أو المستقيم، يتيح العلاج بالأشعة، المقرون غالبًا بالعلاج الكيميائي، تجنّب جراحة ثقيلة أو "
        "تقليصها أحيانًا.",
    "Un symptôme doit être soulagé vite.": "عرض يجب تخفيفه بسرعة.",
    "Une douleur liée à une métastase osseuse est souvent calmée en quelques séances.":
        "غالبًا ما يهدأ الألم المرتبط بنقيلة عظمية في بضع جلسات.",
    "En contrepartie, les effets secondaires sont plus marqués : fatigue, irritation de la bouche, de la gorge ou de "
    "l'intestin selon la zone traitée. Un suivi rapproché (consultation et prise de sang régulières) et un accompagnement "
    "nutritionnel permettent de les gérer au fur et à mesure.":
        "في المقابل، تكون الآثار الجانبية أشد: تعب، وتهيّج الفم أو الحلق أو الأمعاء حسب المنطقة المعالَجة. وتتيح متابعة "
        "عن قرب (استشارة وتحليل دم منتظمان) ومواكبة غذائية التعامل معها أولًا بأول.",
    "Rougeur de la peau dans la zone traitée": "احمرار الجلد في المنطقة المعالَجة",
    "Nausées, aujourd'hui bien prévenues": "الغثيان، الذي يُوقى منه جيدًا اليوم",
    "Irritation selon la zone : bouche, gorge, vessie, intestin": "تهيّج حسب المنطقة: الفم، الحلق، المثانة، الأمعاء",
    "Chute des cheveux, selon les médicaments": "تساقط الشعر، حسب الأدوية",
    "Fatigue progressive, surtout en fin de traitement": "تعب تدريجي، خاصة في نهاية العلاج",
    "Baisse des globules, surveillée par prise de sang": "انخفاض الكريات الدموية، يُراقَب بتحليل الدم",
    "Effets tardifs rares : peau plus ferme, sécheresse": "آثار متأخرة نادرة: جلد أكثر صلابة، جفاف",
    "Fatigue, goût modifié, fourmillements des mains et des pieds": "تعب، وتغيّر الذوق، وتنميل اليدين والقدمين",
    "Quelle est la différence entre radiothérapie et chimiothérapie ?": "ما الفرق بين العلاج بالأشعة والعلاج الكيميائي؟",
    "La radiothérapie est un traitement local : des rayons sont dirigés sur une zone précise. La chimiothérapie est un "
    "traitement général : des médicaments circulent dans tout le corps.":
        "العلاج بالأشعة علاج موضعي: تُوجَّه الأشعة إلى منطقة محددة. والعلاج الكيميائي علاج عام: تنتشر الأدوية في الجسم "
        "كله.",
    "Pourquoi choisir la radiothérapie plutôt que la chimiothérapie ?": "لماذا اختيار العلاج بالأشعة بدل العلاج الكيميائي؟",
    "Parce que le cancer est limité à une zone, qu'il est sensible aux rayons, qu'un organe peut être préservé ou qu'un "
    "symptôme doit être soulagé vite. Quand la maladie peut être présente ailleurs dans le corps, c'est la chimiothérapie "
    "qui est préférée.":
        "لأن السرطان محصور في منطقة واحدة، أو لأنه حساس للأشعة، أو لأنه يمكن الحفاظ على عضو، أو لأن عرضًا يجب تخفيفه "
        "بسرعة. وحين يُحتمل وجود المرض في أماكن أخرى من الجسم، يُفضَّل العلاج الكيميائي.",
    "Laquelle est la plus efficace ?": "أيهما الأكثر فعالية؟",
    "Aucune n'est « meilleure » que l'autre : elles n'ont pas le même rôle. Le traitement proposé dépend du type de cancer "
    "et de son étendue, et les deux sont souvent associées.":
        "ليس أيٌّ منهما «أفضل» من الآخر: فليس لهما الدور نفسه. ويتوقف العلاج المقترح على نوع السرطان ومدى انتشاره، وغالبًا "
        "ما يُجمع بينهما.",
    "Oui, c'est fréquent dans certains cancers. La chimiothérapie renforce l'effet des rayons, mais les effets secondaires "
    "sont plus marqués et demandent un suivi rapproché.":
        "نعم، وهذا شائع في بعض السرطانات. فالعلاج الكيميائي يعزّز أثر الأشعة، لكن الآثار الجانبية تكون أشد وتتطلب متابعة "
        "عن قرب.",
    "Combien de temps entre la chimiothérapie et la radiothérapie ?": "كم من الوقت بين العلاج الكيميائي والعلاج بالأشعة؟",
    "Quand les deux traitements se suivent, on laisse en général quelques semaines entre la dernière cure de chimiothérapie "
    "et le début des rayons, le temps que le corps récupère ; le délai exact dépend du cancer. Quand ils sont donnés en "
    "même temps, il n'y a pas de délai : c'est le cas notamment pour le col de l'utérus, les cancers ORL ou le poumon.":
        "حين يتتابع العلاجان، تُترك عادة بضعة أسابيع بين آخر دورة علاج كيميائي وبداية الأشعة، وهو الوقت اللازم لتعافي "
        "الجسم؛ ويتوقف الأجل الدقيق على نوع السرطان. وحين يُعطيان في الوقت نفسه، لا يوجد أي أجل: وهذا هو الحال خاصة "
        "في سرطان عنق الرحم وسرطانات الأنف والأذن والحنجرة وسرطان الرئة.",
    "Non, sauf si la tête est traitée. La chimiothérapie, elle, fait souvent tomber les cheveux, selon les médicaments "
    "utilisés.":
        "لا، إلا إذا كان الرأس معالَجًا. أما العلاج الكيميائي فيُسقط الشعر غالبًا، حسب الأدوية المستعملة.",
    "Combien de temps durent ces traitements ?": "كم تدوم هذه العلاجات؟",
    "La radiothérapie dure de quelques jours à quelques semaines. La chimiothérapie dure souvent quelques mois. Le "
    "calendrier vous est expliqué avant de commencer.":
        "يدوم العلاج بالأشعة من بضعة أيام إلى بضعة أسابيع. ويدوم العلاج الكيميائي غالبًا بضعة أشهر. ويُشرح لك الجدول "
        "الزمني قبل البدء.",
    "Déroulement d'une séance": "مراحل الجلسة",
    "Quand les deux traitements sont nécessaires, leur ordre dépend du cancer. Voici les déroulements les plus fréquents :":
        "حين يكون العلاجان ضروريين، يتوقف ترتيبهما على نوع السرطان. وهذه أكثر المسارات شيوعًا:",
    "Cancer": "السرطان",
    "Déroulement habituel": "المسار المعتاد",
    "Chirurgie et chimiothérapie (avant ou après l'opération), puis radiothérapie en dernier, quelques semaines plus tard":
        "جراحة وعلاج كيميائي (قبل العملية أو بعدها)، ثم علاج بالأشعة في الأخير، بعد بضعة أسابيع",
    "Radio-chimiothérapie ou radiothérapie courte, souvent associée à une chimiothérapie, avant la chirurgie":
        "علاج إشعاعي كيميائي أو علاج بالأشعة قصير المدة، يُقرن غالبًا بعلاج كيميائي، قبل الجراحة",
    "Radio-chimiothérapie seule, ou chirurgie suivie de radiothérapie, avec ou sans chimiothérapie":
        "علاج إشعاعي كيميائي وحده، أو جراحة يليها علاج بالأشعة، مع علاج كيميائي أو بدونه",
    "Radio-chimiothérapie en même temps, souvent suivie d'une immunothérapie":
        "علاج إشعاعي كيميائي في الوقت نفسه، يليه غالبًا علاج مناعي",
    "Après la chirurgie, radiothérapie avec une chimiothérapie en comprimés, puis chimiothérapie seule (schéma dit de Stupp)":
        "بعد الجراحة، علاج بالأشعة مع علاج كيميائي على شكل أقراص، ثم علاج كيميائي وحده (المخطط المعروف باسم «ستوب»)",
    "Ce sont des schémas habituels, pas une règle. Votre plan de traitement est décidé avec votre oncologue, en lien "
    "avec votre chirurgien et les autres médecins qui vous suivent, puis expliqué en consultation.":
        "هذه مسارات معتادة وليست قاعدة ثابتة. يُقرَّر مخطط علاجك مع طبيب الأورام الذي يتابعك، بتنسيق مع الجرّاح والأطباء "
        "الآخرين الذين يتابعونك، ثم يُشرح لك خلال الاستشارة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
