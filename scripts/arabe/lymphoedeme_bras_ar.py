#!/usr/bin/env python3
"""Page arabe « Lymphœdème du bras après un cancer du sein » (ar/lymphoedeme-bras-cancer-sein-casablanca.html).
Adressée aux patientes (féminin), comme les pages du cancer du sein.

Usage : python3 scripts/arabe/lymphoedeme_bras_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, maladie, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "lymphoedeme-bras-cancer-sein-casablanca"
DATE = "2026-12-10"
NOM = "الوذمة اللمفية في الذراع"
TITRE = f"{NOM} بعد سرطان الثدي: العلامات والعلاج"
DESCRIPTION = (f"{NOM} بعد سرطان الثدي: من هي الأكثر عرضة، والعلامات الأولى، والتصريف والضمادات والكُمّ الضاغط، "
               "والرياضة، والعادات اليومية، وعلامات الإنذار.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Lymphœdème du '
     "bras</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Lymphœdème du bras après un cancer du sein : reconnaître, traiter, prévenir</h1>',
     f'<h1 class="pg-h1">{NOM} بعد سرطان الثدي: التعرّف عليها، وعلاجها، والوقاية منها</h1>'),
    ('<p class="pg-lead"><strong>Votre bras paraît plus lourd ou plus gonflé depuis votre traitement ?</strong> Il peut '
     "s'agir d'un lymphœdème, une complication possible de la chirurgie ou de la radiothérapie des ganglions de l'aisselle. "
     "Pris tôt, il se traite bien. Voici comment le reconnaître, le soigner et protéger votre bras au quotidien.</p>",
     '<p class="pg-lead"><strong>هل أصبحت ذراعك أثقل أو أكثر انتفاخًا منذ علاجك؟</strong> قد يتعلق الأمر بوذمة لمفية، '
     "وهي مضاعفة محتملة للجراحة أو للعلاج بالأشعة على عقد الإبط اللمفاوية. وإذا اكتُشفت مبكرًا، فإن علاجها يعطي نتائج "
     "جيدة. إليك كيف تتعرّفين عليها، وكيف تعالجينها، وكيف تحمين ذراعك في حياتك اليومية.</p>"),
    ('alt="Pose d\'un bandage de compression sur le bras pour traiter un lymphœdème"',
     'alt="وضع ضمادة ضاغطة على الذراع لعلاج الوذمة اللمفية"'),
    # l'essentiel
    ("<li><strong>Le lymphœdème</strong> est un gonflement du bras dû à une mauvaise circulation de la lymphe, après un "
     "traitement des ganglions de l'aisselle.</li>",
     "<li><strong>الوذمة اللمفية</strong> انتفاخ في الذراع سببه ضعف دوران اللمف، بعد علاج العقد اللمفاوية في "
     "الإبط.</li>"),
    ("<li><strong>Il touche environ une femme sur cinq</strong> après un cancer du sein, beaucoup moins souvent après un "
     "ganglion sentinelle qu'après un curage de l'aisselle.</li>",
     "<li><strong>تصيب امرأة واحدة تقريبًا من كل خمس</strong> بعد سرطان الثدي، وهي أقل بكثير بعد خزعة العقدة الحارسة "
     "منها بعد التجريف الإبطي.</li>"),
    ("<li><strong>Les premiers signes</strong> : bras lourd ou tendu, bague ou manche qui serre, main ou avant-bras "
     "gonflé.</li>",
     "<li><strong>العلامات الأولى</strong>: ذراع ثقيلة أو مشدودة، أو خاتم أو كُمّ يضيق، أو انتفاخ في اليد أو "
     "الساعد.</li>"),
    ("<li><strong>Le traitement</strong> associe drainage, bandages, manchon de compression, exercices et soins de la "
     "peau. Plus il commence tôt, mieux il marche.</li>",
     "<li><strong>العلاج</strong> يجمع بين التصريف اللمفي، والضمادات، والكُمّ الضاغط، والتمارين، والعناية بالجلد. "
     "وكلما بدأ مبكرًا، كانت نتيجته أفضل.</li>"),
    ("<li><strong>Un bras rouge, chaud et douloureux</strong>, avec ou sans fièvre, doit faire consulter le jour même.</li>",
     "<li><strong>ذراع حمراء وساخنة ومؤلمة</strong>، مع حمى أو دونها، تستدعي استشارة الطبيب في اليوم نفسه.</li>"),
    # risque
    ("<li><strong>Le curage de l'aisselle</strong> : le risque est environ quatre fois plus élevé qu'après la seule "
     "biopsie du ganglion sentinelle (environ 20 % contre 6 %).</li>",
     "<li><strong>التجريف الإبطي</strong>: يكون الخطر أعلى بنحو أربع مرات منه بعد خزعة العقدة الحارسة وحدها (نحو 20 % "
     "مقابل 6 %).</li>"),
    ("<li><strong>Un nombre important de ganglions retirés</strong>, et la mastectomie.</li>",
     "<li><strong>استئصال عدد كبير من العقد اللمفاوية</strong>، واستئصال الثدي.</li>"),
    ("<li><strong>Le surpoids</strong> : c'est l'un des facteurs les mieux démontrés, et l'un des seuls sur lesquels on "
     "peut agir.</li>",
     "<li><strong>زيادة الوزن</strong>: وهي من أكثر العوامل ثبوتًا، ومن العوامل القليلة التي يمكن التأثير فيها.</li>"),
    ("<li><strong>La radiothérapie des ganglions</strong> (aisselle, creux au-dessus de la clavicule), surtout quand elle "
     "s'ajoute à un curage. Voir <a href=\"radiotherapie-apres-chirurgie-casablanca\">la radiothérapie après la "
     "chirurgie</a>.</li>",
     "<li><strong>العلاج بالأشعة على العقد اللمفاوية</strong> (الإبط، والحفرة فوق الترقوة)، خاصة عندما يُضاف إلى "
     'التجريف. اطّلعي على <a href="radiotherapie-apres-chirurgie-casablanca">العلاج بالأشعة بعد '
     "الجراحة</a>.</li>"),
    ("<li><strong>Une infection du bras</strong> du côté opéré.</li>",
     "<li><strong>عدوى في الذراع</strong> في الجهة التي أُجريت فيها الجراحة.</li>"),
    # traitement
    ("<p>Le traitement de référence s'appelle la <strong>physiothérapie décongestive</strong>. Il se fait en deux temps "
     ":</p>",
     "<p>يُسمّى العلاج المرجعي <strong>العلاج الطبيعي المزيل للاحتقان</strong>. ويتم على مرحلتين:</p>"),
    ("<li><strong>Une phase intensive</strong> de quelques semaines, avec un kinésithérapeute formé : drainage lymphatique "
     "manuel (massage doux qui guide la lymphe), puis bandages de compression en plusieurs couches, gardés entre les "
     "séances, et exercices du bras.</li>",
     "<li><strong>مرحلة مكثفة</strong> تدوم بضعة أسابيع، مع أخصائي علاج طبيعي مُكوَّن في هذا المجال: تصريف لمفي يدوي "
     "(تدليك لطيف يوجّه اللمف)، ثم ضمادات ضاغطة من عدة طبقات تبقى بين الجلسات، وتمارين للذراع.</li>"),
    ("<li><strong>Une phase d'entretien</strong>, pour garder le résultat : un manchon de compression fait sur mesure, "
     "porté dans la journée, des exercices réguliers et des soins de la peau. Le manchon est renouvelé quand il perd sa "
     "tension.</li>",
     "<li><strong>مرحلة المحافظة</strong>، للحفاظ على النتيجة: كُمّ ضاغط مصنوع على المقاس يُلبس خلال النهار، "
     "وتمارين منتظمة، وعناية بالجلد. ويُجدَّد الكُمّ عندما يفقد قوة ضغطه.</li>"),
    # quotidien
    ("<li><strong>Bougez</strong> : la marche, la natation et le renforcement musculaire progressif sont bénéfiques. Une "
     "étude a montré que la musculation reprise doucement, avec un manchon, n'aggravait pas le lymphœdème et réduisait "
     "même les poussées.</li>",
     "<li><strong>تحرّكي</strong>: المشي، والسباحة، وتقوية العضلات التدريجية مفيدة. وقد أظهرت دراسة أن استئناف تمارين القوة "
     "تدريجيًا، مع ارتداء الكُمّ، لا يزيد الوذمة اللمفية سوءًا، بل يقلّل من نوباتها.</li>"),
    ("<li><strong>Prenez soin de la peau</strong> : hydratez-la chaque jour, mettez des gants pour le jardinage et la "
     "vaisselle, désinfectez toute coupure, piqûre ou griffure.</li>",
     "<li><strong>اعتني بجلدك</strong>: رطّبيه كل يوم، والبسي القفازات عند البستنة وغسل الأواني، وطهّري كل جرح أو وخز "
     "أو خدش.</li>"),
    ("<li><strong>Prises de sang et tension</strong> : par prudence, utilisez l'autre bras quand c'est possible.</li>",
     "<li><strong>تحاليل الدم وقياس الضغط</strong>: من باب الحيطة، استعملي الذراع الأخرى كلما أمكن.</li>"),
    ("<li><strong>Chaleur</strong> : le hammam très chaud ou prolongé peut faire gonfler le bras chez certaines patientes ; "
     "limitez sa durée et observez votre bras.</li>",
     "<li><strong>الحرارة</strong>: الحمّام التقليدي الشديد الحرارة أو الطويل قد يزيد انتفاخ الذراع لدى بعض المريضات؛ قلّلي "
     "مدّته وراقبي ذراعك.</li>"),
    ("<li><strong>Voyages en avion</strong> : si vous avez déjà un lymphœdème, portez votre manchon pendant le vol.</li>",
     "<li><strong>السفر بالطائرة</strong>: إذا كانت لديك وذمة لمفية، فالبسي الكُمّ أثناء الرحلة.</li>"),
    # alerte
    ("<li><strong>Un bras rouge, chaud, douloureux, avec ou sans fièvre</strong> : c'est souvent une infection de la peau "
     "(érysipèle), plus fréquente sur un bras qui a un lymphœdème. Elle se soigne par antibiotiques : consultez le jour "
     "même.</li>",
     "<li><strong>ذراع حمراء وساخنة ومؤلمة، مع حمى أو دونها</strong>: غالبًا ما تكون عدوى جلدية (الحُمرة)، وهي أكثر "
     "شيوعًا في الذراع المصابة بالوذمة اللمفية. وتُعالَج بالمضادات الحيوية: استشيري الطبيب في اليوم نفسه.</li>"),
    ("<li><strong>Un gonflement qui apparaît brutalement</strong>, surtout avec une douleur : il doit être examiné "
     "rapidement, pour rechercher une autre cause.</li>",
     "<li><strong>انتفاخ يظهر فجأة</strong>، خاصة مع ألم: يجب فحصه بسرعة للبحث عن سبب آخر.</li>"),
    ("<li><strong>Un gonflement qui augmente malgré le traitement</strong>, ou une gêne pour bouger l'épaule.</li>",
     "<li><strong>انتفاخ يزداد رغم العلاج</strong>، أو صعوبة في تحريك الكتف.</li>"),
    ('<p>Voir aussi <a href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la '
     "radiothérapie</a>.</p>",
     '<p>اطّلعي أيضًا على <a href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج '
     "بالأشعة</a>.</p>"),
    # prise en charge
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Lors du suivi après le "
     "traitement d'un cancer du sein, elle examine votre bras, recherche les premiers signes de lymphœdème et vous oriente "
     "vers un kinésithérapeute formé au drainage lymphatique, en lien avec votre chirurgien.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. خلال المتابعة "
     "بعد علاج سرطان الثدي، تفحص ذراعك، وتبحث عن العلامات الأولى للوذمة اللمفية، وتوجّهك إلى أخصائي علاج طبيعي مُكوَّن "
     "في التصريف اللمفي، بتنسيق مع جرّاحك.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital "
     "Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>À apporter :</strong> le compte rendu opératoire (nombre de ganglions retirés), le compte rendu de "
     "radiothérapie et, si vous en avez, les mesures de vos bras faites par le kinésithérapeute.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقرير العملية الجراحية (عدد العقد المستأصلة)، وتقرير العلاج بالأشعة، وقياسات "
     "ذراعيك التي أجراها أخصائي العلاج الطبيعي إن وُجدت.</li>"),
    # titres avec césure protégée
    ('<h2 id="definition"><span class=nw>Qu\'est-ce</span> que le lymphœdème du bras ?</h2>',
     '<h2 id="definition">ما هي الوذمة اللمفية في الذراع؟</h2>'),
    ('<h2 id="traitement">Comment <span class=nw>traite-t-on</span> un lymphœdème ?</h2>',
     '<h2 id="traitement">كيف تُعالَج الوذمة اللمفية؟</h2>'),
    # questions fréquentes
    ("<summary><span class=q>Le lymphœdème du bras <span class=nw>peut-il</span> guérir ?</span></summary>",
     "<summary>هل يمكن الشفاء من الوذمة اللمفية في الذراع؟</summary>"),
    ("<summary><span class=q>Combien de temps après l'opération <span class=nw>peut-il</span> apparaître "
     "?</span></summary>",
     "<summary>بعد كم من الوقت من العملية يمكن أن تظهر؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> faire du sport et porter des charges avec ce bras "
     "?</span></summary>",
     "<summary>هل يمكنني ممارسة الرياضة وحمل الأثقال بهذه الذراع؟</summary>"),
    ("<summary><span class=q>Le drainage lymphatique <span class=nw>suffit-il</span> ?</span></summary>",
     "<summary>هل يكفي التصريف اللمفي؟</summary>"),
    ("<summary><span class=q>Le hammam <span class=nw>est-il</span> interdit ?</span></summary>",
     "<summary>هل الحمّام التقليدي ممنوع؟</summary>"),
    ("<summary><span class=q>Un lymphœdème <span class=nw>est-il</span> le signe que le cancer revient ?</span></summary>",
     "<summary>هل الوذمة اللمفية علامة على عودة السرطان؟</summary>"),
    # sources
    ("<li><strong>DiSipio T et al. — Incidence of unilateral arm lymphoedema after breast cancer: a systematic review and "
     "meta-analysis (Lancet Oncology, 2013).</strong> Ce qui change pour vous : environ une femme sur cinq développe un "
     "lymphœdème, quatre fois plus souvent après un curage qu'après un ganglion sentinelle ; le surpoids augmente le "
     "risque.</li>",
     "<li><strong>ديسيبيو وآخرون (<span class=nw><bdi>DiSipio T et al.</bdi></span>): معدل الإصابة بالوذمة اللمفية في "
     "ذراع واحدة بعد سرطان الثدي، مراجعة منهجية وتحليل تجميعي، مجلة لانسيت للأورام (2013).</strong> ما الذي تغيّره "
     "بالنسبة لك: تصاب امرأة تقريبًا من كل خمس بالوذمة اللمفية، وهي أكثر بأربع مرات بعد التجريف منها بعد خزعة العقدة "
     "الحارسة؛ وزيادة الوزن ترفع الخطر.</li>"),
    ("<li><strong>ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 1: Definitions, "
     "Assessments, Education (2017).</strong> Ce qui change pour vous : recommande de mesurer les bras et de rechercher les "
     "premiers signes pour traiter tôt.</li>",
     "<li><strong>الجمعية الأمريكية لجرّاحي الثدي (<span class=nw><bdi>ASBrS</bdi></span>): تشخيص الوذمة اللمفية المرتبطة "
     "بسرطان الثدي والوقاية منها وعلاجها، الجزء الأول: التعاريف والتقييم والتثقيف (2017).</strong> ما الذي تغيّره "
     "بالنسبة لك: توصي بقياس الذراعين والبحث عن العلامات الأولى للعلاج مبكرًا.</li>"),
    ("<li><strong>ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 2: Preventive and "
     "Therapeutic Options (2017).</strong> Ce qui change pour vous : décrit le traitement : physiothérapie décongestive, "
     "compression, soins de la peau, chirurgie dans certains cas.</li>",
     "<li><strong>الجمعية الأمريكية لجرّاحي الثدي (<span class=nw><bdi>ASBrS</bdi></span>): تشخيص الوذمة اللمفية المرتبطة "
     "بسرطان الثدي والوقاية منها وعلاجها، الجزء الثاني: خيارات الوقاية والعلاج (2017).</strong> ما الذي تغيّره بالنسبة "
     "لك: تصف العلاج: العلاج الطبيعي المزيل للاحتقان، والضغط، والعناية بالجلد، والجراحة في بعض الحالات.</li>"),
    ("<li><strong>Schmitz KH et al. — Weight lifting in women with breast-cancer-related lymphedema (New England Journal "
     "of Medicine, 2009).</strong> Ce qui change pour vous : la musculation progressive n'aggrave pas le lymphœdème et "
     "réduit les poussées : vous pouvez rester active.</li>",
     "<li><strong>شميتز وآخرون (<span class=nw><bdi>Schmitz KH et al.</bdi></span>): رفع الأثقال لدى النساء المصابات "
     "بالوذمة اللمفية المرتبطة بسرطان الثدي، مجلة نيو إنجلاند الطبية (2009).</strong> ما الذي تغيّره بالنسبة لك: تمارين "
     "القوة التدريجية لا تزيد الوذمة اللمفية سوءًا وتقلّل من نوباتها: يمكنك أن تبقي نشيطة.</li>"),
]

D = {
    "Qu'est-ce que c'est ?": "ما هي؟",
    "Qui est à risque ?": "من هي الأكثر عرضة؟",
    "Les premiers signes": "العلامات الأولى",
    "Le traitement": "العلاج",
    "Quand consulter vite ?": "متى تستشيرين بسرعة؟",
    "La lymphe est un liquide qui circule dans de petits vaisseaux et passe par les ganglions. Ceux de l'aisselle drainent "
    "le bras et une partie du sein. Quand ces ganglions sont retirés (curage) ou traités par radiothérapie, la lymphe peut "
    "moins bien s'évacuer : elle s'accumule et le bras gonfle. Le gonflement peut toucher la main, l'avant-bras, le bras "
    "entier, parfois le sein ou le côté du thorax.":
        "اللمف سائل يجري في أوعية صغيرة ويمرّ عبر العقد اللمفاوية. وعقد الإبط تصرّف لمف الذراع وجزء من الثدي. وعندما "
        "تُستأصل هذه العقد (التجريف) أو تُعالَج بالأشعة، قد يصعب تصريف اللمف: فيتراكم وتنتفخ الذراع. وقد يشمل الانتفاخ "
        "اليد، أو الساعد، أو الذراع كلها، وأحيانًا الثدي أو جانب الصدر.",
    "Il peut apparaître quelques semaines après le traitement, mais aussi des mois ou des années plus tard ; le risque est "
    "le plus élevé pendant les deux premières années.":
        "قد تظهر بعد بضعة أسابيع من العلاج، وقد تظهر أيضًا بعد أشهر أو سنوات؛ ويكون الخطر في أعلى مستوياته خلال "
        "السنتين الأوليين.",
    "Qui est le plus à risque ?": "من هي الأكثر عرضة للخطر؟",
    "La radiothérapie du sein seul, sans les ganglions, expose peu à ce risque.":
        "أما العلاج بالأشعة على الثدي وحده، دون العقد اللمفاوية، فلا يعرّض كثيرًا لهذا الخطر.",
    "Les premiers signes à surveiller": "العلامات الأولى التي يجب مراقبتها",
    "une sensation de lourdeur, de tension ou de fatigue dans le bras ;": "إحساس بالثقل أو الشد أو التعب في الذراع؛",
    "une bague, une montre ou une manche qui serre plus que d'habitude ;": "خاتم أو ساعة أو كُمّ يضيق أكثر من المعتاد؛",
    "un gonflement de la main, des doigts ou de l'avant-bras, plus marqué le soir ou par temps chaud ;":
        "انتفاخ في اليد أو الأصابع أو الساعد، يزداد في المساء أو في الطقس الحار؛",
    "une peau qui paraît plus épaisse, ou un pli du coude moins visible.": "جلد يبدو أكثر سُمكًا، أو ثنية مرفق أقل وضوحًا.",
    "Comparez régulièrement vos deux bras. Au moindre doute, signalez-le : une simple mesure du tour du bras à plusieurs "
    "niveaux permet de suivre l'évolution. Un lymphœdème traité au début régresse beaucoup mieux qu'un lymphœdème installé "
    "depuis longtemps.":
        "قارني ذراعيك بانتظام. وعند أدنى شك، أخبري طبيبك: فقياس بسيط لمحيط الذراع في عدة مستويات يسمح بمتابعة التطور. "
        "والوذمة اللمفية التي تُعالَج في بدايتها تتراجع أفضل بكثير من وذمة مستقرة منذ مدة طويلة.",
    "Le drainage seul ne suffit pas : c'est la compression qui maintient le bras dégonflé. Les diurétiques ne traitent pas "
    "le lymphœdème. Garder un poids stable aide aussi. Quand le lymphœdème résiste malgré un traitement bien suivi, "
    "certaines techniques chirurgicales peuvent être discutées dans des centres spécialisés.":
        "التصريف وحده لا يكفي: فالضغط هو الذي يُبقي الذراع غير منتفخة. ومدرّات البول لا تعالج الوذمة اللمفية. كما يساعد "
        "الحفاظ على وزن مستقر. وعندما تقاوم الوذمة اللمفية رغم علاج متّبع جيدًا، يمكن مناقشة بعض التقنيات الجراحية في "
        "مراكز متخصصة.",
    "Protéger son bras au quotidien": "حماية الذراع في الحياة اليومية",
    "Quand consulter rapidement ?": "متى تستشيرين الطبيب بسرعة؟",
    "Votre bras a changé depuis votre traitement ?": "هل تغيّرت ذراعك منذ علاجك؟",
    # questions fréquentes
    "Il ne disparaît pas toujours complètement, mais pris tôt, il régresse souvent nettement et se contrôle bien avec la "
    "compression, les exercices et les soins de la peau.":
        "لا تختفي دائمًا بشكل كامل، لكن إذا اكتُشفت مبكرًا، فإنها تتراجع غالبًا بشكل واضح ويمكن التحكم فيها جيدًا "
        "بالضغط والتمارين والعناية بالجلد.",
    "Le plus souvent dans les deux premières années, mais il peut survenir plus tard. Signalez tout gonflement nouveau, "
    "même des années après.":
        "غالبًا خلال السنتين الأوليين، لكنها قد تظهر لاحقًا. أخبري طبيبك بأي انتفاخ جديد، حتى بعد سنوات.",
    "Oui, en reprenant progressivement. Le renforcement musculaire progressif, avec un manchon si vous avez un "
    "lymphœdème, n'aggrave pas le gonflement et améliore la force.":
        "نعم، مع الاستئناف التدريجي. فتقوية العضلات التدريجية، مع ارتداء الكُمّ إذا كانت لديك وذمة لمفية، لا تزيد "
        "الانتفاخ وتحسّن القوة.",
    "Non. Il est associé aux bandages, puis au manchon de compression : c'est la compression qui garde le bras dégonflé.":
        "لا. فهو يُقرَن بالضمادات، ثم بالكُمّ الضاغط: فالضغط هو الذي يُبقي الذراع غير منتفخة.",
    "Pas forcément. La chaleur intense et prolongée peut faire gonfler le bras chez certaines patientes : limitez la durée "
    "et arrêtez si le bras gonfle.":
        "ليس بالضرورة. فالحرارة الشديدة والطويلة قد تزيد انتفاخ الذراع لدى بعض المريضات: قلّلي المدة وتوقفي إذا "
        "انتفخت الذراع.",
    "Le plus souvent non : il est lié aux traitements. Mais un gonflement qui apparaît brutalement doit être examiné "
    "rapidement par votre médecin.":
        "غالبًا لا: فهي مرتبطة بالعلاجات. لكن الانتفاخ الذي يظهر فجأة يجب أن يفحصه طبيبك بسرعة.",
    # lexique
    "Lymphe": "اللمف",
    "liquide clair qui circule dans les vaisseaux lymphatiques et passe par les ganglions":
        "سائل صافٍ يجري في الأوعية اللمفية ويمرّ عبر العقد اللمفاوية",
    "Curage axillaire": "التجريف الإبطي",
    "opération qui retire plusieurs ganglions de l'aisselle": "عملية تستأصل عدة عقد لمفاوية من الإبط",
    "Ganglion sentinelle": "العقدة الحارسة",
    "premier ganglion qui draine la tumeur, retiré seul pour vérifier s'il est atteint":
        "أول عقدة لمفاوية تصرّف الورم، تُستأصل وحدها للتحقق من إصابتها",
    "Drainage lymphatique manuel": "التصريف اللمفي اليدوي",
    "massage doux qui aide la lymphe à s'évacuer": "تدليك لطيف يساعد على تصريف اللمف",
    "Manchon de compression": "الكُمّ الضاغط",
    "vêtement élastique fait sur mesure qui comprime le bras et empêche le gonflement":
        "لباس مطاطي مصنوع على المقاس يضغط على الذراع ويمنع الانتفاخ",
    "Érysipèle": "الحُمرة",
    "infection de la peau qui rend le membre rouge, chaud et douloureux": "عدوى جلدية تجعل الطرف أحمر وساخنًا ومؤلمًا",
    # précédent / suivant, pages liées
    "Ramadan et traitement du cancer": "رمضان وعلاج السرطان",
    "Après une radiothérapie": "ما بعد العلاج بالأشعة",
    "Cancer du sein": "سرطان الثدي",
    "Radiothérapie après chirurgie": "العلاج بالأشعة بعد الجراحة",
    "Gérer la fatigue": "التعامل مع التعب",
    "Guides patients": "أدلة المرضى",
    "Article": "مقال",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الوذمة اللمفية بعد سرطان الثدي", "انتفاخ الذراع بعد سرطان الثدي"], anatomie="الطرف العلوي",
             riskFactor=["التجريف الإبطي", "العلاج بالأشعة على العقد اللمفاوية", "زيادة الوزن"],
             signOrSymptom=["انتفاخ الذراع", "ثقل الذراع"],
             possibleTreatment=["العلاج الطبيعي المزيل للاحتقان", "التصريف اللمفي اليدوي", "الكُمّ الضاغط"])})
