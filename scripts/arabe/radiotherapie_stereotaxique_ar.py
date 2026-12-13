#!/usr/bin/env python3
"""Page arabe « Radiothérapie stéréotaxique (SBRT) » (ar/radiotherapie-stereotaxique-sbrt-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_stereotaxique_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-stereotaxique-sbrt-casablanca"
DATE = "2026-12-13"
TITRE = "العلاج بالأشعة التجسيمي (SBRT) بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = ("العلاج بالأشعة التجسيمي (SBRT) بالدار البيضاء: علاج دقيق جدًا في بضع جلسات للأورام الصغيرة "
               "والنقائل. د. غيثة بنتهيلة.")
LEAD = ("<strong>العلاج بالأشعة التجسيمي (SBRT)</strong> علاج بالأشعة بالغ الدقة يوجّه جرعة عالية إلى ورم صغير أو "
        "نقيلة، في جلسة واحدة إلى 5 جلسات، مع حماية الأنسجة السليمة المجاورة.")
FIG = "د. غيثة بنتهيلة تراقب جلسة علاج بالأشعة التجسيمي من غرفة التحكم"

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Radiothérapie stéréotaxique (SBRT)</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج بالأشعة التجسيمي (SBRT)</nav>'),
    ('<h1 class="pg-h1">SBRT (radiothérapie stéréotaxique) à Casablanca : définition, indications et parcours</h1>',
     '<h1 class="pg-h1">العلاج بالأشعة التجسيمي (SBRT) بالدار البيضاء: التعريف، ودواعي العلاج، والمسار '
     'العلاجي</h1>'),
    ('<p class="pg-lead">La <strong>SBRT</strong>, ou radiothérapie stéréotaxique, délivre une dose élevée et très précise '
     "sur une petite tumeur ou une métastase, en 1 à 5 séances, en épargnant les tissus sains voisins.</p>",
     f'<p class="pg-lead">{LEAD}</p>'),
    ('alt="Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande"',
     f'alt="{FIG}"'),
    ("<figcaption>Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de "
     "commande.</figcaption>", f"<figcaption>{FIG}.</figcaption>"),
    ("<strong>Est-ce bien toléré ?</strong>", "<strong>هل يُتحمَّل جيدًا؟</strong>"),
    ("<p><strong>SBRT</strong> est l'abréviation anglaise de <em lang=en>Stereotactic Body Radiation Therapy</em> : la "
     "radiothérapie stéréotaxique du corps, appelée aussi SABR (<em lang=en>Stereotactic Ablative Radiotherapy</em>). Pour le "
     "cerveau, on parle de radiochirurgie (SRS), le plus souvent en une seule séance.</p>"
     "<p>Le principe est toujours le même : de nombreux faisceaux de rayons convergent vers la tumeur, depuis différents "
     "angles. Au centre, la dose est très élevée ; autour, elle diminue très vite, ce qui protège les organes voisins.</p>",
     "<p><strong>SBRT</strong> اختصار إنجليزي يعني «العلاج بالأشعة التجسيمي للجسم»، ويُسمّى أيضًا SABR. أما "
     "بالنسبة للدماغ، فيُتحدَّث عن الجراحة الإشعاعية (SRS)، وتتم في أغلب الأحيان في جلسة واحدة.</p>"
     "<p>والمبدأ واحد دائمًا: تتجمّع حزم عديدة من الأشعة نحو الورم، من زوايا مختلفة. في المركز تكون الجرعة عالية "
     "جدًا، وحوله تنخفض بسرعة كبيرة، مما يحمي الأعضاء المجاورة.</p>"),
    # tableau SBRT / radiothérapie classique
    ('<h3>SBRT ou radiothérapie classique : ce qui change</h3><div class="tbl-wrap"><table class="empile"><thead><tr>'
     "<th></th><th>Radiothérapie classique</th><th>SBRT</th></tr></thead><tbody>"
     '<tr><td data-label="">Dose par séance</td><td data-label="Radiothérapie classique">Environ 2 Gy</td>'
     '<td data-label="SBRT">Bien plus élevée, souvent entre 6 et 20 Gy</td></tr>'
     '<tr><td data-label="">Nombre de séances</td><td data-label="Radiothérapie classique">Souvent 15 à 35, sur 3 à 7 '
     'semaines</td><td data-label="SBRT">1 à 5, sur une à deux semaines</td></tr>'
     '<tr><td data-label="">Zone traitée</td><td data-label="Radiothérapie classique">La tumeur, et parfois les ganglions '
     'voisins</td><td data-label="SBRT">Une petite cible bien délimitée</td></tr>'
     "</tbody></table></div>"
     '<p>Pour comprendre ces chiffres : <a href="dose-radiotherapie-gray-seances">la dose en gray et le nombre de '
     "séances</a>.</p>",
     '<h3>العلاج التجسيمي (SBRT) أم العلاج بالأشعة التقليدي: ما الذي يتغيّر؟</h3><div class="tbl-wrap"><table '
     'class="empile"><thead><tr><th></th><th>العلاج بالأشعة التقليدي</th><th>العلاج التجسيمي (SBRT)</th></tr></thead>'
     '<tbody><tr><td data-label="">الجرعة في كل جلسة</td><td data-label="العلاج بالأشعة التقليدي">نحو 2 غراي</td>'
     '<td data-label="العلاج التجسيمي (SBRT)">أعلى بكثير، غالبًا بين 6 و20 غراي</td></tr>'
     '<tr><td data-label="">عدد الجلسات</td><td data-label="العلاج بالأشعة التقليدي">غالبًا من 15 إلى 35 جلسة، على '
     'مدى 3 إلى 7 أسابيع</td><td data-label="العلاج التجسيمي (SBRT)">من 1 إلى 5 جلسات، على مدى أسبوع إلى أسبوعين</td>'
     '</tr><tr><td data-label="">المنطقة المعالَجة</td><td data-label="العلاج بالأشعة التقليدي">الورم، وأحيانًا العقد '
     'اللمفاوية المجاورة</td><td data-label="العلاج التجسيمي (SBRT)">هدف صغير ومحدَّد بوضوح</td></tr>'
     "</tbody></table></div>"
     '<p>لفهم هذه الأرقام: <a href="dose-radiotherapie-gray-seances">الجرعة بالغراي وعدد الجلسات</a>.</p>'),
    ("<p>Cette précision repose sur une contention sur mesure, une planification minutieuse et une image de contrôle avant "
     'chaque séance (<a href="radiotherapie-igrt-casablanca">IGRT</a>). Pour les tumeurs qui bougent avec la respiration, '
     "comme dans le poumon ou le foie, ce mouvement est pris en compte.</p>",
     "<p>وتعتمد هذه الدقة على تثبيت مصمَّم على المقاس، وتخطيط دقيق، وصورة مراقبة قبل كل جلسة (<a "
     'href="radiotherapie-igrt-casablanca">العلاج الموجَّه بالصور</a>). وبالنسبة للأورام التي تتحرك مع التنفس، كما في '
     "الرئة أو الكبد، تؤخذ هذه الحركة بعين الاعتبار.</p>"),
    ('data-label="Situation"', 'data-label="الحالة"'),
    ('<td data-label="Exemples"><a href="cancer-poumon-nsclc-casablanca">Poumon</a> à un stade précoce, <a '
     'href="cancer-foie-casablanca">foie</a>, <a href="cancer-rein-casablanca">rein</a></td>',
     '<td data-label="أمثلة"><a href="cancer-poumon-nsclc-casablanca">الرئة</a> في مرحلة مبكرة، و<a '
     'href="cancer-foie-casablanca">الكبد</a>، و<a href="cancer-rein-casablanca">الكلية</a></td>'),
    ('<td data-label="Exemples"><a href="meningiome-casablanca">Méningiome</a>, <a href="schwannome-casablanca">schwannome</a>'
     ', <a href="adenome-hypophyse-casablanca">adénome de l\'hypophyse</a></td>',
     '<td data-label="أمثلة"><a href="meningiome-casablanca">الورم السحائي</a>، و<a href="schwannome-casablanca">الورم '
     'الشفاني</a>، و<a href="adenome-hypophyse-casablanca">ورم الغدة النخامية الحميد</a></td>'),
    ("<p>Quand un cancer s'est étendu à un petit nombre d'endroits (on parle d'<a "
     'href="oligometastases-casablanca">oligométastases</a>), traiter chaque métastase par stéréotaxie peut permettre un '
     "contrôle durable de la maladie, en complément des traitements médicaux. Elle est aussi utilisée pour les <a "
     'href="metastases-cerebrales-casablanca">métastases cérébrales</a> et les <a '
     'href="metastases-vertebrales-casablanca">métastases de la colonne</a>, en protégeant le cerveau et la moelle '
     "épinière. Elle peut être répétée si une nouvelle métastase apparaît.</p>",
     "<p>عندما ينتشر السرطان إلى عدد قليل من المواضع (نتحدث عن <a href=\"oligometastases-casablanca\">النقائل القليلة</a>)، "
     "يمكن أن تسمح معالجة كل نقيلة بالعلاج التجسيمي بالسيطرة على المرض لمدة طويلة، إلى جانب العلاجات "
     "الدوائية. ويُستعمل أيضًا لعلاج <a href=\"metastases-cerebrales-casablanca\">النقائل الدماغية</a> و<a "
     "href=\"metastases-vertebrales-casablanca\">نقائل العمود الفقري</a>، مع حماية الدماغ والنخاع الشوكي. ويمكن تكراره "
     "إذا ظهرت نقيلة جديدة.</p>"),
    ("<li><strong>La consultation</strong> : le médecin vérifie que la stéréotaxie est adaptée à votre situation.</li>",
     "<li><strong>الاستشارة</strong>: يتحقق الطبيب من أن العلاج التجسيمي ملائم لحالتك.</li>"),
    ("<li><strong>La préparation</strong> : scanner dans la position de traitement, avec un masque ou un matelas sur mesure "
     "; parfois une IRM ou un TEP-scanner pour délimiter précisément la tumeur.</li>",
     "<li><strong>التحضير</strong>: فحص بالسكانير في وضعية العلاج، مع قناع أو فراش مصمَّم على المقاس؛ وأحيانًا تصوير "
     "بالرنين المغناطيسي أو بالتصوير المقطعي بالإصدار البوزيتروني لتحديد الورم بدقة.</li>"),
    ("<li><strong>La planification</strong> : quelques jours de calcul par le médecin et le physicien.</li>",
     "<li><strong>التخطيط</strong>: بضعة أيام من الحساب يقوم بها الطبيب والفيزيائي.</li>"),
    ("<li><strong>Les séances</strong> : en général 1 à 5, souvent un jour sur deux, de 20 à 45 minutes avec "
     "l'installation. Elles sont indolores.</li>",
     "<li><strong>الجلسات</strong>: عادة من 1 إلى 5، غالبًا يومًا بعد يوم، وتدوم من 20 إلى 45 دقيقة مع التهيئة. وهي غير "
     "مؤلمة.</li>"),
    ("<li><strong>Le suivi</strong> : une imagerie de contrôle quelques semaines à quelques mois plus tard.</li>",
     "<li><strong>المتابعة</strong>: تصوير للمراقبة بعد بضعة أسابيع إلى بضعة أشهر.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose l'indication de la "
     "radiothérapie stéréotaxique, définit avec le physicien la zone à traiter et les organes à protéger, et assure le "
     "suivi après le traitement.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تقرّر دواعي "
     "العلاج بالأشعة التجسيمي، وتحدّد مع الفيزيائي المنطقة المراد علاجها والأعضاء المراد حمايتها، وتتولى المتابعة بعد "
     "العلاج.</p>"),
    ("<li><strong>À apporter :</strong> imageries récentes (scanner, IRM, TEP-scanner sur CD ou clé USB), comptes-rendus "
     "du cancer et des traitements en cours.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات التصوير الحديثة (السكانير، والرنين المغناطيسي، والتصوير المقطعي "
     "بالإصدار البوزيتروني، على قرص مدمج أو مفتاح USB)، وتقارير السرطان والعلاجات الجارية.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la SBRT ?</span></summary>",
     "<summary>ما هو العلاج التجسيمي (SBRT)؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-ce</span> douloureux ?</span></summary>", "<summary>هل هو مؤلم؟</summary>"),
    ("<summary><span class=q>La stéréotaxie <span class=nw>peut-elle</span> remplacer la chirurgie ?</span></summary>",
     "<summary>هل يمكن أن يعوّض العلاج التجسيمي الجراحة؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> traiter plusieurs métastases ?</span></summary>",
     "<summary>هل يمكن علاج عدة نقائل؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل به؟</summary>"),
    # sources
    ("<li><strong>ESTRO — ACROP guidelines on stereotactic body radiotherapy (SBRT pulmonaire, hépatique, vertébrale, "
     "oligométastases).</strong> Ce qui change pour vous : cadrent les indications, contraintes dosimétriques et schémas "
     "par site.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO ACROP): إرشادات العلاج التجسيمي للجسم (الرئة، والكبد، "
     "والفقرات، والنقائل القليلة).</strong> ما الذي تغيّره بالنسبة لك: تؤطّر دواعي العلاج وحدود الجرعات وبروتوكولاته "
     "حسب الموضع.</li>"),
    ("<li><strong>ASTRO — Clinical Practice Guidelines on SBRT.</strong> Ce qui change pour vous : harmonisent les standards "
     "internationaux par localisation.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام بالأشعة (ASTRO): إرشادات الممارسة السريرية للعلاج التجسيمي.</strong> ما "
     "الذي تغيّره بالنسبة لك: توحّد المعايير الدولية حسب موضع السرطان.</li>"),
    ("<li><strong>NCCN — Cancer Guidelines (sections SBRT par cancer).</strong> Ce qui change pour vous : actualisent les "
     "indications validées et émergentes.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): الإرشادات (أقسام العلاج التجسيمي حسب نوع السرطان).</strong> ما "
     "الذي تغيّره بالنسبة لك: تحدّث دواعي العلاج المعتمدة والناشئة.</li>"),
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines (SRS cérébrale, schwannome).</strong> Ce qui "
     "change pour vous : cadrent les indications de SRS intracrânienne.</li>",
     "<li><strong>الجمعية الأوروبية لأورام الجهاز العصبي (EANO): الإرشادات (الجراحة الإشعاعية للدماغ، والورم "
     "الشفاني).</strong> ما الذي تغيّره بالنسبة لك: تؤطّر دواعي الجراحة الإشعاعية داخل الجمجمة.</li>"),
    ("<li><strong>EAU — Recommandations sur SBRT prostatique.</strong> Ce qui change pour vous : positionnent la SBRT comme "
     "option émergente pour la prostate.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): توصيات العلاج التجسيمي للبروستاتا.</strong> ما الذي "
     "تغيّره بالنسبة لك: تعتبر العلاج التجسيمي خيارًا ناشئًا لعلاج البروستاتا.</li>"),
    # précédent / suivant
    ('<span class="pnl">Suivant</span>IGRT</div>', '<span class="pnl">التالي</span>العلاج الموجَّه بالصور (IGRT)</div>'),
]

D = {
    # l'essentiel
    "Une radiothérapie de très haute précision qui délivre une dose élevée sur une petite tumeur, en quelques séances "
    "seulement.": "علاج بالأشعة بالغ الدقة يوجّه جرعة عالية إلى ورم صغير، في بضع جلسات فقط.",
    "Petites tumeurs du poumon, du foie, du rein ou de la prostate, métastases peu nombreuses (os, colonne, cerveau, poumon, "
    "foie), certaines tumeurs bénignes du cerveau.":
        "الأورام الصغيرة في الرئة أو الكبد أو الكلية أو البروستاتا، والنقائل القليلة العدد (العظام، والعمود الفقري، "
        "والدماغ، والرئة، والكبد)، وبعض الأورام الحميدة في الدماغ.",
    "1 à 5 séances en général, sans incision, sans anesthésie et sans hospitalisation.":
        "من 1 إلى 5 جلسات عادة، دون شق جراحي، ودون تخدير، ودون مبيت في المستشفى.",
    "Oui, le plus souvent, car les tissus sains voisins sont très bien épargnés.":
        "نعم في أغلب الأحيان، لأن الأنسجة السليمة المجاورة تبقى محمية جيدًا.",
    "Comme la radiothérapie classique, après accord préalable de votre caisse.":
        "مثل العلاج بالأشعة التقليدي، بعد موافقة مسبقة من صندوقك.",
    # comment, pour qui
    "SBRT : définition et fonctionnement": "العلاج التجسيمي (SBRT): التعريف وطريقة العمل",
    "Définition": "التعريف",
    "Pour qui": "لمن",
    "Pour qui ?": "لمن؟",
    "Situation": "الحالة",
    "Petite tumeur inopérable ou si vous préférez éviter la chirurgie":
        "ورم صغير لا يمكن استئصاله جراحيًا، أو إذا كنت تفضّل تجنّب الجراحة",
    "Cancer de la prostate localisé": "سرطان البروستاتا الموضعي",
    "Pour certains profils, en quelques séances au lieu de plusieurs semaines":
        "لبعض الحالات، في بضع جلسات بدل عدة أسابيع",
    "Métastases peu nombreuses": "النقائل القليلة العدد",
    "Os, colonne, cerveau, poumon, foie, ganglions": "العظام، والعمود الفقري، والدماغ، والرئة، والكبد، والعقد اللمفاوية",
    "Tumeurs bénignes du cerveau": "الأورام الحميدة في الدماغ",
    # métastases
    "Métastases": "النقائل",
    "Traiter des métastases par stéréotaxie": "علاج النقائل بالعلاج التجسيمي",
    # effets
    "Les effets secondaires": "الآثار الجانبية",
    "Ils sont le plus souvent légers et dépendent de la zone traitée : fatigue passagère, irritation locale, toux pour le "
    "poumon, douleur passagère pour un os. Les complications plus importantes sont rares grâce à la précision du traitement "
    "; elles vous sont expliquées avant de commencer.":
        "تكون في أغلب الأحيان خفيفة وتتوقف على المنطقة المعالَجة: تعب عابر، وتهيّج موضعي، وسعال بالنسبة للرئة، وألم "
        "عابر بالنسبة للعظم. أما المضاعفات الأكثر أهمية فهي نادرة بفضل دقة العلاج، وتُشرح لك قبل البدء.",
    "Une radiothérapie stéréotaxique vous a été proposée ?": "هل اقتُرح عليك علاج بالأشعة التجسيمي؟",
    # questions fréquentes
    "La SBRT (Stereotactic Body Radiation Therapy) est une radiothérapie stéréotaxique : une dose élevée et très précise "
    "sur une petite tumeur ou une métastase, en 1 à 5 séances, sans incision ni hospitalisation.":
        "العلاج التجسيمي (SBRT) علاج بالأشعة بالغ الدقة: جرعة عالية ودقيقة جدًا على ورم صغير أو نقيلة، في جلسة واحدة "
        "إلى 5 جلسات، دون شق جراحي ودون مبيت في المستشفى.",
    "Quelle différence entre la SBRT et la radiochirurgie ?": "ما الفرق بين العلاج التجسيمي (SBRT) والجراحة الإشعاعية؟",
    "Le principe est le même : une radiothérapie stéréotaxique de très haute précision. On parle de SBRT pour le corps "
    "(poumon, foie, rein, prostate, os, colonne) et de radiochirurgie (SRS) pour le cerveau, le plus souvent en une seule "
    "séance.":
        "المبدأ واحد: علاج تجسيمي بالأشعة بالغ الدقة. ويُتحدَّث عن العلاج التجسيمي (SBRT) بالنسبة للجسم (الرئة، والكبد، والكلية، "
        "والبروستاتا، والعظام، والعمود الفقري)، وعن الجراحة الإشعاعية (SRS) بالنسبة للدماغ، وتتم في أغلب الأحيان في "
        "جلسة واحدة.",
    "Quelle différence entre la SBRT et une radiothérapie classique ?":
        "ما الفرق بين العلاج التجسيمي (SBRT) والعلاج بالأشعة التقليدي؟",
    "La radiothérapie classique délivre une petite dose, environ 2 Gy, à chaque séance, souvent pendant 3 à 7 semaines. "
    "La SBRT délivre une dose bien plus élevée par séance sur une petite cible, en 1 à 5 séances.":
        "يوجّه العلاج بالأشعة التقليدي جرعة صغيرة، نحو 2 غراي، في كل جلسة، غالبًا على مدى 3 إلى 7 أسابيع. أما العلاج "
        "التجسيمي (SBRT) فيوجّه جرعة أعلى بكثير في كل جلسة إلى هدف صغير، في جلسة واحدة إلى 5 جلسات.",
    "En général 1 à 5 séances, souvent sur une à deux semaines.": "عادة من 1 إلى 5 جلسات، غالبًا على مدى أسبوع إلى أسبوعين.",
    "Non. Les séances sont indolores, sans incision ni anesthésie.": "لا. الجلسات غير مؤلمة، دون شق جراحي ولا تخدير.",
    "Pour certaines petites tumeurs (poumon, foie, rein) chez des patients qui ne peuvent pas ou ne souhaitent pas être "
    "opérés, elle offre un très bon contrôle. Le choix se fait avec vous et le chirurgien.":
        "بالنسبة لبعض الأورام الصغيرة (الرئة، والكبد، والكلية) لدى المرضى الذين لا يمكنهم أو لا يرغبون في الخضوع "
        "للجراحة، يوفّر سيطرة جيدة جدًا على الورم. ويُتخذ القرار معك ومع الجرّاح.",
    "Oui, quand elles sont peu nombreuses. Le traitement peut aussi être répété si une nouvelle métastase apparaît.":
        "نعم، عندما تكون قليلة العدد. ويمكن أيضًا تكرار العلاج إذا ظهرت نقيلة جديدة.",
    "Oui, comme la radiothérapie classique : accord préalable de votre caisse, taux selon votre couverture.":
        "نعم، مثل العلاج بالأشعة التقليدي: موافقة مسبقة من صندوقك، ونسبة تكفّل حسب تغطيتك.",
    # lexique
    "Stereotactic Body Radiation Therapy — radiothérapie stéréotaxique extra-crânienne":
        "العلاج بالأشعة التجسيمي للجسم: علاج تجسيمي خارج الجمجمة",
    "Imagerie de positionnement à chaque séance pour vérifier la précision":
        "تصوير لضبط الوضعية في كل جلسة للتحقق من الدقة",
    "Petit nombre de métastases (≤ 5) accessibles à un traitement local":
        "عدد قليل من النقائل (5 أو أقل) يمكن علاجها علاجًا موضعيًا",
    "Stereotactic Ablative Radiotherapy — autre nom de la SBRT": "اسم آخر للعلاج التجسيمي (SBRT)",
    "Radiochirurgie (SRS)": "الجراحة الإشعاعية (SRS)",
    "Radiothérapie stéréotaxique du cerveau, le plus souvent en une seule séance":
        "علاج تجسيمي للدماغ، يتم في أغلب الأحيان في جلسة واحدة",
    "Gray (Gy)": "الغراي",
    "Unité de mesure de la dose de rayons reçue": "وحدة قياس جرعة الأشعة المتلقّاة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج بالأشعة التجسيمي (SBRT)"],
         permis=("SBRT", "IGRT", "SABR", "SRS"),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie("العلاج بالأشعة التجسيمي (SBRT)", ["SBRT", "SRS", "SABR"])})
