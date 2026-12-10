#!/usr/bin/env python3
"""Page arabe « Cancers ORL » (ar/cancers-orl-casablanca.html), rubrique.

Usage : python3 scripts/arabe/cancers_orl_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancers-orl-casablanca"
DATE = "2026-12-10"
NOM = "سرطانات الأنف والأذن والحنجرة"
TITRE = "سرطانات الأنف والأذن والحنجرة (الرأس والعنق) بالدار البيضاء"
DESCRIPTION = ("سرطانات الأنف والأذن والحنجرة بالدار البيضاء: الفم، والبلعوم الفموي، والحنجرة، والبلعوم الأنفي، والغدة الدرقية. علامات الإنذار والتكفّل لدى د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_hub("Cancers ORL", NOM),
    ('<h1 class="pg-h1">Cancers ORL (tête et cou) pris en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} (الرأس والعنق) بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>cancers ORL</strong>, ou cancers de la tête et du cou, touchent la bouche, la gorge, le '
     "larynx, le cavum (arrière du nez) ou la thyroïde. Chacun a ses propres examens et traitements. Choisissez ci-dessous "
     "la localisation qui vous concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead">تصيب <strong>{NOM}</strong>، أو سرطانات الرأس والعنق، الفم، أو الحلق، أو الحنجرة، أو البلعوم '
     "الأنفي (خلف الأنف)، أو الغدة الدرقية. ولكل منها فحوصاته وعلاجاته الخاصة. اختر أدناه الموضع الذي يخصّك للوصول إلى "
     "دليل المرضى الخاص به.</p>"),
    ('alt="Cancers ORL (tête et cou) pris en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} (الرأس والعنق) بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ('<li>une <a href="ganglion-gonfle-cancer-casablanca">boule dans le cou</a> ;</li>',
     '<li><a href="ganglion-gonfle-cancer-casablanca">كتلة في العنق</a>؛</li>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers ORL, elle "
     "réalise la radiothérapie et prescrit les traitements médicaux (chimiothérapie, immunothérapie, thérapie ciblée), en "
     "lien avec votre chirurgien ORL. Elle organise avec vous le suivi dentaire et nutritionnel, essentiel pendant le "
     "traitement. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة "
     "لسرطانات الأنف والأذن والحنجرة، تُجري العلاج بالأشعة وتصف العلاجات الدوائية (العلاج الكيميائي، والعلاج المناعي، "
     "والعلاج الموجّه)، بالتنسيق مع جرّاح الأنف والأذن والحنجرة. وتنظّم معك المتابعة لدى طبيب الأسنان والمتابعة "
     "الغذائية، الضروريتين خلال العلاج. "),
    ("<summary><span class=q>Le tabac et l'alcool <span class=nw>sont-ils</span> en cause ?</span></summary>",
     "<summary>هل التدخين والكحول من الأسباب؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> pouvoir manger et parler normalement ?</span></summary>",
     "<summary>هل سأتمكن من الأكل والكلام بشكل طبيعي؟</summary>"),
    ("<summary><span class=q>Le cancer de la thyroïde <span class=nw>est-il</span> grave ?</span></summary>",
     "<summary>هل سرطان الغدة الدرقية خطير؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit contenu, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("cancers-orl-casablanca.html")

D = {
    "Cancer de la bouche": "سرطان الفم",
    "Langue, gencive, joue, plancher de la bouche. Une plaie qui ne guérit pas doit faire consulter.":
        "اللسان، واللثة، والخد، وقاع الفم. والجرح الذي لا يلتئم يستوجب الاستشارة.",
    "Cancer de l'oropharynx": "سرطان البلعوم الفموي",
    "Amygdale, base de la langue. De plus en plus souvent lié au HPV.":
        "اللوزة، وقاعدة اللسان. ويرتبط بشكل متزايد بفيروس HPV.",
    "Cancer du larynx": "سرطان الحنجرة",
    "Premier signe fréquent : une voix enrouée qui dure. La voix peut souvent être préservée.":
        "علامة أولى شائعة: بحّة في الصوت تستمر. ويمكن في الغالب الحفاظ على الصوت.",
    "Cancer du cavum": "سرطان البلعوم الأنفي",
    "Fréquent au Maghreb, lié au virus EBV. La radiothérapie est le traitement principal.":
        "شائع في بلدان المغرب العربي، ومرتبط بفيروس EBV. والعلاج بالأشعة هو العلاج الرئيسي.",
    "Cancer de la thyroïde": "سرطان الغدة الدرقية",
    "Le plus souvent de très bon pronostic, traité par chirurgie et parfois iode radioactif.":
        "في الغالب ذو مآل جيد جدًا، ويُعالَج بالجراحة وأحيانًا باليود المشع.",
    "Consultez un médecin ORL si l'un de ces signes dure plus de 3 semaines :":
        "استشر طبيب الأنف والأذن والحنجرة إذا استمرت إحدى هذه العلامات أكثر من 3 أسابيع:",
    "une plaie ou une tache dans la bouche qui ne guérit pas ;": "جرح أو بقعة في الفم لا تلتئم؛",
    "une voix enrouée ;": "بحّة في الصوت؛",
    "une gêne ou une douleur pour avaler, une douleur d'oreille d'un seul côté ;":
        "انزعاج أو ألم عند البلع، أو ألم في الأذن من جهة واحدة؛",
    "un nez bouché d'un seul côté ou des saignements de nez répétés.": "انسداد الأنف من جهة واحدة أو نزيف أنفي متكرر.",
    "Le tabac et l'alcool sont les principaux facteurs de risque, surtout associés.":
        "التدخين والكحول هما عاملا الخطر الرئيسيان، خاصة حين يجتمعان.",
    "Quels signes doivent faire penser à un cancer ORL ?":
        "ما العلامات التي يجب أن تُنبّه إلى سرطان في الأنف والأذن والحنجرة؟",
    "Une plaie de la bouche qui ne guérit pas, une voix enrouée, une gêne pour avaler ou une boule dans le cou qui durent "
    "plus de 3 semaines.":
        "جرح في الفم لا يلتئم، أو بحّة في الصوت، أو انزعاج عند البلع، أو كتلة في العنق، تستمر أكثر من 3 أسابيع.",
    "Oui, ce sont les principaux facteurs de risque, et leur association multiplie le risque. Le HPV et le virus EBV sont "
    "en cause dans certains cancers de la gorge et du cavum.":
        "نعم، إنهما عاملا الخطر الرئيسيان، واجتماعهما يضاعف الخطر. كما أن فيروس HPV وفيروس EBV من أسباب بعض سرطانات الحلق "
        "والبلعوم الأنفي.",
    "Pourquoi voir le dentiste avant la radiothérapie ?": "لماذا زيارة طبيب الأسنان قبل العلاج بالأشعة؟",
    "Pour soigner les dents abîmées avant le traitement et limiter les complications, car la radiothérapie peut rendre la "
    "bouche plus sèche et fragile.":
        "لعلاج الأسنان المتضررة قبل العلاج والحد من المضاعفات، لأن العلاج بالأشعة قد يجعل الفم أكثر جفافًا وهشاشة.",
    "Le plus souvent oui après le traitement. Pendant le traitement, l'alimentation peut être difficile : un suivi "
    "nutritionnel est organisé.":
        "في الغالب نعم بعد العلاج. وخلال العلاج، قد تكون التغذية صعبة: لذا تُنظَّم متابعة غذائية.",
    "Dans la grande majorité des cas, il est de très bon pronostic.": "في الغالبية العظمى من الحالات، يكون مآله جيدًا جدًا.",
    "Cancer de la cavité buccale": "سرطان تجويف الفم",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
