#!/usr/bin/env python3
"""Page arabe « Cancer du rectum » (ar/cancer-rectum-casablanca.html).

Usage : python3 scripts/arabe/cancer_rectum_ar.py && python3 scripts/arabe/langue.py
Le fil d'Ariane français renvoie « Cancers digestifs » vers la page côlon : corrigé ici vers la rubrique.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import SITE, mois, page  # noqa: E402

SLUG = "cancer-rectum-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المستقيم"
DIGESTIFS = "السرطانات الهضمية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والعلاج بالأشعة والعلاج الكيميائي قبل الجراحة، والحفاظ "
               "على العاصرة. التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancer-colon-casablanca">Cancers digestifs</a> › Cancer '
     "du rectum</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-digestifs-casablanca">{DIGESTIFS}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer du rectum à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du rectum à Casablanca : signes, IRM, radiothérapie et chimiothérapie avant la chirurgie, '
     "préservation du sphincter. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والعلاج بالأشعة والعلاج الكيميائي قبل '
     "الجراحة، والحفاظ على العاصرة. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق "
     "الوطني لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du rectum à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Découvert tôt, il se guérit très bien. Les formes plus étendues se traitent aussi "
     "avec de bons résultats grâce à l'association de plusieurs traitements.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، يُشفى بشكل جيد جدًا. والأشكال الأكثر امتدادًا تُعالَج أيضًا "
     "بنتائج جيدة بفضل الجمع بين عدة علاجات.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie, souvent précédée d'une radiothérapie et d'une chimiothérapie "
     "pour réduire la tumeur.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة، التي يسبقها غالبًا علاج بالأشعة وعلاج كيميائي لتقليص الورم.</li>"),
    ("<li><strong>Vais-je avoir une poche ?</strong> Tout est fait pour l'éviter. Quand elle est nécessaire, elle est souvent "
     "temporaire.</li>",
     "<li><strong>هل سأحمل كيسًا؟</strong> يُبذل كل شيء لتجنّبه. وحين يكون ضروريًا، يكون غالبًا مؤقتًا.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (endoscopie, biopsies, IRM) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (التنظير الداخلي، والخزعات، والرنين المغناطيسي) بالدار "
     "البيضاء.</li>"),
    ("<p>La <strong>chirurgie</strong> seule suffit souvent. Elle retire la partie du rectum atteinte avec la graisse qui "
     "l'entoure et contient les ganglions, ce qui réduit fortement le risque de récidive.</p>",
     "<p>تكفي <strong>الجراحة</strong> وحدها غالبًا. فهي تستأصل الجزء المصاب من المستقيم مع الدهون المحيطة به التي تضم "
     "العقد اللمفاوية، مما يقلّل كثيرًا خطر الانتكاس.</p>"),
    ("<p>Un traitement est donné <strong>avant la chirurgie</strong> pour réduire la tumeur, diminuer le risque de récidive "
     "et augmenter les chances de conserver le sphincter :</p>",
     "<p>يُعطى علاج <strong>قبل الجراحة</strong> لتقليص الورم، وتقليل خطر الانتكاس، وزيادة فرص الحفاظ على العاصرة:</p>"),
    ('<li>une <a href="radiotherapie-externe-casablanca">radiothérapie</a> du bassin, associée à une <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a> en comprimés qui la rend plus efficace ;</li>',
     '<li><a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> للحوض، مقرون بـ<a href="chimiotherapie-casablanca">'
     "علاج كيميائي</a> على شكل أقراص يجعله أكثر فعالية؛</li>"),
    ("<p>Les traitements médicaux (chimiothérapie, <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>, <a "
     'href="immunotherapie-casablanca">immunothérapie</a> selon le profil de la tumeur) visent à contrôler la maladie le '
     "plus longtemps possible. Des métastases peu nombreuses peuvent parfois être retirées ou traitées par <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>.</p>',
     '<p>تهدف العلاجات الدوائية (العلاج الكيميائي، و<a href="therapies-ciblees-casablanca">العلاج الموجّه</a>، و<a '
     'href="immunotherapie-casablanca">العلاج المناعي</a> حسب نمط الورم) إلى السيطرة على المرض أطول مدة ممكنة. ويمكن '
     'أحيانًا استئصال النقائل القليلة العدد أو علاجها بـ<a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج '
     "بالأشعة التجسيمي</a>.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> avoir une poche (stomie) ?</span></summary>",
     "<summary>هل سأحمل كيسًا (فغرة)؟</summary>"),
    ("<summary><span class=q>La radiothérapie du bassin <span class=nw>est-elle</span> difficile ?</span></summary>",
     "<summary>هل العلاج بالأشعة للحوض صعب؟</summary>"),
    ("<summary><span class=q>Ma vie intime et ma fertilité <span class=nw>seront-elles</span> touchées ?</span></summary>",
     "<summary>هل ستتأثر حياتي الحميمة وخصوبتي؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gastro-entérologue, "
     "votre chirurgien digestif et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الجهاز الهضمي، وجرّاح الجهاز الهضمي، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus d'endoscopie et de biopsie, IRM et scanner sur CD ou clé USB, derniers "
     "bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير التنظير الداخلي والخزعة، والرنين المغناطيسي والسكانير على قرص مدمج أو "
     "مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> éviter l'opération ?</span></summary>",
     "<summary>هل يمكن تجنّب العملية؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Rectal Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre les indications du "
     "traitement avant la chirurgie (radio-chimiothérapie ou traitement néo-adjuvant total) selon le stade et le risque "
     "local.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان المستقيم.</strong> ما الذي "
     "تغيّره: تؤطّر دواعي العلاج قبل الجراحة (العلاج الإشعاعي الكيميائي أو العلاج المُمهِّد الشامل) حسب المرحلة والخطر "
     "الموضعي.</li>"),
    ("<li><strong>NCCN — Rectal Cancer Guidelines.</strong> Ce que ça change : actualise les schémas thérapeutiques "
     "(radio-chimiothérapie classique vs hypofractionnée, traitement néo-adjuvant total), les indications de "
     "l'immunothérapie en cas de profil MSI instable et les conditions de la surveillance active après réponse clinique "
     "complète.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان المستقيم.</strong> ما الذي تغيّره: تحيّن الخطط "
     "العلاجية (العلاج الإشعاعي الكيميائي التقليدي مقابل المجزّأ بجرعات أعلى، والعلاج المُمهِّد الشامل)، ودواعي العلاج "
     "المناعي في حالة النمط غير المستقر (MSI)، وشروط المراقبة النشطة بعد استجابة سريرية كاملة.</li>"),
    ("<li><strong>ASCO — Recommendations on locally advanced rectal cancer.</strong> Ce que ça change : précise les critères "
     "de sélection pour le traitement néo-adjuvant total et la place de la surveillance active.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول سرطان المستقيم المتقدم موضعيًا.</strong> ما "
     "الذي تغيّره: تحدّد معايير اختيار المرضى للعلاج المُمهِّد الشامل ومكانة المراقبة النشطة.</li>"),
    ("<li><strong>ESTRO — ACROP guidelines on target volume delineation for rectal cancer.</strong> Ce que ça change : "
     "encadre les volumes cibles, les contraintes dosimétriques pour les organes à risque (intestin grêle, vessie, gonades) "
     "et l'optimisation IMRT/VMAT.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إرشادات لجنة ACROP لتحديد الأحجام المستهدفة في "
     "سرطان المستقيم.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة، وقيود الجرعة للأعضاء المعرّضة للخطر (الأمعاء "
     "الدقيقة، والمثانة، والغدد التناسلية)، وتحسين تقنيتي <bdi>IMRT/VMAT</bdi>.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Digestive System (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (adénocarcinome, ses variantes, marqueurs MSI/MMR, RAS, BRAF) intégrée "
     "dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز الهضمي (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية (السرطانة الغدية وأنواعها، والواسمات <bdi>MSI/MMR, RAS, BRAF</bdi>) المدرجة في "
     "تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du rectum": f"فهم {NOM}",
    "Le rectum est la dernière partie du gros intestin, juste avant l'anus. Le cancer du rectum se manifeste souvent par du "
    "sang dans les selles ou un changement du transit.":
        "المستقيم هو الجزء الأخير من الأمعاء الغليظة، قبل فتحة الشرج مباشرة. ويظهر سرطان المستقيم غالبًا بدم في البراز أو "
        "تغيّر في العبور المعوي.",
    "Pourquoi la hauteur de la tumeur compte": "لماذا يهمّ ارتفاع الورم",
    "La distance entre la tumeur et l'anus (le sphincter) est un élément clé. Elle guide le traitement et détermine la "
    "possibilité de conserver le sphincter, et donc d'éviter une poche définitive.":
        "المسافة بين الورم وفتحة الشرج (العاصرة) عنصر أساسي. فهي توجّه العلاج وتحدّد إمكانية الحفاظ على العاصرة، ومن ثم "
        "تجنّب كيس دائم.",
    "L'IRM, examen central": "الرنين المغناطيسي، فحص محوري",
    "L'IRM du bassin mesure précisément la tumeur, sa profondeur et l'atteinte des ganglions voisins. C'est elle qui permet "
    "de savoir si un traitement avant la chirurgie est nécessaire.":
        "يقيس الرنين المغناطيسي للحوض بدقة الورم وعمقه وإصابة العقد اللمفاوية المجاورة. وهو الذي يتيح معرفة ما إذا كان "
        "العلاج قبل الجراحة ضروريًا.",
    "Toucher rectal": "الفحص الشرجي بالإصبع",
    "Un examen simple qui permet souvent de sentir une tumeur basse": "فحص بسيط يتيح غالبًا تحسّس ورم منخفض",
    "Endoscopie (rectoscopie ou coloscopie) et biopsies": "التنظير الداخلي (تنظير المستقيم أو القولون) والخزعات",
    "Voir la tumeur, mesurer sa hauteur, confirmer le cancer": "رؤية الورم، وقياس ارتفاعه، وتأكيد السرطان",
    "IRM du bassin": "الرنين المغناطيسي للحوض",
    "Mesurer la tumeur et voir si elle touche les ganglions voisins":
        "قياس الورم ومعرفة ما إذا كان يصيب العقد اللمفاوية المجاورة",
    "Scanner du thorax, de l'abdomen et du bassin": "سكانير الصدر والبطن والحوض",
    "Vérifier l'absence d'atteinte du foie ou des poumons": "التحقق من عدم إصابة الكبد أو الرئتين",
    "Prise de sang (marqueur ACE)": "تحليل الدم (الواسم ACE)",
    "Servir de référence pour la surveillance": "مرجع للمراقبة",
    "Quand la tumeur est petite": "حين يكون الورم صغيرًا",
    "Quand la tumeur est plus étendue": "حين يكون الورم أكثر امتدادًا",
    "parfois une chimiothérapie plus complète, avant ou après la radiothérapie.":
        "وأحيانًا علاج كيميائي أشمل، قبل العلاج بالأشعة أو بعده.",
    "La chirurgie a lieu ensuite. Quand la tumeur a complètement disparu après le traitement, une simple surveillance "
    "rapprochée peut, dans certains cas, être proposée à la place de l'opération.":
        "ثم تُجرى الجراحة. وحين يختفي الورم تمامًا بعد العلاج، يمكن في بعض الحالات اقتراح مراقبة عن قرب بدل العملية.",
    "Tout le traitement est pensé pour conserver le sphincter. Une poche temporaire est parfois posée pour protéger la "
    "cicatrice, puis refermée. Une poche définitive n'est nécessaire que si la tumeur est très proche de l'anus. Une "
    "infirmière spécialisée vous accompagne si besoin.":
        "صُمّم العلاج كله للحفاظ على العاصرة. وقد يوضع أحيانًا كيس مؤقت لحماية الندبة، ثم يُغلق. ولا يكون الكيس الدائم "
        "ضروريًا إلا إذا كان الورم قريبًا جدًا من فتحة الشرج. وترافقك ممرضة متخصصة عند الحاجة.",
    "Les séances sont courtes et indolores. En fin de traitement, des envies plus fréquentes d'aller à la selle ou d'uriner "
    "et une irritation locale sont possibles ; elles sont traitées et passagères.":
        "الجلسات قصيرة وغير مؤلمة. وفي نهاية العلاج، قد تحدث رغبة أكثر تكرارًا في التبرز أو التبول وتهيّج موضعي؛ وهي "
        "تُعالَج وعابرة.",
    "Comment fonctionnera mon intestin après ?": "كيف ستعمل أمعائي بعد ذلك؟",
    "Les selles peuvent être plus fréquentes ou plus urgentes pendant plusieurs mois. Une alimentation adaptée et une "
    "rééducation aident à retrouver un rythme confortable.":
        "قد يكون التبرز أكثر تكرارًا أو إلحاحًا لعدة أشهر. وتساعد تغذية ملائمة وإعادة تأهيل على استعادة وتيرة مريحة.",
    "Les traitements du bassin peuvent avoir un impact. Parlez-en avant de commencer : une préservation de la fertilité "
    "peut être organisée et des solutions existent pour la vie intime.":
        "قد يكون لعلاجات الحوض أثر. تحدّث عن ذلك قبل البدء: إذ يمكن تنظيم الحفاظ على الخصوبة، وتوجد حلول للحياة الحميمة.",
    "Quels sont les signes du cancer du rectum ?": "ما علامات سرطان المستقيم؟",
    "Du sang dans les selles, un changement du transit, des envies fréquentes et pressantes d'aller à la selle ou une "
    "sensation d'évacuation incomplète. Ces signes ont souvent une cause bénigne mais doivent faire consulter.":
        "دم في البراز، أو تغيّر في العبور المعوي، أو رغبة متكررة وملحّة في التبرز، أو إحساس بإفراغ غير كامل. ولهذه "
        "العلامات غالبًا سبب حميد، لكنها تستوجب الاستشارة.",
    "Pourquoi faire une radiothérapie avant l'opération ?": "لماذا العلاج بالأشعة قبل العملية؟",
    "Pour réduire la tumeur, diminuer le risque qu'elle revienne au même endroit et augmenter les chances de conserver le "
    "sphincter.":
        "لتقليص الورم، وتقليل خطر عودته في المكان نفسه، وزيادة فرص الحفاظ على العاصرة.",
    "Combien de temps dure le traitement avant la chirurgie ?": "كم يدوم العلاج قبل الجراحة؟",
    "La radiothérapie dure de 1 à 5 semaines selon le protocole. La chirurgie a lieu quelques semaines après, le temps que "
    "la tumeur réponde au traitement.":
        "يدوم العلاج بالأشعة من أسبوع إلى 5 أسابيع حسب البروتوكول. وتُجرى الجراحة بعد بضعة أسابيع، وهو الوقت اللازم "
        "لاستجابة الورم للعلاج.",
    "Parfois. Si la tumeur a complètement disparu après le traitement, une surveillance rapprochée peut être proposée dans "
    "certains cas, avec une chirurgie seulement si elle réapparaît.":
        "أحيانًا. إذا اختفى الورم تمامًا بعد العلاج، يمكن اقتراح مراقبة عن قرب في بعض الحالات، مع اللجوء إلى الجراحة فقط "
        "إذا عاد للظهور.",
    "Non avec la radiothérapie et la chimiothérapie en comprimés. Certaines chimiothérapies plus complètes peuvent les "
    "éclaircir, temporairement.":
        "لا مع العلاج بالأشعة والعلاج الكيميائي على شكل أقراص. وقد تجعله بعض أنواع العلاج الكيميائي الأشمل يخفّ، بشكل "
        "مؤقت.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للمستقيم"],
             possibleTreatment=["الجراحة مع الاستئصال الكامل للمساريقا المستقيمية", "العلاج بالأشعة للحوض (IMRT/VMAT)",
                                "العلاج الإشعاعي الكيميائي قبل الجراحة (المُمهِّد)",
                                "العلاج المُمهِّد الشامل (علاج إشعاعي كيميائي مع علاج كيميائي كامل قبل الجراحة)",
                                "العلاج الكيميائي بعد الجراحة (المساعد)", "العلاج الكيميائي في المرحلة النقيلية",
                                "العلاج الموجّه", "العلاج المناعي حسب النمط"],
             typicalTest=["الفحص الشرجي بالإصبع", "تنظير المستقيم والسيني أو تنظير القولون الكامل مع الخزعات",
                          "الرنين المغناطيسي للحوض (التقييم الموضعي والجهوي)", "سكانير الصدر والبطن والحوض",
                          "الواسم الورمي ACE", "حالة MSI/MMR (عدم استقرار السواتل الدقيقة)",
                          "البحث عن الطفرات (RAS، BRAF) في المرحلة النقيلية"])})
    # fil d'Ariane des données structurées : même correction que le lien visible
    f = f"ar/{SLUG}.html"
    s = open(f, encoding="utf-8").read()
    s = s.replace(f'"item":"{SITE}/cancer-colon-casablanca"', f'"item":"{SITE}/cancers-digestifs-casablanca"')
    open(f, "w", encoding="utf-8").write(s)
