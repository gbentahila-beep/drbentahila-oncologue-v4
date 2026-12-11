#!/usr/bin/env python3
"""Page arabe « Patients d'Afrique francophone » (ar/patients-africains-cancer-maroc.html).

Usage : python3 scripts/arabe/patients_africains_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PATIENTS_INTERNATIONAUX, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "patients-africains-cancer-maroc"
DATE = "2026-12-05"
NOM = "المرضى القادمون من إفريقيا الفرنكوفونية"
TITRE = "العلاج من السرطان في المغرب للمرضى القادمين من إفريقيا"
DESCRIPTION = ("المرضى القادمون من إفريقيا: العلاج من السرطان بالدار البيضاء. الملف الواجب إحضاره، ومدة الإقامة، والتأشيرة، "
               "والسكن، والمتابعة بعد العودة. الدكتورة غيثة بنتهيلة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Patients d'Afrique francophone</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ('<h1 class="pg-h1">Se faire soigner du cancer au Maroc : patients d\'Afrique francophone</h1>',
     '<h1 class="pg-h1">العلاج من السرطان في المغرب: المرضى القادمون من إفريقيا الفرنكوفونية</h1>'),
    ("<p class=\"pg-lead\">Chaque année, des patients du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon, de "
     "Mauritanie et d'autres pays d'Afrique viennent à Casablanca pour leur traitement du cancer. La première consultation a "
     "lieu <strong>à Casablanca</strong> : venez avec votre dossier médical complet. Au retour, un compte rendu détaillé est "
     "remis pour votre médecin. Vous êtes Marocain et vivez en Europe ou au Canada ? Voir le guide <a "
     "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a>.</p>",
     "<p class=\"pg-lead\">كل سنة، يأتي مرضى من السنغال وكوت ديفوار والكاميرون ومالي والغابون وموريتانيا وبلدان إفريقية "
     "أخرى إلى الدار البيضاء لعلاج السرطان. تجري الاستشارة الأولى <strong>بالدار البيضاء</strong>: أحضِر ملفك الطبي كاملًا. "
     "وعند العودة، يُسلَّم تقرير مفصّل لطبيبك. هل أنت مغربي وتعيش في أوروبا أو كندا؟ راجع دليل <a "
     "href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a>.</p>"),
    ('alt="Se faire soigner du cancer au Maroc à Casablanca — Dr Rita Bentahila accompagne les patients d\'Afrique '
     'francophone (Sénégal, Côte d\'Ivoire, Cameroun, Mali, Gabon)"',
     'alt="العلاج من السرطان في المغرب بالدار البيضاء: الدكتورة غيثة بنتهيلة ترافق المرضى القادمين من إفريقيا '
     'الفرنكوفونية (السنغال، كوت ديفوار، الكاميرون، مالي، الغابون)"'),
    ("<li><strong>Prenez rendez-vous</strong> auprès du secrétariat (téléphone, WhatsApp ou formulaire) : il vous indique "
     "les documents à apporter.</li>",
     "<li><strong>احجز موعدًا</strong> لدى الكتابة (بالهاتف أو واتساب أو عبر الاستمارة): ستخبرك بالوثائق الواجب "
     "إحضارها.</li>"),
    ("<li><strong>Rassemblez votre dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie (avec les "
     "images), prises de sang récentes.</li>",
     "<li><strong>اجمع ملفك</strong>: تقارير الخزعة والعملية الجراحية والتصوير (مع الصور)، وتحاليل دم حديثة.</li>"),
    ("<li><strong>À Casablanca, la consultation</strong> : le Dr Bentahila vous examine, étudie votre dossier et vous "
     "propose le traitement, avec sa durée. Des examens complémentaires peuvent être demandés.</li>",
     "<li><strong>الاستشارة بالدار البيضاء</strong>: تفحصك الدكتورة بنتهيلة، وتدرس ملفك، وتقترح عليك العلاج ومدته. "
     "وقد تُطلب فحوصات تكميلية.</li>"),
    ("<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour votre médecin.</li>",
     "<li><strong>عند العودة</strong>، يُسلَّم تقرير مفصّل لطبيبك.</li>"),
    ("<p>Vous vivez en Europe ou au Canada ? Voir le guide <a href=\"marocains-du-monde-cancer-casablanca\">Marocains du "
     "monde (MRE)</a>.</p>",
     "<p>تعيش في أوروبا أو كندا؟ راجع دليل <a href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca, formée à Paris, Bordeaux et "
     "Lausanne. Elle reçoit les patients en consultation à Casablanca, assure les traitements médicaux et la radiothérapie, "
     "puis organise le suivi avec votre médecin. Les échanges se font en français.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء، تكوّنت في باريس "
     "وبوردو ولوزان. تستقبل المرضى في الاستشارة بالدار البيضاء، وتتولى العلاجات الدوائية والعلاج بالأشعة، ثم تنظّم "
     "المتابعة مع طبيبك. وتجري الاستشارات بالفرنسية، كما يُتحدَّث بالعربية والإنجليزية.</p>"),
    q("<span class=nw>Faut-il</span> un visa ?", "هل أحتاج إلى تأشيرة؟"),
    q("<span class=nw>Puis-je</span> venir accompagné ?", "هل يمكنني القدوم برفقة أحد؟"),
    q("Combien cela <span class=nw>coûte-t-il</span> ?", "كم يكلّف ذلك؟"),
    q("<span class=nw>Peut-on</span> avoir un avis avant de venir ?", "هل يمكن الحصول على رأي طبي قبل القدوم؟"),
    q("Combien de temps <span class=nw>faut-il</span> rester ?", "كم من الوقت يجب البقاء؟"),
    q("<span class=nw>Faut-il</span> un visa pour le Maroc ?", "هل أحتاج إلى تأشيرة لدخول المغرب؟"),
]

D = {
    "Les étapes, de votre pays au retour": "المراحل، من بلدك إلى العودة",
    "Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à Casablanca, après vous "
    "avoir examiné.":
        "لا يُقدَّم أي رأي طبي عبر الهاتف أو واتساب: يُقرَّر العلاج خلال الاستشارة، بالدار البيضاء، بعد فحصك.",
    "Combien de temps rester à Casablanca ?": "كم من الوقت تبقى بالدار البيضاء؟",
    "Traitement": "العلاج",
    "Selon le protocole : parfois une partie des cures peut se faire au pays":
        "حسب البروتوكول: أحيانًا يمكن إجراء جزء من الدورات في بلدك",
    "La durée exacte vous est indiquée lors de la consultation.": "تُحدَّد لك المدة الدقيقة خلال الاستشارة.",
    "Préparer le voyage": "التحضير للسفر",
    "Cela dépend de votre nationalité : beaucoup de pays d'Afrique francophone en sont dispensés pour un court séjour, "
    "d'autres non. Vérifiez auprès de l'ambassade du Maroc. Une attestation de rendez-vous peut vous être remise pour "
    "faciliter les démarches.":
        "يتوقف ذلك على جنسيتك: كثير من بلدان إفريقيا الفرنكوفونية معفاة منها للإقامة القصيرة، وبعضها غير معفى. تحقّق من ذلك "
        "لدى سفارة المغرب. ويمكن أن تُسلَّم لك شهادة موعد لتسهيل الإجراءات.",
    "Quels documents apporter ?": "ما الوثائق التي يجب إحضارها؟",
    "Passeport, tous les comptes rendus médicaux, les images (CD ou clé USB), la liste de vos médicaments et, si possible, "
    "une lettre de votre médecin.":
        "جواز السفر، وجميع التقارير الطبية، والصور (قرص مدمج أو مفتاح USB)، وقائمة أدويتك، ورسالة من طبيبك إن أمكن.",
    "Où loger ?": "أين أسكن؟",
    "Hôtels, résidences hôtelières ou appartements meublés pour les séjours longs. Le logement n'est pas organisé par "
    "l'hôpital ; choisissez-le près de l'établissement où vous serez traité pour limiter les trajets.":
        "فنادق، أو إقامات فندقية، أو شقق مفروشة للإقامات الطويلة. المستشفى لا يتكفّل بتنظيم السكن؛ اختره قرب المؤسسة التي "
        "ستُعالَج فيها للتقليل من التنقلات.",
    "Oui, c'est même conseillé. Un proche peut vous soutenir au quotidien et assister aux consultations avec votre accord.":
        "نعم، بل يُنصح بذلك. يمكن لأحد أقاربك أن يدعمك في حياتك اليومية وأن يحضر الاستشارات بموافقتك.",
    "Le coût dépend du cancer et du traitement. Une estimation vous est remise avant le début du traitement. "
    "Renseignez-vous aussi sur ce que votre assurance ou votre employeur peut prendre en charge.":
        "تتوقف التكلفة على نوع السرطان والعلاج. ويُسلَّم لك تقدير قبل بدء العلاج. واستفسر أيضًا عمّا يمكن أن يتكفّل به تأمينك "
        "أو مشغّلك.",
    "Le suivi au retour dans votre pays": "المتابعة بعد العودة إلى بلدك",
    "La continuité des soins est préparée dès le départ :": "يُحضَّر لاستمرارية العلاج منذ البداية:",
    "un compte rendu détaillé du traitement reçu est remis pour votre médecin ;":
        "يُسلَّم لطبيبك تقرير مفصّل عن العلاج الذي تلقيته؛",
    "les examens de contrôle peuvent souvent être faits dans votre pays, avec votre médecin.":
        "يمكن في الغالب إجراء فحوصات المراقبة في بلدك، مع طبيبك.",
    "Selon votre cancer": "حسب نوع السرطان",
    "Venir de l'étranger pour une radiothérapie ou un traitement médical du sein.":
        "القدوم من الخارج لعلاج سرطان الثدي بالأشعة أو بالأدوية.",
    "Radiothérapie et curiethérapie de la prostate pour les patients venant d'Afrique.":
        "العلاج بالأشعة والعلاج الإشعاعي الموضعي للبروستاتا للمرضى القادمين من إفريقيا.",
    "Rectum, œsophage, estomac, côlon : organiser son traitement à Casablanca.":
        "المستقيم، والمريء، والمعدة، والقولون: تنظيم العلاج بالدار البيضاء.",
    "Col de l'utérus, endomètre, ovaire : venir de l'étranger pour une radiothérapie ou une curiethérapie.":
        "عنق الرحم، وبطانة الرحم، والمبيض: القدوم من الخارج للعلاج بالأشعة أو العلاج الإشعاعي الموضعي.",
    "Le guide pratique pour tous les patients venant de l'étranger.": "الدليل العملي لجميع المرضى القادمين من الخارج.",
    "Faire relire son dossier avant de décider.": "عرض الملف على طبيب آخر قبل اتخاذ القرار.",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) وفي المستشفى العام بالدار البيضاء "
        "(سيدي البرنوصي).",
    "Questions fréquentes des patients venant d'Afrique": "أسئلة شائعة لدى المرضى القادمين من إفريقيا",
    "Comment se faire soigner d'un cancer au Maroc depuis l'Afrique ?": "كيف أتعالج من السرطان في المغرب انطلاقًا من إفريقيا؟",
    "Prenez rendez-vous auprès du secrétariat, qui vous indique les documents à apporter. Le traitement et la durée du "
    "séjour sont décidés lors de la consultation à Casablanca.":
        "احجز موعدًا لدى الكتابة، التي ستخبرك بالوثائق الواجب إحضارها. ويُقرَّر العلاج ومدة الإقامة خلال الاستشارة بالدار "
        "البيضاء.",
    "Non. Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à Casablanca, après "
    "vous avoir examiné. Le secrétariat vous indique les documents à apporter.":
        "لا. لا يُقدَّم أي رأي طبي عبر الهاتف أو واتساب: يُقرَّر العلاج خلال الاستشارة، بالدار البيضاء، بعد فحصك. وتخبرك "
        "الكتابة بالوثائق الواجب إحضارها.",
    "De quelques jours pour un avis à six à huit semaines pour une radiothérapie associée à une chimiothérapie.":
        "من بضعة أيام لأخذ رأي طبي، إلى ستة أو ثمانية أسابيع لعلاج بالأشعة مع علاج كيميائي.",
    "Cela dépend de votre nationalité. Vérifiez auprès de l'ambassade du Maroc dans votre pays.":
        "يتوقف ذلك على جنسيتك. تحقّق من ذلك لدى سفارة المغرب في بلدك.",
    "Comment se passe le suivi après le retour ?": "كيف تتم المتابعة بعد العودة؟",
    "Un compte rendu est remis pour votre médecin, et les examens de contrôle peuvent souvent être faits dans votre pays.":
        "يُسلَّم تقرير لطبيبك، ويمكن في الغالب إجراء فحوصات المراقبة في بلدك.",
    "Dans quelle langue se passent les consultations ?": "بأي لغة تجري الاستشارات؟",
    "En français. L'arabe et l'anglais sont aussi parlés.": "بالفرنسية. كما يُتحدَّث بالعربية والإنجليزية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
