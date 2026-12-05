#!/usr/bin/env python3
"""Page arabe « Radiothérapie guidée par l'image (IGRT) » (ar/radiotherapie-igrt-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_igrt_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-igrt-casablanca"
DATE = "2026-12-05"
NOM = "العلاج بالأشعة الموجَّه بالصور (IGRT)"
TITRE = f"{NOM} بالدار البيضاء"
DESCRIPTION = ("العلاج الموجَّه بالصور (IGRT) بالدار البيضاء: علاج بالأشعة بدقة المليمتر وآثار جانبية أقل. "
               "د. غيثة بنتهيلة.")
LEAD = "العلاج الموجَّه بالصور (IGRT) بالدار البيضاء: علاج بالأشعة بدقة المليمتر وآثار جانبية أقل."

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     "Radiothérapie guidée par l'image (IGRT)</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     f"{NOM}</nav>"),
    ("<h1 class=\"pg-h1\">Radiothérapie guidée par l'image (IGRT) à Casablanca : guide patient, principes et "
     "indications</h1>",
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريض، والمبادئ، ودواعي العلاج</h1>'),
    ("<p class=\"pg-lead\">IGRT à Casablanca : radiothérapie guidée par l'image pour une précision millimétrique et moins "
     "d'effets secondaires.</p>", f'<p class="pg-lead">{LEAD}</p>'),
    ("alt=\"Radiothérapie guidée par l'image (IGRT) à Casablanca par Dr Rita Bentahila\"",
     f'alt="{NOM} بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ("<strong>Est-ce contraignant ?</strong>", "<strong>هل هو مُرهِق؟</strong>"),
    ("<strong>Par où commencer ?</strong>", "<strong>من أين أبدأ؟</strong>"),
    ('data-label="Avantage"', 'data-label="الميزة"'),
    ('data-label="Pour vous"', 'data-label="بالنسبة لك"'),
    ('<p>Elle est particulièrement utile pour la <a href="cancer-prostate-casablanca">prostate</a>, le <a '
     'href="cancer-poumon-casablanca">poumon</a>, les cancers ORL et la <a '
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>.</p>',
     '<p>وهو مفيد بشكل خاص في علاج <a href="cancer-prostate-casablanca">البروستاتا</a>، و<a '
     'href="cancer-poumon-casablanca">الرئة</a>، وسرطانات الأنف والأذن والحنجرة، وفي <a '
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle choisit la technique de "
     "radiothérapie adaptée à votre cancer, dont le guidage par l'image, et valide les images de contrôle avec "
     "l'équipe.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تختار تقنية "
     "العلاج بالأشعة الملائمة لسرطانك، ومنها التوجيه بالصور، وتصادق على صور المراقبة مع الفريق.</p>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que l'IGRT ?</span></summary>",
     "<summary>ما هو العلاج الموجَّه بالصور (IGRT)؟</summary>"),
    ("<summary><span class=q>Les images de contrôle <span class=nw>sont-elles</span> dangereuses ?</span></summary>",
     "<summary>هل صور المراقبة خطيرة؟</summary>"),
    ("<summary><span class=q>L'IGRT <span class=nw>allonge-t-elle</span> la séance ?</span></summary>",
     "<summary>هل يُطيل التوجيه بالصور مدة الجلسة؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> utilisée pour tous les cancers ?</span></summary>",
     "<summary>هل يُستعمل لجميع السرطانات؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل به؟</summary>"),
    # sources
    ("<li><strong>ESTRO — Recommandations sur l'IGRT et l'adaptive radiotherapy.</strong> Ce qui change pour vous : "
     "cadrent les indications et les bonnes pratiques de l'IGRT par site.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج الموجَّه بالصور والعلاج بالأشعة "
     "التكيّفي.</strong> ما الذي تغيّره بالنسبة لك: تؤطّر دواعي العلاج الموجَّه بالصور وممارساته الجيدة حسب الموضع.</li>"),
    ("<li><strong>ASTRO — Guidelines on IGRT.</strong> Ce qui change pour vous : actualisent les standards internationaux "
     "de précision en radiothérapie.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام بالأشعة (ASTRO): إرشادات العلاج الموجَّه بالصور.</strong> ما الذي "
     "تغيّره بالنسبة لك: تحدّث المعايير الدولية للدقة في العلاج بالأشعة.</li>"),
    ("<li><strong>AAPM — Task Group reports on IGRT (TG-104, TG-179 notamment).</strong> Ce qui change pour vous : "
     "harmonisent les exigences techniques et de contrôle qualité.</li>",
     "<li><strong>الجمعية الأمريكية لفيزيائيي الطب (AAPM): تقارير مجموعات العمل حول العلاج الموجَّه بالصور (ولا سيما "
     "<bdi>TG-104</bdi> و<bdi>TG-179</bdi>).</strong> ما الذي تغيّره بالنسبة لك: توحّد المتطلبات التقنية ومراقبة "
     "الجودة.</li>"),
    ("<li><strong>NCCN — Cancer Guidelines (sections radiothérapie avec IGRT par cancer).</strong> Ce qui change pour "
     "vous : positionnent l'IGRT comme standard dans la majorité des indications.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): الإرشادات (أقسام العلاج بالأشعة الموجَّه بالصور حسب نوع "
     "السرطان).</strong> ما الذي تغيّره بالنسبة لك: تعتبر التوجيه بالصور معيارًا في أغلب دواعي العلاج.</li>"),
    # précédent / suivant
    ('<span class="pnl">Précédent</span>SBRT stéréotaxique</div>',
     '<span class="pnl">السابق</span>العلاج بالأشعة التجسيمي (SBRT)</div>'),
]

D = {
    # l'essentiel
    "L'IGRT (radiothérapie guidée par l'image) consiste à vérifier par une image, avant chaque séance, que la tumeur est "
    "exactement à l'endroit prévu.":
        "يقوم العلاج بالأشعة الموجَّه بالصور على التحقق بواسطة صورة، قبل كل جلسة، من أن الورم يوجد بالضبط في المكان "
        "المتوقع.",
    "À traiter avec une précision de l'ordre du millimètre, et donc à mieux protéger les organes voisins.":
        "إلى العلاج بدقة تصل إلى المليمتر، وبالتالي إلى حماية الأعضاء المجاورة بشكل أفضل.",
    "Non : l'image ne prend que quelques instants, sans douleur.": "لا: لا تستغرق الصورة سوى لحظات، دون ألم.",
    "Le guidage par l'image fait partie du traitement de radiothérapie et suit les mêmes règles : accord préalable, taux "
    "selon votre couverture.":
        "التوجيه بالصور جزء من العلاج بالأشعة ويخضع للقواعد نفسها: موافقة مسبقة، ونسبة تكفّل حسب تغطيتك.",
    "Une consultation pour savoir si elle est utile dans votre situation.":
        "استشارة لمعرفة ما إذا كان مفيدًا في حالتك.",
    # comment
    "Comment fonctionne l'IGRT": "كيف يعمل العلاج الموجَّه بالصور",
    "Les organes bougent légèrement d'un jour à l'autre : la vessie se remplit plus ou moins, l'intestin se déplace, la "
    "respiration fait bouger le thorax. L'IGRT corrige ces variations.":
        "تتحرك الأعضاء قليلًا من يوم لآخر: تمتلئ المثانة بدرجات متفاوتة، وتتحرك الأمعاء، ويحرّك التنفس القفص الصدري. "
        "والتوجيه بالصور يصحّح هذه التغيرات.",
    "Juste avant la séance, la machine de traitement réalise une image (radiographie ou scanner de faible dose). Elle est "
    "comparée au scanner de préparation, et la position de la table est ajustée au millimètre si nécessaire. Le traitement "
    "est ensuite délivré.":
        "قبيل الجلسة مباشرة، يلتقط جهاز العلاج صورة (صورة إشعاعية أو سكانير بجرعة منخفضة). وتُقارن بالسكانير التحضيري، "
        "ويُعدَّل وضع الطاولة بدقة المليمتر عند الحاجة. ثم يُعطى العلاج.",
    # à quoi ça sert
    "À quoi ça sert": "ما فائدته",
    "À quoi sert l'IGRT ?": "ما فائدة العلاج الموجَّه بالصور؟",
    "Avantage": "الميزة",
    "Pour vous": "بالنسبة لك",
    "Une précision au millimètre": "دقة بالمليمتر",
    "La dose va exactement là où elle doit aller": "تصل الجرعة بالضبط إلى حيث يجب أن تصل",
    "Des marges plus petites": "هوامش أصغر",
    "Moins de tissus sains irradiés autour de la tumeur": "أنسجة سليمة أقل تتعرض للأشعة حول الورم",
    "Moins d'effets secondaires": "آثار جانبية أقل",
    "Notamment pour la vessie, le rectum, les poumons ou le cœur": "خاصة بالنسبة للمثانة أو المستقيم أو الرئتين أو القلب",
    "Des traitements plus courts possibles": "إمكانية علاجات أقصر",
    "Elle rend possibles les techniques très précises comme la stéréotaxie":
        "يجعل التقنيات الدقيقة جدًا ممكنة، مثل العلاج التجسيمي",
    # déroulement
    "Comment se passe une séance avec IGRT": "كيف تجري جلسة مع التوجيه بالصور",
    "Vous êtes installé dans la position de traitement, avec votre masque ou coussin sur mesure.":
        "تُوضع في وضعية العلاج، مع قناعك أو وسادتك المصمَّمة على المقاس.",
    "Une image de contrôle est réalisée en quelques instants.": "تُلتقط صورة مراقبة في لحظات.",
    "L'équipe compare cette image au plan de traitement et ajuste la position si besoin.":
        "يقارن الفريق هذه الصورة بخطة العلاج ويعدّل الوضعية عند الحاجة.",
    "La séance de radiothérapie est délivrée.": "تُجرى جلسة العلاج بالأشعة.",
    "Pour certaines localisations, il peut vous être demandé d'avoir la vessie pleine ou le rectum vide, pour que les "
    "organes soient toujours à la même place.":
        "بالنسبة لبعض المواضع، قد يُطلب منك أن تكون المثانة ممتلئة أو المستقيم فارغًا، لتبقى الأعضاء دائمًا في المكان "
        "نفسه.",
    # questions fréquentes
    "Une radiothérapie guidée par l'image : avant chaque séance, une image vérifie la position de la tumeur pour traiter "
    "avec une précision millimétrique.":
        "علاج بالأشعة موجَّه بالصور: قبل كل جلسة، تتحقق صورة من موضع الورم للعلاج بدقة المليمتر.",
    "Non. Elles utilisent une très faible dose, négligeable par rapport au traitement, et apportent un vrai bénéfice de "
    "précision.":
        "لا. فهي تستعمل جرعة ضعيفة جدًا، لا تُذكر مقارنة بالعلاج، وتقدّم فائدة حقيقية من حيث الدقة.",
    "De quelques minutes seulement.": "ببضع دقائق فقط.",
    "Elle est très utilisée aujourd'hui, en particulier quand la tumeur est proche d'organes sensibles ou peut bouger.":
        "يُستعمل كثيرًا اليوم، خاصة عندما يكون الورم قريبًا من أعضاء حساسة أو يمكن أن يتحرك.",
    "Oui, elle fait partie intégrante de la radiothérapie et est couverte avec elle.":
        "نعم، فهو جزء لا يتجزأ من العلاج بالأشعة ويُغطّى معه.",
    # lexique
    "Image-Guided Radiation Therapy — radiothérapie guidée par l'image": "العلاج بالأشعة الموجَّه بالصور",
    # navigation
    "Effets secondaires": "الآثار الجانبية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", NOM],
         permis=("IGRT",),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie(NOM, ["IGRT", "Image-Guided Radiation Therapy"])})
