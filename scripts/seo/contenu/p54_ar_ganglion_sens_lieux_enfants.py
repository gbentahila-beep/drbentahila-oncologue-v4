"""Étape 54 — page arabe « الولسيس » : répondre aux recherches réelles (Search Console, 90 jours au 12/12/2026).

Recherches non couvertes jusqu'ici :
  - le sens du mot et sa traduction : « ما معنى الولسيس », « الولسيس باللغة العربية », « ولسيس بالفرنسية »,
    « ولسيسة بالانجليزي » ;
  - l'endroit : « الولسيس في العنق / تحت الابط / في الفخذ / في البطن » ;
  - les enfants : « ولسيس في الرقبة عند الاطفال », « الولسيس في البطن عند الأطفال » ;
  - les plantes : « علاج الولسيس ... بالاعشاب ».
Ajouts : sections « ما معنى الولسيس؟ », « الولسيس حسب مكانه », « الولسيس عند الأطفال », un paragraphe
sur les plantes, le sommaire, l'espace avant « : » du titre H1, dateModified et lastmod du sitemap.

Usage : python3 scripts/seo/contenu/p54_ar_ganglion_sens_lieux_enfants.py && python3 scripts/arabe/audit.py
"""
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

F = "ar/ganglion-gonfle-cancer-casablanca.html"
DATE = "2026-12-13"
s = lire(F)

SENS = (
    '<section class="blk"><h2 id="sens">ما معنى الولسيس؟</h2>'
    "<p><strong>«الولسيس»</strong> (ويُكتب أيضًا «ولسيس» أو «الونسيس») كلمة من الدارجة المغربية تعني "
    "<strong>الغدد الليمفاوية</strong>، وتُسمّى أيضًا العقد اللمفاوية. ونقول «الولسيس منفوخ» أو «طلع الولسيس» حين "
    "تنتفخ إحدى هذه الغدد وتظهر على شكل كويرة صغيرة تحت الجلد.</p>"
    "<ul>"
    "<li><strong>بالعربية الفصحى</strong>: الغدد الليمفاوية أو العقد اللمفاوية، وانتفاخها: تضخّم العقد "
    "اللمفاوية.</li>"
    '<li><strong>بالفرنسية</strong>: <bdi dir="ltr" lang="fr">ganglions lymphatiques</bdi>، وانتفاخها: '
    '<bdi dir="ltr" lang="fr">adénopathie</bdi>.</li>'
    '<li><strong>بالإنجليزية</strong>: <bdi dir="ltr" lang="en">lymph nodes</bdi>، وانتفاخها: '
    '<bdi dir="ltr" lang="en">swollen lymph nodes</bdi>.</li>'
    "</ul></section>"
)

LIEUX = (
    '<section class="blk"><h2 id="emplacement">الولسيس حسب مكانه</h2>'
    "<ul>"
    "<li><strong>في العنق (الرقبة) أو تحت الفك</strong>: هو المكان الأكثر شيوعًا. يكون الانتفاخ غالبًا بسبب "
    "التهاب الحلق أو اللوزتين أو الأسنان أو الأذن، أو بسبب الزكام.</li>"
    "<li><strong>تحت الإبط</strong>: غالبًا بسبب جرح أو التهاب في اليد أو الذراع، أو بعد تلقيح في الذراع. "
    "ولدى المرأة، يجب فحصه إذا استمر، لأن غدد الإبط مرتبطة أيضًا بالثدي.</li>"
    "<li><strong>في ثنية الفخذ</strong>: من العادي أن نحسّ فيها بغدد صغيرة ليّنة عند البالغين. وقد تنتفخ بسبب "
    "جرح أو التهاب في الرجل أو القدم، أو التهاب في الأعضاء التناسلية.</li>"
    "<li><strong>في البطن</strong>: لا نحسّ بها باليد، وتظهر في الفحص بالصدى أو السكانير. وعند الأطفال، تنتفخ "
    "غدد البطن غالبًا بعد التهاب فيروسي أو التهاب في الأمعاء، وقد تسبّب ألمًا في البطن يزول وحده.</li>"
    "<li><strong>فوق عظمة الترقوة</strong>: يجب أن يفحصه الطبيب دائمًا، حتى لو كان صغيرًا.</li>"
    "</ul></section>"
)

ENFANTS = (
    '<section class="blk"><h2 id="enfants">الولسيس عند الأطفال</h2>'
    "<p>عند الأطفال، انتفاخ الولسيس شائع جدًا، خاصة في العنق، لأن جهازهم المناعي يواجه التهابات كثيرة (الحلق، "
    "والأذن، والزكام). وفي الغالبية العظمى من الحالات يكون حميدًا ويصغر وحده خلال بضعة أسابيع.</p>"
    "<p>استشر طبيب الأطفال إذا كانت الغدة <strong>أكبر من 2 سم</strong> أو تكبر، أو كانت <strong>صلبة "
    "وثابتة</strong>، أو <strong>استمرت أكثر من 4 إلى 6 أسابيع</strong>، أو ظهرت <strong>فوق عظمة "
    "الترقوة</strong>، أو رافقتها حمّى مستمرة أو تعرّق في الليل أو فقدان للوزن أو تعب غير معتاد. واستشره بسرعة "
    "أيضًا إذا أصبحت الغدة حمراء وساخنة ومؤلمة جدًا، لأنها قد تكون مصابة بعدوى وتحتاج إلى علاج.</p></section>"
)

PLANTES = (
    "<p><strong>وماذا عن الأعشاب؟</strong> لا يوجد دليل على أن الأعشاب أو الوصفات التقليدية تُصغّر الغدة. "
    "والأهم هو معرفة السبب: إذا كان التهابًا، يختفي الانتفاخ بعد زواله؛ وإذا استمر، يجب فحصه بدل تأخير "
    "الاستشارة.</p>"
)

# 1. Nouvelles sections
s = remplacer(s, '<section class="blk"><h2 id="ganglion">', SENS + '<section class="blk"><h2 id="ganglion">')
s = remplacer(s, '<section class="blk"><h2 id="bilan">', LIEUX + ENFANTS + '<section class="blk"><h2 id="bilan">')
s = remplacer(s, "</ol><p>إذا تأكد وجود لمفوما", "</ol>" + PLANTES + "<p>إذا تأكد وجود لمفوما")

# 2. Sommaire
s = remplacer(s, '<a href="#ganglion">ما هي الغدة الليمفاوية؟</a>',
              '<a href="#sens">ما معنى الولسيس؟</a><a href="#ganglion">ما هي الغدة الليمفاوية؟</a>')
s = remplacer(s, '<a href="#causes">الأسباب المحتملة</a>',
              '<a href="#causes">الأسباب المحتملة</a><a href="#emplacement">الولسيس حسب مكانه</a>'
              '<a href="#enfants">الولسيس عند الأطفال</a>')

# 3. Titre H1 : pas d'espace avant « : » en arabe
s = remplacer(s, "نفخة الولسيس (الغدد الليمفاوية) : واش خطيرة؟", "نفخة الولسيس (الغدد الليمفاوية): واش خطيرة؟", n=2)  # H1 + données structurées

# 4. Date de mise à jour (données structurées)
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n >= 1, "dateModified introuvable"
ecrire(F, s)

# 5. Sitemap
sm = lire("sitemap.xml")
sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/ar/ganglion-gonfle-cancer-casablanca</loc>\s*<lastmod>)"
                r"\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
assert n == 1, "lastmod introuvable"
ecrire("sitemap.xml", sm)
print("ok", F)
