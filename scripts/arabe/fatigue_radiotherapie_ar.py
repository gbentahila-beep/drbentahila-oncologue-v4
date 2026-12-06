#!/usr/bin/env python3
"""Page arabe « Fatigue pendant la radiothérapie » (ar/fatigue-radiotherapie-conseils-casablanca.html).

Usage : python3 scripts/arabe/fatigue_radiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "fatigue-radiotherapie-conseils-casablanca"
DATE = "2026-12-05"
NOM = "التعب خلال العلاج بالأشعة"
TITRE = f"{NOM}: نصائح | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: لماذا يظهر، ونصائح لتخفيفه (النشاط البدني، والتغذية، والنوم)، وكم يدوم. د. غيثة "
               "بنتهيلة.")
AF = "Après la fin de la radiothérapie"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Fatigue pendant '
     "la radiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Fatigue pendant la radiothérapie : pourquoi et comment la gérer</h1>',
     f'<h1 class="pg-h1">{NOM}: لماذا يظهر وكيف تتعامل معه</h1>'),
    ("<p class=\"pg-lead\"><strong>La fatigue est l'effet le plus fréquent de la radiothérapie, et elle est "
     "normale.</strong> Elle s'installe progressivement, est plus marquée en fin de traitement puis diminue dans les "
     "semaines qui suivent. Le moyen le plus efficace pour la réduire est, paradoxalement, de <strong>bouger un peu chaque "
     "jour</strong>.</p>",
     '<p class="pg-lead"><strong>التعب هو الأثر الأكثر شيوعًا للعلاج بالأشعة، وهو أمر طبيعي.</strong> يظهر تدريجيًا، '
     "ويكون أشد في نهاية العلاج، ثم يخفّ خلال الأسابيع التالية. والمفارقة أن أنجع وسيلة لتخفيفه هي <strong>التحرك قليلًا "
     "كل يوم</strong>.</p>"),
    ('alt="Fatigue pendant la radiothérapie"', f'alt="{NOM}"'),
    ("<h2 id=\"pourquoi\">Pourquoi la radiothérapie <span class=nw>fatigue-t-elle</span> ?</h2>",
     '<h2 id="pourquoi">لماذا يسبّب العلاج بالأشعة التعب؟</h2>'),
    ("Des repas plus petits et plus fréquents, des protéines à chaque repas (poulet, poisson, œufs, lentilles, laitages) et "
     "environ 1,5 litre de boisson par jour. Les conseils sont adaptés à la zone traitée : voir <a "
     "href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant la radiothérapie</a>.",
     "وجبات أصغر وأكثر تكرارًا، وبروتينات في كل وجبة (الدجاج، والسمك، والبيض، والعدس، ومشتقات الحليب)، ونحو لتر ونصف "
     "من السوائل يوميًا. وتُكيَّف النصائح حسب المنطقة المعالَجة: اطّلع على <a "
     'href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج بالأشعة</a>.'),
    ("Prévoyez les tâches importantes aux moments où vous êtes en forme, acceptez l'aide de vos proches et organisez les "
     "trajets vers les séances. Si vous travaillez, des aménagements sont souvent possibles : voir <a "
     'href="travailler-pendant-radiotherapie-casablanca">travailler pendant la radiothérapie</a>.',
     "خطّط للمهام المهمة في الأوقات التي تكون فيها في حالة جيدة، واقبل مساعدة أقاربك، ونظّم التنقلات إلى الجلسات. وإذا "
     'كنت تعمل، فغالبًا ما تكون بعض التعديلات ممكنة: اطّلع على <a href="travailler-pendant-radiotherapie-casablanca">العمل '
     "خلال العلاج بالأشعة</a>."),
    (f'data-label="{AF}"', 'data-label="بعد نهاية العلاج بالأشعة"'),
    ('data-label="En général"', 'data-label="عمومًا"'),
    ("<strong>Signalez rapidement :</strong>", "<strong>أبلغ بسرعة عن:</strong>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pendant la radiothérapie, elle "
     "évalue votre fatigue à chaque consultation, recherche une cause qui se traite (anémie, douleur, mauvais sommeil, "
     "alimentation) et vous oriente si besoin vers un diététicien, un kinésithérapeute ou un psychologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. خلال العلاج "
     "بالأشعة، تقيّم تعبك في كل استشارة، وتبحث عن سبب قابل للعلاج (فقر الدم، أو الألم، أو سوء النوم، أو التغذية)، "
     "وتوجّهك عند الحاجة إلى أخصائي تغذية أو معالج فيزيائي أو أخصائي نفسي.</p>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Est-il</span> normal d'être fatigué pendant la radiothérapie ?</span></summary>",
     "<summary>هل من الطبيعي الشعور بالتعب خلال العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> se reposer ou bouger ?</span></summary>",
     "<summary>هل يجب أن أرتاح أم أتحرك؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> prendre des vitamines contre la fatigue ?</span></summary>",
     "<summary>هل يمكن تناول الفيتامينات ضد التعب؟</summary>"),
    ("<summary><span class=q>La fatigue <span class=nw>veut-elle</span> dire que le traitement ne marche pas "
     "?</span></summary>", "<summary>هل يعني التعب أن العلاج لا ينجح؟</summary>"),
]

D = {
    "Pourquoi la radiothérapie fatigue-t-elle ?": "لماذا يسبّب العلاج بالأشعة التعب؟",
    "Les conseils qui aident vraiment": "النصائح التي تساعد فعلًا",
    "Combien de temps dure la fatigue après le traitement ?": "كم يدوم التعب بعد العلاج؟",
    "Quand en parler sans attendre ?": "متى يجب الحديث عنه دون انتظار؟",
    "Questions fréquentes sur la fatigue pendant la radiothérapie": "أسئلة شائعة حول التعب خلال العلاج بالأشعة",
    "Plusieurs causes s'additionnent :": "تجتمع عدة أسباب:",
    "le corps dépense de l'énergie pour réparer les tissus sains touchés par les rayons ;":
        "يبذل الجسم طاقة لإصلاح الأنسجة السليمة التي أصابتها الأشعة؛",
    "les déplacements quotidiens pour les séances ;": "التنقلات اليومية إلى الجلسات؛",
    "le stress et l'inquiétude liés à la maladie ;": "التوتر والقلق المرتبطان بالمرض؛",
    "les autres traitements (chirurgie récente, chimiothérapie, hormonothérapie) ;":
        "العلاجات الأخرى (جراحة حديثة، أو علاج كيميائي، أو علاج هرموني)؛",
    "parfois un manque de globules rouges (anémie), un mauvais sommeil, une douleur ou une alimentation difficile.":
        "وأحيانًا نقص في الكريات الحمراء (فقر الدم)، أو سوء النوم، أو الألم، أو صعوبة في الأكل.",
    "Certaines de ces causes se traitent : parlez de votre fatigue en consultation.":
        "بعض هذه الأسباب قابل للعلاج: تحدّث عن تعبك خلال الاستشارة.",
    "Bouger chaque jour": "التحرك كل يوم",
    "Une marche de 20 à 30 minutes à votre rythme, de la gymnastique douce ou des étirements. L'activité physique réduit la "
    "fatigue, améliore le sommeil et le moral. Évitez seulement les efforts violents.":
        "مشي لمدة 20 إلى 30 دقيقة حسب وتيرتك، أو رياضة خفيفة، أو تمارين تمديد. فالنشاط البدني يقلّل التعب ويحسّن النوم "
        "والمعنويات. تجنّب فقط المجهودات العنيفة.",
    "Bien manger et boire": "الأكل والشرب جيدًا",
    "Mieux dormir": "نوم أفضل",
    "Des horaires réguliers, une courte sieste de 20 à 30 minutes en début d'après-midi si besoin, pas d'écran ni de café "
    "le soir, une chambre fraîche et calme. Ne prenez pas de somnifère sans avis médical.":
        "مواعيد منتظمة، وقيلولة قصيرة من 20 إلى 30 دقيقة في بداية الظهيرة عند الحاجة، ولا شاشات ولا قهوة في المساء، وغرفة "
        "باردة وهادئة. لا تتناول منوّمًا دون رأي طبي.",
    "Organiser son quotidien": "تنظيم الحياة اليومية",
    "Prendre soin du moral": "العناية بالمعنويات",
    "L'anxiété fatigue aussi. Parler à un psychologue, pratiquer la relaxation ou la respiration profonde peut aider. Votre "
    "médecin peut vous orienter.":
        "القلق يُتعب أيضًا. ويمكن أن يساعد الحديث مع أخصائي نفسي، أو ممارسة الاسترخاء أو التنفس العميق. ويمكن لطبيبك "
        "توجيهك.",
    AF: "بعد نهاية العلاج بالأشعة",
    "En général": "عمومًا",
    "2 à 4 semaines": "من 2 إلى 4 أسابيع",
    "L'énergie revient nettement": "تعود الطاقة بشكل واضح",
    "2 à 3 mois": "من 2 إلى 3 أشهر",
    "Retour proche de la normale pour la plupart des patients": "عودة قريبة من الحالة الطبيعية لدى أغلب المرضى",
    "Plus longtemps": "مدة أطول",
    "Possible après plusieurs traitements, une zone étendue ou chez les personnes âgées":
        "ممكنة بعد عدة علاجات، أو عند علاج منطقة واسعة، أو لدى المسنين",
    "une fatigue qui vous empêche de vous lever ou de faire votre toilette ;":
        "تعب يمنعك من النهوض أو من الاغتسال؛",
    "un essoufflement au moindre effort, des palpitations ;": "ضيق في التنفس عند أدنى مجهود، أو خفقان؛",
    "une fièvre ;": "حمى؛",
    "une perte de poids ou une difficulté importante à manger ;": "فقدان الوزن أو صعوبة كبيرة في الأكل؛",
    "une tristesse permanente ou une perte d'envie.": "حزن دائم أو فقدان الرغبة.",
    "La fatigue vous pèse ?": "هل يُثقل التعب كاهلك؟",
    "Oui. La fatigue est l'effet le plus fréquent. Elle augmente progressivement et est plus marquée en fin de traitement.":
        "نعم. التعب هو الأثر الأكثر شيوعًا. ويزداد تدريجيًا ويكون أشد في نهاية العلاج.",
    "Les deux : de courtes siestes si besoin, mais aussi une activité physique douce chaque jour, qui est le moyen le plus "
    "efficace de réduire la fatigue.":
        "الأمران معًا: قيلولات قصيرة عند الحاجة، وكذلك نشاط بدني خفيف كل يوم، وهو أنجع وسيلة لتخفيف التعب.",
    "Combien de temps dure la fatigue après la radiothérapie ?": "كم يدوم التعب بعد العلاج بالأشعة؟",
    "Elle diminue en quelques semaines. La plupart des patients retrouvent une énergie proche de la normale en 2 à 3 mois.":
        "يخفّ في بضعة أسابيع. ويستعيد أغلب المرضى طاقة قريبة من الطبيعية في 2 إلى 3 أشهر.",
    "Ne prenez pas de complément sans en parler à votre médecin. Une alimentation variée suffit le plus souvent ; un manque "
    "précis (fer par exemple) se traite s'il est démontré.":
        "لا تتناول أي مكمّل غذائي دون الحديث مع طبيبك. فالتغذية المتنوعة تكفي في أغلب الأحيان؛ ويُعالَج النقص المحدد "
        "(في الحديد مثلًا) إذا ثبت وجوده.",
    "Non. La fatigue est liée au traitement lui-même et ne dit rien de son efficacité.":
        "لا. التعب مرتبط بالعلاج نفسه ولا يدل على شيء بخصوص فعاليته.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
