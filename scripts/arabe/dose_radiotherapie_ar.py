#!/usr/bin/env python3
"""Page arabe « Dose et nombre de séances » (ar/dose-radiotherapie-gray-seances.html).

Usage : python3 scripts/arabe/dose_radiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "dose-radiotherapie-gray-seances"
DATE = "2026-12-05"
NOM = "الجرعة وعدد الجلسات"
TITRE = "جرعة العلاج بالأشعة: وحدة الغراي، والجلسات، والجرعة الإضافية"
DESCRIPTION = ("جرعة العلاج بالأشعة بشكل مبسّط: وحدة الغراي (Gy)، ولماذا الجلسات يومية، وكم جلسة حسب نوع السرطان، "
               "وتقليص عدد الجلسات، والجرعة الإضافية.")
NB = "Nombre de séances habituel"
GY = "<bdi>Gy</bdi>"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Dose et nombre '
     "de séances</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Dose de radiothérapie : comprendre le Gray, le nombre de séances et le boost</h1>',
     '<h1 class="pg-h1">جرعة العلاج بالأشعة: فهم وحدة الغراي، وعدد الجلسات، والجرعة الإضافية</h1>'),
    ('<p class="pg-lead"><strong>« 50 Gy en 25 séances », « un boost », « une radiothérapie hypofractionnée » : ces mots '
     "figurent sur votre plan de traitement.</strong> Voici ce qu'ils veulent dire, pourquoi la dose est répartie en "
     "plusieurs séances et pourquoi leur nombre varie autant d'un cancer à l'autre.</p>",
     f'<p class="pg-lead"><strong>«50 غراي في 25 جلسة»، و«جرعة إضافية»، و«علاج بالأشعة بعدد مقلَّص من الجلسات»: '
     "هذه العبارات مكتوبة في خطة علاجك.</strong> إليك ما تعنيه، ولماذا تُوزَّع الجرعة على عدة جلسات، ولماذا يختلف عددها "
     "كثيرًا من سرطان لآخر.</p>"),
    ('alt="Le Dr Rita Bentahila calcule la dose d\'une radiothérapie sur les images du patient"',
     'alt="د. غيثة بنتهيلة تحسب جرعة العلاج بالأشعة على صور المريض"'),
    # l'essentiel
    ("<li><strong>Le Gray (Gy)</strong> est l'unité de la dose de rayons reçue par les tissus.</li>",
     f"<li><strong>الغراي ({GY})</strong> هو وحدة قياس جرعة الأشعة التي تتلقاها الأنسجة.</li>"),
    ("<li><strong>La dose totale est répartie en séances</strong>, le plus souvent une par jour, du lundi au vendredi : les "
     "cellules saines ont ainsi le temps de se réparer entre deux séances.</li>",
     "<li><strong>تُوزَّع الجرعة الإجمالية على جلسات</strong>، غالبًا جلسة واحدة في اليوم، من الاثنين إلى الجمعة: فيكون "
     "للخلايا السليمة الوقت لإصلاح نفسها بين جلستين.</li>"),
    ("<li><strong>Le nombre de séances</strong> va d'une seule à environ 35, selon le cancer, la zone et le but du "
     "traitement.</li>",
     "<li><strong>عدد الجلسات</strong> يتراوح بين جلسة واحدة ونحو 35 جلسة، حسب نوع السرطان والمنطقة وهدف العلاج.</li>"),
    ("<li><strong>Le boost</strong> est un complément de dose donné sur la zone où se trouvait la tumeur.</li>",
     "<li><strong>الجرعة الإضافية</strong> هي تكملة للجرعة تُعطى على المنطقة التي كان فيها الورم.</li>"),
    ("<li><strong>Après une radiothérapie externe</strong>, vous n'êtes pas radioactif.</li>",
     "<li><strong>بعد العلاج بالأشعة الخارجية</strong>، لا تصبح مشعًّا.</li>"),
    # gray
    ('<h2 id="gray"><span class=nw>Qu\'est-ce</span> que le Gray ?</h2>', '<h2 id="gray">ما هو الغراي؟</h2>'),
    ("<p>Le <strong>Gray</strong>, noté <strong>Gy</strong>, mesure l'énergie des rayons absorbée par les tissus : un Gray "
     "correspond à un joule absorbé par kilogramme. Il porte le nom d'un physicien britannique, Louis Harold Gray.</p>",
     f"<p><strong>الغراي</strong>، ورمزه <strong>{GY}</strong>، يقيس طاقة الأشعة التي تمتصها الأنسجة: غراي واحد يعادل "
     "جولًا واحدًا ممتصًّا لكل كيلوغرام. ويحمل اسم فيزيائي بريطاني هو لويس هارولد غراي.</p>"),
    ("<p>Sur votre plan de traitement, deux chiffres comptent : la <strong>dose totale</strong> (par exemple 50 Gy) et la "
     "<strong>dose par séance</strong> (par exemple 2 Gy). 50 Gy en séances de 2 Gy font 25 séances, soit 5 semaines à "
     "raison de 5 séances par semaine.</p>",
     "<p>في خطة علاجك، رقمان مهمان: <strong>الجرعة الإجمالية</strong> (مثلًا 50 غراي) و<strong>الجرعة في كل "
     "جلسة</strong> (مثلًا 2 غراي). و50 غراي في جلسات من 2 غراي تساوي 25 جلسة، أي 5 أسابيع بمعدل 5 جلسات في "
     "الأسبوع.</p>"),
    ("<p>Cette dose ne se sent pas : une séance ne fait pas mal, et les rayons ne restent pas dans le corps. Les effets "
     "secondaires viennent de l'irradiation des tissus sains proches de la tumeur : voir <a "
     'href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la radiothérapie</a>.</p>',
     "<p>هذه الجرعة لا تُحَسّ: الجلسة لا تؤلم، والأشعة لا تبقى في الجسم. وتنتج الآثار الجانبية عن تعرّض الأنسجة السليمة "
     'القريبة من الورم للأشعة: اطّلع على <a href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج '
     "بالأشعة</a>.</p>"),
    # fractionnement
    ("<p>Donner toute la dose en une fois abîmerait trop les tissus sains. En la <strong>fractionnant</strong>, on profite "
     "d'une différence entre les cellules : les cellules saines réparent mieux et plus vite les dégâts des rayons que les "
     "cellules cancéreuses. Séance après séance, la tumeur accumule les dégâts, alors que les tissus sains récupèrent.</p>",
     "<p>إعطاء الجرعة كلها دفعة واحدة سيُلحق ضررًا كبيرًا بالأنسجة السليمة. وعند <strong>تجزئتها</strong>، نستفيد من "
     "اختلاف بين الخلايا: فالخلايا السليمة تُصلح أضرار الأشعة بشكل أفضل وأسرع من الخلايا السرطانية. وجلسة بعد جلسة، "
     "تتراكم الأضرار في الورم، بينما تتعافى الأنسجة السليمة.</p>"),
    ("<p>C'est aussi pourquoi la <strong>régularité</strong> compte : interrompre le traitement plusieurs jours peut laisser "
     "à la tumeur le temps de repousser. Une séance manquée n'est pas perdue : elle est en général rattrapée, par exemple "
     "ajoutée à la fin du traitement. Prévenez l'équipe si vous ne pouvez pas venir.</p>",
     "<p>ولهذا أيضًا تهمّ <strong>المواظبة</strong>: فانقطاع العلاج عدة أيام قد يمنح الورم وقتًا ليعاود النمو. والجلسة "
     "الفائتة لا تضيع: فهي تُستدرك عادة، بإضافتها مثلًا في نهاية العلاج. أخبر الفريق إذا لم تستطع الحضور.</p>"),
    # schémas
    ('data-label="Situation"', 'data-label="الحالة"'),
    (f'data-label="{NB}"', 'data-label="العدد المعتاد للجلسات"'),
    ('data-label="Durée"', 'data-label="المدة"'),
    ('<a href="cancer-sein-casablanca">Sein</a>, après une chirurgie conservatrice',
     '<a href="cancer-sein-casablanca">الثدي</a>، بعد جراحة تحافظ عليه'),
    ('<a href="cancer-prostate-casablanca">Prostate</a>', '<a href="cancer-prostate-casablanca">البروستاتا</a>'),
    ('<a href="cancer-rectum-casablanca">Rectum</a>, avant l\'opération',
     '<a href="cancer-rectum-casablanca">المستقيم</a>، قبل العملية'),
    ('<a href="cancer-col-uterus-casablanca">Col de l\'utérus</a>', '<a href="cancer-col-uterus-casablanca">عنق الرحم</a>'),
    ('<a href="cancers-orl-casablanca">Cancers ORL</a>',
     '<a href="cancers-orl-casablanca">سرطانات الأنف والأذن والحنجرة</a>'),
    ('<a href="metastases-osseuses-casablanca">Métastase osseuse douloureuse</a>',
     '<a href="metastases-osseuses-casablanca">نقيلة عظمية مؤلمة</a>'),
    ("<p><small>Exemples tirés des recommandations et des grands essais publiés ; votre plan de traitement vous est expliqué "
     "en consultation.</small></p>",
     "<p><small>أمثلة مأخوذة من التوصيات ومن كبريات الدراسات المنشورة؛ وتُشرح لك خطة علاجك خلال الاستشارة.</small></p>"),
    # hypofractionnement
    ("<p>L'<strong>hypofractionnement</strong> consiste à donner une dose un peu plus élevée à chaque séance, ce qui permet "
     "d'en faire moins. De grands essais ont montré qu'il est aussi efficace et aussi bien toléré que les schémas longs dans "
     "plusieurs cancers, notamment ceux du sein et de la prostate. Le traitement est plus court, avec moins de trajets.</p>",
     "<p>يقوم <strong>تقليص عدد الجلسات</strong> على إعطاء جرعة أعلى قليلًا في كل جلسة، مما يسمح بإجراء جلسات أقل. وقد "
     "أظهرت دراسات كبرى أنه فعّال ويُتحمَّل جيدًا بالقدر نفسه الذي تُتحمَّل به البروتوكولات الطويلة في عدة سرطانات، ولا "
     "سيما سرطان الثدي والبروستاتا. ويكون العلاج أقصر، مع تنقلات أقل.</p>"),
    ('<p>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> va plus loin : une dose '
     "très élevée et très précise, en une à quelques séances, pour de petites tumeurs ou des métastases. Elle n'est "
     "possible que grâce à des techniques de précision et à un contrôle par l'image avant chaque séance (<a "
     'href="radiotherapie-igrt-casablanca">IGRT</a>).</p>',
     '<p>ويذهب <a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> أبعد من ذلك: جرعة عالية '
     "جدًا ودقيقة جدًا، في جلسة واحدة إلى بضع جلسات، للأورام الصغيرة أو النقائل. ولا يكون ممكنًا إلا بفضل تقنيات دقيقة "
     'ومراقبة بالصور قبل كل جلسة (<a href="radiotherapie-igrt-casablanca">العلاج الموجَّه بالصور</a>).</p>'),
    # boost
    ('<h2 id="boost"><span class=nw>Qu\'est-ce</span> qu\'un boost ?</h2>', '<h2 id="boost">ما هي الجرعة الإضافية؟</h2>'),
    ("<p>Le <strong>boost</strong> est un <strong>complément de dose</strong> donné sur une zone plus petite : là où se "
     "trouvait la tumeur, où le risque de récidive est le plus élevé. Il peut être donné à la fin du traitement, en quelques "
     "séances supplémentaires, ou en même temps que le reste, au cours des mêmes séances (boost intégré).</p>",
     "<p><strong>الجرعة الإضافية</strong> هي <strong>تكملة للجرعة</strong> تُعطى على منطقة أصغر: حيث كان الورم، وحيث "
     "يكون خطر عودة المرض أعلى. ويمكن إعطاؤها في نهاية العلاج، في بضع جلسات إضافية، أو في الوقت نفسه مع باقي العلاج، "
     "خلال الجلسات نفسها (جرعة إضافية مدمجة).</p>"),
    ("<li><strong>Sein</strong> : après une chirurgie conservatrice, un boost sur le lit de la tumeur est proposé selon l'âge "
     "et les caractéristiques du cancer.</li>",
     "<li><strong>الثدي</strong>: بعد جراحة تحافظ على الثدي، تُقترح جرعة إضافية على موضع الورم حسب السن وخصائص "
     "السرطان.</li>"),
    ('<li><strong>Col de l\'utérus</strong> : le complément de dose est donné par <a '
     'href="curietherapie-gynecologique-casablanca">curiethérapie</a>, au contact de la tumeur.</li>',
     '<li><strong>عنق الرحم</strong>: تُعطى تكملة الجرعة ب<a href="curietherapie-gynecologique-casablanca">العلاج '
     "الإشعاعي الموضعي</a>، ملامسةً للورم.</li>"),
    ("<li><strong>Prostate</strong> : une curiethérapie peut aussi servir de complément à la radiothérapie externe (<a "
     'href="curietherapie-prostate-casablanca">curiethérapie de la prostate</a>).</li>',
     "<li><strong>البروستاتا</strong>: يمكن أن يُستعمل العلاج الإشعاعي الموضعي أيضًا مكمّلًا للعلاج بالأشعة الخارجية "
     '(<a href="curietherapie-prostate-casablanca">العلاج الإشعاعي الموضعي للبروستاتا</a>).</li>'),
    # calcul
    ("<p>La dose et le nombre de séances sont <strong>prescrits par l'oncologue radiothérapeute</strong>, selon les "
     "recommandations. Le plan de traitement est ensuite calculé sur les images du scanner de préparation, avec un "
     "physicien médical : on vérifie, organe par organe, que la tumeur reçoit la dose prévue et que les organes voisins "
     "restent sous leurs limites de tolérance. Le plan est validé par le médecin et le physicien avant la première "
     "séance.</p>",
     "<p>يصف <strong>طبيب الأورام والعلاج بالأشعة</strong> الجرعة وعدد الجلسات، وفق التوصيات. ثم تُحسب خطة العلاج على "
     "صور السكانير التحضيري، مع فيزيائي طبي: يُتحقق، عضوًا بعضو، من أن الورم يتلقى الجرعة المقررة وأن الأعضاء المجاورة "
     "تبقى دون حدود تحمّلها. ويصادق الطبيب والفيزيائي على الخطة قبل الجلسة الأولى.</p>"),
    # prise en charge
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle définit la dose et votre plan "
     "de radiothérapie, en supervise le calcul avec le physicien et vous suit chaque semaine pendant le traitement.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تحدّد الجرعة "
     "وخطة علاجك بالأشعة، وتشرف على حسابها مع الفيزيائي، وتتابعك كل أسبوع خلال العلاج.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général "
     "de Casablanca (Sidi Bernoussi), avec des techniques modernes (IMRT, VMAT, IGRT, stéréotaxie).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي)، بتقنيات حديثة (<bdi>IMRT، VMAT، IGRT</bdi>، والعلاج التجسيمي).</li>"),
    ("<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, "
     "CNOPS, FAR, mutuelle ou assurance privée) avant le début de la radiothérapie. La reconnaissance en affection de longue "
     "durée (ALD) réduit fortement la part restant à votre charge. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">le "
     "coût de la radiothérapie</a>.</li>",
     "<li><strong>التكفّل:</strong> يُرسل طلب موافقة مسبقة إلى صندوقك (CNSS التي تدبّر التأمين الإجباري عن المرض، أو "
     "CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص) قبل بدء العلاج بالأشعة. والاعتراف بالمرض المزمن طويل الأمد يقلّص "
     'كثيرًا المبلغ الباقي على عاتقك. اطّلع على <a href="radiotherapie-prix-maroc-casablanca">تكلفة العلاج '
     "بالأشعة</a>.</li>"),
    # questions fréquentes
    ("<summary><span class=q>Pourquoi <span class=nw>faut-il</span> venir tous les jours ?</span></summary>",
     "<summary>لماذا يجب الحضور كل يوم؟</summary>"),
    ("<summary><span class=q>Que se <span class=nw>passe-t-il</span> si je manque une séance ?</span></summary>",
     "<summary>ماذا يحدث إذا فاتتني جلسة؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'un boost en radiothérapie ?</span></summary>",
     "<summary>ما هي الجرعة الإضافية في العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q>Moins de séances, <span class=nw>est-ce</span> moins efficace ?</span></summary>",
     "<summary>هل جلسات أقل تعني فعالية أقل؟</summary>"),
    # sources
    ("<li><strong>SFRO — RECORAD, recommandations françaises de radiothérapie (2022).</strong> Ce qui change pour vous : "
     "fixent pour chaque cancer les doses, le nombre de séances et les limites pour les organes sains.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO): مرجع <bdi>RECORAD</bdi>، التوصيات الفرنسية للعلاج "
     "بالأشعة (2022).</strong> ما الذي تغيّره بالنسبة لك: تحدّد لكل سرطان الجرعات وعدد الجلسات وحدود الأعضاء "
     "السليمة.</li>"),
    ("<li><strong>Haviland JS et al. The UK Standardisation of Breast Radiotherapy (START) trials. Lancet Oncol "
     "2013.</strong> Ce qui change pour vous : ont validé le schéma en 15 séances pour le sein.</li>",
     "<li><strong>دراسات <bdi>START</bdi> البريطانية لتوحيد العلاج بالأشعة لسرطان الثدي (<bdi>Haviland JS et al.</bdi>، "
     "مجلة <em dir=ltr>Lancet Oncol</em>، 2013).</strong> ما الذي تغيّره بالنسبة لك: اعتمدت بروتوكول 15 جلسة لعلاج "
     "الثدي.</li>"),
    ("<li><strong>Murray Brunt A et al. FAST-Forward trial. Lancet 2020.</strong> Ce qui change pour vous : a montré qu'un "
     "schéma en 5 séances sur une semaine convient à de nombreuses patientes.</li>",
     "<li><strong>دراسة <bdi>FAST-Forward</bdi> (<bdi>Murray Brunt A et al.</bdi>، مجلة <em dir=ltr>Lancet</em>، "
     "2020).</strong> ما الذي تغيّره بالنسبة لك: أظهرت أن بروتوكول 5 جلسات في أسبوع واحد يناسب كثيرًا من المريضات.</li>"),
    ("<li><strong>Dearnaley D et al. CHHiP trial. Lancet Oncol 2016.</strong> Ce qui change pour vous : a validé le schéma "
     "en 20 séances pour la prostate.</li>",
     "<li><strong>دراسة <bdi>CHHiP</bdi> (<bdi>Dearnaley D et al.</bdi>، مجلة <em dir=ltr>Lancet Oncol</em>، "
     "2016).</strong> ما الذي تغيّره بالنسبة لك: اعتمدت بروتوكول 20 جلسة لعلاج البروستاتا.</li>"),
    # précédent / suivant
    ('<span class="pnl">Précédent</span>Radiothérapie externe</div>',
     '<span class="pnl">السابق</span>العلاج بالأشعة الخارجية</div>'),
]

D = {
    "Le Gray": "الغراي",
    "Pourquoi plusieurs séances": "لماذا عدة جلسات",
    "Combien de séances ?": "كم جلسة؟",
    "Hypofractionnement": "تقليص عدد الجلسات",
    "Le boost": "الجرعة الإضافية",
    "Qui calcule la dose ?": "من يحسب الجرعة؟",
    "Sources": "المراجع",
    "Pourquoi répartir la dose en plusieurs séances ?": "لماذا تُوزَّع الجرعة على عدة جلسات؟",
    "Combien de séances selon le cancer ?": "كم جلسة حسب نوع السرطان؟",
    "Voici des schémas courants. Le vôtre peut être différent : il dépend du stade, de l'association avec d'autres "
    "traitements et de votre état de santé.":
        "إليك بروتوكولات شائعة. وقد يكون بروتوكولك مختلفًا: فهو يتوقف على المرحلة، والجمع مع علاجات أخرى، وحالتك الصحية.",
    "Situation": "الحالة",
    NB: "العدد المعتاد للجلسات",
    "Durée": "المدة",
    "15 séances, parfois 5 ; un complément (boost) peut s'ajouter": "15 جلسة، وأحيانًا 5؛ وقد تُضاف جرعة إضافية",
    "3 semaines, parfois 1 semaine": "3 أسابيع، وأحيانًا أسبوع واحد",
    "20 à 28 séances environ, ou 5 en stéréotaxie": "من 20 إلى 28 جلسة تقريبًا، أو 5 في العلاج التجسيمي",
    "4 à 6 semaines, ou 1 à 2 semaines": "من 4 إلى 6 أسابيع، أو من أسبوع إلى أسبوعين",
    "5 séances, ou 25 séances avec une chimiothérapie": "5 جلسات، أو 25 جلسة مع علاج كيميائي",
    "1 semaine, ou 5 semaines": "أسبوع واحد، أو 5 أسابيع",
    "25 séances environ, puis une curiethérapie": "نحو 25 جلسة، ثم علاج إشعاعي موضعي",
    "5 semaines, puis la curiethérapie": "5 أسابيع، ثم العلاج الإشعاعي الموضعي",
    "33 à 35 séances": "من 33 إلى 35 جلسة",
    "7 semaines environ": "نحو 7 أسابيع",
    "1 séance, ou 5 à 10": "جلسة واحدة، أو من 5 إلى 10",
    "1 jour à 2 semaines": "من يوم واحد إلى أسبوعين",
    "Hypofractionnement et stéréotaxie : moins de séances": "تقليص عدد الجلسات والعلاج التجسيمي: جلسات أقل",
    "Qui décide et calcule la dose ?": "من يقرّر الجرعة ويحسبها؟",
    "Vous voulez comprendre votre plan de traitement ?": "هل تريد فهم خطة علاجك؟",
    # questions fréquentes
    "Que veut dire Gy en radiothérapie ?": "ماذا يعني الرمز Gy في العلاج بالأشعة؟",
    "Gy est l'abréviation de Gray, l'unité de la dose de rayons absorbée par les tissus. Un Gray correspond à un joule "
    "absorbé par kilogramme.":
        "الرمز Gy اختصار لكلمة الغراي، وهي وحدة قياس جرعة الأشعة التي تمتصها الأنسجة. وغراي واحد يعادل جولًا واحدًا ممتصًّا "
        "لكل كيلوغرام.",
    "Que signifie 50 Gy en 25 séances ?": "ماذا تعني عبارة 50 غراي في 25 جلسة؟",
    "La dose totale de 50 Gray est répartie en 25 séances de 2 Gray, le plus souvent une par jour du lundi au vendredi, "
    "soit 5 semaines de traitement.":
        "تُوزَّع الجرعة الإجمالية البالغة 50 غراي على 25 جلسة من 2 غراي، غالبًا جلسة واحدة في اليوم من الاثنين إلى "
        "الجمعة، أي 5 أسابيع من العلاج.",
    "Répartir la dose permet aux cellules saines de se réparer entre deux séances, mieux que les cellules cancéreuses. La "
    "régularité est importante pour l'efficacité du traitement.":
        "توزيع الجرعة يسمح للخلايا السليمة بإصلاح نفسها بين جلستين، بشكل أفضل من الخلايا السرطانية. والمواظبة مهمة "
        "لفعالية العلاج.",
    "Elle n'est pas perdue : elle est en général rattrapée, par exemple ajoutée à la fin du traitement. Prévenez l'équipe "
    "dès que possible.":
        "لا تضيع: فهي تُستدرك عادة، بإضافتها مثلًا في نهاية العلاج. أخبر الفريق في أقرب وقت ممكن.",
    "Un complément de dose donné sur une zone plus petite, là où se trouvait la tumeur. Pour le col de l'utérus, il est "
    "donné par curiethérapie.":
        "تكملة للجرعة تُعطى على منطقة أصغر، حيث كان الورم. وبالنسبة لعنق الرحم، تُعطى بالعلاج الإشعاعي الموضعي.",
    "Non, quand le schéma est validé. De grands essais ont montré que les traitements plus courts sont aussi efficaces et "
    "aussi bien tolérés dans plusieurs cancers, dont ceux du sein et de la prostate.":
        "لا، عندما يكون البروتوكول معتمدًا. فقد أظهرت دراسات كبرى أن العلاجات الأقصر فعّالة وتُتحمَّل جيدًا بالقدر نفسه "
        "في عدة سرطانات، منها سرطان الثدي والبروستاتا.",
    # lexique
    "Gray (Gy)": "الغراي (Gy)",
    "unité de dose de rayons absorbée : un joule par kilogramme": "وحدة جرعة الأشعة الممتصة: جول واحد لكل كيلوغرام",
    "Fraction": "الجزء",
    "une séance de radiothérapie, avec sa dose": "جلسة علاج بالأشعة، مع جرعتها",
    "Fractionnement": "التجزئة",
    "répartition de la dose totale en plusieurs séances": "توزيع الجرعة الإجمالية على عدة جلسات",
    "schéma avec moins de séances, chacune à dose un peu plus élevée": "بروتوكول بجلسات أقل، كل منها بجرعة أعلى قليلًا",
    "Boost": "الجرعة الإضافية",
    "complément de dose sur la zone la plus à risque": "تكملة للجرعة على المنطقة الأكثر عرضة للخطر",
    "Physicien médical": "الفيزيائي الطبي",
    "spécialiste qui calcule et vérifie le plan de dose avec le médecin": "مختص يحسب خطة الجرعة ويتحقق منها مع الطبيب",
    # navigation
    "Effets secondaires": "الآثار الجانبية",
    "Prise en charge": "التكفّل",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie("العلاج بالأشعة الخارجية المجزّأ",
                                              ["جرعة العلاج بالأشعة", "تقليص عدد الجلسات", "الجرعة الإضافية"])})
