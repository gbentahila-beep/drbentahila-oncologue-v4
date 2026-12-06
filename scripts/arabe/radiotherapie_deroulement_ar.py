#!/usr/bin/env python3
"""Page arabe « Déroulement d'une séance de radiothérapie » (ar/radiotherapie-deroulement-seance-casablanca.html).

Usage : python3 scripts/arabe/radiotherapie_deroulement_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, SOURCES_RADIO, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "radiotherapie-deroulement-seance-casablanca"
DATE = "2026-12-05"
NOM = "مراحل جلسة العلاج بالأشعة"
TITRE = "العلاج بالأشعة: مراحل الجلسة | د. غيثة بنتهيلة"
DESCRIPTION = ("كيف تجري جلسة العلاج بالأشعة: الاستشارة، والسكانير التحضيري، وجلسات غير مؤلمة، والتعليمات، والمتابعة. "
               "د. غيثة بنتهيلة، الدار البيضاء.")
FIG = "د. غيثة بنتهيلة تراقب جلسة علاج بالأشعة التجسيمي من غرفة التحكم"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Déroulement '
     "d'une séance de radiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Radiothérapie : comment se déroule une séance à Casablanca ?</h1>',
     '<h1 class="pg-h1">العلاج بالأشعة: كيف تجري الجلسة بالدار البيضاء؟</h1>'),
    ('<p class="pg-lead"><strong>Une séance de radiothérapie dure en général 15 à 30 minutes, dont quelques minutes '
     "seulement de traitement.</strong> Vous êtes allongé, immobile, et vous ne sentez rien. Vous rentrez chez vous juste "
     "après, sans hospitalisation. Avant la première séance, une consultation et un scanner de préparation sont "
     "nécessaires.</p>",
     '<p class="pg-lead"><strong>تدوم جلسة العلاج بالأشعة عادة من 15 إلى 30 دقيقة، منها بضع دقائق فقط من '
     "العلاج.</strong> تكون مستلقيًا، دون حركة، ولا تشعر بأي شيء. وتعود إلى منزلك مباشرة بعدها، دون مبيت في المستشفى. "
     "وقبل الجلسة الأولى، يلزم إجراء استشارة وسكانير تحضيري.</p>"),
    ('alt="Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande"',
     f'alt="{FIG}"'),
    ("<figcaption>Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de "
     "commande.</figcaption>", f"<figcaption>{FIG}.</figcaption>"),
    ("<li><strong>La consultation</strong> : le médecin étudie votre dossier, vous explique le but du traitement, sa durée "
     "et ses effets possibles, et répond à vos questions.</li>",
     "<li><strong>الاستشارة</strong>: يدرس الطبيب ملفك، ويشرح لك هدف العلاج ومدته وآثاره المحتملة، ويجيب عن "
     "أسئلتك.</li>"),
    ("<li><strong>Le scanner de préparation</strong> : il est réalisé dans la position du traitement, parfois avec un "
     "masque ou un coussin moulé sur mesure pour vous aider à rester immobile. De petits repères sont placés sur la peau. "
     "Comptez 30 à 60 minutes.</li>",
     "<li><strong>الفحص بالسكانير التحضيري</strong>: يُجرى في وضعية العلاج، أحيانًا مع قناع أو وسادة مصبوبة على المقاس "
     "لمساعدتك على البقاء دون حركة. وتُوضع علامات صغيرة على الجلد. واحسب من 30 إلى 60 دقيقة.</li>"),
    ("<li><strong>La préparation du plan</strong> : pendant quelques jours, le médecin définit la zone à traiter et les "
     "organes à protéger, et le physicien calcule le traitement. C'est aussi le temps d'obtenir l'accord de prise en "
     "charge.</li>",
     "<li><strong>إعداد خطة العلاج</strong>: خلال بضعة أيام، يحدّد الطبيب المنطقة المراد علاجها والأعضاء المراد حمايتها، "
     "ويحسب الفيزيائي العلاج. وهي أيضًا المدة اللازمة للحصول على موافقة التكفّل.</li>"),
    ("<li><strong>Les séances</strong> : en général chaque jour de la semaine, pendant quelques jours à quelques semaines "
     "selon le cancer.</li>",
     "<li><strong>الجلسات</strong>: عادة كل يوم من أيام الأسبوع، لمدة تتراوح بين بضعة أيام وبضعة أسابيع حسب نوع "
     "السرطان.</li>"),
    ("<li><strong>Le suivi</strong> : une consultation régulière pendant le traitement, puis des consultations de contrôle "
     "après.</li>",
     "<li><strong>المتابعة</strong>: استشارة منتظمة خلال العلاج، ثم استشارات مراقبة بعده.</li>"),
    ('data-label="Zone traitée"', 'data-label="المنطقة المعالَجة"'),
    ('data-label="Consigne habituelle"', 'data-label="التعليمات المعتادة"'),
    ('<a href="cancer-prostate-casablanca">Prostate</a>, bassin',
     '<a href="cancer-prostate-casablanca">البروستاتا</a>، والحوض'),
    ('<a href="cancer-sein-casablanca">Sein</a>', '<a href="cancer-sein-casablanca">الثدي</a>'),
    ('<a href="cancers-orl-casablanca">Tête et cou</a>', '<a href="cancers-orl-casablanca">الرأس والعنق</a>'),
    ("<summary><span class=q><span class=nw>Puis-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل يمكنني مواصلة العمل؟</summary>"),
    ("Souvent oui, avec des aménagements si la fatigue s'installe. Voir <a "
     'href="travailler-pendant-radiotherapie-casablanca">travailler pendant la radiothérapie</a>.',
     'غالبًا نعم، مع بعض التعديلات إذا ظهر التعب. اطّلع على <a href="travailler-pendant-radiotherapie-casablanca">العمل '
     "خلال العلاج بالأشعة</a>."),
    ("<summary><span class=q><span class=nw>Puis-je</span> conduire ?</span></summary>",
     "<summary>هل يمكنني السياقة؟</summary>"),
    ("Une alimentation normale et équilibrée, adaptée si la zone traitée touche la bouche ou l'intestin. Voir <a "
     "href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant la radiothérapie</a>.",
     "تغذية عادية ومتوازنة، تُكيَّف إذا كانت المنطقة المعالَجة تشمل الفم أو الأمعاء. اطّلع على <a "
     'href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج بالأشعة</a>.'),
    ("Surtout de la fatigue et une rougeur de la peau, qui apparaissent progressivement. Voir <a "
     'href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la radiothérapie</a>.',
     'خاصة التعب واحمرار الجلد، اللذان يظهران تدريجيًا. اطّلع على <a '
     'href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a>.'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation, "
     "définit la zone à traiter et les organes à protéger, valide le plan de traitement avec le physicien et vous suit "
     "pendant toute la durée des séances.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة، وتحدّد المنطقة المراد علاجها والأعضاء المراد حمايتها، وتصادق على خطة العلاج مع الفيزيائي، وتتابعك طوال "
     "مدة الجلسات.</p>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Est-ce</span> douloureux ?</span></summary>", "<summary>هل هو مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> être hospitalisé ?</span></summary>",
     "<summary>هل يجب المبيت في المستشفى؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q>Pourquoi <span class=nw>faut-il</span> attendre entre le scanner et la première séance "
     "?</span></summary>", "<summary>لماذا يجب الانتظار بين السكانير والجلسة الأولى؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif après la séance ?</span></summary>",
     "<summary>هل أصبح مشعًّا بعد الجلسة؟</summary>"),
    *SOURCES_RADIO,
]

D = {
    # étapes
    "Les étapes, de la consultation à la dernière séance": "المراحل، من الاستشارة إلى الجلسة الأخيرة",
    # séance
    "Une séance, concrètement": "الجلسة، بشكل ملموس",
    "Vous êtes accueilli, puis installé sur la table de traitement, dans la même position qu'au scanner.":
        "يتم استقبالك، ثم تُوضع على طاولة العلاج، في الوضعية نفسها التي كنت عليها في السكانير.",
    "Une image de contrôle vérifie votre position au millimètre avant chaque séance.":
        "تتحقق صورة مراقبة من وضعيتك بدقة المليمتر قبل كل جلسة.",
    "L'appareil tourne autour de vous. Vous êtes seul dans la salle, mais l'équipe vous voit et vous entend en permanence "
    "par caméra et interphone.":
        "يدور الجهاز حولك. تكون وحدك في القاعة، لكن الفريق يراك ويسمعك طوال الوقت عبر الكاميرا والاتصال الداخلي.",
    "Vous ne sentez rien : pas de douleur, pas de chaleur. Vous respirez normalement.":
        "لا تشعر بأي شيء: لا ألم ولا حرارة. وتتنفس بشكل عادي.",
    "Vous repartez juste après et pouvez reprendre vos activités.": "تغادر مباشرة بعدها ويمكنك استئناف أنشطتك.",
    "Vous n'êtes pas radioactif après une séance de radiothérapie externe : vous pouvez être en contact avec vos proches, y "
    "compris les enfants et les femmes enceintes.":
        "لا تصبح مشعًّا بعد جلسة العلاج بالأشعة الخارجية: يمكنك أن تكون على اتصال بأقاربك، بمن فيهم الأطفال والنساء "
        "الحوامل.",
    # consignes
    "Les consignes selon la zone traitée": "التعليمات حسب المنطقة المعالَجة",
    "Zone traitée": "المنطقة المعالَجة",
    "Consigne habituelle": "التعليمات المعتادة",
    "Vessie pleine (boire de l'eau avant la séance) et rectum vide, pour éloigner ces organes des rayons":
        "مثانة ممتلئة (شرب الماء قبل الجلسة) ومستقيم فارغ، لإبعاد هذه الأعضاء عن الأشعة",
    "Pas de déodorant, parfum ou crème sur la zone juste avant la séance":
        "عدم وضع مزيل العرق أو العطر أو الكريم على المنطقة قبيل الجلسة",
    "Bilan des dents avant de commencer, bonne hygiène de la bouche": "فحص الأسنان قبل البدء، والعناية الجيدة بنظافة الفم",
    "Ventre": "البطن",
    "Parfois venir à jeun quelques heures avant": "أحيانًا الامتناع عن الأكل لبضع ساعات قبل الجلسة",
    "Les consignes exactes vous sont données lors du scanner de préparation.":
        "تُعطى لك التعليمات الدقيقة خلال السكانير التحضيري.",
    # quotidien
    "Pendant les semaines de traitement": "خلال أسابيع العلاج",
    "Oui, en général, si vous vous en sentez capable.": "نعم عمومًا، إذا شعرت بأنك قادر على ذلك.",
    "Que manger ?": "ماذا آكل؟",
    "Et le soleil ?": "وماذا عن الشمس؟",
    "Protégez la zone traitée du soleil (vêtements, crème solaire) pendant le traitement et plusieurs mois après.":
        "احمِ المنطقة المعالَجة من الشمس (الملابس، والكريم الواقي) خلال العلاج ولعدة أشهر بعده.",
    "Quels effets secondaires ?": "ما هي الآثار الجانبية؟",
    # questions fréquentes
    "Questions fréquentes sur le déroulement de la radiothérapie": "أسئلة شائعة حول مراحل العلاج بالأشعة",
    "Combien de temps dure une séance ?": "كم تدوم الجلسة؟",
    "En général 15 à 30 minutes au total, dont quelques minutes seulement de traitement.":
        "عادة من 15 إلى 30 دقيقة في المجموع، منها بضع دقائق فقط من العلاج.",
    "Non. Vous ne sentez rien pendant la séance.": "لا. لا تشعر بأي شيء خلال الجلسة.",
    "Non. Vous rentrez chez vous juste après chaque séance.": "لا. تعود إلى منزلك مباشرة بعد كل جلسة.",
    "Cela dépend du cancer : de quelques séances à plusieurs semaines de traitement, en général en semaine.":
        "يتوقف ذلك على نوع السرطان: من بضع جلسات إلى عدة أسابيع من العلاج، عادة في أيام الأسبوع.",
    "Pour préparer un plan de traitement précis et obtenir l'accord de prise en charge. Cela prend en général quelques "
    "jours.":
        "لإعداد خطة علاج دقيقة والحصول على موافقة التكفّل. ويستغرق ذلك عادة بضعة أيام.",
    "Non. Après une radiothérapie externe, vous pouvez être en contact avec vos proches sans précaution particulière.":
        "لا. بعد العلاج بالأشعة الخارجية، يمكنك أن تكون على اتصال بأقاربك دون أي احتياط خاص.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
