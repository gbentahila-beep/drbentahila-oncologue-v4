#!/usr/bin/env python3
"""Page arabe « Cancer du rein » (ar/cancer-rein-casablanca.html).

Usage : python3 scripts/arabe/cancer_rein_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-rein-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الكلى"
URO = "سرطانات المسالك البولية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: الفحوصات، والجراحة، والعلاج بالأشعة التجسيمي، والعلاج المناعي والعلاجات الموجّهة. "
               "التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-urologiques-casablanca">Cancers urologiques</a> › '
     "Cancer du rein</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-urologiques-casablanca">{URO}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer du rein à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du rein à Casablanca : examens, chirurgie, radiothérapie stéréotaxique, immunothérapie et '
     "thérapies ciblées. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: الفحوصات، والجراحة، والعلاج بالأشعة التجسيمي، والعلاج المناعي والعلاجات '
     "الموجّهة. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات "
     "الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du rein à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais sa prise en charge a beaucoup progressé. Découvert "
     "tôt, il se guérit très bien par la chirurgie.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، لكن التكفّل به تقدّم كثيرًا. وإذا اكتُشف مبكرًا، يُشفى بشكل جيد جدًا "
     "بالجراحة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie pour les formes localisées, souvent en conservant une partie du "
     "rein ; des traitements médicaux efficaces pour les formes étendues.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة للأشكال الموضعية، غالبًا مع الحفاظ على جزء من الكلية؛ وعلاجات دوائية "
     "فعّالة للأشكال الممتدة.</li>"),
    ("<li><strong>Vivre avec un seul rein ?</strong> C'est tout à fait possible si l'autre rein fonctionne bien.</li>",
     "<li><strong>العيش بكلية واحدة؟</strong> هذا ممكن تمامًا إذا كانت الكلية الأخرى تعمل جيدًا.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (scanner, bilan sanguin) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (السكانير، وتحاليل الدم) بالدار البيضاء.</li>"),
    ("<li><strong>La chirurgie partielle</strong> retire uniquement la tumeur et préserve le reste du rein. C'est le "
     "traitement de référence, souvent par cœlioscopie.</li>",
     "<li><strong>الجراحة الجزئية</strong> تستأصل الورم فقط وتحافظ على بقية الكلية. وهي العلاج المرجعي، وتُجرى غالبًا "
     "بالمنظار.</li>"),
    ("<li><strong>Une simple surveillance</strong> par imagerie peut être proposée pour les très petites tumeurs, chez les "
     "personnes âgées ou fragiles.</li>",
     "<li><strong>مراقبة بسيطة</strong> بالتصوير يمكن اقتراحها للأورام الصغيرة جدًا، لدى المسنّين أو الأشخاص الهشّين."
     "</li>"),
    ("<li><strong>Une destruction locale</strong> (par le froid ou la chaleur) ou une <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> sont des alternatives quand la '
     "chirurgie est difficile.</li>",
     "<li><strong>الإتلاف الموضعي</strong> (بالتبريد أو بالحرارة) أو <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> بديلان حين تكون الجراحة صعبة.</li>'),
    ('<p>La chirurgie retire tout le rein. Après l\'opération, un traitement par <a href="immunotherapie-casablanca">'
     "immunothérapie</a> peut être proposé si le risque de récidive est élevé.</p>",
     '<p>تستأصل الجراحة الكلية كلها. وبعد العملية، يمكن اقتراح <a href="immunotherapie-casablanca">علاج مناعي</a> إذا كان '
     "خطر الانتكاس مرتفعًا.</p>"),
    ('<p>L\'association d\'une <a href="immunotherapie-casablanca">immunothérapie</a> et d\'une <a '
     'href="therapies-ciblees-casablanca">thérapie ciblée</a> a transformé le pronostic. Des métastases peu nombreuses '
     "peuvent être traitées par chirurgie ou par radiothérapie stéréotaxique. La radiothérapie soulage aussi les douleurs "
     "osseuses.</p>",
     '<p>غيّر الجمع بين <a href="immunotherapie-casablanca">العلاج المناعي</a> و<a '
     'href="therapies-ciblees-casablanca">العلاج الموجّه</a> مآل المرض. ويمكن علاج النقائل القليلة العدد بالجراحة أو '
     "بالعلاج بالأشعة التجسيمي. ويخفّف العلاج بالأشعة أيضًا آلام العظام.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> vivre avec un seul rein ?</span></summary>",
     "<summary>هل سأتمكن من العيش بكلية واحدة؟</summary>"),
    ("<summary><span class=q>L'opération <span class=nw>est-elle</span> lourde ?</span></summary>",
     "<summary>هل العملية ثقيلة؟</summary>"),
    ("<summary><span class=q>Les traitements médicaux <span class=nw>sont-ils</span> bien tolérés ?</span></summary>",
     "<summary>هل تُتحمَّل العلاجات الدوائية جيدًا؟</summary>"),
    ("<summary><span class=q>Que <span class=nw>puis-je</span> faire pour mes reins ?</span></summary>",
     "<summary>ماذا يمكنني أن أفعل من أجل كليتيّ؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre urologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب المسالك البولية والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de scanner ou d'IRM (avec les images sur CD ou clé USB), "
     "compte-rendu d'opération si elle a eu lieu, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير السكانير أو الرنين المغناطيسي (مع الصور على قرص مدمج أو مفتاح USB)، "
     "وتقرير العملية إن أُجريت، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> retirer tout le rein ?</span></summary>",
     "<summary>هل يجب استئصال الكلية كلها؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>a-t-elle</span> une place ?</span></summary>",
     "<summary>هل للعلاج بالأشعة مكانة؟</summary>"),
    ("<summary><span class=q>Le cancer du rein se <span class=nw>soigne-t-il</span> à un stade avancé ?</span></summary>",
     "<summary>هل يُعالَج سرطان الكلى في مرحلة متقدمة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EAU — European Association of Urology Guidelines on Renal Cell Carcinoma.</strong> Ce que ça change : "
     "encadre les indications de la néphrectomie partielle vs totale et de l'ablation percutanée selon la taille et la "
     "localisation.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): إرشادات سرطانة الخلايا الكلوية.</strong> ما الذي تغيّره: "
     "تؤطّر دواعي استئصال الكلية الجزئي مقابل الكلي، والإتلاف الموضعي عبر الجلد، حسب حجم الورم وموضعه.</li>"),
    ("<li><strong>ESMO — Renal Cell Carcinoma Clinical Practice Guidelines.</strong> Ce que ça change : actualise la "
     "stratégie systémique en stade avancé (associations immunothérapie + thérapies ciblées).</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطانة الخلايا الكلوية.</strong> ما "
     "الذي تغيّره: تحيّن الاستراتيجية الجهازية في المرحلة المتقدمة (الجمع بين العلاج المناعي والعلاجات الموجّهة).</li>"),
    ("<li><strong>NCCN — Kidney Cancer Guidelines.</strong> Ce que ça change : précise les options thérapeutiques selon le "
     "profil de risque et les sous-types histologiques.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الكلى.</strong> ما الذي تغيّره: تحدّد الخيارات "
     "العلاجية حسب درجة الخطر والأنواع النسيجية الفرعية.</li>"),
    ("<li><strong>ESTRO — Recommendations on stereotactic radiotherapy for primary renal cell carcinoma.</strong> Ce que ça "
     "change : encadre les indications émergentes de la SBRT pour les tumeurs primitives non opérables.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة التجسيمي لسرطانة الخلايا "
     "الكلوية الأولية.</strong> ما الذي تغيّره: تؤطّر الدواعي الناشئة للعلاج بالأشعة التجسيمي (SBRT) للأورام الأولية غير "
     "القابلة للجراحة.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Urinary System (5e édition).</strong> Ce que ça change : "
     "standardise la classification histologique des cancers du rein intégrée dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز البولي (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "التصنيف النسيجي لسرطانات الكلى المدرج في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du rein": f"فهم {NOM}",
    "Les reins filtrent le sang pour fabriquer l'urine. On peut vivre normalement avec un seul rein en bonne santé.":
        "تُصفّي الكليتان الدم لصنع البول. ويمكن العيش بشكل طبيعي بكلية واحدة سليمة.",
    "Souvent découvert par hasard": "يُكتشف غالبًا بالصدفة",
    "Aujourd'hui, de nombreux cancers du rein sont découverts lors d'une échographie ou d'un scanner fait pour une autre "
    "raison, à un stade précoce. Plus rarement, il se révèle par du sang dans les urines, une douleur du dos ou une perte "
    "de poids.":
        "اليوم، تُكتشف كثير من سرطانات الكلى خلال فحص بالصدى أو سكانير أُجري لسبب آخر، في مرحلة مبكرة. وفي حالات أندر، "
        "يظهر بالدم في البول، أو ألم في الظهر أو فقدان الوزن.",
    "Plusieurs types": "عدة أنواع",
    "Le plus fréquent est le carcinome « à cellules claires ». Le type est précisé par l'analyse de la tumeur ; il oriente "
    "les traitements des stades avancés.":
        "الأكثر شيوعًا هو السرطانة «ذات الخلايا الصافية». ويُحدَّد النوع بتحليل الورم؛ وهو يوجّه علاجات المراحل "
        "المتقدمة.",
    "Scanner (ou IRM) de l'abdomen": "سكانير البطن (أو الرنين المغناطيسي)",
    "Décrire la tumeur du rein et son étendue": "وصف ورم الكلية وامتداده",
    "Scanner du thorax": "سكانير الصدر",
    "Vérifier l'absence d'atteinte des poumons": "التحقق من عدم إصابة الرئتين",
    "Prise de sang": "تحليل الدم",
    "Évaluer le fonctionnement des reins": "تقييم عمل الكليتين",
    "Biopsie": "الخزعة",
    "Pas toujours nécessaire ; utile dans certaines situations": "ليست ضرورية دائمًا؛ مفيدة في بعض الحالات",
    "Quand la tumeur est petite": "حين يكون الورم صغيرًا",
    "Quand la tumeur est plus grosse": "حين يكون الورم أكبر",
    "Oui, si l'autre rein fonctionne normalement. Le fonctionnement des reins est simplement surveillé par des prises de "
    "sang régulières.":
        "نعم، إذا كانت الكلية الأخرى تعمل بشكل طبيعي. ويُراقَب عمل الكليتين ببساطة بتحاليل دم منتظمة.",
    "Elle se fait le plus souvent par cœlioscopie (petites incisions), avec une hospitalisation de quelques jours et une "
    "reprise d'activité en quelques semaines.":
        "تُجرى في الغالب بالمنظار (شقوق صغيرة)، مع مبيت في المستشفى لبضعة أيام واستئناف للنشاط في بضعة أسابيع.",
    "Ils peuvent provoquer fatigue, troubles digestifs, réactions de la peau ou hypertension. Ces effets sont surveillés et "
    "traités ; les doses peuvent être adaptées.":
        "قد تُسبّب التعب، واضطرابات هضمية، وتفاعلات جلدية أو ارتفاع ضغط الدم. وتُراقَب هذه الآثار وتُعالَج؛ ويمكن تكييف "
        "الجرعات.",
    "Bien boire, éviter les médicaments anti-inflammatoires sans avis médical, surveiller sa tension et ne pas fumer.":
        "شرب الماء جيدًا، وتجنّب الأدوية المضادة للالتهاب دون رأي طبي، ومراقبة ضغط الدم وعدم التدخين.",
    "Quels sont les signes du cancer du rein ?": "ما علامات سرطان الكلى؟",
    "Souvent aucun : il est fréquemment découvert par hasard. Parfois du sang dans les urines, une douleur du dos ou une "
    "perte de poids.":
        "غالبًا لا شيء: فهو يُكتشف كثيرًا بالصدفة. وأحيانًا الدم في البول، أو ألم في الظهر أو فقدان الوزن.",
    "Pas toujours. Pour les petites tumeurs, on retire seulement la tumeur en conservant le reste du rein.":
        "ليس دائمًا. بالنسبة للأورام الصغيرة، يُستأصل الورم فقط مع الحفاظ على بقية الكلية.",
    "Oui : la radiothérapie stéréotaxique peut traiter une petite tumeur quand la chirurgie est difficile, ou des "
    "métastases peu nombreuses, et soulager des douleurs osseuses.":
        "نعم: يمكن للعلاج بالأشعة التجسيمي علاج ورم صغير حين تكون الجراحة صعبة، أو نقائل قليلة العدد، وتخفيف آلام "
        "العظام.",
    "Les traitements actuels (immunothérapie, thérapies ciblées) permettent souvent de contrôler la maladie pendant "
    "longtemps.":
        "تتيح العلاجات الحالية (العلاج المناعي، والعلاجات الموجّهة) غالبًا السيطرة على المرض لمدة طويلة.",
    "Quels sont les facteurs de risque ?": "ما عوامل الخطر؟",
    "Le tabac, le surpoids, l'hypertension et, plus rarement, une prédisposition familiale.":
        "التدخين، والوزن الزائد، وارتفاع ضغط الدم، وفي حالات أندر، استعداد عائلي.",
    "cœlioscopie": "الجراحة بالمنظار",
    "chirurgie mini-invasive par petites incisions et caméra": "جراحة طفيفة التوغّل عبر شقوق صغيرة وكاميرا",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", URO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانة الخلايا الكلوية الصافية", "السرطانة الحليمية للكلية"],
             possibleTreatment=["المراقبة الفعّالة للأورام الصغيرة جدًا", "الاستئصال الجزئي للكلية",
                                "الاستئصال الكلي للكلية", "الإتلاف الموضعي عبر الجلد (الترددات الراديوية، والتبريد)",
                                "العلاج بالأشعة التجسيمي (SBRT)", "العلاج المناعي", "العلاجات الموجّهة"],
             typicalTest=["سكانير الصدر والبطن والحوض بالحقن", "الرنين المغناطيسي للكلية",
                          "خزعة الكلية عبر الجلد عند الحاجة", "تحاليل بيولوجية كاملة (وظيفة الكلى، والكالسيوم)"])})
