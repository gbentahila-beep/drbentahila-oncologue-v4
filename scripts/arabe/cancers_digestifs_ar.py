#!/usr/bin/env python3
"""Page arabe « Cancers digestifs » (ar/cancers-digestifs-casablanca.html), rubrique.

Usage : python3 scripts/arabe/cancers_digestifs_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancers-digestifs-casablanca"
DATE = "2026-12-10"
NOM = "السرطانات الهضمية"
TITRE = f"{NOM} بالدار البيضاء: أدلة المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: القولون، والمستقيم، والمعدة، والمريء، والكبد، والبنكرياس. أدلة المرضى والتكفّل لدى "
               "د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_hub("Cancers digestifs", NOM),
    ('<h1 class="pg-h1">Cancers digestifs pris en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>cancers digestifs</strong> touchent le côlon, le rectum, l\'estomac, l\'œsophage, le '
     "foie ou le pancréas. Chacun a ses propres examens et traitements. Choisissez ci-dessous la localisation qui vous "
     "concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead">تصيب <strong>{NOM}</strong> القولون، أو المستقيم، أو المعدة، أو المريء، أو الكبد، أو البنكرياس. '
     "ولكل منها فحوصاته وعلاجاته الخاصة. اختر أدناه الموضع الذي يخصّك للوصول إلى دليل المرضى الخاص به.</p>"),
    ('alt="Cancers digestifs pris en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers digestifs, elle "
     "prescrit les traitements médicaux (chimiothérapie, immunothérapie, thérapie ciblée) et la radiothérapie lorsqu'elle "
     "est utile. Elle travaille en lien avec votre gastro-entérologue, votre chirurgien et votre hépatologue. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة "
     "للسرطانات الهضمية، تصف العلاجات الدوائية (العلاج الكيميائي، والعلاج المناعي، والعلاج الموجّه) والعلاج بالأشعة حين "
     "يكون مفيدًا. وتعمل بالتنسيق مع طبيب الجهاز الهضمي، وجرّاحك، وطبيب الكبد. "),
    ("<summary><span class=q><span class=nw>Existe-t-il</span> un dépistage du cancer du côlon ?</span></summary>",
     "<summary>هل يوجد كشف مبكر عن سرطان القولون؟</summary>"),
    ("<summary><span class=q>Les cancers digestifs <span class=nw>sont-ils</span> héréditaires ?</span></summary>",
     "<summary>هل السرطانات الهضمية وراثية؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> avoir une poche (stomie) ?</span></summary>",
     "<summary>هل سأحمل كيسًا (فغرة)؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("cancers-digestifs-casablanca.html")

D = {
    "Le plus fréquent des cancers digestifs. Il se soigne d'autant mieux qu'il est découvert tôt.":
        "الأكثر شيوعًا بين السرطانات الهضمية. وكلما اكتُشف مبكرًا، كان علاجه أنجع.",
    "La radiothérapie y tient souvent une place importante, avant la chirurgie.":
        "يحتل فيه العلاج بالأشعة غالبًا مكانة مهمة، قبل الجراحة.",
    "Cancer de l'estomac": "سرطان المعدة",
    "Encore fréquent au Maroc, souvent favorisé par une bactérie de l'estomac (Helicobacter pylori).":
        "لا يزال شائعًا بالمغرب، وتساعد على ظهوره غالبًا بكتيريا المعدة (الملوية البوابية).",
    "Cancer de l'œsophage": "سرطان المريء",
    "Favorisé par le tabac, l'alcool ou un reflux ancien. Premier signe : une gêne pour avaler.":
        "يساعد على ظهوره التدخين، أو الكحول، أو ارتجاع قديم. العلامة الأولى: انزعاج عند البلع.",
    "Cancer du foie": "سرطان الكبد",
    "Souvent lié à une hépatite B ou C, ou à une cirrhose. Plusieurs traitements possibles.":
        "مرتبط غالبًا بالتهاب الكبد من نوع B أو C، أو بتليّف الكبد. وعدة علاجات ممكنة.",
    "Cancer du pancréas": "سرطان البنكرياس",
    "Plus rare, souvent découvert tardivement. Il demande une prise en charge rapide.":
        "أندر، ويُكتشف غالبًا متأخرًا. ويتطلب تكفّلًا سريعًا.",
    "Quels signes doivent faire penser à un cancer digestif ?": "ما العلامات التي يجب أن تُنبّه إلى سرطان هضمي؟",
    "Du sang dans les selles, un changement durable du transit, des douleurs du ventre qui persistent, une gêne pour "
    "avaler, une perte de poids inexpliquée ou une jaunisse. Ces signes ont souvent une autre cause, mais ils justifient de "
    "consulter un gastro-entérologue.":
        "دم في البراز، أو تغيّر دائم في العبور المعوي، أو آلام في البطن تستمر، أو انزعاج عند البلع، أو فقدان وزن غير "
        "مفسَّر، أو اليرقان. ولهذه العلامات غالبًا سبب آخر، لكنها تستدعي استشارة طبيب الجهاز الهضمي.",
    "Oui. À partir de 50 ans, un test de recherche de sang dans les selles est recommandé. En cas de test positif ou "
    "d'antécédents familiaux, une coloscopie est proposée. Parlez-en à votre médecin traitant.":
        "نعم. ابتداءً من سن 50، يُنصح باختبار البحث عن الدم في البراز. وفي حالة اختبار إيجابي أو سوابق عائلية، يُقترح "
        "تنظير القولون. تحدّث عن ذلك مع طبيبك المعالج.",
    "Rarement. Une petite partie des cancers du côlon et du rectum est liée à une prédisposition familiale. En cas de "
    "plusieurs cancers dans la famille, une consultation de génétique peut être proposée.":
        "نادرًا. فجزء صغير من سرطانات القولون والمستقيم مرتبط باستعداد عائلي. وفي حالة عدة سرطانات في العائلة، يمكن "
        "اقتراح استشارة في علم الوراثة.",
    "Pas forcément. La plupart des patients n'en ont pas, ou seulement de façon temporaire. Cela dépend surtout de la "
    "position de la tumeur dans le rectum.":
        "ليس بالضرورة. فمعظم المرضى لا يحملونه، أو يحملونه بشكل مؤقت فقط. ويتوقف ذلك أساسًا على موضع الورم في المستقيم.",
    "Comment se faire soigner à Casablanca ?": "كيف أتلقّى العلاج بالدار البيضاء؟",
    "Prenez rendez-vous avec votre dossier complet : comptes-rendus d'endoscopie et de biopsie, imageries, bilans sanguins. "
    "Le traitement vous est ensuite expliqué et organisé avec vous.":
        "احجز موعدًا بملفك الكامل: تقارير التنظير الداخلي والخزعة، وفحوصات التصوير، وتحاليل الدم. ثم يُشرح لك العلاج "
        "ويُنظَّم معك.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
