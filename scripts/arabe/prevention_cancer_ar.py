#!/usr/bin/env python3
"""Page arabe « Prévention du cancer » (ar/prevention-cancer-casablanca.html).

Usage : python3 scripts/arabe/prevention_cancer_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "prevention-cancer-casablanca"
DATE = "2026-12-05"
NOM = "الوقاية من السرطان"
TITRE = f"{NOM}: عوامل الخطر، واللقاحات، والكشف | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: التبغ، والكحول، والوزن، والنشاط البدني، والتغذية، ولقاحا فيروس الورم الحليمي البشري والتهاب الكبد "
               "ب، وفحوصات الكشف حسب السن. د. غيثة بنتهيلة، الدار البيضاء.")
CA, AP = "Ce qui aide", "À partir de"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Prévention du '
     "cancer</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Prévention du cancer : les gestes qui réduisent le risque</h1>',
     f'<h1 class="pg-h1">{NOM}: العادات التي تقلّل الخطر</h1>'),
    ('<p class="pg-lead"><strong>Une part importante des cancers, de l\'ordre de 4 sur 10, est liée à des facteurs sur '
     "lesquels on peut agir</strong> : tabac, alcool, surpoids, sédentarité, alimentation, soleil et certaines infections. "
     "La prévention repose sur trois gestes : limiter ces facteurs, se faire vacciner (HPV, hépatite B) et se faire dépister "
     "selon son âge.</p>",
     '<p class="pg-lead"><strong>جزء مهم من السرطانات، نحو 4 من كل 10، مرتبط بعوامل يمكن التأثير فيها</strong>: التبغ، '
     "والكحول، وزيادة الوزن، وقلة الحركة، والتغذية، والشمس، وبعض أنواع العدوى. وتقوم الوقاية على ثلاث خطوات: الحدّ من "
     "هذه العوامل، والتلقيح (ضد فيروس الورم الحليمي البشري HPV والتهاب الكبد ب)، وإجراء الكشف حسب السن.</p>"),
    ('alt="Prévention du cancer"', f'alt="{NOM}"'),
    (f"<thead><tr><th>Facteur</th><th>Cancers concernés</th><th>{CA}</th></tr></thead>",
     "<thead><tr><th>العامل</th><th>السرطانات المعنية</th><th>ما يساعد</th></tr></thead>"),
    ('data-label="Facteur"', 'data-label="العامل"'),
    ('data-label="Cancers concernés"', 'data-label="السرطانات المعنية"'),
    (f'data-label="{CA}"', 'data-label="ما يساعد"'),
    ("<li><strong>Le vaccin contre le HPV (papillomavirus)</strong> prévient la plupart des "
     '<a href="cancer-col-uterus-casablanca">cancers du col de l\'utérus</a> et d\'autres cancers liés à ce virus. Il est '
     "plus efficace quand il est fait tôt, avant le début de la vie sexuelle ; au Maroc, il est proposé aux jeunes filles "
     "dans le cadre du programme national de vaccination.</li>",
     "<li><strong>اللقاح ضد فيروس الورم الحليمي البشري (HPV)</strong> يقي من أغلب "
     '<a href="cancer-col-uterus-casablanca">سرطانات عنق الرحم</a> ومن سرطانات أخرى مرتبطة بهذا الفيروس. ويكون أكثر '
     "فعالية حين يُعطى مبكرًا، قبل بداية الحياة الجنسية؛ وفي المغرب، يُقترح على الفتيات في إطار البرنامج الوطني "
     "للتلقيح.</li>"),
    ("<li><strong>Le vaccin contre l'hépatite B</strong>, donné aux nourrissons, protège contre une cause majeure de "
     '<a href="cancer-foie-casablanca">cancer du foie</a>.</li>',
     "<li><strong>اللقاح ضد التهاب الكبد ب</strong>، الذي يُعطى للرضّع، يحمي من سبب رئيسي "
     '<a href="cancer-foie-casablanca">لسرطان الكبد</a>.</li>'),
    ("<p>Traiter certaines infections aide aussi : l'hépatite C, ou la bactérie de l'estomac <em>Helicobacter pylori</em>."
     "</p>",
     "<p>ويساعد أيضًا علاج بعض أنواع العدوى: التهاب الكبد ج، أو بكتيريا المعدة "
     "(<em><span class=nw><bdi>Helicobacter pylori</bdi></span></em>).</p>"),
    (f"<thead><tr><th>Cancer</th><th>Dépistage</th><th>{AP}</th></tr></thead>",
     "<thead><tr><th>السرطان</th><th>الكشف</th><th>ابتداءً من</th></tr></thead>"),
    ('data-label="Cancer"><a href="depistage-cancer-sein-casablanca">Sein</a>',
     'data-label="السرطان"><a href="depistage-cancer-sein-casablanca">الثدي</a>'),
    ('data-label="Cancer"><a href="cancer-col-uterus-casablanca">Col de l\'utérus</a>',
     'data-label="السرطان"><a href="cancer-col-uterus-casablanca">عنق الرحم</a>'),
    ('data-label="Cancer"><a href="cancer-colon-casablanca">Côlon et rectum</a>',
     'data-label="السرطان"><a href="cancer-colon-casablanca">القولون والمستقيم</a>'),
    ('data-label="Cancer"><a href="cancer-prostate-symptomes-casablanca">Prostate</a>',
     'data-label="السرطان"><a href="cancer-prostate-symptomes-casablanca">البروستاتا</a>'),
    ('data-label="Dépistage"', 'data-label="الكشف"'),
    (f'data-label="{AP}"', 'data-label="ابتداءً من"'),
    ('<p>La prévention ne remplace pas la vigilance. Consultez en cas de <a href="ganglion-gonfle-cancer-casablanca">boule '
     'ou ganglion</a> qui persiste, de saignement inhabituel, de <a href="toux-persistante-cancer-casablanca">toux qui dure'
     '</a>, de <a href="perte-poids-cancer-casablanca">perte de poids inexpliquée</a>, de grain de beauté qui change ou de '
     "plaie qui ne guérit pas.</p>",
     "<p>الوقاية لا تعوّض اليقظة. استشر الطبيب في حال وجود <a href=\"ganglion-gonfle-cancer-casablanca\">كتلة أو عقدة "
     'لمفاوية</a> مستمرة، أو نزيف غير معتاد، أو <a href="toux-persistante-cancer-casablanca">سعال يدوم</a>، أو '
     '<a href="perte-poids-cancer-casablanca">فقدان للوزن غير مبرَّر</a>، أو شامة تتغيّر، أو جرح لا يلتئم.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. En consultation, elle peut vous "
     "conseiller sur le dépistage adapté à vos antécédents familiaux et, si un cancer est découvert, assurer le bilan, les "
     "traitements et le suivi.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. في الاستشارة، "
     "يمكنها أن تنصحك بالكشف المناسب لسوابقك العائلية، وإذا اكتُشف سرطان، تتولّى الفحوصات التقييمية والعلاجات "
     "والمتابعة.</p>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> vraiment prévenir le cancer ?</span></summary>",
     "<summary>هل يمكن حقًا الوقاية من السرطان؟</summary>"),
    ("<summary><span class=q>Arrêter de fumer tard <span class=nw>sert-il</span> encore ?</span></summary>",
     "<summary>هل يفيد الإقلاع عن التدخين في سن متأخرة؟</summary>"),
    ("<summary><span class=q>Les antécédents familiaux <span class=nw>changent-ils</span> le dépistage ?</span></summary>",
     "<summary>هل تغيّر السوابق العائلية الكشف؟</summary>"),
    ("<li><strong>Centre International de Recherche sur le Cancer (CIRC)</strong> — Code européen contre le cancer.</li>",
     "<li><strong>الوكالة الدولية لأبحاث السرطان (CIRC)</strong>: المدوّنة الأوروبية لمكافحة السرطان.</li>"),
    ("<li><strong>Organisation Mondiale de la Santé (OMS)</strong> — Prévention du cancer.</li>",
     "<li><strong>منظمة الصحة العالمية (OMS)</strong>: الوقاية من السرطان.</li>"),
    ("<li><strong>Ministère de la Santé du Maroc</strong> — Plan national de prévention et de contrôle du cancer.</li>",
     "<li><strong>وزارة الصحة المغربية</strong>: المخطط الوطني للوقاية من السرطان ومكافحته.</li>"),
]

D = {
    "Les facteurs de risque sur lesquels agir": "عوامل الخطر التي يمكن التأثير فيها",
    "Tabac": "التبغ",
    "Poumon, gorge, bouche, vessie, œsophage, pancréas…": "الرئة، والحلق، والفم، والمثانة، والمريء، والبنكرياس…",
    "Arrêter, à tout âge ; une aide médicale existe": "الإقلاع، في أي سن؛ وتوجد مساعدة طبية",
    "Alcool": "الكحول",
    "Bouche et gorge, œsophage, foie, sein, côlon": "الفم والحلق، والمريء، والكبد، والثدي، والقولون",
    "Le moins possible ; aucun verre n'est sans risque": "أقل قدر ممكن؛ فلا يوجد كأس بلا خطر",
    "Surpoids, sédentarité": "زيادة الوزن، وقلة الحركة",
    "Sein après la ménopause, côlon, utérus, rein": "الثدي بعد سن اليأس، والقولون، والرحم، والكلية",
    "30 minutes d'activité par jour, la marche rapide compte": "30 دقيقة من النشاط يوميًا، والمشي السريع يُحتسب",
    "Alimentation": "التغذية",
    "Côlon, estomac": "القولون، والمعدة",
    "Plus de fruits, légumes, légumineuses ; moins de viande rouge, charcuterie et produits très transformés":
        "مزيد من الفواكه والخضر والبقوليات؛ وأقل من اللحوم الحمراء واللحوم المصنَّعة والمنتجات شديدة التصنيع",
    "Soleil": "الشمس",
    "Peau": "الجلد",
    "Éviter les heures chaudes, chapeau, vêtements, crème solaire": "تجنّب ساعات الحرّ، والقبعة، والملابس، والكريم الواقي من الشمس",
    "Expositions au travail": "التعرّض في العمل",
    "Poumon, plèvre, vessie…": "الرئة، وغشاء الجنب، والمثانة…",
    "Respecter les protections (amiante, solvants, poussières)": "احترام وسائل الحماية (الأميانت، والمذيبات، والغبار)",
    "Deux vaccins qui préviennent des cancers": "لقاحان يقيان من السرطانات",
    "Les dépistages selon l'âge": "فحوصات الكشف حسب السن",
    "Mammographie tous les 2 ans": "تصوير شعاعي للثدي كل سنتين",
    "50 ans, plus tôt en cas d'antécédents familiaux": "50 سنة، وقبل ذلك في حال وجود سوابق عائلية",
    "Frottis ou test HPV régulier": "لطاخة عنق الرحم أو اختبار فيروس الورم الحليمي بانتظام",
    "25 à 30 ans": "من 25 إلى 30 سنة",
    "Test de recherche de sang dans les selles, coloscopie selon le risque":
        "اختبار البحث عن الدم في البراز، وتنظير القولون حسب الخطر",
    "PSA, à discuter avec le médecin": "المستضد البروستاتي النوعي، يُناقَش مع الطبيب",
    "50 ans, 45 ans en cas de risque": "50 سنة، و45 سنة في حال وجود خطر",
    "En cas de plusieurs cancers dans la famille, parlez-en à votre médecin : un dépistage plus précoce ou une "
    "consultation de génétique peut être proposé.":
        "في حال وجود عدة إصابات بالسرطان في العائلة، تحدّث مع طبيبك: فقد يُقترح كشف أبكر أو استشارة في علم الوراثة.",
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "Plusieurs cancers dans votre famille ?": "عدة إصابات بالسرطان في عائلتك؟",
    "Questions fréquentes sur la prévention du cancer": f"أسئلة شائعة حول {NOM}",
    "En partie. Environ 4 cancers sur 10 sont liés à des facteurs sur lesquels on peut agir, comme le tabac, l'alcool, le "
    "surpoids ou la sédentarité.":
        "جزئيًا. فنحو 4 سرطانات من كل 10 مرتبطة بعوامل يمكن التأثير فيها، مثل التبغ، والكحول، وزيادة الوزن، وقلة الحركة.",
    "Oui. Le risque diminue après l'arrêt, quel que soit l'âge.": "نعم. يتراجع الخطر بعد الإقلاع، مهما كان السن.",
    "À quel âge faire le vaccin HPV ?": "في أي سن يُعطى لقاح فيروس الورم الحليمي البشري؟",
    "Idéalement au début de l'adolescence, avant le début de la vie sexuelle. Parlez-en à votre médecin pour un "
    "rattrapage.":
        "يُفضَّل في بداية المراهقة، قبل بداية الحياة الجنسية. وتحدّث مع طبيبك بشأن التلقيح الاستدراكي.",
    "Quels dépistages faire après 50 ans ?": "ما فحوصات الكشف التي تُجرى بعد سن 50؟",
    "Mammographie pour les femmes, dépistage du cancer du côlon pour tous, et discussion du PSA pour les hommes.":
        "التصوير الشعاعي للثدي للنساء، والكشف عن سرطان القولون للجميع، ومناقشة تحليل المستضد البروستاتي النوعي للرجال.",
    "Oui. Il peut commencer plus tôt ou être plus fréquent, et une consultation de génétique peut être proposée.":
        "نعم. فقد يبدأ في سن أبكر أو يكون أكثر تكرارًا، وقد تُقترح استشارة في علم الوراثة.",
    "Où se faire traiter à Casablanca": "أين تتعالج بالدار البيضاء",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
