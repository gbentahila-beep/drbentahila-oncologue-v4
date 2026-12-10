#!/usr/bin/env python3
"""Page arabe « Radiothérapie externe » (ar/radiotherapie-externe-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_externe_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-externe-casablanca"
DATE = "2026-12-05"
TITRE = "العلاج بالأشعة الخارجية بالدار البيضاء: دليل المريض | د. بنتهيلة"
DESCRIPTION = ("العلاج بالأشعة الخارجية بالدار البيضاء: كيف يعمل، وتقنيتا IMRT وVMAT، ومراحل الجلسات، والآثار "
               "الجانبية. د. غيثة بنتهيلة.")
LEAD = ("العلاج بالأشعة الخارجية بالدار البيضاء: كيف يعمل، والتقنيات الحديثة (IMRT أو VMAT)، ومراحل الجلسات، "
        "والآثار الجانبية.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Radiothérapie externe</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج بالأشعة الخارجية</nav>'),
    ('<h1 class="pg-h1">Radiothérapie externe à Casablanca : guide patient, parcours et techniques (IMRT, VMAT, IGRT)</h1>',
     '<h1 class="pg-h1">العلاج بالأشعة الخارجية بالدار البيضاء: دليل المريض، والمسار العلاجي، والتقنيات '
     '(<bdi>IMRT، VMAT، IGRT</bdi>)</h1>'),
    ('<p class="pg-lead">Radiothérapie externe à Casablanca : comment elle fonctionne, techniques IMRT et VMAT, déroulement '
     'des séances, effets secondaires.</p>', f'<p class="pg-lead">{LEAD}</p>'),
    ('alt="Radiothérapie externe à Casablanca par Dr Rita Bentahila"',
     'alt="العلاج بالأشعة الخارجية بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ("<strong>Les effets secondaires ?</strong> Ils dépendent de la zone traitée. Les techniques modernes (IMRT, VMAT) les "
     "réduisent nettement.",
     "<strong>الآثار الجانبية؟</strong> تتوقف على المنطقة المعالَجة. والتقنيات الحديثة (IMRT أو VMAT) تقلّصها بشكل "
     "واضح."),
    ("<strong>Est-ce pris en charge ?</strong> En grande partie, selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou "
     "assurance privée), après accord préalable de votre caisse. La reconnaissance en affection de longue durée (ALD), à "
     "demander, réduit fortement la part restant à votre charge. En radiothérapie externe, la technique VMAT peut entraîner "
     "un supplément, parfois remboursé par les mutuelles privées ou complémentaires.",
     "<strong>هل يُتكفَّل به؟</strong> في جزء كبير منه، حسب تغطيتك (CNSS أو CNOPS أو FAR أو التعاضدية أو التأمين "
     "الخاص)، بعد موافقة مسبقة من صندوقك. والاعتراف بالمرض المزمن طويل الأمد، الذي يجب طلبه، يقلّص كثيرًا المبلغ الباقي "
     "على عاتقك. وفي العلاج بالأشعة الخارجية، قد تترتب على تقنية VMAT مصاريف إضافية، تسترجعها أحيانًا التعاضديات الخاصة "
     "أو التكميلية."),
    ("<p>Des rayons de haute énergie, produits par une machine appelée accélérateur, traversent le corps et détruisent les "
     "cellules cancéreuses dans la zone visée. Les cellules saines voisines, elles, se réparent mieux entre les séances : "
     "c'est pourquoi le traitement est réparti en plusieurs séances (<a href=\"dose-radiotherapie-gray-seances\">la dose et "
     "le nombre de séances</a>).</p>",
     "<p>تخترق أشعة عالية الطاقة، يُنتجها جهاز يُسمّى المسرِّع، الجسمَ وتدمّر الخلايا السرطانية في المنطقة المستهدفة. أما "
     "الخلايا السليمة المجاورة فتُصلح نفسها بشكل أفضل بين الجلسات، ولهذا يُوزَّع العلاج على عدة جلسات (<a "
     "href=\"dose-radiotherapie-gray-seances\">الجرعة وعدد الجلسات</a>).</p>"),
    ("<li><strong>IMRT</strong> : la dose épouse précisément la forme de la tumeur, pour mieux protéger les organes "
     "voisins.</li>",
     "<li><strong>العلاج بالأشعة متغيّر الشدة (IMRT)</strong>: تتطابق الجرعة بدقة مع شكل الورم، لحماية الأعضاء المجاورة "
     "بشكل أفضل.</li>"),
    ("<li><strong>VMAT</strong> : une forme plus rapide de l'IMRT, délivrée en tournant autour de vous.</li>",
     "<li><strong>العلاج القوسي الحجمي (VMAT)</strong>: صيغة أسرع من تقنية IMRT، تُعطى بينما يدور الجهاز حولك.</li>"),
    ('<li><strong><a href="radiotherapie-igrt-casablanca">IGRT</a></strong> : une image de contrôle avant chaque séance '
     "vérifie la position, au millimètre près.</li>",
     '<li><strong><a href="radiotherapie-igrt-casablanca">العلاج الموجَّه بالصور (IGRT)</a></strong>: صورة مراقبة قبل '
     "كل جلسة تتحقق من الوضعية بدقة المليمتر.</li>"),
    ('<li><strong><a href="radiotherapie-stereotaxique-sbrt-casablanca">Stéréotaxie</a></strong> : une dose très élevée et '
     "très précise, en quelques séances, pour de petites tumeurs.</li>",
     '<li><strong><a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج التجسيمي</a></strong>: جرعة عالية جدًا '
     "ودقيقة جدًا، في بضع جلسات، للأورام الصغيرة.</li>"),
    ("<li><strong>La consultation</strong> : le médecin explique le traitement, ses bénéfices et ses effets possibles.</li>",
     "<li><strong>الاستشارة</strong>: يشرح الطبيب العلاج وفوائده وآثاره المحتملة.</li>"),
    ("<li><strong>Le scanner de préparation</strong> : réalisé dans la position du traitement, parfois avec un masque ou un "
     "coussin sur mesure. De petits repères sont dessinés ou tatoués sur la peau.</li>",
     "<li><strong>الفحص بالسكانير التحضيري</strong>: يُجرى في وضعية العلاج، أحيانًا مع قناع أو وسادة مصمَّمة على "
     "المقاس. وتُرسم على الجلد علامات صغيرة أو تُوشم.</li>"),
    ("<li><strong>La préparation du plan</strong> : pendant quelques jours, le médecin et le physicien calculent "
     "précisément le traitement.</li>",
     "<li><strong>إعداد خطة العلاج</strong>: خلال بضعة أيام، يحسب الطبيب والفيزيائي العلاج بدقة.</li>"),
    ("<li><strong>Les séances</strong> : du lundi au vendredi, quelques minutes chacune. Vous êtes seul dans la salle, mais "
     "l'équipe vous voit et vous entend en permanence.</li>",
     "<li><strong>الجلسات</strong>: من الاثنين إلى الجمعة، بضع دقائق لكل جلسة. تكون وحدك في القاعة، لكن الفريق يراك "
     "ويسمعك طوال الوقت.</li>"),
    ("<li><strong>Le suivi</strong> : une consultation chaque semaine pendant le traitement, puis des consultations "
     "régulières après.</li>",
     "<li><strong>المتابعة</strong>: استشارة كل أسبوع خلال العلاج، ثم استشارات منتظمة بعده.</li>"),
    ('<p>Pour plus de détails : <a href="radiotherapie-deroulement-seance-casablanca">le déroulement d\'une séance</a>.</p>',
     '<p>لمزيد من التفاصيل: <a href="radiotherapie-deroulement-seance-casablanca">مراحل الجلسة</a>.</p>'),
    ('<p>Pour en savoir plus : <a href="effets-secondaires-radiotherapie-casablanca">effets secondaires de la '
     'radiothérapie</a>, <a href="fatigue-radiotherapie-conseils-casablanca">gérer la fatigue</a>, <a '
     'href="radiotherapie-alimentation-casablanca">alimentation pendant la radiothérapie</a>.</p>',
     '<p>لمعرفة المزيد: <a href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a>، و<a '
     'href="fatigue-radiotherapie-conseils-casablanca">التعامل مع التعب</a>، و<a '
     'href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج بالأشعة</a>.</p>'),
    ('data-label="Zone traitée"', 'data-label="المنطقة المعالَجة"'),
    ('data-label="Effets possibles"', 'data-label="الآثار المحتملة"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle définit votre plan de "
     "radiothérapie, en supervise la préparation avec le physicien et vous suit chaque semaine pendant le traitement, puis "
     "après.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تحدّد خطة "
     "علاجك بالأشعة، وتشرف على إعدادها مع الفيزيائي، وتتابعك كل أسبوع خلال العلاج، ثم بعده.</p>"),
    # questions fréquentes
    ("<summary><span class=q>La radiothérapie <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif après une séance ?</span></summary>",
     "<summary>هل أصبح مشعًّا بعد الجلسة؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> tomber les cheveux ?</span></summary>",
     "<summary>هل يُسقط العلاج بالأشعة الشعر؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> travailler pendant la radiothérapie ?</span></summary>",
     "<summary>هل يمكنني العمل خلال العلاج بالأشعة؟</summary>"),
    ('Souvent oui, en adaptant votre rythme. Voir <a href="travailler-pendant-radiotherapie-casablanca">travailler pendant '
     "une radiothérapie</a>.",
     'غالبًا نعم، مع تكييف وتيرتك. اطّلع على <a href="travailler-pendant-radiotherapie-casablanca">العمل خلال العلاج '
     "بالأشعة</a>."),
    # sources
    ("<li><strong>ESTRO — European Society for Radiotherapy and Oncology Guidelines.</strong> Ce qui change pour vous : "
     "cadrent les indications, techniques et fractionnements modernes par cancer.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): الإرشادات.</strong> ما الذي تغيّره بالنسبة لك: "
     "تؤطّر دواعي العلاج والتقنيات وطرق تجزئة الجرعة الحديثة حسب نوع السرطان.</li>"),
    ("<li><strong>ASTRO — American Society for Radiation Oncology Guidelines.</strong> Ce qui change pour vous : "
     "actualisent les standards internationaux (IMRT, VMAT, IGRT, hypofractionnement).</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام بالأشعة (ASTRO): الإرشادات.</strong> ما الذي تغيّره بالنسبة لك: تحدّث "
     "المعايير الدولية (<bdi>IMRT، VMAT، IGRT</bdi>، وتقليص عدد الجلسات).</li>"),
    ("<li><strong>NCCN — Cancer Guidelines (sections radiothérapie par cancer).</strong> Ce qui change pour vous : "
     "harmonisent les stratégies par stade et localisation.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): الإرشادات (أقسام العلاج بالأشعة حسب نوع السرطان).</strong> ما "
     "الذي تغيّره بالنسبة لك: توحّد الاستراتيجيات حسب المرحلة وموضع السرطان.</li>"),
    ("<li><strong>SFRO — Société Française de Radiothérapie Oncologique — recommandations.</strong> Ce qui change pour "
     "vous : référentiels francophones par localisation.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO): التوصيات.</strong> ما الذي تغيّره بالنسبة لك: "
     "مراجع فرنكوفونية حسب موضع السرطان.</li>"),
    ("<li><strong>ICRU — International Commission on Radiation Units — rapports.</strong> Ce qui change pour vous : "
     "harmonisent les définitions de volumes cibles et de doses.</li>",
     "<li><strong>اللجنة الدولية للوحدات الإشعاعية (ICRU): التقارير.</strong> ما الذي تغيّره بالنسبة لك: توحّد تعريفات "
     "الأحجام المستهدفة والجرعات.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    # l'essentiel
    "Un traitement par rayons, dirigés avec précision sur la tumeur depuis une machine placée à l'extérieur du corps.":
        "علاج بالأشعة، تُوجَّه بدقة نحو الورم من جهاز موضوع خارج الجسم.",
    "Non. On ne sent rien pendant la séance, qui dure quelques minutes.":
        "لا. لا تشعر بأي شيء خلال الجلسة، التي تدوم بضع دقائق.",
    "Des séances du lundi au vendredi, pendant quelques jours à quelques semaines selon le cancer, sans hospitalisation.":
        "جلسات من الاثنين إلى الجمعة، لمدة تتراوح بين بضعة أيام وبضعة أسابيع حسب نوع السرطان، دون مبيت في المستشفى.",
    # comment
    "Comment fonctionne la radiothérapie externe": "كيف يعمل العلاج بالأشعة الخارجية",
    "Les techniques modernes": "التقنيات الحديثة",
    "Vous n'êtes pas radioactif après une séance : vous pouvez approcher vos proches, y compris les enfants.":
        "لا تصبح مشعًّا بعد الجلسة: يمكنك الاقتراب من أقاربك، بمن فيهم الأطفال.",
    # pourquoi
    "Pour quels cancers et dans quel but": "لأي سرطانات ولأي هدف",
    "Environ un patient atteint de cancer sur deux reçoit une radiothérapie à un moment de son traitement. Selon la "
    "situation, elle peut être utilisée :":
        "يتلقى مريض واحد تقريبًا من كل مريضين مصابين بالسرطان علاجًا بالأشعة في مرحلة ما من علاجه. وحسب الحالة، يمكن "
        "استعماله:",
    "Seule, pour guérir": "وحده، بهدف الشفاء",
    "Certains cancers de la prostate, du larynx, du poumon à un stade précoce":
        "بعض سرطانات البروستاتا والحنجرة والرئة في مرحلة مبكرة",
    "Après une chirurgie": "بعد الجراحة",
    "Cancer du sein, cancers ORL, cancers gynécologiques": "سرطان الثدي، وسرطانات الأنف والأذن والحنجرة، والسرطانات النسائية",
    "Avec une chimiothérapie": "مع العلاج الكيميائي",
    "Cancers du col de l'utérus, du rectum, de l'œsophage, ORL":
        "سرطانات عنق الرحم والمستقيم والمريء والأنف والأذن والحنجرة",
    "Avant une chirurgie": "قبل الجراحة",
    "Cancer du rectum, certains sarcomes": "سرطان المستقيم، وبعض الساركومات",
    "Pour soulager": "لتخفيف الأعراض",
    "Douleur d'une métastase osseuse, saignement, compression": "ألم نقيلة عظمية، أو نزيف، أو انضغاط",
    # déroulement
    "Le déroulement, étape par étape": "مراحل العلاج خطوة بخطوة",
    # effets
    "La radiothérapie agit seulement sur la zone traitée : les effets dépendent donc de cette zone. Ils apparaissent en "
    "général après une à deux semaines et diminuent quelques semaines après la fin du traitement.":
        "يؤثر العلاج بالأشعة فقط في المنطقة المعالَجة، لذلك تتوقف الآثار على هذه المنطقة. وتظهر عادة بعد أسبوع إلى "
        "أسبوعين، وتخفّ بعد بضعة أسابيع من نهاية العلاج.",
    "Zone traitée": "المنطقة المعالَجة",
    "Effets possibles": "الآثار المحتملة",
    "Toutes": "جميع المناطق",
    "Fatigue, rougeur de la peau dans la zone traitée": "التعب، واحمرار الجلد في المنطقة المعالَجة",
    "Sein": "الثدي",
    "Rougeur et sensibilité de la peau du sein": "احمرار جلد الثدي وحساسيته",
    "Gorge, bouche": "الحلق والفم",
    "Douleur pour avaler, bouche sèche, goût modifié": "ألم عند البلع، وجفاف الفم، وتغيّر الذوق",
    "Thorax": "الصدر",
    "Gêne pour avaler, toux": "صعوبة في البلع، وسعال",
    "Bassin": "الحوض",
    "Envies fréquentes d'uriner, selles plus fréquentes": "رغبة متكررة في التبول، وتبرّز أكثر تكرارًا",
    "Cerveau": "الدماغ",
    "Fatigue, chute des cheveux dans la zone traitée": "التعب، وتساقط الشعر في المنطقة المعالَجة",
    # questions fréquentes
    "Non. On ne sent rien pendant la séance. Les effets secondaires éventuels apparaissent progressivement et sont traités.":
        "لا. لا تشعر بأي شيء خلال الجلسة. والآثار الجانبية المحتملة تظهر تدريجيًا وتُعالَج.",
    "Cela dépend du cancer et du but du traitement : d'une seule séance à plusieurs semaines de séances du lundi au "
    "vendredi.":
        "يتوقف ذلك على نوع السرطان وهدف العلاج: من جلسة واحدة إلى عدة أسابيع من الجلسات من الاثنين إلى الجمعة.",
    "Combien de temps dure une séance ?": "كم تدوم الجلسة؟",
    "Quelques minutes pour l'irradiation elle-même ; comptez 15 à 30 minutes au centre avec l'installation.":
        "بضع دقائق للتشعيع نفسه؛ واحسب من 15 إلى 30 دقيقة في المركز مع التهيئة.",
    "Non. Vous pouvez être en contact avec vos proches, y compris les enfants et les femmes enceintes.":
        "لا. يمكنك أن تكون على اتصال بأقاربك، بمن فيهم الأطفال والنساء الحوامل.",
    "Seulement si la tête est dans la zone traitée. Ailleurs, les cheveux ne tombent pas.":
        "فقط إذا كان الرأس ضمن المنطقة المعالَجة. أما في غير ذلك، فلا يتساقط الشعر.",
    # lexique
    "Traitement par rayons ionisants depuis un appareil extérieur au corps": "علاج بالأشعة المؤيِّنة من جهاز خارج الجسم",
    "Radiothérapie Conformationnelle avec Modulation d'Intensité — épouse la forme de la tumeur":
        "العلاج بالأشعة المطابق متغيّر الشدة: يتطابق مع شكل الورم",
    "Arc-thérapie Volumétrique Modulée — rotation continue, séances plus rapides":
        "العلاج القوسي الحجمي المعدَّل: دوران متواصل، وجلسات أسرع",
    "Radiothérapie Guidée par l'Image — vérification du positionnement à chaque séance":
        "العلاج بالأشعة الموجَّه بالصور: التحقق من الوضعية في كل جلسة",
    # navigation
    "Effets secondaires": "الآثار الجانبية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج بالأشعة الخارجية"],
         permis=("IMRT", "VMAT", "IGRT"),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie("العلاج بالأشعة الخارجية", ["IMRT", "VMAT", "IGRT"])})
