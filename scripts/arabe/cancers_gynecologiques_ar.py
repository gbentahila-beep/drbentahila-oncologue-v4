#!/usr/bin/env python3
"""Page arabe « Cancers gynécologiques » (ar/cancers-gynecologiques-casablanca.html), rubrique.

Usage : python3 scripts/arabe/cancers_gynecologiques_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancers-gynecologiques-casablanca"
DATE = "2026-12-05"
NOM = "السرطانات النسائية"
TITRE = f"{NOM} بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء (عنق الرحم، وبطانة الرحم، والمبيض، والمهبل، والفرج): العلامات، والعلاجات، والعلاج "
               "بالأشعة، والعلاج الإشعاعي الموضعي. د. بنتهيلة.")

T = [
    redige(mois(DATE)),
    fil_hub("Cancers gynécologiques", NOM),
    ('<h1 class="pg-h1">Cancers gynécologiques à Casablanca : col, endomètre, ovaire</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: عنق الرحم، وبطانة الرحم، والمبيض</h1>'),
    ('<p class="pg-lead">Les <strong>cancers gynécologiques</strong> touchent le col de l\'utérus, le corps de l\'utérus '
     "(endomètre), l'ovaire, le vagin ou la vulve. Chacun a ses propres examens et traitements. Choisissez ci-dessous la "
     "localisation qui vous concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead">تصيب <strong>{NOM}</strong> عنق الرحم، أو جسم الرحم (بطانة الرحم)، أو المبيض، أو المهبل، أو '
     "الفرج. ولكل منها فحوصاته وعلاجاته الخاصة. اختاري أدناه الموضع الذي يخصّك للوصول إلى دليل المريضات الخاص به.</p>"),
    ('alt="Dr Rita Bentahila réalisant une curiethérapie gynécologique au bloc opératoire, à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة تُجري علاجًا إشعاعيًا موضعيًا نسائيًا في غرفة العمليات، بالدار البيضاء"'),
    ('<a href="#traitements">Les traitements</a><a href="#fertilite">Fertilité et vie intime</a><a href="#ou">Où se faire '
     "traiter</a>",
     '<a href="#traitements">العلاجات</a><a href="#fertilite">الخصوبة والحياة الحميمة</a><a href="#ou">أين تتلقّين '
     "العلاج</a>"),
    ("<li><strong>La chirurgie</strong>, faite par le gynécologue ou le chirurgien, est le premier traitement de nombreux "
     "cancers de l'endomètre, de l'ovaire et des formes débutantes du col.</li>",
     "<li><strong>الجراحة</strong>، التي يُجريها طبيب النساء أو الجرّاح، هي العلاج الأول لكثير من سرطانات بطانة الرحم "
     "والمبيض والأشكال المبكرة لسرطان العنق.</li>"),
    ('<li><strong>La <a href="radiotherapie-externe-casablanca">radiothérapie externe</a></strong> traite le bassin avec des '
     "techniques modernes (IMRT, VMAT) qui protègent au mieux la vessie, le rectum et l'intestin.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a></strong> يعالج الحوض بتقنيات '
     "حديثة (<bdi>IMRT, VMAT</bdi>) تحمي على أفضل وجه المثانة والمستقيم والأمعاء.</li>"),
    ('<li><strong>La <a href="curietherapie-gynecologique-casablanca">curiethérapie</a></strong> délivre une dose élevée au '
     "contact de la tumeur ou de la cicatrice vaginale : elle est indispensable pour la plupart des cancers du col traités "
     "par radiothérapie, et fréquente après la chirurgie d'un cancer de l'endomètre.</li>",
     '<li><strong><a href="curietherapie-gynecologique-casablanca">العلاج الإشعاعي الموضعي</a></strong> يوصل جرعة عالية '
     "ملامسة للورم أو للندبة المهبلية: وهو ضروري لمعظم سرطانات العنق المعالَجة بالأشعة، وشائع بعد جراحة سرطان بطانة "
     "الرحم.</li>"),
    ('<li><strong>La <a href="chimiotherapie-casablanca">chimiothérapie</a></strong>, souvent donnée en même temps que la '
     "radiothérapie pour le col de l'utérus, ou après la chirurgie pour l'ovaire.</li>",
     '<li><strong><a href="chimiotherapie-casablanca">العلاج الكيميائي</a></strong>، الذي يُعطى غالبًا في الوقت نفسه مع '
     "العلاج بالأشعة بالنسبة لعنق الرحم، أو بعد الجراحة بالنسبة للمبيض.</li>"),
    ('<li><strong>Les autres traitements médicaux</strong> (<a href="immunotherapie-casablanca">immunothérapie</a>, <a '
     'href="therapies-ciblees-casablanca">thérapies ciblées</a>, <a href="hormonotherapie-casablanca">hormonothérapie</a>) '
     "dans certaines situations, selon le profil de la tumeur.</li>",
     '<li><strong>العلاجات الدوائية الأخرى</strong> (<a href="immunotherapie-casablanca">العلاج المناعي</a>، و<a '
     'href="therapies-ciblees-casablanca">العلاجات الموجّهة</a>، و<a href="hormonotherapie-casablanca">العلاج '
     "الهرموني</a>) في بعض الحالات، حسب نمط الورم.</li>"),
    ("<p>Chez une femme jeune, la question de la fertilité est abordée <strong>avant</strong> de commencer : selon la "
     "situation, une consultation spécialisée peut proposer de conserver des ovocytes ou de déplacer les ovaires hors de la "
     "zone de radiothérapie.</p>",
     "<p>لدى المرأة الشابة، تُطرح مسألة الخصوبة <strong>قبل</strong> البدء: فحسب الحالة، يمكن لاستشارة متخصصة أن تقترح "
     "حفظ البويضات أو نقل المبيضين خارج منطقة العلاج بالأشعة.</p>"),
    ('<p>Un traitement vous a déjà été proposé ? Un <a href="second-avis-cancer-maroc">deuxième avis</a> est possible en '
     "consultation.</p>",
     '<p>هل سبق أن اقتُرح عليك علاج؟ يمكن الحصول على <a href="second-avis-cancer-maroc">رأي طبي ثانٍ</a> خلال '
     "الاستشارة.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers gynécologiques, "
     "elle prescrit les traitements médicaux (chimiothérapie, immunothérapie, hormonothérapie, thérapie ciblée) et réalise "
     'la radiothérapie et la <a href="curietherapie-gynecologique-casablanca">curiethérapie</a>, en lien avec votre '
     "gynécologue et votre chirurgien. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة "
     "للسرطانات النسائية، تصف العلاجات الدوائية (العلاج الكيميائي، والعلاج المناعي، والعلاج الهرموني، والعلاج الموجّه) "
     'وتُجري العلاج بالأشعة و<a href="curietherapie-gynecologique-casablanca">العلاج الإشعاعي الموضعي</a>، بالتنسيق مع '
     "طبيب النساء وجرّاحك. "),
    ("<p>Des patientes vivant à l'étranger, Marocaines du monde ou patientes d'autres pays, notamment d'Afrique, viennent à "
     "Casablanca pour la radiothérapie et la curiethérapie des cancers gynécologiques. La consultation a lieu à Casablanca, "
     "et un compte rendu est remis pour votre médecin à votre retour. Voir le guide des <a "
     'href="marocains-du-monde-cancer-casablanca">Marocains du monde (MRE)</a> ou celui des <a '
     'href="patients-africains-cancer-maroc">patientes d\'Afrique</a>.</p>',
     "<p>تأتي إلى الدار البيضاء مريضات يقمن في الخارج، من مغربيات العالم أو مريضات من بلدان أخرى، خاصة من إفريقيا، "
     "لتلقّي العلاج بالأشعة والعلاج الإشعاعي الموضعي للسرطانات النسائية. وتُجرى الاستشارة بالدار البيضاء، ويُسلَّم تقرير "
     'لطبيبك عند عودتك. اطّلعي على دليل <a href="marocains-du-monde-cancer-casablanca">مغاربة العالم</a> أو دليل <a '
     'href="patients-africains-cancer-maroc">المريضات القادمات من إفريقيا</a>.</p>'),
    ("<summary><span class=q><span class=nw>Existe-t-il</span> un dépistage ?</span></summary>",
     "<summary>هل يوجد كشف مبكر؟</summary>"),
    ("<summary><span class=q>Le vaccin HPV <span class=nw>protège-t-il</span> de tous ces cancers ?</span></summary>",
     "<summary>هل يحمي لقاح HPV من كل هذه السرطانات؟</summary>"),
    ("<summary><span class=q>Ces cancers <span class=nw>sont-ils</span> héréditaires ?</span></summary>",
     "<summary>هل هذه السرطانات وراثية؟</summary>"),
    ("<summary><span class=q>Le traitement <span class=nw>aura-t-il</span> un effet sur ma fertilité et ma vie intime ?"
     "</span></summary>",
     "<summary>هل سيؤثر العلاج على خصوبتي وحياتي الحميمة؟</summary>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "Choisissez votre localisation": "اختاري الموضع الذي يخصّك",
    "Vous ne savez pas par où commencer ?": "لا تعرفين من أين تبدئين؟",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Fréquent au Maroc et presque toujours lié au HPV. Le dépistage et le vaccin le préviennent.":
        "شائع بالمغرب ومرتبط في كل الحالات تقريبًا بفيروس HPV. والكشف المبكر واللقاح يقيان منه.",
    "Le plus fréquent après la ménopause. Premier signe : un saignement, à ne jamais négliger.":
        "الأكثر شيوعًا بعد سن اليأس. العلامة الأولى: نزيف، لا يجب إهماله أبدًا.",
    "Souvent découvert tard, car ses signes sont discrets : ballonnements, ventre qui gonfle.":
        "يُكتشف غالبًا متأخرًا، لأن علاماته خفية: انتفاخ، وبطن يكبر.",
    "Sarcome de l'utérus": "ساركوما الرحم",
    "Une tumeur rare du muscle de l'utérus, parfois découverte lors d'une opération pour fibrome.":
        "ورم نادر في عضلة الرحم، يُكتشف أحيانًا خلال عملية لاستئصال ورم ليفي.",
    "Cancer du vagin": "سرطان المهبل",
    "Rare, souvent lié au HPV. La radiothérapie et la curiethérapie y tiennent une place centrale.":
        "نادر، ومرتبط غالبًا بفيروس HPV. ويحتل فيه العلاج بالأشعة والعلاج الإشعاعي الموضعي مكانة محورية.",
    "Cancer de la vulve": "سرطان الفرج",
    "Rare, surtout après 65 ans. Une démangeaison ou une plaie qui persiste doit faire consulter.":
        "نادر، خاصة بعد سن 65. والحكة أو الجرح الذي يستمر يستوجبان الاستشارة.",
    "des saignements en dehors des règles, après les rapports ou après la ménopause ;":
        "نزيف خارج فترات الحيض، أو بعد العلاقات الزوجية، أو بعد سن اليأس؛",
    "des pertes inhabituelles ;": "إفرازات غير معتادة؛",
    "des douleurs du bas-ventre ou des ballonnements qui durent ;": "آلام أسفل البطن أو انتفاخ يستمر؛",
    "une démangeaison, une boule ou une plaie de la vulve qui persiste.": "حكة أو كتلة أو جرح في الفرج يستمر.",
    "Ces signes ont le plus souvent une autre cause, mais ils justifient un examen chez votre gynécologue.":
        "لهذه العلامات في الغالب سبب آخر، لكنها تستدعي فحصًا لدى طبيب النساء.",
    "Les traitements": "العلاجات",
    "Le traitement dépend de l'organe touché, du stade et de votre état de santé. Plusieurs traitements sont souvent "
    "associés, dans un ordre précis :":
        "يتوقف العلاج على العضو المصاب والمرحلة وحالتك الصحية. وغالبًا ما يُجمع بين عدة علاجات، بترتيب محدد:",
    "Fertilité et vie intime": "الخصوبة والحياة الحميمة",
    "Après une radiothérapie du bassin ou une curiethérapie, le vagin peut devenir plus sec et plus étroit : des "
    "dilatateurs, un lubrifiant et la reprise des rapports permettent de l'éviter. Une ménopause provoquée par le "
    "traitement se soulage aussi. N'hésitez pas à en parler en consultation : ces sujets font partie du soin.":
        "بعد العلاج بالأشعة للحوض أو العلاج الإشعاعي الموضعي، قد يصبح المهبل أكثر جفافًا وضيقًا: وتتيح الموسّعات "
        "والمزلّقات واستئناف العلاقات الزوجية تجنّب ذلك. كما يمكن تخفيف أعراض سن اليأس الناتج عن العلاج. لا تتردّدي في "
        "الحديث عن ذلك خلال الاستشارة: فهذه المواضيع جزء من العلاج.",
    "Où se faire traiter à Casablanca ?": "أين تتلقّين العلاج بالدار البيضاء؟",
    "Le Dr Bentahila consulte à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général "
    "de Casablanca (Sidi Bernoussi). La curiethérapie gynécologique est réalisée à l'Hôpital Cheikh Khalifa, et dans une "
    "clinique partenaire pour les patientes suivies à l'Hôpital Général. Le traitement est coordonné avec votre "
    "gynécologue et votre chirurgien.":
        "تستقبل الدكتورة بنتهيلة المريضات في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار "
        "البيضاء (سيدي البرنوصي). ويُجرى العلاج الإشعاعي الموضعي النسائي في مستشفى الشيخ خليفة، وفي مصحة شريكة بالنسبة "
        "للمريضات المتابَعات في المستشفى العام. ويُنسَّق العلاج مع طبيب النساء وجرّاحك.",
    "Vous venez de l'étranger ?": "هل تأتين من الخارج؟",
    "Quels signes doivent faire penser à un cancer gynécologique ?": "ما العلامات التي يجب أن تُنبّه إلى سرطان نسائي؟",
    "Des saignements anormaux, surtout après la ménopause, des pertes inhabituelles, des douleurs ou ballonnements du "
    "bas-ventre qui durent, ou une plaie de la vulve qui persiste.":
        "نزيف غير طبيعي، خاصة بعد سن اليأس، أو إفرازات غير معتادة، أو آلام أو انتفاخ أسفل البطن يستمر، أو جرح في الفرج "
        "يستمر.",
    "Oui pour le col de l'utérus : frottis ou test HPV régulier à partir de 25 à 30 ans. Pour les autres, c'est la "
    "consultation devant un symptôme qui compte.":
        "نعم بالنسبة لعنق الرحم: لطاخة أو اختبار HPV منتظم ابتداءً من سن 25 أو 30. وبالنسبة للسرطانات الأخرى، المهم هو "
        "الاستشارة عند ظهور عرض.",
    "Il protège contre la plupart des cancers du col, du vagin et de la vulve. Il ne protège pas contre les cancers de "
    "l'endomètre et de l'ovaire.":
        "يحمي من معظم سرطانات العنق والمهبل والفرج. ولا يحمي من سرطانات بطانة الرحم والمبيض.",
    "Parfois, surtout pour l'ovaire et l'endomètre. En cas de cancers du sein, de l'ovaire ou du côlon dans la famille, une "
    "consultation de génétique peut être proposée.":
        "أحيانًا، خاصة بالنسبة للمبيض وبطانة الرحم. وفي حالة وجود سرطانات الثدي أو المبيض أو القولون في العائلة، يمكن "
        "اقتراح استشارة في علم الوراثة.",
    "C'est possible selon le traitement. Parlez-en avant de commencer : des solutions existent pour préserver la fertilité "
    "dans certains cas et pour accompagner la vie intime.":
        "هذا ممكن حسب العلاج. تحدّثي عن ذلك قبل البدء: إذ توجد حلول للحفاظ على الخصوبة في بعض الحالات ولمواكبة الحياة "
        "الحميمة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
