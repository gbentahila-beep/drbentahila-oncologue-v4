#!/usr/bin/env python3
"""Page arabe « Marocains du monde (MRE) » (ar/marocains-du-monde-cancer-casablanca.html).

Usage : python3 scripts/arabe/marocains_du_monde_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PATIENTS_INTERNATIONAUX, maladie,  # noqa: E402
                           redige)
from moteur import mois, page  # noqa: E402

SLUG = "marocains-du-monde-cancer-casablanca"
DATE = "2026-12-05"
NOM = "مغاربة العالم"
TITRE = "مغاربة العالم: العلاج من السرطان بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = ("تعيش في فرنسا أو بلجيكا أو إسبانيا أو كندا؟ رأي طبي ثانٍ، أو علاج، أو رعاية أحد الوالدين بالدار البيضاء: "
               "المراحل، والتأمين، والمتابعة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


def li(fort_fr, reste_fr, fort_ar, reste_ar):
    return (f"<li><strong>{fort_fr}</strong>{reste_fr}</li>", f"<li><strong>{fort_ar}</strong>{reste_ar}</li>")


T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Marocains du monde (MRE)</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ('<h1 class="pg-h1">Marocains du monde (MRE) : se faire soigner du cancer à Casablanca</h1>',
     '<h1 class="pg-h1">مغاربة العالم: العلاج من السرطان بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\"><strong>Vous vivez en France, en Belgique, en Espagne, en Italie, au Canada ou ailleurs, et vous "
     "pensez à Casablanca pour vous soigner, pour un deuxième avis ou pour un parent resté au Maroc ?</strong> Voici comment "
     "organiser la consultation, le traitement et le suivi entre les deux pays.</p>",
     "<p class=\"pg-lead\"><strong>تعيش في فرنسا أو بلجيكا أو إسبانيا أو إيطاليا أو كندا أو في بلد آخر، وتفكر في الدار "
     "البيضاء للعلاج، أو لأخذ رأي طبي ثانٍ، أو من أجل أحد والديك المقيم في المغرب؟</strong> إليك كيف تنظّم الاستشارة "
     "والعلاج والمتابعة بين البلدين.</p>"),
    ('alt="Hôpital Universitaire International Cheikh Khalifa à Casablanca, où consulte le Dr Rita Bentahila"',
     'alt="المستشفى الجامعي الدولي الشيخ خليفة بالدار البيضاء، حيث تستقبل الدكتورة غيثة بنتهيلة مرضاها"'),
    li("La consultation a lieu à Casablanca", " : aucun avis n'est donné à distance, ni par téléphone ni par WhatsApp.",
       "تجري الاستشارة بالدار البيضاء", ": لا يُقدَّم أي رأي طبي عن بُعد، لا بالهاتف ولا عبر واتساب."),
    li("Apportez tout votre dossier", " : les comptes rendus rédigés en français ou en anglais sont lus directement.",
       "أحضِر ملفك كاملًا", ": التقارير المحرَّرة بالفرنسية أو الإنجليزية تُقرأ مباشرة."),
    li("Une radiothérapie ne s'interrompt pas", " : prévoyez toute sa durée sur place.",
       "العلاج بالأشعة لا ينقطع", ": خطّط للبقاء طوال مدته."),
    li("Au retour", ", un compte rendu détaillé est remis pour le médecin qui vous suit dans votre pays.",
       "عند العودة", "، يُسلَّم تقرير مفصّل للطبيب الذي يتابعك في بلدك."),
    li("L'assurance", " : renseignez-vous avant le départ auprès de votre caisse ou de votre assurance.",
       "التأمين", ": استفسر قبل السفر لدى صندوقك أو شركة تأمينك."),
    ("<p>Un traitement vous a été proposé et vous voulez en parler en arabe ou en darija, près de votre famille, ou "
     "simplement avoir un autre regard. Le Dr Bentahila a été formée en France (Sorbonne Université, internat à l'Institut "
     "Gustave Roussy et à l'Institut Curie) : elle connaît la façon dont les dossiers sont présentés en Europe. Voir <a "
     "href=\"second-avis-cancer-maroc\">le deuxième avis</a>.</p>",
     "<p>اقتُرح عليك علاج وتريد مناقشته بالعربية أو بالدارجة، قرب عائلتك، أو تريد ببساطة رأيًا آخر. تكوّنت الدكتورة بنتهيلة "
     "في فرنسا (جامعة السوربون، والإقامة الطبية في معهد غوستاف روسي ومعهد كوري): وهي تعرف الطريقة التي تُعرض بها الملفات "
     "في أوروبا. راجع <a href=\"second-avis-cancer-maroc\">الرأي الطبي الثاني</a>.</p>"),
    ("<p>C'est l'une des situations les plus fréquentes : un père ou une mère malade au Maroc, des enfants installés en "
     "Europe ou au Canada. Voir plus bas <a href=\"#parent\">comment vous impliquer</a>.</p>",
     "<p>إنها من أكثر الحالات شيوعًا: أب أو أم مريض في المغرب، وأبناء مقيمون في أوروبا أو كندا. راجع أدناه <a "
     "href=\"#parent\">كيف تشارك في ذلك</a>.</p>"),
    li("Le rendez-vous", " : par téléphone, WhatsApp ou <a href=\"contact\">formulaire</a>. Indiquez vos dates de séjour : "
       "le secrétariat vous propose une date et vous donne la liste des documents à apporter.",
       "الموعد", ": بالهاتف أو واتساب أو عبر <a href=\"contact\">الاستمارة</a>. حدّد تواريخ إقامتك: تقترح عليك الكتابة "
       "تاريخًا وتسلّمك قائمة الوثائق الواجب إحضارها."),
    li("Le dossier", " : comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes (CD ou clé USB), les "
       "dernières prises de sang et la liste de vos médicaments. Les documents en français ou en anglais sont lus "
       "directement ; pour une autre langue, apportez si possible une traduction.",
       "الملف", ": تقارير الخزعة والعملية الجراحية والتصوير، والصور نفسها (قرص مدمج أو مفتاح USB)، وآخر تحاليل الدم، "
       "وقائمة أدويتك. الوثائق المحرَّرة بالفرنسية أو الإنجليزية تُقرأ مباشرة؛ وبالنسبة للغات الأخرى، أحضِر ترجمة إن "
       "أمكن."),
    li("Les examens manquants", " peuvent être faits à Casablanca, pendant votre séjour.",
       "الفحوصات الناقصة", " يمكن إجراؤها بالدار البيضاء، خلال إقامتك."),
    ("<p>Une radiothérapie se fait <strong>sans interruption</strong>, du lundi au vendredi : ne la commencez pas si vous "
     "devez repartir avant la fin. La durée exacte vous est indiquée dès la consultation, ce qui permet d'organiser votre "
     "congé ou votre arrêt de travail.</p>",
     "<p>يُجرى العلاج بالأشعة <strong>دون انقطاع</strong>، من الاثنين إلى الجمعة: لا تبدأه إن كان عليك المغادرة قبل نهايته. "
     "وتُحدَّد لك المدة الدقيقة منذ الاستشارة، مما يسمح لك بتنظيم عطلتك أو رخصتك المرضية.</p>"),
    li("Venez à la consultation", " si vous le pouvez, ou demandez à un proche sur place de l'accompagner : avec l'accord de "
       "votre parent, vous pouvez y assister, poser vos questions et repartir avec le plan de traitement.",
       "احضر الاستشارة", " إن استطعت، أو اطلب من أحد الأقارب في عين المكان مرافقته: بموافقة والدك أو والدتك، يمكنك حضورها، "
       "وطرح أسئلتك، والعودة بالخطة العلاجية."),
    li("Rassemblez son dossier", " avant le rendez-vous : comptes rendus, images, ordonnances.",
       "اجمع ملفه", " قبل الموعد: التقارير، والصور، والوصفات الطبية."),
    li("La prise en charge", " passe par sa caisse marocaine (CNSS qui gère l'AMO, CNOPS, FAR, mutuelle ou assurance "
       "privée) : une demande d'accord préalable est envoyée avant la radiothérapie ou la chimiothérapie, et la "
       "reconnaissance en affection de longue durée (ALD) réduit la part restant à sa charge.",
       "التكفّل", " يتم عبر صندوقه المغربي (CNSS التي تدبّر AMO، أو CNOPS، أو FAR، أو تعاضدية أو تأمين خاص): يُرسَل طلب "
       "موافقة مسبقة قبل العلاج بالأشعة أو العلاج الكيميائي، والاعتراف بالمرض المزمن طويل الأمد (ALD) يقلّل الجزء المتبقي "
       "على عاتقه."),
    li("Les informations médicales", " sont données en consultation, pas par téléphone : cela protège votre parent et "
       "garantit que chaque décision est prise avec tout le dossier.",
       "المعلومات الطبية", " تُقدَّم خلال الاستشارة، لا عبر الهاتف: فذلك يحمي والدك أو والدتك ويضمن أن يُتَّخذ كل قرار "
       "بالاطلاع على الملف كاملًا."),
    ("<p>La prise en charge de soins programmés au Maroc dépend de votre caisse ou de votre assurance (sécurité sociale, "
     "mutuelle, assurance privée). Certaines demandent une autorisation <strong>avant le départ</strong> : renseignez-vous "
     "auprès d'elles avant de venir, et demandez quels documents elles exigent.</p>",
     "<p>يتوقف التكفّل بالعلاجات المبرمجة في المغرب على صندوقك أو شركة تأمينك (الضمان الاجتماعي، أو التعاضدية، أو التأمين "
     "الخاص). وبعضها يشترط ترخيصًا <strong>قبل السفر</strong>: استفسر لديها قبل القدوم، واسأل عن الوثائق التي تشترطها.</p>"),
    ("<p>Une estimation écrite vous est remise avant le début du traitement, ainsi que les comptes rendus nécessaires. Si "
     "vous êtes aussi affilié à une caisse marocaine, la demande d'accord préalable se fait comme pour tout patient. Voir <a "
     "href=\"radiotherapie-prix-maroc-casablanca\">le coût de la radiothérapie</a> et <a "
     "href=\"prix-chimiotherapie-casablanca-maroc\">de la chimiothérapie</a>.</p>",
     "<p>يُسلَّم لك تقدير مكتوب قبل بدء العلاج، وكذلك التقارير اللازمة. وإذا كنت منخرطًا أيضًا في صندوق مغربي، فإن طلب "
     "الموافقة المسبقة يتم كما هو الحال بالنسبة لأي مريض. راجع <a href=\"radiotherapie-prix-maroc-casablanca\">تكلفة "
     "العلاج بالأشعة</a> و<a href=\"prix-chimiotherapie-casablanca-maroc\">تكلفة العلاج الكيميائي</a>.</p>"),
    ("<li>un <strong>compte rendu détaillé</strong> du traitement est remis pour le médecin qui vous suit ;</li>",
     "<li>يُسلَّم <strong>تقرير مفصّل</strong> عن العلاج للطبيب الذي يتابعك؛</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à Paris, à Bordeaux et à "
     "Lausanne, elle reçoit des patients et des familles venant de l'étranger, en français, en arabe ou en anglais.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تكوّنت في باريس "
     "وبوردو ولوزان، وتستقبل المرضى والعائلات القادمين من الخارج، بالفرنسية أو العربية أو الإنجليزية.</p>"),
    li("Où :", " à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de Casablanca "
       "(Sidi Bernoussi), du lundi au vendredi, sur rendez-vous.",
       "أين:", " في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء (سيدي البرنوصي)، من "
       "الاثنين إلى الجمعة، بموعد مسبق."),
    li("Avant de venir :", " le secrétariat vous donne la liste des documents à apporter.",
       "قبل القدوم:", " تسلّمك الكتابة قائمة الوثائق الواجب إحضارها."),
    li("Après :", " un compte rendu détaillé est remis pour votre médecin.",
       "بعد ذلك:", " يُسلَّم تقرير مفصّل لطبيبك."),
    q("Je vis en France : <span class=nw>puis-je</span> me faire soigner à Casablanca ?",
      "أعيش في فرنسا: هل يمكنني العلاج بالدار البيضاء؟"),
    q("<span class=nw>Puis-je</span> envoyer mon dossier avant de venir pour avoir un avis ?",
      "هل يمكنني إرسال ملفي قبل القدوم للحصول على رأي طبي؟"),
    q("<span class=nw>Peut-on</span> faire une radiothérapie pendant les vacances au Maroc ?",
      "هل يمكن إجراء العلاج بالأشعة خلال العطلة في المغرب؟"),
    q("Mon assurance française ou belge <span class=nw>prend-elle</span> en charge les soins au Maroc ?",
      "هل يتكفّل تأميني الفرنسي أو البلجيكي بالعلاج في المغرب؟"),
    q("<span class=nw>Puis-je</span> assister à la consultation de mon père ou de ma mère ?",
      "هل يمكنني حضور استشارة والدي أو والدتي؟"),
    q("Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?", "هل يمكن أن تتم المتابعة في بلدي؟"),
    ("<dfn>MRE</dfn>", "<dfn>مغاربة العالم (<bdi>MRE</bdi>)</dfn>"),
    ("<li><strong>CLEISS — Centre des liaisons européennes et internationales de sécurité sociale : conventions "
     "bilatérales, dont celle entre la France et le Maroc.</strong> Ce qui change pour vous : indique quelles règles de "
     "sécurité sociale s'appliquent entre les deux pays ; votre caisse vous dit ce qui vaut pour vous.</li>",
     "<li><strong>مركز الارتباطات الأوروبية والدولية للضمان الاجتماعي (<bdi>CLEISS</bdi>): الاتفاقيات الثنائية، ومنها "
     "الاتفاقية بين فرنسا والمغرب.</strong> ما الذي يغيّره ذلك بالنسبة لك: يبيّن قواعد الضمان الاجتماعي المطبَّقة بين "
     "البلدين؛ وصندوقك يخبرك بما ينطبق على حالتك.</li>"),
    ("<li><strong>Assurance maladie (ameli.fr) — Soins programmés à l'étranger.</strong> Ce qui change pour vous : rappelle "
     "qu'une autorisation peut être demandée avant de partir se soigner à l'étranger.</li>",
     "<li><strong>التأمين الصحي الفرنسي (<bdi>ameli.fr</bdi>): العلاجات المبرمجة في الخارج.</strong> ما الذي يغيّره ذلك "
     "بالنسبة لك: يذكّر بأنه قد يُطلب ترخيص قبل السفر للعلاج في الخارج.</li>"),
]

D = {
    "Marocains du monde": NOM,
    "L'essentiel en 30 secondes": "الأهم في 30 ثانية",
    "Trois situations fréquentes": "ثلاث حالات شائعة",
    "Trois situations": "ثلاث حالات",
    "Un parent au Maroc": "أحد الوالدين في المغرب",
    "Le suivi au retour": "المتابعة بعد العودة",
    "Assurance": "التأمين",
    "Vous êtes suivi à l'étranger et vous voulez un deuxième avis": "تُتابَع في الخارج وتريد رأيًا طبيًا ثانيًا",
    "Vous voulez être traité au Maroc": "تريد العلاج في المغرب",
    "Pour être entouré de vos proches pendant le traitement, ou parce que vous rentrez vous installer au Maroc. Le "
    "traitement est organisé à l'Hôpital Universitaire International Cheikh Khalifa ou à l'Hôpital Général de Casablanca, "
    "et le suivi est coordonné avec votre médecin à l'étranger si vous y repartez.":
        "لتكون محاطًا بأقاربك خلال العلاج، أو لأنك عائد للاستقرار في المغرب. يُنظَّم العلاج في المستشفى الجامعي الدولي "
        "الشيخ خليفة أو في المستشفى العام بالدار البيضاء، وتُنسَّق المتابعة مع طبيبك في الخارج إن عدت إليه.",
    "Vous organisez les soins d'un parent qui vit au Maroc": "تنظّم علاج أحد والديك المقيم في المغرب",
    "Préparer la consultation": "التحضير للاستشارة",
    "Un symptôme vous inquiète ? N'attendez pas les vacances : consultez d'abord votre médecin dans votre pays, puis venez "
    "avec les résultats de vos examens.":
        "عَرَض يقلقك؟ لا تنتظر العطلة: استشر أولًا طبيبك في بلدك، ثم تعال بنتائج فحوصاتك.",
    "Se faire traiter au Maroc : combien de temps prévoir ?": "العلاج في المغرب: كم من الوقت يجب توقّعه؟",
    "Se faire traiter au Maroc": "العلاج في المغرب",
    "Selon le protocole : parfois une partie des cures peut se faire dans votre pays":
        "حسب البروتوكول: أحيانًا يمكن إجراء جزء من الدورات في بلدك",
    "Vous organisez les soins d'un parent au Maroc": "تنظّم علاج أحد والديك في المغرب",
    "Vous êtes assuré à l'étranger": "أنت مؤمَّن في الخارج",
    "Le suivi au retour dans votre pays": "المتابعة بعد العودة إلى بلدك",
    "les examens de contrôle peuvent souvent être faits dans votre pays, au rythme prévu ;":
        "يمكن في الغالب إجراء فحوصات المراقبة في بلدك، بالوتيرة المحدَّدة؛",
    "vous pouvez aussi revenir en consultation de suivi à Casablanca, lors d'un prochain séjour.":
        "ويمكنك أيضًا العودة لاستشارة متابعة بالدار البيضاء، خلال إقامة مقبلة.",
    "Vous préparez un séjour au Maroc ?": "تحضّر لإقامة في المغرب؟",
    "Votre prise en charge avec le Dr Bentahila": "تكفّلك لدى الدكتورة بنتهيلة",
    "Questions fréquentes": "أسئلة شائعة",
    "Oui. La première consultation a lieu à Casablanca, avec votre dossier complet : le Dr Bentahila vous propose un plan "
    "de traitement et sa durée. Un compte rendu est remis pour le médecin qui vous suit en France.":
        "نعم. تجري الاستشارة الأولى بالدار البيضاء، مع ملفك الكامل: تقترح عليك الدكتورة بنتهيلة خطة علاجية ومدتها. "
        "ويُسلَّم تقرير للطبيب الذي يتابعك في فرنسا.",
    "Non. Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp. Le secrétariat vous donne un "
    "rendez-vous à Casablanca et la liste des documents à apporter.":
        "لا. لا يُقدَّم أي رأي طبي عن بُعد، لا بالهاتف ولا عبر واتساب. وتمنحك الكتابة موعدًا بالدار البيضاء وقائمة الوثائق "
        "الواجب إحضارها.",
    "Seulement si toute la durée du traitement tient dans votre séjour : une radiothérapie se fait sans interruption, d'une "
    "à deux semaines pour une stéréotaxie à plusieurs semaines pour une radiothérapie classique.":
        "فقط إذا كانت مدة العلاج كلها تدخل ضمن إقامتك: فالعلاج بالأشعة يُجرى دون انقطاع، من أسبوع إلى أسبوعين للعلاج "
        "التجسيمي، وعدة أسابيع للعلاج بالأشعة التقليدي.",
    "Cela dépend de votre caisse ou de votre assurance. Certaines demandent une autorisation avant le départ : "
    "renseignez-vous auprès d'elles avant de venir. Une estimation écrite vous est remise avant le début du traitement.":
        "يتوقف ذلك على صندوقك أو شركة تأمينك. وبعضها يشترط ترخيصًا قبل السفر: استفسر لديها قبل القدوم. ويُسلَّم لك تقدير "
        "مكتوب قبل بدء العلاج.",
    "Oui, avec son accord. C'est même conseillé : vous pourrez poser vos questions et repartir avec le plan de traitement.":
        "نعم، بموافقته. بل يُنصح بذلك: ستتمكن من طرح أسئلتك والعودة بالخطة العلاجية.",
    "Oui, le plus souvent. Un compte rendu détaillé est remis pour votre médecin, et les examens de contrôle peuvent souvent "
    "être faits dans votre pays.":
        "نعم، في أغلب الأحيان. يُسلَّم تقرير مفصّل لطبيبك، ويمكن في الغالب إجراء فحوصات المراقبة في بلدك.",
    "Marocains résidant à l'étranger, aussi appelés Marocains du monde": "المغاربة المقيمون بالخارج، ويُسمَّون أيضًا مغاربة العالم",
    "Deuxième avis": "الرأي الطبي الثاني",
    "relecture complète d'un dossier par un autre spécialiste avant de décider d'un traitement":
        "قراءة كاملة للملف من طرف اختصاصي آخر قبل اتخاذ قرار العلاج",
    "Accord préalable": "الموافقة المسبقة",
    "accord demandé à la caisse avant le début d'un traitement, pour sa prise en charge":
        "موافقة تُطلب من الصندوق قبل بدء العلاج، من أجل التكفّل به",
    "affection de longue durée : reconnaissance qui réduit la part restant à la charge du patient":
        "المرض المزمن طويل الأمد: اعتراف يقلّل الجزء المتبقي على عاتق المريض",
    "Soins programmés": "العلاجات المبرمجة",
    "soins prévus à l'avance dans un autre pays, par opposition aux soins urgents":
        "علاجات مقرّرة مسبقًا في بلد آخر، بخلاف العلاجات المستعجلة",
    "Contact et accès": "الاتصال والوصول",
    "Consultation d'oncologie": "استشارة طب الأورام",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie("السرطان", ["الورم الخبيث"])})
