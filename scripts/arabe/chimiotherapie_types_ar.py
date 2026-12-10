#!/usr/bin/env python3
"""Page arabe « Les types de chimiothérapie » (ar/chimiotherapie-adjuvante-neoadjuvante-palliative.html).

Usage : python3 scripts/arabe/chimiotherapie_types_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "chimiotherapie-adjuvante-neoadjuvante-palliative"
DATE = "2026-12-05"
NOM = "أنواع العلاج الكيميائي"
TITRE = "العلاج الكيميائي المساعد أم المُمهِّد أم التلطيفي؟"
DESCRIPTION = ("العلاج الكيميائي المساعد، والمُمهِّد، والمتزامن، والتلطيفي، والمداوِم: في أي وقت، ولأي هدف، وما الذي "
               "يغيّره بالنسبة لك. د. غيثة بنتهيلة، الدار البيضاء.")
DB = "Dans quel but ?"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Les types de '
     "chimiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Chimiothérapie adjuvante, néoadjuvante, palliative : quelles différences ?</h1>',
     '<h1 class="pg-h1">العلاج الكيميائي المساعد والمُمهِّد والتلطيفي: ما الفروق؟</h1>'),
    ('<p class="pg-lead"><strong>Ces mots ne désignent pas des médicaments différents, mais le moment et le but du '
     "traitement.</strong> Une chimiothérapie peut être donnée avant une opération, après, en même temps qu'une "
     "radiothérapie, ou pour contrôler un cancer étendu. Savoir lequel vous concerne aide à comprendre ce que l'on attend de "
     "votre traitement.</p>",
     '<p class="pg-lead"><strong>هذه الكلمات لا تدل على أدوية مختلفة، بل على توقيت العلاج وهدفه.</strong> فيمكن إعطاء '
     "العلاج الكيميائي قبل العملية الجراحية، أو بعدها، أو في الوقت نفسه مع العلاج بالأشعة، أو للسيطرة على سرطان منتشر. "
     "ومعرفة النوع الذي يخصّك تساعد على فهم ما يُنتظر من علاجك.</p>"),
    ('alt="Les différents types de chimiothérapie expliqués"', 'alt="شرح الأنواع المختلفة للعلاج الكيميائي"'),
    ('<a href="#tableau">En un coup d\'œil</a><a href="#neoadjuvante">Néoadjuvante</a><a href="#adjuvante">Adjuvante</a><a '
     'href="#concomitante">Avec la radiothérapie</a><a href="#palliative">Palliative</a><a href="#entretien">D\'entretien'
     '</a><a href="#obligatoire">Est-elle obligatoire ?</a>',
     '<a href="#tableau">في لمحة</a><a href="#neoadjuvante">المُمهِّد</a><a href="#adjuvante">المساعد</a><a '
     'href="#concomitante">مع العلاج بالأشعة</a><a href="#palliative">التلطيفي</a><a href="#entretien">المداوِم</a><a '
     'href="#obligatoire">هل هو إلزامي؟</a>'),
    ("<li><strong>Néoadjuvante</strong> : avant l'opération, pour réduire la tumeur.</li>",
     "<li><strong>المُمهِّد</strong>: قبل العملية، لتقليص الورم.</li>"),
    ("<li><strong>Adjuvante</strong>, parfois appelée « préventive » : après l'opération, pour diminuer le risque que le "
     "cancer revienne.</li>",
     "<li><strong>المساعد</strong>، ويُسمّى أحيانًا «الوقائي»: بعد العملية، لتقليل خطر عودة السرطان.</li>"),
    ("<li><strong>Concomitante</strong> : en même temps que la radiothérapie, pour la rendre plus efficace.</li>",
     "<li><strong>المتزامن</strong>: في الوقت نفسه مع العلاج بالأشعة، لجعله أكثر فعالية.</li>"),
    ("<li><strong>Palliative</strong> : quand le cancer s'est étendu, pour le contrôler et vivre mieux, parfois pendant des "
     "années. Ce n'est pas un traitement de fin de vie.</li>",
     "<li><strong>التلطيفي</strong>: حين يكون السرطان قد انتشر، للسيطرة عليه والعيش بشكل أفضل، أحيانًا لسنوات. وهو ليس "
     "علاجًا لنهاية الحياة.</li>"),
    ("<li><strong>D'entretien</strong> : un traitement plus léger, pour garder le bénéfice obtenu.</li>",
     "<li><strong>المداوِم</strong>: علاج أخف، للحفاظ على الفائدة المحقَّقة.</li>"),
    ('data-label="Nom"', 'data-label="الاسم"'),
    ('data-label="Quand ?"', 'data-label="متى؟"'),
    (f'data-label="{DB}"', 'data-label="لأي هدف؟"'),
    ("<p>Elle est donnée <strong>avant la chirurgie</strong>. Elle a plusieurs avantages :</p>",
     "<p>يُعطى <strong>قبل الجراحة</strong>. وله عدة مزايا:</p>"),
    ("<p>Elle est utilisée dans certains cancers du sein, de l'estomac, de l'œsophage, du rectum ou de la vessie. Pour "
     "l'estomac et l'œsophage, elle est souvent donnée avant <strong>et</strong> après l'opération : on parle de "
     "chimiothérapie périopératoire.</p>",
     "<p>يُستعمل في بعض سرطانات الثدي أو المعدة أو المريء أو المستقيم أو المثانة. وبالنسبة للمعدة والمريء، يُعطى غالبًا "
     "قبل العملية <strong>و</strong>بعدها: ويُسمّى العلاج الكيميائي المحيط بالجراحة.</p>"),
    ("<p>Même quand la tumeur a été entièrement enlevée, des cellules cancéreuses invisibles aux examens peuvent rester dans "
     "le corps. La chimiothérapie <strong>adjuvante</strong>, donnée après l'opération, a pour but de les détruire et de "
     "<strong>diminuer le risque de récidive</strong>. C'est ce que l'on appelle couramment la « chimio préventive ».</p>",
     "<p>حتى حين يُستأصل الورم بالكامل، قد تبقى في الجسم خلايا سرطانية لا تظهر في الفحوصات. والعلاج الكيميائي "
     "<strong>المساعد</strong>، الذي يُعطى بعد العملية، هدفه تدميرها و<strong>تقليل خطر الانتكاس</strong>. وهو ما يُسمّى "
     "عادة «الكيميائي الوقائي».</p>"),
    ("<p>Elle est proposée quand ce risque est suffisant : selon la taille de la tumeur, l'atteinte des ganglions et les "
     "caractéristiques du cancer. Elle concerne par exemple certains cancers du côlon, du sein, du poumon, de l'estomac, du "
     "pancréas ou de l'ovaire. Elle dure le plus souvent <strong>trois à six mois</strong> et commence en général quelques "
     "semaines après l'opération, une fois la cicatrisation faite.</p>",
     "<p>يُقترح حين يكون هذا الخطر كافيًا: حسب حجم الورم، وإصابة العقد اللمفاوية، وخصائص السرطان. ويخصّ مثلًا بعض "
     "سرطانات القولون أو الثدي أو الرئة أو المعدة أو البنكرياس أو المبيض. ويدوم في الغالب <strong>من ثلاثة إلى ستة "
     "أشهر</strong> ويبدأ عادة بعد بضعة أسابيع من العملية، بعد التئام الجرح.</p>"),
    ("<p>Donnée <strong>pendant</strong> la radiothérapie, souvent à dose plus faible, elle rend les cellules cancéreuses "
     "plus sensibles aux rayons. On parle de radio-chimiothérapie. C'est le traitement de référence de nombreux cancers du "
     "col de l'utérus, de la tête et du cou (ORL), du rectum, de l'œsophage, de certains cancers du poumon et du "
     "glioblastome.</p>",
     "<p>يُعطى <strong>خلال</strong> العلاج بالأشعة، غالبًا بجرعة أقل، فيجعل الخلايا السرطانية أكثر حساسية للأشعة. "
     "ويُسمّى العلاج الإشعاعي الكيميائي. وهو العلاج المرجعي لكثير من سرطانات عنق الرحم، والرأس والعنق (الأنف والأذن "
     "والحنجرة)، والمستقيم، والمريء، وبعض سرطانات الرئة، والورم الأرومي الدبقي.</p>"),
    ("<p>Le rythme dépend du protocole : par exemple une perfusion par semaine, ou toutes les trois semaines, pendant les "
     "semaines de radiothérapie. Les effets secondaires des deux traitements peuvent s'additionner : ils sont surveillés "
     'chaque semaine. Voir aussi <a href="radiotherapie-vs-chimiotherapie-casablanca">radiothérapie ou chimiothérapie : '
     "quelle différence ?</a></p>",
     "<p>تتوقف الوتيرة على البروتوكول: مثلًا تسريب واحد في الأسبوع، أو كل ثلاثة أسابيع، خلال أسابيع العلاج بالأشعة. "
     "وقد تتراكم الآثار الجانبية للعلاجين: لذا تُراقَب كل أسبوع. اطّلع أيضًا على <a "
     'href="radiotherapie-vs-chimiotherapie-casablanca">العلاج بالأشعة أم العلاج الكيميائي: ما الفرق؟</a></p>'),
    ("<p>Dans certains cancers ORL, dont le cancer du cavum, une chimiothérapie dite <strong>d'induction</strong> peut être "
     "donnée avant la radio-chimiothérapie, pour réduire la tumeur dès le départ.</p>",
     "<p>في بعض سرطانات الأنف والأذن والحنجرة، ومنها سرطان البلعوم الأنفي، يمكن إعطاء علاج كيميائي يُسمّى "
     "<strong>تحريضيًا</strong> قبل العلاج الإشعاعي الكيميائي، لتقليص الورم منذ البداية.</p>"),
    ("<p>Quand le cancer s'est étendu à d'autres organes et qu'il ne peut pas être guéri, la chimiothérapie a pour but de "
     "<strong>le contrôler</strong> : ralentir ou faire régresser la maladie, soulager les symptômes et prolonger la vie, en "
     "préservant au mieux sa qualité.</p>",
     "<p>حين يكون السرطان قد انتشر إلى أعضاء أخرى ولا يمكن شفاؤه، يهدف العلاج الكيميائي إلى <strong>السيطرة "
     "عليه</strong>: إبطاء المرض أو جعله يتراجع، وتخفيف الأعراض وإطالة الحياة، مع الحفاظ قدر الإمكان على جودتها.</p>"),
    ("<p><strong>Palliative ne veut pas dire fin de vie.</strong> Certaines personnes vivent des mois ou des années avec ce "
     "traitement, en gardant leurs activités. Il est adapté à votre forme : la dose, le rythme et les pauses sont discutés "
     "pour que le traitement reste supportable.</p>",
     "<p><strong>التلطيفي لا يعني نهاية الحياة.</strong> فبعض الأشخاص يعيشون أشهرًا أو سنوات مع هذا العلاج، محافظين "
     "على أنشطتهم. وهو يُكيَّف مع حالتك: تُناقَش الجرعة والوتيرة وفترات التوقف ليبقى العلاج محتمَلًا.</p>"),
    ("<p>Après une première phase de traitement qui a bien fonctionné, un traitement <strong>plus léger</strong> peut être "
     "poursuivi pour garder ce résultat le plus longtemps possible. C'est le cas dans certains cancers du poumon, de "
     "l'ovaire ou du côlon. Il peut s'agir d'une chimiothérapie allégée ou d'une <a href=\"therapies-ciblees-casablanca\">"
     "thérapie ciblée</a>. Il se poursuit tant qu'il est efficace et bien toléré.</p>",
     "<p>بعد مرحلة أولى من العلاج أعطت نتيجة جيدة، يمكن مواصلة علاج <strong>أخف</strong> للحفاظ على هذه النتيجة أطول "
     "مدة ممكنة. وهذا حال بعض سرطانات الرئة أو المبيض أو القولون. وقد يكون علاجًا كيميائيًا مخففًا أو <a "
     'href="therapies-ciblees-casablanca">علاجًا موجّهًا</a>. ويستمر ما دام فعّالًا ومحتمَلًا جيدًا.</p>'),
    ('<h2 id="obligatoire">La chimiothérapie <span class=nw>est-elle</span> obligatoire ?</h2>',
     '<h2 id="obligatoire">هل العلاج الكيميائي إلزامي؟</h2>'),
    ("<p>Non. Aucun traitement n'est imposé : il vous est <strong>proposé</strong>, après une discussion entre les médecins "
     "qui vous suivent (chirurgien, oncologue, radiothérapeute). Pour décider, on met en balance le bénéfice attendu, qui "
     "dépend de votre cancer, et les effets secondaires possibles, qui dépendent aussi de votre âge et de votre santé.</p>",
     "<p>لا. لا يُفرض أي علاج: بل <strong>يُقترح</strong> عليك، بعد نقاش بين الأطباء الذين يتابعونك (الجرّاح، وطبيب "
     "الأورام، وطبيب العلاج بالأشعة). ولاتخاذ القرار، يُوازَن بين الفائدة المنتظرة، التي تتوقف على سرطانك، والآثار "
     "الجانبية المحتملة، التي تتوقف أيضًا على سنّك وصحتك.</p>"),
    ("<p>Posez toutes vos questions : que gagne-t-on avec ce traitement ? Que se passe-t-il sans lui ? Combien de temps "
     'dure-t-il ? Vous pouvez aussi demander un <a href="second-avis-cancer-maroc">deuxième avis</a> avant de décider.</p>',
     "<p>اطرح كل أسئلتك: ما الذي نكسبه بهذا العلاج؟ ماذا يحدث بدونه؟ كم يدوم؟ ويمكنك أيضًا طلب <a "
     'href="second-avis-cancer-maroc">رأي طبي ثانٍ</a> قبل اتخاذ القرار.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit les "
     "traitements médicaux du cancer, dont la chimiothérapie, et réalise la radiothérapie : quand les deux sont associés, "
     "vous gardez le même médecin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تصف وتتابع "
     "العلاجات الدوائية للسرطان، ومنها العلاج الكيميائي، وتُجري العلاج بالأشعة: وحين يُجمع بين العلاجين، تتابعك "
     "الطبيبة نفسها في العلاجين معًا.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général "
     "de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, "
     "CNOPS, FAR, mutuelle ou assurance privée) avant le début de la chimiothérapie. La reconnaissance en affection de longue "
     'durée (ALD) réduit fortement la part restant à votre charge. Voir <a href="prix-chimiotherapie-casablanca-maroc">le '
     "coût de la chimiothérapie</a>.</li>",
     "<li><strong>التكفّل:</strong> يُرسل طلب موافقة مسبقة إلى صندوقك (CNSS التي تدبّر التأمين الإجباري عن المرض، أو "
     "CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص) قبل بدء العلاج الكيميائي. والاعتراف بالمرض المزمن طويل الأمد يقلّص "
     'كثيرًا المبلغ الباقي على عاتقك. اطّلع على <a href="prix-chimiotherapie-casablanca-maroc">تكلفة العلاج '
     "الكيميائي</a>.</li>"),
    ("<li><strong>À apporter :</strong> comptes rendus d'opération et d'anatomopathologie, imagerie, prises de sang "
     "récentes.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير العملية والتشريح المرضي، وفحوصات التصوير، وتحاليل الدم الحديثة.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une chimiothérapie préventive ?</span></summary>",
     "<summary>ما هو العلاج الكيميائي الوقائي؟</summary>"),
    ("<summary><span class=q>Chimiothérapie palliative <span class=nw>veut-elle</span> dire fin de vie ?</span></summary>",
     "<summary>هل يعني العلاج الكيميائي التلطيفي نهاية الحياة؟</summary>"),
    ("<summary><span class=q>La chimiothérapie <span class=nw>est-elle</span> obligatoire ?</span></summary>",
     "<summary>هل العلاج الكيميائي إلزامي؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une chimiothérapie concomitante ?</span></summary>",
     "<summary>ما هو العلاج الكيميائي المتزامن؟</summary>"),
    # sources
    ("<li><strong>ESMO — Recommandations de pratique clinique (cancers du sein, du côlon, du rectum, de l'estomac, du "
     "poumon).</strong> Ce qui change pour vous : définissent pour chaque cancer quand une chimiothérapie avant ou après "
     "l'opération apporte un bénéfice.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): توصيات الممارسة السريرية (سرطانات الثدي، والقولون، والمستقيم، "
     "والمعدة، والرئة).</strong> ما الذي تغيّره بالنسبة لك: تحدّد لكل سرطان متى يفيد العلاج الكيميائي قبل العملية أو "
     "بعدها.</li>"),
    ("<li><strong>Institut national du cancer (INCa) — Comprendre la chimiothérapie, guide patients.</strong> Ce qui change "
     "pour vous : décrit les différents moments et objectifs de la chimiothérapie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa): فهم العلاج الكيميائي، دليل المرضى.</strong> ما الذي تغيّره "
     "بالنسبة لك: يصف مختلف أوقات العلاج الكيميائي وأهدافه.</li>"),
    ("<li><strong>Ferrell BR et al. Integration of palliative care into standard oncology care : ASCO clinical practice "
     "guideline update. J Clin Oncol 2017.</strong> Ce qui change pour vous : recommande d'associer tôt les soins de "
     "support au traitement d'un cancer avancé.</li>",
     "<li><strong>إدماج الرعاية التلطيفية في الرعاية المعيارية للأورام، تحديث إرشادات الجمعية الأمريكية لطب الأورام "
     "السريري (ASCO)، 2017: <bdi>Ferrell BR et al., J Clin Oncol 2017</bdi>.</strong> ما الذي تغيّره بالنسبة لك: "
     "توصي بالجمع المبكر بين الرعاية الداعمة وعلاج السرطان المتقدم.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "Les cinq types en un coup d'œil": "الأنواع الخمسة في لمحة",
    "La chimiothérapie néoadjuvante : avant l'opération": "العلاج الكيميائي المُمهِّد: قبل العملية",
    "La chimiothérapie adjuvante : après l'opération": "العلاج الكيميائي المساعد: بعد العملية",
    "La chimiothérapie concomitante : avec la radiothérapie": "العلاج الكيميائي المتزامن: مع العلاج بالأشعة",
    "La chimiothérapie palliative : contrôler la maladie et vivre mieux":
        "العلاج الكيميائي التلطيفي: السيطرة على المرض والعيش بشكل أفضل",
    "La chimiothérapie d'entretien": "العلاج الكيميائي المداوِم",
    "Nom": "الاسم",
    "Quand ?": "متى؟",
    DB: "لأي هدف؟",
    "Néoadjuvante": "المُمهِّد",
    "Avant l'opération": "قبل العملية",
    "Réduire la tumeur pour mieux l'opérer": "تقليص الورم لتسهيل استئصاله",
    "Adjuvante (« préventive »)": "المساعد («الوقائي»)",
    "Après l'opération": "بعد العملية",
    "Diminuer le risque de récidive": "تقليل خطر الانتكاس",
    "Concomitante": "المتزامن",
    "En même temps que la radiothérapie": "في الوقت نفسه مع العلاج بالأشعة",
    "Rendre la radiothérapie plus efficace": "جعل العلاج بالأشعة أكثر فعالية",
    "Palliative": "التلطيفي",
    "Quand le cancer s'est étendu": "حين يكون السرطان قد انتشر",
    "Contrôler la maladie, soulager, préserver la qualité de vie": "السيطرة على المرض، والتخفيف، والحفاظ على جودة الحياة",
    "D'entretien": "المداوِم",
    "Après une première phase de traitement": "بعد مرحلة أولى من العلاج",
    "Garder le bénéfice obtenu le plus longtemps possible": "الحفاظ على الفائدة المحقَّقة أطول مدة ممكنة",
    "réduire la taille de la tumeur, pour rendre l'opération possible ou moins étendue : par exemple, garder le sein au lieu "
    "de l'enlever ;":
        "تقليص حجم الورم، لجعل العملية ممكنة أو أقل اتساعًا: مثلًا، الحفاظ على الثدي بدل استئصاله؛",
    "traiter tôt les cellules qui auraient pu quitter la tumeur ;": "المعالجة المبكرة للخلايا التي قد تكون غادرت الورم؛",
    "vérifier que le cancer répond au traitement : ce que montre l'analyse de la tumeur après l'opération aide à décider de "
    "la suite.":
        "التحقق من استجابة السرطان للعلاج: فما يُظهره تحليل الورم بعد العملية يساعد على تقرير الخطوات التالية.",
    "Quand le bénéfice attendu est faible, elle n'est pas proposée : la surveillance seule est alors le bon choix.":
        "حين تكون الفائدة المنتظرة ضعيفة، لا يُقترح: وتكون المراقبة وحدها حينئذ الاختيار الصائب.",
    "L'expression « chimiothérapie de confort » est parfois utilisée pour un traitement plus léger, dont le but principal "
    "est de soulager. Quand un traitement n'apporte plus de bénéfice, l'arrêter peut aussi être la meilleure décision : les "
    "soins de support (douleur, nutrition, soutien) continuent toujours.":
        "تُستعمل عبارة «العلاج الكيميائي للراحة» أحيانًا لعلاج أخف هدفه الأساسي التخفيف. وحين لا يعود العلاج يقدّم "
        "فائدة، قد يكون إيقافه أيضًا أفضل قرار: فالرعاية الداعمة (الألم، والتغذية، والدعم) تستمر دائمًا.",
    "Une chimiothérapie vous a été proposée ?": "هل اقتُرح عليك علاج كيميائي؟",
    "Quelle est la différence entre chimiothérapie adjuvante et néoadjuvante ?":
        "ما الفرق بين العلاج الكيميائي المساعد والمُمهِّد؟",
    "La néoadjuvante est donnée avant l'opération, pour réduire la tumeur. L'adjuvante est donnée après, pour diminuer le "
    "risque de récidive.":
        "المُمهِّد يُعطى قبل العملية، لتقليص الورم. والمساعد يُعطى بعدها، لتقليل خطر الانتكاس.",
    "C'est le nom courant de la chimiothérapie adjuvante : donnée après l'opération, elle cherche à détruire les cellules "
    "cancéreuses invisibles qui pourraient rester, pour diminuer le risque que le cancer revienne.":
        "هو الاسم الشائع للعلاج الكيميائي المساعد: يُعطى بعد العملية، ويسعى إلى تدمير الخلايا السرطانية غير المرئية التي "
        "قد تبقى، لتقليل خطر عودة السرطان.",
    "Non. Elle sert à contrôler un cancer qui s'est étendu, à soulager les symptômes et à prolonger la vie. Certaines "
    "personnes vivent des mois ou des années avec ce traitement.":
        "لا. فهو يساعد على السيطرة على سرطان منتشر، وتخفيف الأعراض وإطالة الحياة. وبعض الأشخاص يعيشون أشهرًا أو سنوات "
        "مع هذا العلاج.",
    "Combien de temps dure une chimiothérapie adjuvante ?": "كم يدوم العلاج الكيميائي المساعد؟",
    "Le plus souvent trois à six mois, selon le cancer et le protocole. Elle commence en général quelques semaines après "
    "l'opération.":
        "في الغالب من ثلاثة إلى ستة أشهر، حسب نوع السرطان والبروتوكول. ويبدأ عادة بعد بضعة أسابيع من العملية.",
    "Non. Elle vous est proposée après une discussion entre vos médecins, en mettant en balance le bénéfice attendu et les "
    "effets secondaires. La décision se prend avec vous ; un deuxième avis est possible.":
        "لا. يُقترح عليك بعد نقاش بين أطبائك، بالموازنة بين الفائدة المنتظرة والآثار الجانبية. ويُتخذ القرار معك؛ "
        "ويمكن طلب رأي طبي ثانٍ.",
    "Une chimiothérapie donnée en même temps que la radiothérapie, pour la rendre plus efficace. C'est le traitement de "
    "référence de nombreux cancers du col de l'utérus, ORL ou du rectum.":
        "علاج كيميائي يُعطى في الوقت نفسه مع العلاج بالأشعة، لجعله أكثر فعالية. وهو العلاج المرجعي لكثير من سرطانات عنق "
        "الرحم أو الأنف والأذن والحنجرة أو المستقيم.",
    # lexique
    "Néoadjuvant": "مُمهِّد",
    "donné avant le traitement principal, le plus souvent la chirurgie": "يُعطى قبل العلاج الرئيسي، وهو غالبًا الجراحة",
    "Adjuvant": "مساعد",
    "donné après le traitement principal, pour diminuer le risque de récidive":
        "يُعطى بعد العلاج الرئيسي، لتقليل خطر الانتكاس",
    "Concomitant": "متزامن",
    "donné en même temps qu'un autre traitement, ici la radiothérapie":
        "يُعطى في الوقت نفسه مع علاج آخر، وهو هنا العلاج بالأشعة",
    "Palliatif": "تلطيفي",
    "qui vise à contrôler la maladie et à soulager, quand la guérison n'est pas possible":
        "يهدف إلى السيطرة على المرض والتخفيف، حين لا يكون الشفاء ممكنًا",
    "Récidive": "الانتكاس",
    "retour du cancer après un traitement": "عودة السرطان بعد العلاج",
    "Périopératoire": "محيط بالجراحة",
    "donné avant et après l'opération": "يُعطى قبل العملية وبعدها",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("العلاج الكيميائي", [
             "العلاج الكيميائي المساعد", "العلاج الكيميائي المُمهِّد", "العلاج الكيميائي التلطيفي",
             "العلاج الكيميائي المتزامن", "العلاج الكيميائي المداوِم"])})
