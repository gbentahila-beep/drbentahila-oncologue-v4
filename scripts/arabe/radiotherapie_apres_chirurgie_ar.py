#!/usr/bin/env python3
"""Page arabe « Radiothérapie après chirurgie » (ar/radiotherapie-apres-chirurgie-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_apres_chirurgie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-apres-chirurgie-casablanca"
DATE = "2026-12-05"
NOM = "العلاج بالأشعة بعد الجراحة"
TITRE = f"{NOM}: لماذا ومتى؟"
DESCRIPTION = (f"{NOM}: لماذا يُقترح، ومتى يبدأ، ومدته حسب نوع السرطان، ومراحله. د. غيثة بنتهيلة، الدار البيضاء.")
PL = "Place de la radiothérapie après l'opération"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Radiothérapie '
     "après chirurgie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Radiothérapie après chirurgie : pourquoi, quand et comment ?</h1>',
     f'<h1 class="pg-h1">{NOM}: لماذا ومتى وكيف؟</h1>'),
    ('<p class="pg-lead"><strong>Après une opération, la radiothérapie sert à détruire les cellules cancéreuses invisibles '
     "qui pourraient rester autour de la zone opérée.</strong> Elle réduit le risque que le cancer revienne au même endroit. "
     "Elle commence en général quelques semaines après l'intervention, une fois la cicatrice consolidée. Elle n'est pas "
     "systématique : elle dépend des résultats de l'analyse de la tumeur enlevée.</p>",
     '<p class="pg-lead"><strong>بعد العملية الجراحية، يُستعمل العلاج بالأشعة لتدمير الخلايا السرطانية غير المرئية التي '
     "قد تبقى حول المنطقة التي أُجريت فيها الجراحة.</strong> فهو يقلّل خطر عودة السرطان في المكان نفسه. ويبدأ عادة بعد "
     "بضعة أسابيع من الجراحة، بعد التئام الندبة. وليس إجراءً تلقائيًا: إذ يتوقف على نتائج تحليل الورم المستأصَل.</p>"),
    ('alt="Radiothérapie après chirurgie"', f'alt="{NOM}"'),
    ('<a href="#pourquoi">Pourquoi une radiothérapie après l\'opération ?</a><a href="#delais">Quand commence-t-elle et '
     "combien de temps dure-t-elle ?</a>",
     '<a href="#pourquoi">لماذا العلاج بالأشعة بعد العملية؟</a><a href="#delais">متى يبدأ وكم يدوم؟</a>'),
    ("<h2 id=\"delais\">Quand commence-t-elle et combien de temps <span class=nw>dure-t-elle</span> ?</h2>",
     '<h2 id="delais">متى يبدأ وكم يدوم؟</h2>'),
    (f'data-label="{PL}"', 'data-label="مكانة العلاج بالأشعة بعد العملية"'),
    ('<td data-label="Cancer"><a href="cancer-endometre-casablanca">Endomètre</a>, <a '
     'href="cancer-col-uterus-casablanca">col de l\'utérus</a></td>',
     '<td data-label="السرطان"><a href="cancer-endometre-casablanca">بطانة الرحم</a>، <a '
     'href="cancer-col-uterus-casablanca">عنق الرحم</a></td>'),
    ("Selon le stade ; parfois une <a href=\"curietherapie-casablanca\">curiethérapie</a> seule</td>",
     'حسب المرحلة؛ وأحيانًا <a href="curietherapie-casablanca">علاج إشعاعي موضعي</a> وحده</td>'),
    ("<li><strong>La consultation</strong> : le médecin relit le compte rendu opératoire et l'analyse de la tumeur, vous "
     "examine et vous explique le traitement.</li>",
     "<li><strong>الاستشارة</strong>: يعيد الطبيب قراءة التقرير الجراحي وتحليل الورم، ويفحصك ويشرح لك العلاج.</li>"),
    ("<li><strong>Le scanner de préparation</strong> : il permet de définir précisément la zone à traiter et les organes à "
     "protéger.</li>",
     "<li><strong>فحص السكانير التحضيري</strong>: يتيح التحديد الدقيق للمنطقة المراد علاجها والأعضاء التي يجب حمايتها.</li>"),
    ("<li><strong>Les séances</strong> : quelques minutes, indolores, en semaine. Voir <a "
     'href="radiotherapie-deroulement-seance-casablanca">le déroulement d\'une séance</a>.</li>',
     "<li><strong>الجلسات</strong>: بضع دقائق، غير مؤلمة، خلال أيام الأسبوع. اطّلع على <a "
     'href="radiotherapie-deroulement-seance-casablanca">مراحل الجلسة</a>.</li>'),
    ("<li><strong>Le suivi</strong> : une consultation régulière pendant le traitement, puis une surveillance après.</li>",
     "<li><strong>المتابعة</strong>: استشارة منتظمة خلال العلاج، ثم مراقبة بعده.</li>"),
    ("<p>Les effets dépendent de la zone : surtout fatigue et rougeur de la peau. Voir <a "
     'href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la radiothérapie</a>.</p>',
     "<p>تتوقف الآثار على المنطقة المعالَجة: أساسًا التعب واحمرار الجلد. اطّلع على <a "
     'href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Après votre opération, elle "
     "étudie les résultats avec votre chirurgien, vous dit si une radiothérapie est utile, la planifie et assure le "
     "suivi.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بعد عمليتك، "
     "تدرس النتائج مع جرّاحك، وتخبرك إن كان العلاج بالأشعة مفيدًا، وتخطّط له وتتولى المتابعة.</p>"),
    ("<p><strong>À apporter :</strong> compte rendu opératoire, compte rendu d'anatomopathologie, imageries avant "
     "l'opération.</p>",
     "<p><strong>ما يجب إحضاره:</strong> التقرير الجراحي، وتقرير التشريح المرضي، وفحوصات التصوير السابقة للعملية.</p>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> toujours nécessaire ?</span></summary>",
     "<summary>هل هو ضروري دائمًا؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-elle</span> abîmer la cicatrice ?</span></summary>",
     "<summary>هل يمكن أن يُتلف الندبة؟</summary>"),
]

D = {
    "Pourquoi une radiothérapie après l'opération ?": "لماذا العلاج بالأشعة بعد العملية؟",
    "Selon le cancer": "حسب نوع السرطان",
    "Comment se passe le traitement ?": "كيف يجري العلاج؟",
    "Questions fréquentes sur la radiothérapie après chirurgie": "أسئلة شائعة حول العلاج بالأشعة بعد الجراحة",
    "Le chirurgien enlève la tumeur visible, mais quelques cellules microscopiques peuvent rester, invisibles même à "
    "l'imagerie. La radiothérapie est proposée quand ce risque est réel, par exemple si :":
        "يستأصل الجرّاح الورم المرئي، لكن بعض الخلايا المجهرية قد تبقى، ولا تظهر حتى في فحوصات التصوير. ويُقترح العلاج "
        "بالأشعة حين يكون هذا الخطر حقيقيًا، مثلًا إذا:",
    "la tumeur était proche du bord de la zone enlevée ;": "كان الورم قريبًا من حافة المنطقة المستأصَلة؛",
    "des ganglions étaient atteints ;": "كانت هناك عقد لمفاوية مصابة؛",
    "la tumeur était grande ou d'un type plus agressif ;": "كان الورم كبيرًا أو من نوع أكثر عدوانية؛",
    "la chirurgie a conservé l'organe, comme dans le cancer du sein.": "حافظت الجراحة على العضو، كما في سرطان الثدي.",
    "La décision se prend à partir du compte rendu de l'analyse de la tumeur (anatomopathologie), en pesant le bénéfice "
    "attendu et les effets possibles.":
        "يُتخذ القرار انطلاقًا من تقرير تحليل الورم (التشريح المرضي)، بالموازنة بين الفائدة المنتظرة والآثار المحتملة.",
    "Situation": "الحالة",
    "En général": "عمومًا",
    "Radiothérapie seule après l'opération": "علاج بالأشعة وحده بعد العملية",
    "Début 4 à 8 semaines après l'intervention, le temps de la cicatrisation":
        "البدء بعد 4 إلى 8 أسابيع من الجراحة، وهو الوقت اللازم لالتئام الجرح",
    "Chimiothérapie prévue": "علاج كيميائي مبرمج",
    "Le plus souvent faite d'abord ; la radiothérapie commence ensuite":
        "يُجرى في الغالب أولًا؛ ثم يبدأ العلاج بالأشعة بعده",
    "Hormonothérapie prévue": "علاج هرموني مبرمج",
    "Elle peut être commencée avant, pendant ou après la radiothérapie":
        "يمكن بدؤه قبل العلاج بالأشعة أو خلاله أو بعده",
    "Durée du traitement": "مدة العلاج",
    "D'une à six semaines selon le cancer, avec des séances courtes en semaine":
        "من أسبوع إلى ستة أسابيع حسب نوع السرطان، بجلسات قصيرة خلال أيام الأسبوع",
    "Il ne faut pas trop retarder le début sans raison médicale. Si votre cicatrice pose problème, signalez-le : le "
    "calendrier sera adapté.":
        "لا ينبغي تأخير البدء كثيرًا دون سبب طبي. وإذا كانت ندبتك تطرح مشكلة، فأخبر طبيبك: سيُكيَّف الجدول الزمني.",
    "Cancer": "السرطان",
    PL: "مكانة العلاج بالأشعة بعد العملية",
    "Sein": "الثدي",
    "Presque toujours après une chirurgie qui conserve le sein ; après l'ablation du sein, selon la taille de la tumeur et "
    "les ganglions":
        "في كل الحالات تقريبًا بعد جراحة تحافظ على الثدي؛ وبعد استئصال الثدي، حسب حجم الورم والعقد اللمفاوية",
    "Prostate": "البروستاتا",
    "Selon l'analyse de la tumeur, ou plus tard si le PSA remonte":
        "حسب تحليل الورم، أو لاحقًا إذا عاد مؤشر PSA إلى الارتفاع",
    "Cancers ORL": "سرطانات الأنف والأذن والحنجرة",
    "Fréquente, parfois associée à une chimiothérapie": "شائع، ويُقرن أحيانًا بعلاج كيميائي",
    "Rectum": "المستقيم",
    "Le plus souvent donnée avant l'opération plutôt qu'après": "يُعطى في الغالب قبل العملية لا بعدها",
    "Sarcomes": "الساركومات",
    "Souvent, pour réduire le risque de récidive locale": "في الغالب، لتقليل خطر الانتكاس الموضعي",
    "Vous avez été opéré et une radiothérapie est envisagée ?": "أُجريت لك عملية ويُنظر في علاج بالأشعة؟",
    "Pourquoi faire une radiothérapie si la tumeur a été enlevée ?": "لماذا العلاج بالأشعة إذا كان الورم قد استؤصل؟",
    "Parce que des cellules invisibles peuvent rester autour de la zone opérée. La radiothérapie réduit le risque que le "
    "cancer revienne au même endroit.":
        "لأن خلايا غير مرئية قد تبقى حول المنطقة التي أُجريت فيها الجراحة. والعلاج بالأشعة يقلّل خطر عودة السرطان في "
        "المكان نفسه.",
    "Combien de temps après l'opération commence-t-elle ?": "بعد كم من الوقت من العملية يبدأ؟",
    "En général 4 à 8 semaines après, le temps de la cicatrisation. Si une chimiothérapie est prévue, elle est souvent faite "
    "avant.":
        "عادة بعد 4 إلى 8 أسابيع، وهو الوقت اللازم لالتئام الجرح. وإذا كان علاج كيميائي مبرمجًا، فإنه يُجرى غالبًا قبله.",
    "Non. Elle dépend du type de cancer et des résultats de l'analyse de la tumeur enlevée.":
        "لا. فهو يتوقف على نوع السرطان ونتائج تحليل الورم المستأصَل.",
    "Selon le cancer, le traitement dure d'une à six semaines, avec des séances courtes en semaine.":
        "حسب نوع السرطان، يدوم العلاج من أسبوع إلى ستة أسابيع، بجلسات قصيرة خلال أيام الأسبوع.",
    "Elle commence quand la cicatrice est consolidée. La peau de la zone peut rougir ; des soins simples suffisent le plus "
    "souvent.":
        "يبدأ حين تكون الندبة قد التأمت. وقد يحمرّ جلد المنطقة؛ وتكفي عناية بسيطة في أغلب الأحيان.",
    "Déroulement d'une séance": "مراحل الجلسة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
