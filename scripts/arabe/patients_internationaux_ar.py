#!/usr/bin/env python3
"""Page arabe « Patients internationaux » (ar/patients-internationaux.html).

Usage : python3 scripts/arabe/patients_internationaux_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PATIENTS_INTERNATIONAUX  # noqa: E402
from moteur import page  # noqa: E402

SLUG = "patients-internationaux"
DATE = "2026-12-05"
NOM = PATIENTS_INTERNATIONAUX
TITRE = "المرضى الدوليون ومغاربة العالم: علاج السرطان بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = ("تعيش في فرنسا أو بلجيكا أو كندا أو في إفريقيا؟ الاستشارة بالدار البيضاء، ومدة الإقامة، والوثائق، والتكفّل، "
               "والمتابعة بعد العودة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


def cta(fr, ar):
    return (f'<span class="subtype-card-cta">{fr}</span>', f'<span class="subtype-card-cta">{ar}</span>')


T = [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Patients internationaux</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Patients internationaux et Marocains du monde : se soigner du cancer à Casablanca</h1>',
     '<h1 class="pg-h1">المرضى الدوليون ومغاربة العالم: العلاج من السرطان بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Cette page s'adresse à deux publics : les <strong>Marocains du monde (MRE)</strong> et leurs "
     "familles, et les <strong>patients d'autres pays</strong>, notamment d'Afrique francophone, qui viennent à Casablanca "
     "pour un avis ou un traitement du cancer. Choisissez le guide qui vous correspond ; le parcours, la durée du séjour et "
     "la prise en charge, communs à tous, sont détaillés plus bas.</p>",
     "<p class=\"pg-lead\">هذه الصفحة موجّهة إلى فئتين: <strong>مغاربة العالم</strong> وأسرهم، و<strong>المرضى القادمين من "
     "بلدان أخرى</strong>، لا سيما من إفريقيا الفرنكوفونية، الذين يأتون إلى الدار البيضاء من أجل رأي طبي أو علاج للسرطان. "
     "اختر الدليل الذي يناسبك؛ أما المسار العلاجي ومدة الإقامة والتكفّل، وهي مشتركة بين الجميع، فمفصّلة أدناه.</p>"),
    ("<li><strong>Le rendez-vous</strong> : par téléphone, WhatsApp ou <a href=\"contact\">formulaire</a>. Le secrétariat vous "
     "propose une date et vous donne la liste des documents à apporter. Une attestation de rendez-vous peut vous être remise "
     "si l'ambassade du Maroc la demande pour votre visa.</li>",
     "<li><strong>الموعد</strong>: بالهاتف أو واتساب أو عبر <a href=\"contact\">الاستمارة</a>. تقترح عليك الكتابة تاريخًا "
     "وتسلّمك قائمة الوثائق الواجب إحضارها. ويمكن أن تُسلَّم لك شهادة موعد إذا طلبتها سفارة المغرب من أجل تأشيرتك.</li>"),
    ("<li><strong>Le dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes (CD ou "
     "clé USB), une prise de sang récente et la liste de vos médicaments.</li>",
     "<li><strong>الملف</strong>: تقارير الخزعة والعملية الجراحية والتصوير، والصور نفسها (قرص مدمج أو مفتاح USB)، وتحليل "
     "دم حديث، وقائمة أدويتك.</li>"),
    ("<li><strong>La consultation à Casablanca</strong> : le Dr Bentahila relit votre dossier, vous examine et vous propose "
     "un plan de traitement, avec sa durée. Des examens complémentaires peuvent être demandés sur place.</li>",
     "<li><strong>الاستشارة بالدار البيضاء</strong>: تعيد الدكتورة بنتهيلة قراءة ملفك، وتفحصك، وتقترح عليك خطة علاجية "
     "ومدتها. وقد تُطلب فحوصات تكميلية في عين المكان.</li>"),
    ("<li><strong>Le traitement</strong>, à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) ou à "
     "l'Hôpital Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>العلاج</strong>، في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) أو في المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Le retour</strong> : un compte rendu détaillé pour votre médecin et le calendrier des contrôles, qui "
     "peuvent souvent être faits dans votre pays.</li>",
     "<li><strong>العودة</strong>: تقرير مفصّل لطبيبك وجدول فحوصات المراقبة، التي يمكن في الغالب إجراؤها في بلدك.</li>"),
    ("<p>Visa, logement, accompagnant : tout est détaillé dans le <a href=\"traitement-cancer-maroc\">guide pratique du "
     "voyage</a>.</p>",
     "<p>التأشيرة، والسكن، والمرافق: كل ذلك مفصّل في <a href=\"traitement-cancer-maroc\">الدليل العملي للسفر</a>.</p>"),
    ("<li><strong>Vous êtes affilié à une caisse marocaine</strong> (CNSS qui gère l'AMO, CNOPS, FAR, mutuelle ou assurance "
     "privée) : pour la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée à votre caisse avant "
     "le début du traitement, comme pour tout patient. La reconnaissance en affection de longue durée (ALD) réduit la part "
     "restant à votre charge. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">le coût de la radiothérapie</a>.</li>",
     "<li><strong>إذا كنت منخرطًا في صندوق مغربي</strong> (CNSS التي تدبّر AMO، أو CNOPS، أو FAR، أو تعاضدية أو تأمين "
     "خاص): بالنسبة للعلاج بالأشعة والعلاج الكيميائي، يُرسَل طلب موافقة مسبقة إلى صندوقك قبل بدء العلاج، كما هو الحال "
     "بالنسبة لأي مريض. والاعتراف بالمرض المزمن طويل الأمد (ALD) يقلّل الجزء المتبقي على عاتقك. راجع <a "
     "href=\"radiotherapie-prix-maroc-casablanca\">تكلفة العلاج بالأشعة</a>.</li>"),
    ("<li><strong>Vous êtes assuré à l'étranger</strong> : demandez à votre caisse ou à votre assurance, avant le départ, si "
     "elle prend en charge des soins programmés au Maroc et quels documents elle exige. Une estimation écrite vous est "
     "remise avant le début du traitement.</li>",
     "<li><strong>إذا كنت مؤمَّنًا في الخارج</strong>: اسأل صندوقك أو شركة تأمينك، قبل السفر، هل تتكفّل بالعلاجات المبرمجة "
     "في المغرب وما الوثائق التي تشترطها. ويُسلَّم لك تقدير مكتوب قبل بدء العلاج.</li>"),
    cta("Lire le guide", "اقرأ الدليل"),
    cta("En savoir plus", "اقرأ المزيد"),
    q("Je vis à l'étranger : <span class=nw>puis-je</span> consulter à Casablanca ?",
      "أعيش في الخارج: هل يمكنني الاستشارة بالدار البيضاء؟"),
    q("<span class=nw>Puis-je</span> envoyer mon dossier par WhatsApp pour avoir un avis ?",
      "هل يمكنني إرسال ملفي عبر واتساب للحصول على رأي طبي؟"),
    q("<span class=nw>Faut-il</span> un visa pour venir se soigner au Maroc ?", "هل أحتاج إلى تأشيرة للقدوم للعلاج في المغرب؟"),
    q("Mon assurance étrangère <span class=nw>prend-elle</span> en charge les soins au Maroc ?",
      "هل يتكفّل تأميني الأجنبي بالعلاج في المغرب؟"),
    q("Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?", "هل يمكن أن تتم المتابعة في بلدي؟"),
]

D = {
    "Quel guide pour vous ?": "أي دليل يناسبك؟",
    "Vous vivez en France, en Belgique, en Espagne, au Canada… ou vous organisez les soins d'un parent au Maroc.":
        "تعيش في فرنسا أو بلجيكا أو إسبانيا أو كندا… أو تنظّم علاج أحد والديك في المغرب.",
    "Vous venez du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon… : les étapes, du rendez-vous au retour.":
        "تأتي من السنغال أو كوت ديفوار أو الكاميرون أو مالي أو الغابون…: المراحل، من الموعد إلى العودة.",
    "Visa, documents, logement, accompagnant : pour tous les patients qui viennent de l'étranger.":
        "التأشيرة، والوثائق، والسكن، والمرافق: لجميع المرضى القادمين من الخارج.",
    "Votre parcours, étape par étape": "مسارك العلاجي، خطوة بخطوة",
    "Votre parcours": "مسارك العلاجي",
    "Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp : un avis fiable demande de relire tout le "
    "dossier et de vous examiner. Les consultations se font en français, en arabe ou en anglais.":
        "لا يُقدَّم أي رأي طبي عن بُعد، لا بالهاتف ولا عبر واتساب: فالرأي الموثوق يتطلب قراءة الملف كاملًا وفحصك. وتجري "
        "الاستشارات بالفرنسية أو العربية أو الإنجليزية.",
    "Combien de temps prévoir sur place ?": "كم من الوقت يجب توقّعه في عين المكان؟",
    "Durée du séjour": "مدة الإقامة",
    "Selon le protocole : parfois une partie des cures peut se faire dans votre pays":
        "حسب البروتوكول: أحيانًا يمكن إجراء جزء من الدورات في بلدك",
    "Prise en charge et assurance": "التكفّل والتأمين",
    "Prise en charge": "التكفّل",
    "Guides selon votre cancer": "أدلة حسب نوع السرطان",
    "À lire aussi": "اقرأ أيضًا",
    "Venir de l'étranger pour une radiothérapie ou un traitement médical du sein.":
        "القدوم من الخارج لعلاج سرطان الثدي بالأشعة أو بالأدوية.",
    "Radiothérapie et curiethérapie de la prostate pour les patients venant de l'étranger.":
        "العلاج بالأشعة والعلاج الإشعاعي الموضعي للبروستاتا للمرضى القادمين من الخارج.",
    "Rectum, œsophage, estomac, côlon : organiser son traitement à Casablanca.":
        "المستقيم، والمريء، والمعدة، والقولون: تنظيم العلاج بالدار البيضاء.",
    "Faire relire son dossier avant de décider d'un traitement.": "عرض الملف على طبيب آخر قبل اتخاذ قرار العلاج.",
    "Col de l'utérus, endomètre, ovaire : radiothérapie et curiethérapie.":
        "عنق الرحم، وبطانة الرحم، والمبيض: العلاج بالأشعة والعلاج الإشعاعي الموضعي.",
    "Quelques séances très précises, pour un séjour court.": "بضع حصص عالية الدقة، لإقامة قصيرة.",
    "Questions fréquentes des patients venant de l'étranger": "أسئلة شائعة لدى المرضى القادمين من الخارج",
    "Oui, que vous soyez Marocain du monde ou patient d'un autre pays. La première consultation a lieu à Casablanca, avec "
    "votre dossier complet ; un compte rendu est remis pour le médecin qui vous suit dans votre pays.":
        "نعم، سواء كنت من مغاربة العالم أو مريضًا من بلد آخر. تجري الاستشارة الأولى بالدار البيضاء، مع ملفك الكامل؛ "
        "ويُسلَّم تقرير للطبيب الذي يتابعك في بلدك.",
    "Non. Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp. Le secrétariat vous donne un "
    "rendez-vous à Casablanca et la liste des documents à apporter.":
        "لا. لا يُقدَّم أي رأي طبي عن بُعد، لا بالهاتف ولا عبر واتساب. وتمنحك الكتابة موعدًا بالدار البيضاء وقائمة الوثائق "
        "الواجب إحضارها.",
    "Cela dépend de votre nationalité : vérifiez auprès de l'ambassade du Maroc dans votre pays. Une attestation de "
    "rendez-vous peut vous être remise si l'ambassade la demande.":
        "يتوقف ذلك على جنسيتك: تحقّق من ذلك لدى سفارة المغرب في بلدك. ويمكن أن تُسلَّم لك شهادة موعد إذا طلبتها السفارة.",
    "Cela dépend de votre caisse ou de votre assurance : renseignez-vous avant le départ. Une estimation écrite vous est "
    "remise avant le début du traitement.":
        "يتوقف ذلك على صندوقك أو شركة تأمينك: استفسر قبل السفر. ويُسلَّم لك تقدير مكتوب قبل بدء العلاج.",
    "Oui, le plus souvent. Un compte rendu détaillé est remis pour votre médecin, et les examens de contrôle peuvent souvent "
    "être faits dans votre pays.":
        "نعم، في أغلب الأحيان. يُسلَّم تقرير مفصّل لطبيبك، ويمكن في الغالب إجراء فحوصات المراقبة في بلدك.",
    "En quelle langue se passent les consultations ?": "بأي لغة تجري الاستشارات؟",
    "En français, en arabe ou en anglais.": "بالفرنسية أو العربية أو الإنجليزية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
