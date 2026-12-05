#!/usr/bin/env python3
"""Page arabe « Deuxième avis en cancérologie » (ar/second-avis-cancer-maroc.html).

Usage : python3 scripts/arabe/second_avis_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT, redige  # noqa: E402
from moteur import NOM, mois, page  # noqa: E402

SLUG = "second-avis-cancer-maroc"
DATE = "2026-12-05"
TITRE = "الرأي الطبي الثاني في السرطان بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = ("الرأي الطبي الثاني في السرطان بالدار البيضاء: مراجعة الملف من طرف طبيبة أورام وعلاج بالأشعة تكوّنت في "
               "معهد غوستاف روسي ومعهد كوري.")
DOC = "الوثائق التي يجب إحضارها"

T = ATTRIBUTS[:1] + [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Deuxième avis '
     'en cancérologie</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">المقالات</a> › الرأي '
     'الطبي الثاني في طب الأورام</nav>'),
    ('<h1 class="pg-h1">Deuxième avis (second avis) en cancérologie à Casablanca : pourquoi, quand, comment ?</h1>',
     '<h1 class="pg-h1">الرأي الطبي الثاني في طب الأورام بالدار البيضاء: لماذا، ومتى، وكيف؟</h1>'),
    ('<p class="pg-lead"><strong>Demander un deuxième avis est un droit et une démarche courante en cancérologie.</strong> '
     "Il permet de confirmer un diagnostic ou un traitement proposé, ou de mieux comprendre les options possibles. Il ne "
     "remet pas en cause votre médecin et, organisé rapidement, il ne retarde pas le traitement. Il demande une "
     "consultation avec relecture de tout le dossier.</p>",
     '<p class="pg-lead"><strong>طلب رأي طبي ثانٍ حق من حقوقك وإجراء شائع في طب الأورام.</strong> فهو يسمح بتأكيد '
     "تشخيص أو علاج مقترح، أو بفهم الخيارات الممكنة بشكل أفضل. ولا يشكّك في طبيبك، وإذا نُظّم بسرعة فإنه لا يؤخّر "
     "العلاج. ويتطلب استشارة مع مراجعة الملف كاملًا.</p>"),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca — deuxième avis en cancérologie"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء، الرأي الطبي الثاني في طب الأورام"'),
    ('<h2 id="quand">Quand un deuxième avis <span class=nw>est-il</span> utile ?</h2>',
     '<h2 id="quand">متى يكون الرأي الطبي الثاني مفيدًا؟</h2>'),
    # comment
    ("<li><strong>Prenez rendez-vous directement</strong> auprès du secrétariat, en précisant qu'il s'agit d'un deuxième "
     "avis. L'accord de votre médecin actuel n'est pas nécessaire.</li>",
     "<li><strong>احجز موعدًا مباشرة</strong> لدى الكتابة، مع التوضيح أن الأمر يتعلق برأي طبي ثانٍ. ولا تحتاج إلى "
     "موافقة طبيبك الحالي.</li>"),
    ("<li><strong>Rassemblez votre dossier</strong> : vous avez le droit d'obtenir une copie de vos comptes rendus.</li>",
     "<li><strong>اجمع ملفك</strong>: من حقك الحصول على نسخة من تقاريرك الطبية.</li>"),
    ("<li><strong>Apportez-le complet</strong> le jour de la consultation (comptes rendus et images).</li>",
     "<li><strong>أحضره كاملًا</strong> يوم الاستشارة (التقارير والصور).</li>"),
    ("<li><strong>Lors de la consultation</strong>, le médecin relit le dossier, vous examine, puis vous donne son avis et "
     "le rédige dans un compte rendu que vous pouvez transmettre à votre médecin.</li>",
     "<li><strong>خلال الاستشارة</strong>، تراجع الطبيبة الملف وتفحصك، ثم تعطيك رأيها وتدوّنه في تقرير يمكنك "
     "تسليمه لطبيبك.</li>"),
    ('data-label="Documents à apporter"', f'data-label="{DOC}"'),
    ('data-label="Pourquoi"', 'data-label="لماذا"'),
    # et après
    ("<p>Les patients qui vivent à l'étranger sont reçus en consultation à Casablanca. Voir le guide des <a "
     "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a>, celui des <a "
     "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a> et la page <a href=\"patients-internationaux\">patients "
     "internationaux</a>.</p>",
     "<p>يُستقبل المرضى الذين يعيشون في الخارج للاستشارة بالدار البيضاء. اطّلع على دليل <a "
     "href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a>، ودليل <a "
     "href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>، وصفحة <a "
     "href=\"patients-internationaux\">المرضى القادمون من الخارج</a>.</p>"),
    # rôle
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle donne des deuxièmes avis sur "
     "les traitements médicaux comme sur la radiothérapie, après relecture complète du dossier et consultation, et rédige un "
     "compte rendu pour votre médecin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تقدّم "
     "آراء طبية ثانية في العلاجات الدوائية وفي العلاج بالأشعة على حد سواء، بعد مراجعة كاملة للملف واستشارة، وتحرّر "
     "تقريرًا لطبيبك.</p>"),
    ("<p>Elle s'appuie sur une formation dans de grands centres européens de cancérologie : internat à l'Institut Gustave "
     "Roussy, à l'Institut Curie et dans les hôpitaux de Sorbonne Université, puis exercice à l'Institut Bergonié "
     "(Bordeaux). Elle connaît donc de l'intérieur les recommandations suivies en France et en Europe. <a "
     "href=\"a-propos-casablanca\">Voir son parcours</a>.</p>",
     "<p>وتستند إلى تكوين في كبرى المراكز الأوروبية لطب الأورام: الإقامة في معهد غوستاف روسي، ومعهد كوري، ومستشفيات "
     "جامعة السوربون، ثم الممارسة في معهد بيرغونيي (بوردو). لذلك فهي تعرف من الداخل التوصيات المتبعة في فرنسا "
     "وأوروبا. <a href=\"a-propos-casablanca\">اطّلع على مسارها</a>.</p>"),
    ('<aside aria-label="Profil du médecin" class="oncologue-card">', '<aside aria-label="بطاقة الطبيبة" class="oncologue-card">'),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء"'),
    ('<a class="oc-link" href="a-propos-casablanca">Voir le parcours ', '<a class="oc-link" href="a-propos-casablanca">المسار '),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Ai-je</span> le droit de demander un deuxième avis ?</span></summary>",
     "<summary>هل من حقي طلب رأي طبي ثانٍ؟</summary>"),
    ("<summary><span class=q>Mon médecin <span class=nw>va-t-il</span> mal le prendre ?</span></summary>",
     "<summary>هل سينزعج طبيبي من ذلك؟</summary>"),
    ("<summary><span class=q>Le deuxième avis <span class=nw>retarde-t-il</span> le traitement ?</span></summary>",
     "<summary>هل يؤخّر الرأي الطبي الثاني العلاج؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> aller en France pour avoir un deuxième avis ?</span></summary>",
     "<summary>هل يجب السفر إلى فرنسا للحصول على رأي طبي ثانٍ؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> donner un avis sans consultation ?</span></summary>",
     "<summary>هل يمكن إعطاء رأي دون استشارة؟</summary>"),
    ("<summary><span class=q>Quels documents <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>ما هي الوثائق اللازمة؟</summary>"),
    # sources
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Le parcours de soins en cancérologie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: مسار العلاج في طب الأورام.</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى.</li>"),
    ('<section aria-label="Articles connexes"', '<section aria-label="مقالات ذات صلة"'),
]

D = {
    # sommaire
    "Quand un deuxième avis est-il utile ?": "متى يكون الرأي الطبي الثاني مفيدًا؟",
    "Comment l'obtenir ?": "كيف تحصل عليه؟",
    "Et après ?": "وبعد ذلك؟",
    "Questions fréquentes sur le deuxième avis": "أسئلة شائعة حول الرأي الطبي الثاني",
    "Sources": "المراجع",
    "Guide patient": "دليل المريض",
    # quand
    "avant de commencer un traitement lourd ou long ;": "قبل بدء علاج ثقيل أو طويل؛",
    "quand plusieurs options sont possibles (par exemple chirurgie ou radiothérapie pour la prostate) ;":
        "عندما تكون عدة خيارات ممكنة (مثلًا الجراحة أو العلاج بالأشعة في سرطان البروستاتا)؛",
    "pour un cancer rare ou une situation complexe ;": "في حالة سرطان نادر أو وضعية معقّدة؛",
    "en cas de récidive, pour choisir la suite ;": "عند عودة المرض، لاختيار الخطوة التالية؛",
    "tout simplement si vous avez un doute ou besoin d'être rassuré.": "أو ببساطة إذا كان لديك شك أو كنت بحاجة إلى الاطمئنان.",
    "Dans les situations courantes où le traitement suit clairement les recommandations, il n'est pas toujours nécessaire.":
        "وفي الحالات الشائعة التي يتبع فيها العلاج التوصيات بوضوح، لا يكون دائمًا ضروريًا.",
    # tableau
    "Documents à apporter": DOC,
    "Pourquoi": "لماذا",
    "Compte rendu de biopsie ou d'opération (anatomopathologie)": "تقرير الخزعة أو العملية الجراحية (التشريح المرضي)",
    "C'est la base du diagnostic": "هو أساس التشخيص",
    "Comptes rendus et images (scanner, IRM, TEP-scanner) sur CD ou clé USB":
        "التقارير والصور (السكانير، والرنين المغناطيسي، والتصوير المقطعي بالإصدار البوزيتروني) على قرص مدمج أو مفتاح USB",
    "Pour relire les images elles-mêmes": "لمراجعة الصور نفسها",
    "Prises de sang récentes": "تحاليل الدم الحديثة",
    "Pour connaître votre état général": "لمعرفة حالتك العامة",
    "Traitement proposé ou reçu": "العلاج المقترح أو الذي تلقيته",
    "Pour donner un avis précis": "لإعطاء رأي دقيق",
    # et après
    "Le plus souvent, le deuxième avis confirme le traitement proposé : vous le commencez alors plus sereinement. S'il "
    "diffère, il est discuté avec votre médecin. Vous restez libre de choisir où vous faire traiter.":
        "في أغلب الأحيان، يؤكد الرأي الطبي الثاني العلاج المقترح، فتبدؤه بطمأنينة أكبر. وإذا اختلف، تتم مناقشته مع "
        "طبيبك. وتبقى حرًا في اختيار مكان العلاج.",
    # carte du médecin
    "Dr Rita Bentahila": NOM,
    "Oncologue-Radiothérapeute": "طبيبة اختصاصية في الأورام والعلاج بالأشعة",
    "Hôpital Universitaire International Cheikh Khalifa Ibn Zaid": "المستشفى الجامعي الدولي الشيخ خليفة بن زايد",
    "Hôpital Général de Casablanca, Sidi Bernoussi": "المستشفى العام بالدار البيضاء، سيدي البرنوصي",
    "Vous souhaitez un deuxième avis ?": "هل ترغب في رأي طبي ثانٍ؟",
    # questions fréquentes
    "Oui. C'est un droit du patient, et vous n'avez pas besoin de l'accord de votre médecin.":
        "نعم. إنه حق من حقوق المريض، ولا تحتاج إلى موافقة طبيبك.",
    "C'est une démarche courante en cancérologie. Le compte rendu du deuxième avis peut d'ailleurs lui être transmis.":
        "إنه إجراء شائع في طب الأورام. ويمكن أيضًا تسليمه تقرير الرأي الطبي الثاني.",
    "Non, s'il est organisé rapidement : il est en général obtenu en quelques jours.":
        "لا، إذا نُظّم بسرعة: فهو يُحصل عليه عادة في بضعة أيام.",
    "Pas forcément. Le Dr Bentahila, formée à l'Institut Gustave Roussy et à l'Institut Curie, donne des deuxièmes avis en "
    "consultation à Casablanca, à partir des mêmes recommandations internationales. Elle n'exerce pas dans ces instituts : "
    "l'avis est donné à Casablanca, avec votre dossier complet.":
        "ليس بالضرورة. فالدكتورة بنتهيلة، التي تكوّنت في معهد غوستاف روسي ومعهد كوري، تقدّم آراء طبية ثانية في "
        "استشارة بالدار البيضاء، استنادًا إلى التوصيات الدولية نفسها. وهي لا تمارس في هذين المعهدين: يُعطى الرأي "
        "بالدار البيضاء، مع ملفك الكامل.",
    "Un avis fiable demande une consultation avec relecture du dossier et examen.":
        "الرأي الموثوق يتطلب استشارة مع مراجعة الملف وفحص طبي.",
    "Le compte rendu de biopsie ou d'opération, les imageries avec les images, les prises de sang et le traitement proposé.":
        "تقرير الخزعة أو العملية الجراحية، وفحوصات التصوير مع الصور، وتحاليل الدم، والعلاج المقترح.",
    "Voir les sources scientifiques": "عرض المراجع العلمية",
    # navigation et pages liées
    "Coût de la radiothérapie au Maroc": "تكلفة العلاج بالأشعة بالمغرب",
    "Où se faire traiter à Casablanca": "أين تتلقى العلاج بالدار البيضاء",
    "Article": "مقال",
    "Technique": "تقنية",
    "À propos du Dr Rita Bentahila": "عن الدكتورة غيثة بنتهيلة",
    "Radiothérapie vs chimiothérapie": "العلاج بالأشعة أم العلاج الكيميائي",
    "Coût de la chimiothérapie au Maroc": "تكلفة العلاج الكيميائي بالمغرب",
    "Radiothérapie — guide général": "العلاج بالأشعة: دليل عام",
    "Tous les articles santé": "جميع المقالات الصحية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "المقالات", "الرأي الطبي الثاني في طب الأورام"],
         optionnels=dict(GABARIT, **ETIQUETTES))
