#!/usr/bin/env python3
"""Page arabe « Curiethérapie de la prostate » (ar/curietherapie-prostate-casablanca.html).

Usage : python3 scripts/arabe/curietherapie_prostate_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PRISE_EN_CHARGE_CURIE, OU_CURIE,  # noqa: E402
                           redige, therapie)
from moteur import mois, page  # noqa: E402

SLUG = "curietherapie-prostate-casablanca"
DATE = "2026-12-05"
NOM = "العلاج الإشعاعي الموضعي للبروستاتا"
TITRE = f"{NOM} بالدار البيضاء (جرعة عالية)"
DESCRIPTION = (f"{NOM} عالي الجرعة بالدار البيضاء: لمن، ومراحل العلاج، والآثار البولية والجنسية، ومتابعة "
               "مستضد البروستاتا (PSA). د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › <a '
     'href="curietherapie-casablanca">Curiethérapie</a> › Curiethérapie de la prostate</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › <a '
     f'href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Curiethérapie de la prostate à haut débit à Casablanca</h1>',
     f'<h1 class="pg-h1">{NOM} عالي الجرعة بالدار البيضاء</h1>'),
    ('<p class="pg-lead"><strong>La curiethérapie à haut débit traite la prostate de l\'intérieur.</strong> De fines '
     "aiguilles guident une source radioactive pendant quelques minutes, puis tout est retiré. Elle est utilisée seule pour "
     "certains cancers localisés, ou en complément de la radiothérapie externe. Le Dr Rita Bentahila la réalise à "
     "Casablanca.</p>",
     '<p class="pg-lead"><strong>يعالج العلاج الإشعاعي الموضعي عالي الجرعة البروستاتا من الداخل.</strong> توجّه إبر '
     "دقيقة مصدرًا مشعًّا لبضع دقائق، ثم يُسحب كل شيء. ويُستعمل وحده لعلاج بعض السرطانات الموضعية، أو مكمّلًا للعلاج "
     "بالأشعة الخارجية. وتُجريه د. غيثة بنتهيلة بالدار البيضاء.</p>"),
    ('alt="Curiethérapie de la prostate à haut débit à Casablanca"', f'alt="{NOM} عالي الجرعة بالدار البيضاء"'),
    ("<strong>Comment ?</strong>", "<strong>كيف؟</strong>"),
    ("<strong>Combien de séances ?</strong>", "<strong>كم عدد الجلسات؟</strong>"),
    ("<strong>Hospitalisation ?</strong>", "<strong>المبيت في المستشفى؟</strong>"),
    ("<strong>Où ?</strong>", "<strong>أين؟</strong>"),
    ('<p>La curiethérapie fait partie des traitements reconnus du <a href="cancer-prostate-casablanca">cancer de la '
     "prostate</a> localisé. Elle est proposée dans trois situations :</p>",
     '<p>العلاج الإشعاعي الموضعي من العلاجات المعترف بها لـ<a href="cancer-prostate-casablanca">سرطان البروستاتا</a> '
     "الموضعي. ويُقترح في ثلاث حالات:</p>"),
    ("<li><strong>Seule</strong>, pour certains cancers localisés de risque faible ou intermédiaire, quand un traitement est "
     "préféré à la surveillance.</li>",
     "<li><strong>وحده</strong>، لبعض السرطانات الموضعية ذات الخطورة المنخفضة أو المتوسطة، عندما يُفضَّل العلاج على "
     "المراقبة.</li>"),
    ("<li><strong>En complément de la radiothérapie externe</strong>, pour les cancers de risque intermédiaire ou élevé : "
     "elle augmente la dose dans la prostate après quelques semaines de rayons externes, souvent avec une "
     "hormonothérapie.</li>",
     "<li><strong>مكمّلًا للعلاج بالأشعة الخارجية</strong>، للسرطانات ذات الخطورة المتوسطة أو العالية: يرفع الجرعة في "
     "البروستاتا بعد بضعة أسابيع من الأشعة الخارجية، غالبًا مع علاج هرموني.</li>"),
    ("<li><strong>En cas de récidive</strong> dans la prostate après une première radiothérapie, dans des cas "
     "sélectionnés.</li>",
     "<li><strong>في حالة عودة المرض</strong> في البروستاتا بعد علاج أول بالأشعة، في حالات منتقاة.</li>"),
    ("<li><strong>La préparation</strong> : IRM de la prostate, consultation d'anesthésie et explications sur la "
     "journée.</li>",
     "<li><strong>التحضير</strong>: تصوير البروستاتا بالرنين المغناطيسي، واستشارة التخدير، وشرح مجريات اليوم.</li>"),
    ("<li><strong>La mise en place</strong> : sous rachianesthésie ou anesthésie générale, une sonde urinaire est posée, "
     "puis de fines aiguilles sont introduites dans la prostate à travers le périnée, sous contrôle échographique. Il n'y a "
     "pas d'incision.</li>",
     "<li><strong>الوضع</strong>: تحت التخدير النصفي أو العام، تُوضع قسطرة بولية، ثم تُدخَل إبر دقيقة في البروستاتا "
     "عبر العِجان، تحت مراقبة بالموجات فوق الصوتية. ولا يوجد أي شق جراحي.</li>"),
    ("<li><strong>Le calcul du plan</strong> : la dose est calculée sur les images, au millimètre, pour traiter la prostate "
     "en protégeant l'urètre et le rectum.</li>",
     "<li><strong>حساب الخطة</strong>: تُحسب الجرعة على الصور، بدقة المليمتر، لعلاج البروستاتا مع حماية الإحليل "
     "والمستقيم.</li>"),
    ("<li><strong>L'irradiation</strong> : la source passe dans les aiguilles pendant quelques minutes, puis elle est "
     "retirée.</li>",
     "<li><strong>التشعيع</strong>: يمر المصدر داخل الإبر لبضع دقائق، ثم يُسحب.</li>"),
    ("<li><strong>Le retrait</strong> des aiguilles et, le plus souvent, de la sonde ; retour à domicile le jour même ou le "
     "lendemain.</li>",
     "<li><strong>سحب</strong> الإبر، وفي أغلب الأحيان القسطرة؛ والعودة إلى المنزل في اليوم نفسه أو في اليوم التالي.</li>"),
    ("<p>Il existe deux techniques de curiethérapie de prostate. Avec les grains permanents, de petites sources sont laissées "
     "définitivement dans la prostate. Avec le <strong>haut débit</strong>, que pratique le Dr Bentahila, rien ne reste "
     "dans votre corps : la source est retirée à la fin de la séance, sans précaution particulière à la maison. Les deux "
     "techniques sont reconnues par les recommandations ; le choix dépend de la situation.</p>",
     "<p>توجد تقنيتان للعلاج الإشعاعي الموضعي للبروستاتا. مع الحبيبات الدائمة، تُترك مصادر صغيرة نهائيًا في البروستاتا. "
     "ومع <strong>الجرعة العالية</strong>، التي تمارسها الدكتورة بنتهيلة، لا يبقى شيء في جسمك: يُسحب المصدر في نهاية "
     "الجلسة، دون أي احتياط خاص في المنزل. والتقنيتان معترف بهما في التوصيات؛ ويتوقف الاختيار على الحالة.</p>"),
    ("<li><strong>Urinaires</strong> : brûlures, envies fréquentes ou jet plus faible pendant quelques semaines, soulagés "
     "par un traitement. Une difficulté à uriner nécessitant une sonde quelques jours est rare.</li>",
     "<li><strong>بولية</strong>: حرقة، أو رغبة متكررة في التبول، أو ضعف في تدفق البول لبضعة أسابيع، يخففها علاج. ومن "
     "النادر أن تحدث صعوبة في التبول تستدعي قسطرة لبضعة أيام.</li>"),
    ("<li><strong>Sexuels</strong> : l'érection peut diminuer progressivement au fil des mois ou des années, plutôt moins "
     "souvent qu'après une chirurgie ; des traitements efficaces existent. Le volume de l'éjaculation peut diminuer, et un "
     "peu de sang dans le sperme est possible au début, sans gravité.</li>",
     "<li><strong>جنسية</strong>: قد يضعف الانتصاب تدريجيًا على مر الأشهر أو السنوات، وبشكل أقل عمومًا مما يحدث بعد "
     "الجراحة؛ وتوجد علاجات فعالة. وقد يقل حجم القذف، ومن الممكن ظهور قليل من الدم في السائل المنوي في البداية، دون "
     "خطورة.</li>"),
    ("<li><strong>Rectaux</strong> : rares, grâce à la précision du traitement.</li>",
     "<li><strong>على مستوى المستقيم</strong>: نادرة، بفضل دقة العلاج.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à la curiethérapie "
     "urologique à l'Institut Gustave Roussy, elle pose l'indication avec votre urologue, réalise la curiethérapie et "
     "coordonne, si besoin, la radiothérapie externe et l'hormonothérapie.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تكوّنت في "
     "العلاج الإشعاعي الموضعي للمسالك البولية بمعهد غوستاف روسي، وهي تقرّر دواعي العلاج مع طبيب المسالك البولية الخاص "
     "بك، وتُجري العلاج الإشعاعي الموضعي، وتنسّق عند الحاجة العلاج بالأشعة الخارجية والعلاج الهرموني.</p>"),
    OU_CURIE("patients", "المرضى"),
    PRISE_EN_CHARGE_CURIE,
    ("<li><strong>À apporter :</strong> compte rendu de biopsie, IRM de la prostate sur CD ou clé USB, derniers dosages du "
     "PSA.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقرير الخزعة، وتصوير البروستاتا بالرنين المغناطيسي على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل مستضد البروستاتا (PSA).</li>"),
    # questions fréquentes
    ("<summary><span class=q>La curiethérapie de prostate <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     f"<summary>هل {NOM} مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif après la séance ?</span></summary>",
     "<summary>هل أصبح مشعًّا بعد الجلسة؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes érections ?</span></summary>",
     "<summary>هل سأفقد الانتصاب؟</summary>"),
    ("<summary><span class=q>La curiethérapie <span class=nw>est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بالعلاج الإشعاعي الموضعي؟</summary>"),
    # sources
    ("<li><strong>EAU – EANM – ESTRO – ESUR – ISUP – SIOG — Recommandations européennes sur le cancer de la "
     "prostate.</strong> Ce qui change pour vous : placent la curiethérapie, seule ou en complément de la radiothérapie "
     "externe, parmi les traitements de référence du cancer localisé.</li>",
     "<li><strong>التوصيات الأوروبية حول سرطان البروستاتا (<bdi>EAU – EANM – ESTRO – ESUR – ISUP – SIOG</bdi>).</strong> "
     "ما الذي تغيّره بالنسبة لك: تضع العلاج الإشعاعي الموضعي، وحده أو مكمّلًا للعلاج بالأشعة الخارجية، ضمن العلاجات "
     "المرجعية للسرطان الموضعي.</li>"),
    ("<li><strong>Association française d'urologie (CCAFU) — Recommandations françaises sur le cancer de la "
     "prostate.</strong> Ce qui change pour vous : précisent les indications de la curiethérapie selon le groupe de "
     "risque.</li>",
     "<li><strong>الجمعية الفرنسية لجراحة المسالك البولية (CCAFU): التوصيات الفرنسية حول سرطان البروستاتا.</strong> ما "
     "الذي تغيّره بالنسبة لك: تحدّد دواعي العلاج الإشعاعي الموضعي حسب فئة الخطورة.</li>"),
    ("<li><strong>GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie de prostate à haut débit.</strong> Ce qui "
     "change pour vous : décrivent la technique, le calcul de dose et les contre-indications.</li>",
     "<li><strong>توصيات <span class=nw><bdi>GEC-ESTRO / ESTRO-ACROP</bdi></span> للعلاج الإشعاعي الموضعي عالي الجرعة للبروستاتا.</strong> ما "
     "الذي تغيّره بالنسبة لك: تصف التقنية وحساب الجرعة وموانع الاستعمال.</li>"),
    ("<li><strong>SFRO — RECORAD, recommandations françaises de radiothérapie et de curiethérapie (2022).</strong> Ce qui "
     "change pour vous : fixent les doses et les associations de référence.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO): مرجع <bdi>RECORAD</bdi>، التوصيات الفرنسية للعلاج "
     "بالأشعة والعلاج الإشعاعي الموضعي (2022).</strong> ما الذي تغيّره بالنسبة لك: تحدّد الجرعات والتوليفات "
     "المرجعية.</li>"),
]

D = {
    # l'essentiel
    "Certains cancers localisés de la prostate : seule, ou associée à la radiothérapie externe et parfois à une "
    "hormonothérapie.":
        "بعض سرطانات البروستاتا الموضعية: وحده، أو مع العلاج بالأشعة الخارجية وأحيانًا مع علاج هرموني.",
    "Sous anesthésie, de fines aiguilles sont placées dans la prostate à travers la peau du périnée, guidées par "
    "échographie, sans incision. L'irradiation dure quelques minutes.":
        "تحت التخدير، تُوضع إبر دقيقة في البروستاتا عبر جلد العِجان، بتوجيه من الموجات فوق الصوتية، دون شق جراحي. "
        "ويدوم التشعيع بضع دقائق.",
    "Le plus souvent une ou deux.": "في أغلب الأحيان جلسة أو جلستان.",
    "Courte : retour à domicile le jour même ou le lendemain.": "قصير: العودة إلى المنزل في اليوم نفسه أو في اليوم التالي.",
    "À l'Hôpital Cheikh Khalifa ; pour les patients suivis à l'Hôpital Général, dans une clinique partenaire.":
        "في مستشفى الشيخ خليفة؛ وبالنسبة للمرضى المتابَعين في المستشفى العام، في مصحة شريكة.",
    # sections
    "Pour qui ?": "لمن؟",
    "Suivi du PSA": "متابعة مستضد البروستاتا",
    "Sources": "المراجع",
    "Elle ne convient pas à tous : une prostate très volumineuse, des troubles urinaires importants ou une ancienne "
    "opération de la prostate par les voies naturelles peuvent la contre-indiquer. Le bilan (IRM, volume de la prostate, "
    "qualité du jet urinaire) permet de décider avec vous.":
        "وهو لا يناسب الجميع: فقد يمنع استعماله تضخم كبير في البروستاتا، أو اضطرابات بولية مهمة، أو عملية سابقة على "
        "البروستاتا عبر المسالك الطبيعية. وتسمح الفحوصات (الرنين المغناطيسي، وحجم البروستاتا، وجودة تدفق البول) باتخاذ "
        "القرار معك.",
    "Haut débit ou grains permanents ?": "الجرعة العالية أم الحبيبات الدائمة؟",
    "Les effets secondaires": "الآثار الجانبية",
    "Une curiethérapie de prostate vous a été proposée ?": "هل اقتُرح عليك علاج إشعاعي موضعي للبروستاتا؟",
    "Le suivi après le traitement": "المتابعة بعد العلاج",
    "Le PSA baisse lentement, sur un à deux ans. Il est contrôlé tous les 3 à 6 mois au début, avec une consultation. Une "
    "remontée passagère du PSA, appelée « rebond », est possible dans les premières années : elle ne signifie pas une "
    "récidive et se corrige seule. Votre médecin interprète l'évolution sur plusieurs dosages.":
        "ينخفض مستضد البروستاتا (PSA) ببطء، على مدى سنة إلى سنتين. ويُراقَب كل 3 إلى 6 أشهر في البداية، مع استشارة. وقد "
        "يحدث ارتفاع عابر في مستواه، يُسمّى «الارتداد»، خلال السنوات الأولى: وهو لا يعني عودة المرض ويزول من تلقاء نفسه. "
        "ويفسّر طبيبك التطور بناءً على عدة تحاليل.",
    # questions fréquentes
    "Elle se fait sous anesthésie : vous ne sentez pas la mise en place des aiguilles. Une gêne au niveau du périnée est "
    "possible quelques jours, soulagée par des antalgiques simples.":
        "يُجرى تحت التخدير: فلا تشعر بوضع الإبر. وقد يظهر انزعاج على مستوى العِجان لبضعة أيام، تخففه مسكّنات بسيطة.",
    "Non. Avec la curiethérapie à haut débit, la source est retirée à la fin de la séance : aucune précaution n'est "
    "nécessaire avec vos proches.":
        "لا. مع العلاج الإشعاعي الموضعي عالي الجرعة، يُسحب المصدر في نهاية الجلسة: ولا حاجة لأي احتياط مع أقاربك.",
    "Combien de temps dure l'hospitalisation ?": "كم يدوم المبيت في المستشفى؟",
    "Le plus souvent, vous rentrez chez vous le jour même ou le lendemain. Les activités habituelles reprennent en quelques "
    "jours.":
        "في أغلب الأحيان، تعود إلى منزلك في اليوم نفسه أو في اليوم التالي. وتُستأنف الأنشطة المعتادة في بضعة أيام.",
    "Pas forcément. L'érection peut diminuer progressivement, plutôt moins souvent qu'après une chirurgie, et des "
    "traitements efficaces existent. Le risque dépend aussi de votre âge, de vos érections avant le traitement et d'une "
    "éventuelle hormonothérapie.":
        "ليس بالضرورة. قد يضعف الانتصاب تدريجيًا، وبشكل أقل عمومًا مما يحدث بعد الجراحة، وتوجد علاجات فعالة. ويتوقف "
        "الخطر أيضًا على سنّك، وعلى حالة الانتصاب قبل العلاج، وعلى علاج هرموني محتمل.",
    "Curiethérapie, radiothérapie externe ou chirurgie : que choisir ?":
        "العلاج الإشعاعي الموضعي، أم العلاج بالأشعة الخارجية، أم الجراحة: ماذا أختار؟",
    "Pour un cancer localisé, ces traitements sont souvent d'efficacité comparable ; ils diffèrent par leurs effets et leur "
    "déroulement. Le choix se fait avec vous, avec votre urologue et votre oncologue radiothérapeute. Un deuxième avis est "
    "possible.":
        "بالنسبة للسرطان الموضعي، تكون هذه العلاجات في الغالب متقاربة الفعالية؛ وتختلف في آثارها ومراحلها. ويتم الاختيار "
        "معك، ومع طبيب المسالك البولية وطبيب الأورام والعلاج بالأشعة. ومن الممكن طلب رأي طبي ثانٍ.",
    "Oui, comme la radiothérapie : une demande d'accord préalable est envoyée à votre caisse avant le début du traitement. "
    "La reconnaissance en ALD réduit fortement le reste à charge.":
        "نعم، مثل العلاج بالأشعة: يُرسل طلب موافقة مسبقة إلى صندوقك قبل بدء العلاج. والاعتراف بالمرض المزمن طويل الأمد "
        "يقلّص كثيرًا المبلغ الباقي على عاتقك.",
    # lexique
    "Curiethérapie à haut débit": "العلاج الإشعاعي الموضعي عالي الجرعة",
    "la source radioactive passe quelques minutes dans des aiguilles, puis elle est retirée":
        "يمر المصدر المشع بضع دقائق داخل الإبر، ثم يُسحب",
    "Périnée": "العِجان",
    "zone de peau située entre les bourses et l'anus, par laquelle passent les aiguilles":
        "منطقة الجلد الواقعة بين كيس الصفن والشرج، تمر عبرها الإبر",
    "PSA": "مستضد البروستاتا (PSA)",
    "protéine sécrétée par la prostate, dosée dans le sang pour suivre l'efficacité du traitement":
        "بروتين تفرزه البروستاتا، يُقاس في الدم لمتابعة فعالية العلاج",
    "Rebond du PSA": "ارتداد مستضد البروستاتا",
    "remontée passagère du PSA après une radiothérapie ou une curiethérapie, sans signification de récidive":
        "ارتفاع عابر لمستضد البروستاتا بعد العلاج بالأشعة أو العلاج الإشعاعي الموضعي، لا يعني عودة المرض",
    # navigation
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج الإشعاعي الموضعي", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie(f"{NOM} عالي الجرعة",
                                              [f"{NOM} عالي الجرعة (HDR)", "البراكيثيرابي البروستاتي عالي الجرعة"])})
