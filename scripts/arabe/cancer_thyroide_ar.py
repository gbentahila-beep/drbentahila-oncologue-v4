#!/usr/bin/env python3
"""Page arabe « Cancer de la thyroïde » (ar/cancer-thyroide-casablanca.html).

Usage : python3 scripts/arabe/cancer_thyroide_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ORL, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_orl, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-thyroide-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الغدة الدرقية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العقيدة، والبزل بالإبرة الدقيقة، والجراحة، واليود المشع والمتابعة. التكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة. د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE)),
    fil_orl("Cancer de la thyroïde", NOM),
    ('<h1 class="pg-h1">Cancer de la thyroïde à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de la thyroïde à Casablanca : nodule, cytoponction, chirurgie, iode radioactif et suivi. '
     "Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العقيدة، والبزل بالإبرة الدقيقة، والجراحة، واليود المشع والمتابعة. التكفّل '
     "عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، "
     "والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de la thyroïde à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Dans la grande majorité des cas, non : les formes les plus fréquentes se guérissent "
     "très bien.</li>",
     "<li><strong>هل هو خطير؟</strong> في أغلب الحالات، لا: فالأشكال الأكثر شيوعًا تُشفى بشكل جيد جدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal, parfois suivie d'un traitement par "
     "iode radioactif.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي، ويليها أحيانًا علاج باليود المشع.</li>"),
    ("<li><strong>Un traitement à vie ?</strong> Si toute la thyroïde est retirée, un comprimé d'hormone thyroïdienne chaque "
     "matin remplace sa fonction.</li>",
     "<li><strong>علاج مدى الحياة؟</strong> إذا استؤصلت الغدة الدرقية كلها، يعوّض قرص من هرمون الغدة الدرقية كل صباح "
     "وظيفتها.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (échographie, cytoponction, bilan "
     "sanguin) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الفحص بالصدى، والبزل بالإبرة الدقيقة، وتحاليل الدم) بالدار "
     "البيضاء.</li>"),
    ("<p>Les nodules (petites boules) de la thyroïde sont très fréquents et presque toujours bénins. L'échographie et, si "
     "besoin, une <strong>cytoponction</strong> (prélèvement de quelques cellules à l'aiguille fine, en consultation) "
     "permettent de faire la différence.</p>",
     "<p>عقيدات الغدة الدرقية (كتل صغيرة) شائعة جدًا وحميدة في جميع الحالات تقريبًا. ويتيح الفحص بالصدى، وعند الحاجة "
     "<strong>البزل بالإبرة الدقيقة</strong> (أخذ بضع خلايا بإبرة دقيقة، خلال الاستشارة)، التمييز بينها.</p>"),
    ("<li><strong>Les formes les plus fréquentes</strong> (papillaire et folliculaire, environ 9 cas sur 10) ont un "
     "excellent pronostic.</li>",
     "<li><strong>الأشكال الأكثر شيوعًا</strong> (الحليمي والجريبي، نحو 9 حالات من كل 10) لها مآل ممتاز.</li>"),
    ("<li><strong>La forme médullaire</strong>, plus rare, est parfois héréditaire : un test génétique est alors proposé, "
     "ainsi qu'à la famille.</li>",
     "<li><strong>الشكل اللبّي</strong>، الأندر، وراثي أحيانًا: يُقترح حينها فحص جيني، وكذلك للعائلة.</li>"),
    ("<li><strong>La forme anaplasique</strong>, rare, est plus agressive et demande une prise en charge rapide.</li>",
     "<li><strong>الشكل الكشمي</strong> (غير المتمايز)، النادر، أكثر عدوانية ويتطلب تكفّلًا سريعًا.</li>"),
    ("<p>Pour certaines formes fréquentes, après l'ablation complète de la thyroïde, un traitement par <strong>iode "
     "radioactif</strong> (une capsule à avaler) détruit les cellules thyroïdiennes restantes. Il nécessite une courte "
     "hospitalisation en chambre protégée et un régime pauvre en iode les semaines précédentes.</p>",
     "<p>بالنسبة لبعض الأشكال الشائعة، وبعد الاستئصال الكامل للغدة الدرقية، يُتلف علاج بـ<strong>اليود المشع</strong> "
     "(كبسولة تُبلع) خلايا الغدة الدرقية المتبقية. ويتطلب مبيتًا قصيرًا في المستشفى في غرفة محمية، ونظامًا غذائيًا فقيرًا "
     "باليود في الأسابيع السابقة.</p>"),
    ('<p>La <a href="radiotherapie-externe-casablanca">radiothérapie externe</a> et les <a '
     'href="therapies-ciblees-casablanca">thérapies ciblées</a> sont réservées à des situations particulières : formes rares '
     "ou agressives, maladie qui ne répond plus à l'iode, métastases.</p>",
     '<p>يُخصَّص <a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a> و<a '
     'href="therapies-ciblees-casablanca">العلاجات الموجّهة</a> لحالات خاصة: الأشكال النادرة أو العدوانية، والمرض الذي لم '
     "يعد يستجيب لليود، والنقائل.</p>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> une cicatrice visible ?</span></summary>",
     "<summary>هل ستكون لي ندبة ظاهرة؟</summary>"),
    ("<summary><span class=q>Ma voix <span class=nw>sera-t-elle</span> touchée ?</span></summary>",
     "<summary>هل سيتأثر صوتي؟</summary>"),
    ("<summary><span class=q>L'iode radioactif <span class=nw>est-il</span> dangereux pour mes proches ?</span></summary>",
     "<summary>هل اليود المشع خطير على أقاربي؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien, votre "
     "endocrinologue et votre médecin nucléaire.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاحك، وطبيب الغدد، وطبيب الطب النووي.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus d'échographie, de cytoponction et d'opération si elle a eu lieu, "
     "derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الفحص بالصدى والبزل والعملية إن أُجريت، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le cancer de la thyroïde <span class=nw>est-il</span> grave ?</span></summary>",
     "<summary>هل سرطان الغدة الدرقية خطير؟</summary>"),
    ("<summary><span class=q>Tous les nodules de la thyroïde <span class=nw>sont-ils</span> des cancers ?</span></summary>",
     "<summary>هل كل عقيدات الغدة الدرقية سرطانات؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que le traitement par iode radioactif ?</span></summary>",
     "<summary>ما هو العلاج باليود المشع؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Thyroid Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre la stratégie "
     "chirurgicale (vs thyroïdectomie totale), les indications de l'iode radioactif et les nouvelles thérapies ciblées pour "
     "les formes avancées.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الغدة الدرقية.</strong> ما الذي "
     "تغيّره: تؤطّر الاستراتيجية الجراحية (الاستئصال الجزئي مقابل الاستئصال الكلي للغدة الدرقية)، ودواعي اليود المشع، "
     "والعلاجات الموجّهة الجديدة للأشكال المتقدمة.</li>"),
    ("<li><strong>NCCN — Thyroid Carcinoma Guidelines.</strong> Ce que ça change : actualise la classification du risque, "
     "les schémas d'hormonothérapie freinatrice, les indications des thérapies ciblées.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانة الغدة الدرقية.</strong> ما الذي تغيّره: تحيّن "
     "تصنيف الخطر، وبروتوكولات العلاج الهرموني الكابح، ودواعي العلاجات الموجّهة.</li>"),
    ("<li><strong>ATA (American Thyroid Association) — Management Guidelines for Differentiated Thyroid Cancer.</strong> Ce "
     "que ça change : référence internationale pour la stratification du risque et le suivi par thyroglobuline.</li>",
     "<li><strong>الجمعية الأمريكية للغدة الدرقية (ATA): إرشادات التكفّل بسرطان الغدة الدرقية المتمايز.</strong> ما الذي "
     "تغيّره: مرجع دولي لتصنيف الخطر والمتابعة بالثيروغلوبولين.</li>"),
    ("<li><strong>ETA (European Thyroid Association) — Guidelines on Medullary Thyroid Cancer.</strong> Ce que ça change : "
     "encadre la prise en charge des formes médullaires et le conseil génétique RET / NEM 2.</li>",
     "<li><strong>الجمعية الأوروبية للغدة الدرقية (ETA): إرشادات سرطان الغدة الدرقية اللبّي.</strong> ما الذي تغيّره: "
     "تؤطّر التكفّل بالأشكال اللبّية والاستشارة الوراثية (<span class=nw><bdi>RET / NEM 2</bdi></span>).</li>"),
    ("<li><strong>OMS / WHO Classification of Endocrine and Neuroendocrine Tumours (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (papillaire, folliculaire, médullaire, peu différencié, anaplasique) "
     "intégrée dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الغدد الصماء والأورام العصبية الصماوية (الطبعة الخامسة)."
     "</strong> ما الذي تغيّره: توحّد المصطلحات التشريحية المرضية (الحليمي، والجريبي، واللبّي، وضعيف التمايز، والكشمي) "
     "المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de la thyroïde": f"فهم {NOM}",
    "La thyroïde est une petite glande en forme de papillon, à la base du cou. Elle fabrique des hormones qui règlent de "
    "nombreuses fonctions du corps.":
        "الغدة الدرقية غدة صغيرة على شكل فراشة، في أسفل العنق. وتصنع هرمونات تنظّم العديد من وظائف الجسم.",
    "Un nodule n'est pas forcément un cancer": "العقيدة ليست بالضرورة سرطانًا",
    "Plusieurs types de cancer": "عدة أنواع من السرطان",
    "Échographie de la thyroïde et du cou": "الفحص بالصدى للغدة الدرقية والعنق",
    "Décrire le nodule et rechercher des ganglions": "وصف العقيدة والبحث عن عقد لمفاوية",
    "Cytoponction": "البزل بالإبرة الدقيقة",
    "Prélever des cellules du nodule pour savoir s'il est bénin ou non":
        "أخذ خلايا من العقيدة لمعرفة ما إذا كانت حميدة أم لا",
    "Prise de sang": "تحليل الدم",
    "Vérifier le fonctionnement de la thyroïde ; doser des marqueurs selon le type":
        "التحقق من عمل الغدة الدرقية؛ وقياس واسمات حسب النوع",
    "Examen des cordes vocales": "فحص الحبال الصوتية",
    "Avoir une référence avant l'opération": "الحصول على مرجع قبل العملية",
    "La chirurgie": "الجراحة",
    "Elle retire la moitié de la thyroïde pour les petits cancers à faible risque, ou toute la thyroïde dans les autres "
    "cas, avec parfois les ganglions du cou. L'hospitalisation est courte.":
        "تستأصل نصف الغدة الدرقية للسرطانات الصغيرة ذات الخطر المنخفض، أو الغدة كلها في الحالات الأخرى، مع العقد "
        "اللمفاوية للعنق أحيانًا. والمبيت في المستشفى قصير.",
    "L'iode radioactif": "اليود المشع",
    "L'hormone thyroïdienne": "هرمون الغدة الدرقية",
    "Après l'ablation complète, un comprimé quotidien d'hormone thyroïdienne remplace la fonction de la glande. Sa dose "
    "est ajustée par des prises de sang régulières.":
        "بعد الاستئصال الكامل، يعوّض قرص يومي من هرمون الغدة الدرقية وظيفة الغدة. وتُضبط جرعته بتحاليل دم منتظمة.",
    "Les autres traitements": "العلاجات الأخرى",
    "Une petite cicatrice horizontale à la base du cou, qui s'estompe nettement en quelques mois.":
        "ندبة أفقية صغيرة في أسفل العنق، تبهت بوضوح في بضعة أشهر.",
    "Le chirurgien protège avec soin le nerf des cordes vocales. Une voix enrouée passagère est possible ; elle récupère le "
    "plus souvent.":
        "يحمي الجرّاح بعناية عصب الحبال الصوتية. وقد تحدث بحّة عابرة في الصوت؛ ويتعافى الصوت في الغالب.",
    "Pendant quelques jours après le traitement, des précautions simples sont nécessaires (distance avec les enfants et les "
    "femmes enceintes, hygiène). Elles vous sont expliquées en détail.":
        "خلال بضعة أيام بعد العلاج، تلزم احتياطات بسيطة (الابتعاد عن الأطفال والنساء الحوامل، والنظافة). وتُشرح لك "
        "بالتفصيل.",
    "Oui. Il est seulement recommandé d'attendre quelques mois après un traitement par iode radioactif avant une "
    "grossesse.":
        "نعم. يُنصح فقط بالانتظار بضعة أشهر بعد العلاج باليود المشع قبل الحمل.",
    "Dans la grande majorité des cas, non : les formes les plus fréquentes se guérissent très bien. Certaines formes rares "
    "demandent un traitement plus important.":
        "في أغلب الحالات، لا: فالأشكال الأكثر شيوعًا تُشفى بشكل جيد جدًا. وتتطلب بعض الأشكال النادرة علاجًا أكبر.",
    "Non, la grande majorité sont bénins. L'échographie et la cytoponction permettent de faire la différence.":
        "لا، فأغلبها حميدة. ويتيح الفحص بالصدى والبزل بالإبرة الدقيقة التمييز بينها.",
    "Une capsule d'iode radioactif, captée par les cellules thyroïdiennes restantes, qui les détruit de l'intérieur. Il se "
    "fait lors d'une courte hospitalisation.":
        "كبسولة من اليود المشع، تلتقطها خلايا الغدة الدرقية المتبقية، فتُتلفها من الداخل. ويُجرى خلال مبيت قصير في "
        "المستشفى.",
    "Pourquoi un traitement hormonal à vie ?": "لماذا علاج هرموني مدى الحياة؟",
    "Parce qu'après l'ablation de toute la thyroïde, le corps ne fabrique plus ces hormones indispensables. Un comprimé "
    "quotidien les remplace.":
        "لأنه بعد استئصال الغدة الدرقية كلها، لا يعود الجسم يصنع هذه الهرمونات الضرورية. ويعوّضها قرص يومي.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des prises de sang et des échographies du cou régulières, pendant plusieurs années.":
        "بتحاليل دم وفحوصات بالصدى للعنق منتظمة، لعدة سنوات.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", ORL, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحليمية للغدة الدرقية", "السرطانة الجريبية",
                                                   "السرطانة اللبّية", "السرطانة الكشمية"],
             possibleTreatment=["الاستئصال الكلي للغدة الدرقية أو استئصال الفص", "تجريف العقد اللمفاوية للعنق",
                                "العلاج باليود المشع (اليود 131)", "العلاج الهرموني التعويضي أو الكابح",
                                "العلاج بالأشعة الخارجية للعنق (IMRT/VMAT)", "العلاج الموجّه",
                                "العلاج الكيميائي في المرحلة المتقدمة"],
             typicalTest=["الفحص بالصدى للغدة الدرقية (تصنيف TI-RADS)", "البزل بالإبرة الدقيقة (تصنيف Bethesda)",
                          "التحاليل البيولوجية (TSH، والكالسيتونين عند الاشتباه في الشكل اللبّي)",
                          "سكانير العنق والصدر للأشكال الممتدة", "البحث عن جين RET (الشكل اللبّي العائلي)"])})
