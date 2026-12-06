#!/usr/bin/env python3
"""Page arabe « Guide pratique du voyage » (ar/traitement-cancer-maroc.html).

Usage : python3 scripts/arabe/traitement_cancer_maroc_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PATIENTS_INTERNATIONAUX, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "traitement-cancer-maroc"
DATE = "2026-12-05"
NOM = "الدليل العملي للسفر"
TITRE = "العلاج من السرطان في المغرب: دليل عملي | د. غيثة بنتهيلة"
DESCRIPTION = ("دليل عملي للقدوم إلى الدار البيضاء للعلاج من السرطان: الوثائق، والتأشيرة، والرحلات، والسكن، ومدة الإقامة، "
               "والتكلفة، والعودة. الدكتورة غيثة بنتهيلة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     'Guide pratique du voyage</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ('<h1 class="pg-h1">Venir se faire soigner d\'un cancer au Maroc : guide pratique</h1>',
     '<h1 class="pg-h1">القدوم للعلاج من السرطان في المغرب: دليل عملي</h1>'),
    ("<p class=\"pg-lead\">Cette page vous aide à <strong>préparer concrètement votre venue à Casablanca</strong> pour un "
     "traitement du cancer : documents, visa, logement, accompagnant, coût et retour. Elle s'adresse à tous les patients qui "
     "viennent de l'étranger. Pour les étapes du parcours, voir le guide qui vous correspond : <a "
     "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> ou <a "
     "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>",
     "<p class=\"pg-lead\">تساعدك هذه الصفحة على <strong>التحضير العملي لقدومك إلى الدار البيضاء</strong> من أجل علاج "
     "السرطان: الوثائق، والتأشيرة، والسكن، والمرافق، والتكلفة، والعودة. وهي موجّهة إلى جميع المرضى القادمين من الخارج. "
     "ولمعرفة مراحل المسار العلاجي، راجع الدليل الذي يناسبك: <a href=\"marocains-du-monde-cancer-casablanca\">مغاربة "
     "العالم</a> أو <a href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>.</p>"),
    ('alt="Guide pratique pour venir se faire soigner d\'un cancer à Casablanca depuis l\'étranger"',
     'alt="دليل عملي للقدوم من الخارج إلى الدار البيضاء للعلاج من السرطان"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation "
     "à Casablanca, assure les traitements médicaux et la radiothérapie, et organise le suivi avec votre médecin au retour. "
     "Voir aussi le <a href=\"second-avis-cancer-maroc\">deuxième avis</a>.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة بالدار البيضاء، وتتولى العلاجات الدوائية والعلاج بالأشعة، وتنظّم المتابعة مع طبيبك بعد العودة. راجع أيضًا "
     "<a href=\"second-avis-cancer-maroc\">الرأي الطبي الثاني</a>.</p>"),
    q("<span class=nw>Faut-il</span> un visa ?", "هل أحتاج إلى تأشيرة؟"),
    q("Le logement <span class=nw>est-il</span> organisé par l'hôpital ?", "هل يتكفّل المستشفى بتنظيم السكن؟"),
    q("<span class=nw>Peut-on</span> avoir une estimation du coût ?", "هل يمكن الحصول على تقدير للتكلفة؟"),
]

D = {
    "La liste à préparer avant le départ": "قائمة ما يجب تحضيره قبل السفر",
    "un passeport valide pour toute la durée du séjour, et un visa si votre nationalité l'exige ;":
        "جواز سفر صالح طوال مدة الإقامة، وتأشيرة إن كانت جنسيتك تستلزمها؛",
    "tous vos comptes rendus : biopsie et anatomopathologie, opérations, traitements déjà reçus ;":
        "جميع تقاريرك: الخزعة والتشريح المرضي، والعمليات الجراحية، والعلاجات التي تلقيتها؛",
    "les images de vos examens (CD ou clé USB), pas seulement les comptes rendus ;":
        "صور فحوصاتك (قرص مدمج أو مفتاح USB)، وليس التقارير فقط؛",
    "une prise de sang récente et vos ordonnances en cours ;": "تحليل دم حديث ووصفاتك الطبية الجارية؛",
    "une lettre de votre médecin, si possible ;": "رسالة من طبيبك، إن أمكن؛",
    "votre logement réservé, au moins pour les premiers jours ;": "سكن محجوز، على الأقل للأيام الأولى؛",
    "une carte bancaire internationale et un peu d'argent en dirhams.": "بطاقة بنكية دولية وبعض المال بالدرهم.",
    "Le voyage et l'arrivée": "السفر والوصول",
    "Visa": "التأشيرة",
    "Les Marocains n'ont pas besoin de visa. Pour les autres nationalités, cela dépend : beaucoup de pays d'Europe et "
    "d'Afrique francophone en sont dispensés pour un court séjour, d'autres non. Vérifiez auprès de l'ambassade du Maroc "
    "dans votre pays. Une attestation de rendez-vous peut vous être remise si l'ambassade la demande.":
        "لا يحتاج المغاربة إلى تأشيرة. أما بالنسبة للجنسيات الأخرى، فالأمر يختلف: كثير من بلدان أوروبا وإفريقيا "
        "الفرنكوفونية معفاة منها للإقامة القصيرة، وبعضها غير معفى. تحقّق من ذلك لدى سفارة المغرب في بلدك. ويمكن أن تُسلَّم "
        "لك شهادة موعد إذا طلبتها السفارة.",
    "Vols": "الرحلات الجوية",
    "Casablanca est reliée par des vols directs à de nombreuses villes d'Europe et à la plupart des capitales d'Afrique de "
    "l'Ouest et centrale. Les vols arrivent à l'aéroport Mohammed V, à environ 30 à 45 minutes de la ville.":
        "ترتبط الدار البيضاء برحلات مباشرة بالعديد من مدن أوروبا وبمعظم عواصم غرب إفريقيا ووسطها. وتصل الرحلات إلى مطار "
        "محمد الخامس، على بعد 30 إلى 45 دقيقة تقريبًا من المدينة.",
    "Logement": "السكن",
    "Hôtels, résidences hôtelières ou appartements meublés pour les séjours de plusieurs semaines. Le logement n'est pas "
    "organisé par l'hôpital : choisissez-le près de l'établissement où vous serez traité, à Hay Hassani ou à Sidi Bernoussi.":
        "فنادق، أو إقامات فندقية، أو شقق مفروشة للإقامات التي تمتد عدة أسابيع. المستشفى لا يتكفّل بتنظيم السكن: اختره قرب "
        "المؤسسة التي ستُعالَج فيها، في الحي الحسني أو في سيدي البرنوصي.",
    "Accompagnant": "المرافق",
    "Venir avec un proche est conseillé, pour le soutien au quotidien et les consultations. Les mêmes formalités d'entrée "
    "s'appliquent à lui.":
        "يُنصح بالقدوم مع أحد الأقارب، للدعم في الحياة اليومية وخلال الاستشارات. وتسري عليه إجراءات الدخول نفسها.",
    "Heure et langue": "التوقيت واللغة",
    "Le Maroc est le plus souvent à l'heure GMT+1 : peu ou pas de décalage avec l'Afrique de l'Ouest et avec l'Europe de "
    "l'Ouest. Les consultations se font en français ; l'arabe et l'anglais sont aussi parlés.":
        "يعتمد المغرب في أغلب الأحيان توقيت غرينتش زائد ساعة: فارق ضئيل أو منعدم مع غرب إفريقيا وغرب أوروبا. وتجري "
        "الاستشارات بالفرنسية، كما يُتحدَّث بالعربية والإنجليزية.",
    "Combien de temps et combien cela coûte ?": "كم تدوم الإقامة وكم تكلّف؟",
    "Traitement": "العلاج",
    "Selon le protocole, parfois en alternance avec votre pays": "حسب البروتوكول، وأحيانًا بالتناوب مع بلدك",
    "Le coût dépend du cancer et du traitement. Une estimation écrite vous est remise avant le début du traitement. "
    "Prévoyez aussi le logement, les repas et les trajets. Renseignez-vous sur ce que votre assurance, votre mutuelle ou "
    "votre employeur peut prendre en charge.":
        "تتوقف التكلفة على نوع السرطان والعلاج. ويُسلَّم لك تقدير مكتوب قبل بدء العلاج. واحسب أيضًا تكاليف السكن والوجبات "
        "والتنقلات. واستفسر عمّا يمكن أن يتكفّل به تأمينك أو تعاضديتك أو مشغّلك.",
    "Avant de repartir": "قبل المغادرة",
    "un compte rendu détaillé du traitement vous est remis pour votre médecin ;": "يُسلَّم لك تقرير مفصّل عن العلاج لطبيبك؛",
    "le calendrier des examens de contrôle est fixé, à faire si possible dans votre pays ;":
        "يُحدَّد جدول فحوصات المراقبة، لإجرائها في بلدك إن أمكن؛",
    "vous savez qui appeler en cas de problème.": "تعرف بمن تتصل عند حدوث مشكلة.",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca, Hay Hassani) et à "
    "l'Hôpital Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء، الحي الحسني) وفي المستشفى العام بالدار "
        "البيضاء (سيدي البرنوصي).",
    "Questions fréquentes sur la venue à Casablanca": "أسئلة شائعة حول القدوم إلى الدار البيضاء",
    "Quels documents médicaux apporter ?": "ما الوثائق الطبية التي يجب إحضارها؟",
    "Les comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes sur CD ou clé USB, une prise de sang "
    "récente et vos ordonnances.":
        "تقارير الخزعة والعملية الجراحية والتصوير، والصور نفسها على قرص مدمج أو مفتاح USB، وتحليل دم حديث، ووصفاتك الطبية.",
    "Pas pour les Marocains. Pour les autres nationalités, cela dépend : vérifiez auprès de l'ambassade du Maroc ; une "
    "attestation de rendez-vous peut être fournie.":
        "ليس بالنسبة للمغاربة. أما الجنسيات الأخرى، فالأمر يختلف: تحقّق لدى سفارة المغرب؛ ويمكن تقديم شهادة موعد.",
    "Combien de temps rester ?": "كم من الوقت يجب البقاء؟",
    "De quelques jours pour un avis à six à huit semaines pour une radiothérapie associée à une chimiothérapie.":
        "من بضعة أيام لأخذ رأي طبي، إلى ستة أو ثمانية أسابيع لعلاج بالأشعة مع علاج كيميائي.",
    "Non. Vous le choisissez selon votre budget, de préférence près de l'établissement où vous serez traité.":
        "لا. تختاره حسب ميزانيتك، ويُفضَّل أن يكون قرب المؤسسة التي ستُعالَج فيها.",
    "Oui, une estimation écrite est remise avant le début du traitement.": "نعم، يُسلَّم تقدير مكتوب قبل بدء العلاج.",
    "Comment se passe le suivi après le retour ?": "كيف تتم المتابعة بعد العودة؟",
    "Un compte rendu est remis pour votre médecin et les contrôles sont souvent faits dans votre pays.":
        "يُسلَّم تقرير لطبيبك، وغالبًا ما تُجرى فحوصات المراقبة في بلدك.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
