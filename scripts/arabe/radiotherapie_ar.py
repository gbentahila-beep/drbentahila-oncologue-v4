#!/usr/bin/env python3
"""Page arabe « Radiothérapie du cancer » (ar/radiotherapie-cancer-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-cancer-casablanca"
DATE = "2026-12-05"
TITRE = "العلاج بالأشعة بالدار البيضاء: التقنيات والمراحل | د. غيثة بنتهيلة"
DESCRIPTION = ("العلاج بالأشعة بالدار البيضاء: التقنيات (الخارجي، والتجسيمي، والإشعاعي الموضعي)، والسرطانات المعنية، "
               "ومراحل العلاج، والتكفّل. د. غيثة بنتهيلة.")

T = ATTRIBUTS + [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Radiothérapie</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج بالأشعة</nav>'),
    ('<h1 class="pg-h1">Radiothérapie à Casablanca : techniques, déroulement et prise en charge</h1>',
     '<h1 class="pg-h1">العلاج بالأشعة بالدار البيضاء: التقنيات، والمراحل، والتكفّل</h1>'),
    ('<p class="pg-lead">La <strong>radiothérapie</strong> utilise des rayons dirigés avec précision sur la tumeur pour '
     "détruire les cellules cancéreuses, en protégeant au mieux les organes voisins. Elle est utilisée dans plus de la moitié "
     "des cancers, seule ou avec d'autres traitements. Les séances sont courtes et indolores.</p>",
     '<p class="pg-lead">يستعمل <strong>العلاج بالأشعة</strong> أشعة موجَّهة بدقة نحو الورم لتدمير الخلايا السرطانية، '
     "مع حماية الأعضاء المجاورة قدر الإمكان. ويُستعمل في أكثر من نصف حالات السرطان، وحده أو مع علاجات أخرى. "
     "والجلسات قصيرة وغير مؤلمة.</p>"),
    ('alt="Radiothérapie du cancer à Casablanca — accélérateur linéaire de précision — Dr Rita Bentahila"',
     'alt="العلاج بالأشعة للسرطان بالدار البيضاء: مسرّع خطي عالي الدقة، د. غيثة بنتهيلة"'),
    # pour quels cancers
    ('<li>le <a href="cancer-sein-casablanca">cancer du sein</a>, le plus souvent après la chirurgie ;</li>',
     '<li><a href="cancer-sein-casablanca">سرطان الثدي</a>، غالبًا بعد الجراحة؛</li>'),
    ('<li>le <a href="cancer-prostate-casablanca">cancer de la prostate</a>, en radiothérapie externe, stéréotaxique ou en '
     '<a href="curietherapie-prostate-casablanca">curiethérapie</a> ;</li>',
     '<li><a href="cancer-prostate-casablanca">سرطان البروستاتا</a>، بالعلاج بالأشعة الخارجية أو التجسيمي أو '
     '<a href="curietherapie-prostate-casablanca">العلاج الإشعاعي الموضعي</a>؛</li>'),
    ('<li>les <a href="cancers-gynecologiques-casablanca">cancers gynécologiques</a> : col de l\'utérus et endomètre, avec '
     'la <a href="curietherapie-gynecologique-casablanca">curiethérapie</a> ;</li>',
     '<li><a href="cancers-gynecologiques-casablanca">السرطانات النسائية</a>: عنق الرحم وبطانة الرحم، مع '
     '<a href="curietherapie-gynecologique-casablanca">العلاج الإشعاعي الموضعي</a>؛</li>'),
    ('<li>les <a href="cancers-orl-casablanca">cancers ORL</a> (cavum, larynx, gorge, bouche) et le <a '
     'href="cancer-rectum-casablanca">cancer du rectum</a>, souvent avec une chimiothérapie ;</li>',
     '<li><a href="cancers-orl-casablanca">سرطانات الأنف والأذن والحنجرة</a> (البلعوم الأنفي، والحنجرة، والحلق، '
     'والفم) و<a href="cancer-rectum-casablanca">سرطان المستقيم</a>، غالبًا مع العلاج الكيميائي؛</li>'),
    ('<li>le <a href="cancer-poumon-casablanca">cancer du poumon</a> ;</li>',
     '<li><a href="cancer-poumon-casablanca">سرطان الرئة</a>؛</li>'),
    ('<li>les <a href="tumeurs-cerebrales-casablanca">tumeurs cérébrales</a> (glioblastome, méningiome…) ;</li>',
     '<li><a href="tumeurs-cerebrales-casablanca">أورام الدماغ</a> (الورم الأرومي الدبقي، والورم السحائي…)؛</li>'),
    ('<li>les <a href="metastases-casablanca">métastases</a>, osseuses ou cérébrales, pour soulager ou contrôler la '
     'maladie.</li>',
     '<li><a href="metastases-casablanca">النقائل</a> العظمية أو الدماغية، لتخفيف الأعراض أو السيطرة على المرض.</li>'),
    # déroulement
    ("<li><strong>La consultation</strong> : le Dr Bentahila relit votre dossier, vous examine et vous explique le "
     "traitement, ses bénéfices et ses effets possibles.</li>",
     "<li><strong>الاستشارة</strong>: تراجع الدكتورة بنتهيلة ملفك، وتفحصك، وتشرح لك العلاج وفوائده وآثاره "
     "المحتملة.</li>"),
    ("<li><strong>L'accord préalable</strong> : une demande est envoyée à votre caisse avant le début du traitement.</li>",
     "<li><strong>الموافقة المسبقة</strong>: يُرسَل طلب إلى صندوقك قبل بدء العلاج.</li>"),
    ("<li><strong>Le scanner de préparation</strong> : il est fait dans la position du traitement, parfois avec un masque "
     "ou un coussin sur mesure.</li>",
     "<li><strong>سكانير التحضير</strong>: يُجرى في وضعية العلاج نفسها، أحيانًا مع قناع أو وسادة مصمَّمين على "
     "المقاس.</li>"),
    ("<li><strong>Le plan de traitement</strong> : le médecin dessine la zone à traiter et les organes à protéger, puis le "
     "physicien calcule la dose. Cela demande en général une à deux semaines.</li>",
     "<li><strong>خطة العلاج</strong>: تحدد الطبيبة المنطقة المراد علاجها والأعضاء التي يجب حمايتها، ثم يحسب "
     "الفيزيائي الطبي الجرعة. ويتطلب ذلك عادة أسبوعًا إلى أسبوعين.</li>"),
    ("<li><strong>Les séances</strong> : du lundi au vendredi, quelques minutes d'irradiation, sans douleur, pendant "
     "quelques jours à plusieurs semaines selon le cancer. Une image de contrôle vérifie la position.</li>",
     "<li><strong>الجلسات</strong>: من الاثنين إلى الجمعة، بضع دقائق من التشعيع دون ألم، لمدة تتراوح بين بضعة أيام "
     "وعدة أسابيع حسب نوع السرطان. وتتحقق صورة مراقبة من الوضعية.</li>"),
    ("<li><strong>Le suivi</strong> : une consultation chaque semaine pendant le traitement, puis des consultations "
     "régulières après.</li>",
     "<li><strong>المتابعة</strong>: استشارة كل أسبوع خلال العلاج، ثم استشارات منتظمة بعده.</li>"),
    ('<p>Pour le détail : <a href="radiotherapie-deroulement-seance-casablanca">le déroulement d\'une séance</a>.</p>',
     '<p>للتفاصيل: <a href="radiotherapie-deroulement-seance-casablanca">كيف تجري الجلسة</a>.</p>'),
    # où se faire traiter
    ("<p>Le Dr Bentahila consulte et traite à l'<strong>Hôpital Universitaire International Cheikh Khalifa</strong> (Hay "
     "Hassani) et à l'<strong>Hôpital Général de Casablanca</strong> (Sidi Bernoussi). La curiethérapie est réalisée à "
     "l'Hôpital Cheikh Khalifa, et dans une clinique partenaire pour les patients suivis à l'Hôpital Général.</p>",
     "<p>تستقبل الدكتورة بنتهيلة مرضاها وتعالجهم في <strong>المستشفى الجامعي الدولي الشيخ خليفة</strong> (الحي "
     "الحسني) وفي <strong>المستشفى العام بالدار البيضاء</strong> (سيدي البرنوصي). ويُجرى العلاج الإشعاعي الموضعي في "
     "مستشفى الشيخ خليفة، وفي مصحة شريكة بالنسبة للمرضى المتابَعين في المستشفى العام.</p>"),
    ("<p>Vous habitez une autre ville ou un autre pays ? La consultation a lieu à Casablanca : aucun avis n'est donné à "
     "distance, par téléphone ou par WhatsApp. Le secrétariat vous donne le rendez-vous et la liste des documents à "
     "apporter. Voir <a href=\"radiotherapie-ou-se-faire-traiter-casablanca\">comment choisir où se faire traiter</a> et "
     "<a href=\"patients-internationaux\">patients venant de l'étranger</a>.</p>",
     "<p>تسكن في مدينة أخرى أو بلد آخر؟ تتم الاستشارة بالدار البيضاء، ولا يُعطى أي رأي عن بُعد، لا بالهاتف ولا عبر "
     "واتساب. وتحدد لك الكتابة الموعد وقائمة الوثائق التي يجب إحضارها. اطّلع على <a "
     "href=\"radiotherapie-ou-se-faire-traiter-casablanca\">كيف تختار مكان العلاج</a> و<a "
     "href=\"patients-internationaux\">صفحة المرضى الدوليين</a>.</p>"),
    # prise en charge
    ("<li>Une <strong>demande d'accord préalable</strong> est envoyée à votre caisse (CNSS qui gère l'AMO, CNOPS, FAR, "
     "mutuelle ou assurance privée) avant le début du traitement : une fois l'accord obtenu, vous n'avancez pas les "
     "frais.</li>",
     "<li>يُرسَل <strong>طلب موافقة مسبقة</strong> إلى صندوقك (الصندوق الوطني للضمان الاجتماعي الذي يدبّر التأمين "
     "الإجباري عن المرض، أو CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص) قبل بدء العلاج، وبعد الحصول على "
     "الموافقة لا تدفع المصاريف مسبقًا.</li>"),
    ("<li>La reconnaissance en <strong>affection de longue durée (ALD)</strong>, à demander à votre caisse, réduit "
     "fortement la part restant à votre charge : par exemple, à la CNSS (dont l'AMO), en général 5 % avec l'ALD, contre "
     "30 % sans ; d'autres caisses, mutuelles ou assurances prennent en charge à 100 % ou à un autre taux.</li>",
     "<li>الاعتراف بالمرض بصفته <strong>مرضًا مزمنًا طويل الأمد (ALD)</strong>، وهو ما يُطلب من صندوقك، يقلّص كثيرًا "
     "المبلغ الباقي على عاتقك: فمثلًا، لدى الصندوق الوطني للضمان الاجتماعي (بما في ذلك التأمين الإجباري عن المرض)، "
     "يكون عادة 5٪ مع هذا الاعتراف مقابل 30٪ بدونه؛ وتتكفّل صناديق وتعاضديات وشركات تأمين أخرى بنسبة 100٪ أو "
     "بنسبة أخرى.</li>"),
    ("<li>En radiothérapie externe, la technique <strong>VMAT</strong> peut entraîner un supplément, parfois remboursé "
     "par les mutuelles privées ou complémentaires.</li>",
     "<li>في العلاج بالأشعة الخارجية، قد تترتب على تقنية <strong>VMAT</strong> مصاريف إضافية، تسترجعها أحيانًا "
     "التعاضديات الخاصة أو التكميلية.</li>"),
    ('<p>Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie au Maroc</a>.</p>',
     '<p>اطّلع على <a href="radiotherapie-prix-maroc-casablanca">تكلفة العلاج بالأشعة بالمغرب</a>.</p>'),
    # en pratique
    ('<li><a href="radiotherapie-deroulement-seance-casablanca">Le déroulement d\'une séance</a>, de la consultation au '
     'suivi ;</li>',
     '<li><a href="radiotherapie-deroulement-seance-casablanca">كيف تجري الجلسة</a>، من الاستشارة إلى المتابعة؛</li>'),
    ('<li><a href="dose-radiotherapie-gray-seances">La dose et le nombre de séances</a> : le Gray, le boost ;</li>',
     '<li><a href="dose-radiotherapie-gray-seances">الجرعة وعدد الجلسات</a>: وحدة الغراي، والجرعة الإضافية؛</li>'),
    ('<li><a href="effets-secondaires-radiotherapie-casablanca">Les effets secondaires</a> et comment les soulager ;</li>',
     '<li><a href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية</a> وكيفية تخفيفها؛</li>'),
    ('<li><a href="apres-radiotherapie-casablanca">Après la radiothérapie</a> : récupération et suivi ;</li>',
     '<li><a href="apres-radiotherapie-casablanca">بعد العلاج بالأشعة</a>: التعافي والمتابعة؛</li>'),
    ('<li><a href="radiotherapie-apres-chirurgie-casablanca">La radiothérapie après une opération</a> ;</li>',
     '<li><a href="radiotherapie-apres-chirurgie-casablanca">العلاج بالأشعة بعد العملية الجراحية</a>؛</li>'),
    ('<li><a href="radiotherapie-alimentation-casablanca">L\'alimentation</a> et <a '
     'href="fatigue-radiotherapie-conseils-casablanca">la fatigue</a> pendant le traitement ;</li>',
     '<li><a href="radiotherapie-alimentation-casablanca">التغذية</a> و<a '
     'href="fatigue-radiotherapie-conseils-casablanca">التعب</a> خلال العلاج؛</li>'),
    ('<li><a href="radiotherapie-ou-se-faire-traiter-casablanca">Où se faire traiter à Casablanca</a> et <a '
     'href="radiotherapie-prix-maroc-casablanca">la prise en charge</a>.</li>',
     '<li><a href="radiotherapie-ou-se-faire-traiter-casablanca">أين تتلقى العلاج بالدار البيضاء</a> و<a '
     'href="radiotherapie-prix-maroc-casablanca">التكفّل</a>.</li>'),
    # rôle
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose l'indication de la "
     "radiothérapie, définit avec le physicien la zone à traiter et les organes à protéger, et vous suit pendant et après "
     "le traitement. <a href=\"a-propos-casablanca\">En savoir plus sur son parcours →</a></p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي التي "
     "تقرر اللجوء إلى العلاج بالأشعة، وتحدد مع الفيزيائي الطبي المنطقة المراد علاجها والأعضاء التي يجب حمايتها، "
     "وتتابعك خلال العلاج وبعده. <a href=\"a-propos-casablanca\">تعرّف على مسارها ←</a></p>"),
    # questions fréquentes
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> mal ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif après une séance ?</span></summary>",
     "<summary>هل أصبح مُشِعًّا بعد الجلسة؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل يمكنني مواصلة العمل؟</summary>"),
    ('<div class="acc-body">Souvent oui, en adaptant votre rythme : les séances sont courtes. Voir <a '
     'href="travailler-pendant-radiotherapie-casablanca">travailler pendant une radiothérapie</a>.</div>',
     '<div class="acc-body">نعم في الغالب، مع تكييف وتيرتك، لأن الجلسات قصيرة. اطّلع على <a '
     'href="travailler-pendant-radiotherapie-casablanca">العمل خلال العلاج بالأشعة</a>.</div>'),
    ("<summary><span class=q><span class=nw>Est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل تتكفّل التأمينات بالعلاج بالأشعة؟</summary>"),
    ('<div class="acc-body">Oui, selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou assurance privée), après accord '
     "préalable de votre caisse et sans avance de frais. La reconnaissance en ALD réduit le reste à charge. En radiothérapie "
     "externe, la technique VMAT peut entraîner un supplément, parfois remboursé par les mutuelles privées ou "
     'complémentaires. Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie</a>.</div>',
     '<div class="acc-body">نعم، حسب تغطيتك (CNSS أو CNOPS أو FAR أو التعاضدية أو التأمين الخاص)، بعد الموافقة '
     "المسبقة من صندوقك ودون دفع المصاريف مسبقًا. ويقلّص الاعتراف بالمرض المزمن طويل الأمد المبلغ الباقي على "
     "عاتقك. وفي العلاج بالأشعة الخارجية، قد تترتب على تقنية VMAT مصاريف إضافية، تسترجعها أحيانًا التعاضديات "
     'الخاصة أو التكميلية. اطّلع على <a href="radiotherapie-prix-maroc-casablanca">تكلفة العلاج بالأشعة</a>.</div>'),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "Traitements": "العلاجات",
    # sommaire
    "Choisissez une technique": "اختر تقنية",
    "Pour quels cancers ?": "لأي أنواع من السرطان؟",
    "Déroulement": "مراحل العلاج",
    "Où se faire traiter": "أين تتلقى العلاج",
    "Prise en charge": "التكفّل",
    "En pratique": "عمليًا",
    # techniques
    "La technique la plus courante : un appareil envoie les rayons depuis l'extérieur du corps.":
        "التقنية الأكثر شيوعًا: تُرسَل الأشعة من جهاز خارج الجسم.",
    "Radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "Une dose très précise sur une petite tumeur ou une métastase, en quelques séances.":
        "جرعة دقيقة جدًا على ورم صغير أو نقيلة، في بضع جلسات.",
    "Radiothérapie guidée par l'image": "العلاج بالأشعة الموجَّه بالصور",
    "Une image de contrôle avant chaque séance pour une précision au millimètre.":
        "صورة مراقبة قبل كل جلسة لدقة تصل إلى المليمتر.",
    "Curiethérapie": "العلاج الإشعاعي الموضعي",
    "La source de rayons est placée au contact de la tumeur, notamment pour l'utérus et la prostate.":
        "يوضع مصدر الأشعة ملامسًا للورم، خاصة في سرطانات الرحم والبروستاتا.",
    # sections
    "La radiothérapie est utilisée dans plus de la moitié des cancers : seule, après une opération pour réduire le risque "
    "de récidive, ou associée à une chimiothérapie. Le Dr Bentahila la propose notamment pour :":
        "يُستعمل العلاج بالأشعة في أكثر من نصف حالات السرطان: وحده، أو بعد عملية جراحية للحد من خطر عودة المرض، أو مع "
        "العلاج الكيميائي. وتقترحه الدكتورة بنتهيلة خاصة في الحالات التالية:",
    "Comment se déroule une radiothérapie ?": "كيف يجري العلاج بالأشعة؟",
    "Où se faire traiter à Casablanca ?": "أين تتلقى العلاج بالدار البيضاء؟",
    "La prise en charge": "التكفّل",
    # questions fréquentes
    "Non. Les séances sont indolores et durent en général 15 à 30 minutes, installation comprise.":
        "لا. الجلسات غير مؤلمة، وتدوم عادة من 15 إلى 30 دقيقة، بما في ذلك وقت التهيئة.",
    "De quelques séances à plusieurs semaines, selon le cancer et la technique.":
        "من بضع جلسات إلى عدة أسابيع، حسب نوع السرطان والتقنية.",
    "Combien de temps entre la consultation et la première séance ?": "كم من الوقت بين الاستشارة والجلسة الأولى؟",
    "En général une à trois semaines : le temps d'obtenir l'accord de votre caisse, de faire le scanner de préparation et "
    "de calculer le plan de traitement.":
        "عادة من أسبوع إلى ثلاثة أسابيع: وهو الوقت اللازم للحصول على موافقة صندوقك، وإجراء سكانير التحضير، وحساب "
        "خطة العلاج.",
    "Non, avec la radiothérapie externe. Vous pouvez être en contact avec vos proches.":
        "لا، في حالة العلاج بالأشعة الخارجية. ويمكنك أن تبقى على اتصال بأقاربك.",
    "Quelle différence entre radiothérapie externe et curiethérapie ?":
        "ما الفرق بين العلاج بالأشعة الخارجية والعلاج الإشعاعي الموضعي؟",
    "En radiothérapie externe, les rayons viennent d'un appareil à distance. En curiethérapie, la source est placée au "
    "contact de la tumeur.":
        "في العلاج بالأشعة الخارجية، تأتي الأشعة من جهاز على مسافة من الجسم. أما في العلاج الإشعاعي الموضعي، فيوضع "
        "المصدر ملامسًا للورم.",
    # pages liées
    "Déroulement d'une séance": "كيف تجري الجلسة",
    "Effets secondaires": "الآثار الجانبية",
    "Prix au Maroc": "التكلفة بالمغرب",
    "Travailler pendant": "العمل خلال العلاج",
    "Fatigue : conseils": "التعب: نصائح",
    "Radio vs chimio": "الأشعة أم الكيميائي؟",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج بالأشعة"], permis=("VMAT",),
         optionnels=dict(GABARIT, **ETIQUETTES))
