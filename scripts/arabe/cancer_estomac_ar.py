#!/usr/bin/env python3
"""Page arabe « Cancer de l'estomac » (ar/cancer-estomac-casablanca.html).

Usage : python3 scripts/arabe/cancer_estomac_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (DIGESTIFS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_digestif, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-estomac-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المعدة"
HP = "<em dir=ltr>Helicobacter pylori</em>"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والعلاج الكيميائي والجراحة، والتغذية بعد العملية. "
               "التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_digestif("Cancer de l'estomac", NOM),
    ('<h1 class="pg-h1">Cancer de l\'estomac à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de l\'estomac à Casablanca : signes, examens, chimiothérapie et chirurgie, alimentation '
     "après l'opération. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والعلاج الكيميائي والجراحة، والتغذية بعد '
     "العملية. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات "
     "الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de l\'estomac à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais quand il est opérable, l'association de la "
     "chirurgie et de la chimiothérapie donne de bonnes chances de guérison.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، لكن حين تكون الجراحة ممكنة، يمنح الجمع بين الجراحة والعلاج "
     "الكيميائي فرصًا جيدة للشفاء.</li>"),
    ("<li><strong>Quels traitements ?</strong> Le plus souvent une chimiothérapie avant et après la chirurgie. Aux stades "
     "avancés, des traitements médicaux plus récents ont amélioré le pronostic.</li>",
     "<li><strong>ما العلاجات؟</strong> في الغالب علاج كيميائي قبل الجراحة وبعدها. وفي المراحل المتقدمة، حسّنت علاجات "
     "دوائية أحدث مآل المرض.</li>"),
    ("<li><strong>Pourrai-je manger normalement ?</strong> Oui, en changeant ses habitudes : petits repas fractionnés, "
     "avec l'aide d'une diététicienne.</li>",
     "<li><strong>هل سأتمكن من الأكل بشكل طبيعي؟</strong> نعم، مع تغيير العادات: وجبات صغيرة متفرقة، بمساعدة "
     "أخصائية تغذية.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (gastroscopie, biopsies, scanner) "
     "à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (تنظير المعدة، والخزعات، والسكانير) بالدار البيضاء.</li>"),
    ("<p>L'estomac est la poche qui reçoit les aliments après l'œsophage. Le cancer de l'estomac reste fréquent au Maroc. "
     "Il est souvent favorisé par une bactérie de l'estomac, <em>Helicobacter pylori</em>, par une alimentation très salée "
     "ou fumée et par le tabac.</p>",
     "<p>المعدة هي الجيب الذي يستقبل الطعام بعد المريء. ولا يزال سرطان المعدة شائعًا في المغرب. وكثيرًا ما تُسهم في "
     f"ظهوره جرثومة في المعدة تُسمّى الملوية البوابية ({HP})، والتغذية المالحة جدًا أو المدخّنة، والتدخين.</p>"),
    ('<li>une <a href="chimiotherapie-casablanca">chimiothérapie</a> <strong>avant</strong> la chirurgie, pour réduire la '
     "tumeur ;</li>",
     '<li><a href="chimiotherapie-casablanca">علاج كيميائي</a> <strong>قبل</strong> الجراحة، لتقليص الورم؛</li>'),
    ("<li>la <strong>chirurgie</strong>, qui retire tout ou partie de l'estomac avec les ganglions voisins ;</li>",
     "<li><strong>الجراحة</strong>، التي تستأصل المعدة كلها أو جزءًا منها مع العقد اللمفاوية المجاورة؛</li>"),
    ("<li>la suite de la chimiothérapie <strong>après</strong> l'opération.</li>",
     "<li>استكمال العلاج الكيميائي <strong>بعد</strong> العملية.</li>"),
    ('<p>La <a href="radiotherapie-externe-casablanca">radiothérapie</a> peut être proposée dans certaines situations, '
     "notamment pour les tumeurs situées à la jonction avec l'œsophage.</p>",
     '<p>يمكن اقتراح <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> في بعض الحالات، خاصة للأورام الواقعة '
     "عند الملتقى مع المريء.</p>"),
    ("<p>L'objectif est de contrôler la maladie et de préserver la qualité de vie. La chimiothérapie est associée, selon le "
     'profil de la tumeur, à une <a href="therapies-ciblees-casablanca">thérapie ciblée</a> ou à une <a '
     'href="immunotherapie-casablanca">immunothérapie</a>. Les soins de support (nutrition, douleur) sont essentiels.</p>',
     "<p>الهدف هو السيطرة على المرض والحفاظ على جودة الحياة. ويُقرن العلاج الكيميائي، حسب نمط الورم، بـ<a "
     'href="therapies-ciblees-casablanca">علاج موجّه</a> أو بـ<a href="immunotherapie-casablanca">علاج مناعي</a>. '
     "والرعاية الداعمة (التغذية، والألم) أساسية.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> manger normalement après l'opération ?</span></summary>",
     "<summary>هل سأتمكن من الأكل بشكل طبيعي بعد العملية؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre du poids ?</span></summary>",
     "<summary>هل سأفقد من وزني؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> un traitement à vie ?</span></summary>",
     "<summary>هل سأتناول علاجًا مدى الحياة؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gastro-entérologue, "
     "votre chirurgien digestif et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الجهاز الهضمي، وجرّاح الجهاز الهضمي، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de gastroscopie, de biopsie et d'opération si elle a eu lieu, "
     "scanner sur CD ou clé USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير تنظير المعدة والخزعة والعملية إن أُجريت، والسكانير على قرص مدمج أو "
     "مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary>Quel est le lien avec Helicobacter pylori ?</summary>",
     f"<summary>ما علاقته بجرثومة الملوية البوابية ({HP})؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> retirer tout l'estomac ?</span></summary>",
     "<summary>هل يجب استئصال المعدة كلها؟</summary>"),
    faq_pec(feminin=False),
    ("<dt><dfn>Helicobacter pylori</dfn></dt><dd>bactérie de l'estomac qui peut favoriser le cancer ; se traite par "
     "antibiotiques</dd>",
     f"<dt><dfn>الملوية البوابية ({HP})</dfn></dt><dd>جرثومة في المعدة قد تُسهم في ظهور السرطان؛ تُعالَج بالمضادات "
     "الحيوية</dd>"),
    # sources
    ("<li><strong>ESMO — Gastric Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre la stratégie "
     "périopératoire (chimiothérapie avant et après la chirurgie) comme référence pour les tumeurs localement "
     "avancées.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان المعدة.</strong> ما الذي "
     "تغيّره: تعتمد الاستراتيجية المحيطة بالجراحة (علاج كيميائي قبل الجراحة وبعدها) مرجعًا للأورام المتقدمة "
     "موضعيًا.</li>"),
    ("<li><strong>NCCN — Gastric Cancer Guidelines.</strong> Ce que ça change : actualise la place de l'immunothérapie "
     "selon le statut MSI et des thérapies ciblées en stade avancé.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان المعدة.</strong> ما الذي تغيّره: تحيّن مكانة "
     "العلاج المناعي حسب حالة عدم استقرار السواتل الدقيقة (MSI)، ومكانة العلاجات الموجّهة في المرحلة المتقدمة.</li>"),
    ("<li><strong>ESTRO — Recommendations on target volume delineation for gastric cancer radiotherapy.</strong> Ce que ça "
     "change : encadre les volumes cibles et les contraintes dosimétriques pour les organes voisins (foie, reins, intestin "
     "grêle).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول تحديد الأحجام المستهدفة في العلاج "
     "بالأشعة لسرطان المعدة.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة وحدود الجرعة للأعضاء المجاورة (الكبد، "
     "والكليتان، والأمعاء الدقيقة).</li>"),
    ("<li><strong>OMS / Maastricht VI consensus on Helicobacter pylori.</strong> Ce que ça change : recommande l'éradication "
     "de Helicobacter pylori en cas d'infection, notamment chez les sujets à risque.</li>",
     "<li><strong>منظمة الصحة العالمية وإجماع ماستريخت السادس حول الملوية البوابية (<bdi>Maastricht VI, Helicobacter "
     "pylori</bdi>).</strong> ما الذي تغيّره: يوصي بالقضاء على هذه الجرثومة في حالة العدوى، خاصة لدى الأشخاص المعرّضين "
     "للخطر.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Digestive System (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (adénocarcinome gastrique et ses sous-types) intégrée dans votre "
     "compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز الهضمي (الطبعة الخامسة).</strong> ما الذي تغيّره: "
     "توحّد المصطلحات التشريحية المرضية (السرطانة الغدية للمعدة وأنواعها الفرعية) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de l'estomac": f"فهم {NOM}",
    "Des signes souvent discrets": "علامات خفية في الغالب",
    "Des douleurs ou brûlures de l'estomac qui persistent, une perte d'appétit, une sensation d'être vite rassasié, une "
    "perte de poids ou une anémie doivent faire consulter, surtout après 50 ans.":
        "آلام أو حرقة في المعدة تستمر، وفقدان الشهية، والإحساس بالشبع بسرعة، وفقدان الوزن أو فقر الدم: كلها تستوجب "
        "الاستشارة، خاصة بعد سن الخمسين.",
    "Le stade et le profil": "المرحلة والنمط",
    "Le stade décrit l'étendue de la maladie. Des analyses de la biopsie précisent aussi le profil de la tumeur, utile pour "
    "choisir les traitements des stades avancés.":
        "تصف المرحلة امتداد المرض. وتحدّد تحاليل الخزعة أيضًا نمط الورم، وهو مفيد لاختيار علاجات المراحل المتقدمة.",
    "Gastroscopie et biopsies": "تنظير المعدة والخزعات",
    "Voir la tumeur, la prélever et confirmer le cancer": "رؤية الورم وأخذ عيّنة منه وتأكيد السرطان",
    "Scanner du thorax, de l'abdomen et du bassin": "سكانير الصدر والبطن والحوض",
    "Vérifier l'étendue de la maladie": "التحقق من امتداد المرض",
    "Écho-endoscopie": "التنظير بالصدى",
    "Mesurer la profondeur de la tumeur dans la paroi de l'estomac": "قياس عمق الورم في جدار المعدة",
    "Cœlioscopie": "تنظير البطن",
    "Parfois, vérifier l'absence d'atteinte de la membrane du ventre avant l'opération":
        "أحيانًا، التحقق من عدم إصابة غشاء البطن قبل العملية",
    "Analyses de la tumeur": "تحاليل الورم",
    "Connaître son profil pour les traitements des stades avancés": "معرفة نمطه من أجل علاجات المراحل المتقدمة",
    "Les formes très débutantes": "الأشكال المبكرة جدًا",
    "Une tumeur très superficielle peut parfois être retirée pendant une endoscopie, sans opération classique.":
        "يمكن أحيانًا استئصال ورم سطحي جدًا خلال التنظير، دون عملية جراحية تقليدية.",
    "Les formes opérables": "الأشكال القابلة للجراحة",
    "Le traitement de référence associe :": "يجمع العلاج المرجعي بين:",
    "L'alimentation change : on mange par petits repas fractionnés (5 à 6 par jour), en limitant les sucres rapides pour "
    "éviter les malaises après les repas. Une diététicienne vous accompagne pendant plusieurs mois.":
        "تتغيّر التغذية: تُتناول وجبات صغيرة متفرقة (من 5 إلى 6 في اليوم)، مع الحدّ من السكريات السريعة لتجنّب الوعكات "
        "بعد الأكل. وترافقك أخصائية تغذية لعدة أشهر.",
    "Une perte de poids est fréquente au début. Elle se stabilise le plus souvent avec une alimentation adaptée.":
        "فقدان الوزن شائع في البداية. ويستقر في الغالب مع تغذية ملائمة.",
    "Après l'ablation de tout l'estomac, une injection régulière de vitamine B12 est nécessaire à vie, car l'estomac est "
    "indispensable à son absorption.":
        "بعد استئصال المعدة كلها، يلزم حقن منتظم لفيتامين B12 مدى الحياة، لأن المعدة ضرورية لامتصاصه.",
    "Certaines chimiothérapies utilisées peuvent faire tomber les cheveux, de façon temporaire.":
        "قد تُسقط بعض أدوية العلاج الكيميائي المستعملة الشعر، بشكل مؤقت.",
    "Quels sont les signes du cancer de l'estomac ?": "ما علامات سرطان المعدة؟",
    "Des douleurs ou brûlures de l'estomac qui persistent, une perte d'appétit, une sensation d'être vite rassasié, des "
    "vomissements, une perte de poids ou une anémie. Ces signes justifient une gastroscopie.":
        "آلام أو حرقة في المعدة تستمر، وفقدان الشهية، والإحساس بالشبع بسرعة، والتقيؤ، وفقدان الوزن أو فقر الدم. وتستدعي "
        "هذه العلامات إجراء تنظير للمعدة.",
    "Cette bactérie, fréquente au Maroc, provoque une inflammation chronique de l'estomac qui favorise le cancer. Son "
    "traitement par antibiotiques réduit le risque.":
        "تُسبّب هذه الجرثومة، الشائعة في المغرب، التهابًا مزمنًا في المعدة يُسهم في ظهور السرطان. وعلاجها بالمضادات "
        "الحيوية يقلّل الخطر.",
    "Pourquoi une chimiothérapie avant l'opération ?": "لماذا العلاج الكيميائي قبل العملية؟",
    "Pour réduire la tumeur, faciliter une chirurgie complète et traiter tôt d'éventuelles cellules cancéreuses invisibles.":
        "لتقليص الورم، وتسهيل جراحة كاملة، ومعالجة خلايا سرطانية محتملة غير مرئية في وقت مبكر.",
    "Pas toujours : cela dépend de la position de la tumeur. Une partie seulement de l'estomac est retirée quand c'est "
    "possible.":
        "ليس دائمًا: يتوقف ذلك على موضع الورم. ويُستأصل جزء من المعدة فقط حين يكون ذلك ممكنًا.",
    "Comment se passe le suivi après le traitement ?": "كيف تجري المتابعة بعد العلاج؟",
    "Par des consultations régulières, des examens d'imagerie et un suivi nutritionnel pour adapter l'alimentation.":
        "باستشارات منتظمة، وفحوصات بالتصوير، ومتابعة غذائية لتكييف التغذية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للمعدة"],
             possibleTreatment=["الاستئصال بالتنظير للأورام المبكرة جدًا",
                                "الجراحة (استئصال المعدة الكلي أو الجزئي) مع تجريف العقد اللمفاوية",
                                "العلاج الكيميائي المحيط بالجراحة (قبلها وبعدها)", "العلاج الكيميائي المساعد وحده",
                                "العلاج الإشعاعي الكيميائي بعد الجراحة (حالات مختارة)",
                                "العلاج الكيميائي في المرحلة النقيلية", "العلاج الموجّه",
                                "العلاج المناعي (عدم استقرار السواتل الدقيقة MSI)"],
             typicalTest=["التنظير العلوي (تنظير المعدة) مع الخزعات", "سكانير الصدر والبطن والحوض",
                          "التنظير بالصدى للمعدة", "حالة HER2", "حالة MSI/MMR", "التقييم الغذائي"])})
