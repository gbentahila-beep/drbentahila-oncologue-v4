#!/usr/bin/env python3
"""Page arabe « Travailler pendant la chimiothérapie » (ar/travailler-pendant-chimiotherapie-casablanca.html).

Usage : python3 scripts/arabe/travailler_pendant_chimiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "travailler-pendant-chimiotherapie-casablanca"
DATE = "2026-12-05"
NOM = "العمل خلال العلاج الكيميائي"
TITRE = f"{NOM}: هل هو ممكن؟ | د. بنتهيلة"
DESCRIPTION = (f"{NOM}: هل هو ممكن، وكيف تنظّم عملك حول الدورات، والتعديلات الممكنة، وعلامات الإنذار. "
               "د. غيثة بنتهيلة.")
CC = "Ce que cela change"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Travailler '
     "pendant la chimiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1"><span class=nw>Peut-on</span> travailler pendant la chimiothérapie au Maroc ?</h1>',
     '<h1 class="pg-h1">هل يمكن العمل خلال العلاج الكيميائي في المغرب؟</h1>'),
    ('<p class="pg-lead"><strong>Oui, beaucoup de patients continuent à travailler pendant une chimiothérapie</strong>, '
     "surtout dans un emploi de bureau ou en télétravail, en adaptant leur emploi du temps au rythme des cures. Cela dépend "
     "du traitement, de la fatigue et du type de travail. Si ce n'est pas possible, un arrêt de travail peut être "
     "prescrit.</p>",
     '<p class="pg-lead"><strong>نعم، كثير من المرضى يواصلون العمل خلال العلاج الكيميائي</strong>، خاصة في وظيفة مكتبية '
     "أو في العمل عن بُعد، مع تكييف جدولهم الزمني حسب وتيرة الدورات. ويتوقف ذلك على العلاج، والتعب، ونوع العمل. وإذا "
     "تعذّر ذلك، يمكن وصف رخصة مرضية.</p>"),
    ('alt="Travailler pendant la chimiothérapie"', f'alt="{NOM}"'),
    (f"<thead><tr><th>Facteur</th><th>{CC}</th></tr></thead>", "<thead><tr><th>العامل</th><th>ما يغيّره</th></tr></thead>"),
    ('data-label="Facteur"', 'data-label="العامل"'),
    (f'data-label="{CC}"', 'data-label="ما يغيّره"'),
    ("<strong>Contactez rapidement le secrétariat ou rendez-vous aux urgences en cas de :</strong>",
     "<strong>اتصل بالكتابة بسرعة أو توجّه إلى المستعجلات في حال:</strong>"),
    ("<p>La chimiothérapie n'est pas contagieuse : vous pouvez côtoyer vos collègues et vos proches normalement. Pour en "
     'savoir plus : <a href="effets-secondaires-chimiotherapie-casablanca">les effets secondaires de la chimiothérapie</a>.'
     "</p>",
     "<p>العلاج الكيميائي غير مُعدٍ: يمكنك مخالطة زملائك وأقاربك بشكل طبيعي. لمعرفة المزيد: "
     '<a href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية للعلاج الكيميائي</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous aide à évaluer ce qui "
     "est possible pour votre travail selon votre traitement, adapte si besoin le calendrier des cures et établit les "
     "certificats nécessaires.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تساعدك على "
     "تقييم ما هو ممكن في عملك حسب علاجك، وتكيّف عند الحاجة جدول الدورات، وتحرّر الشهادات اللازمة.</p>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> travailler pendant une chimiothérapie ?</span></summary>",
     "<summary>هل يمكن العمل خلال العلاج الكيميائي؟</summary>"),
    ("<summary><span class=q>La chimiothérapie <span class=nw>est-elle</span> contagieuse ?</span></summary>",
     "<summary>هل العلاج الكيميائي مُعدٍ؟</summary>"),
    ("<summary><span class=q><span class=nw>Dois-je</span> informer mon employeur ?</span></summary>",
     "<summary>هل يجب أن أُخبر مشغّلي؟</summary>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Cancer et travail.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: السرطان والعمل.</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients : vivre pendant les traitements.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى، الحياة خلال العلاجات.</li>"),
]

D = {
    "Ce qui compte pour décider": "ما يهمّ لاتخاذ القرار",
    "Le traitement": "العلاج",
    "Certains protocoles sont bien tolérés, d'autres plus fatigants": "بعض البروتوكولات تُتحمَّل جيدًا، وأخرى أكثر إتعابًا",
    "Le rythme des cures": "وتيرة الدورات",
    "Cures chaque semaine ou toutes les 2 à 3 semaines : la fatigue ne se répartit pas de la même façon":
        "دورات كل أسبوع أو كل 2 إلى 3 أسابيع: فالتعب لا يتوزع بالطريقة نفسها",
    "Le type de travail": "نوع العمل",
    "Un poste de bureau est souvent compatible ; un travail physique lourd l'est rarement":
        "الوظيفة المكتبية متوافقة غالبًا؛ أما العمل البدني الشاق فنادرًا ما يكون كذلك",
    "Le contact avec le public ou les enfants": "الاحتكاك بالجمهور أو بالأطفال",
    "Prudence quand les globules blancs sont bas, à cause du risque d'infection":
        "الحذر حين تكون الكريات البيضاء منخفضة، بسبب خطر العدوى",
    "Votre état général": "حالتك العامة",
    "Âge, autres maladies, trajets": "السن، والأمراض الأخرى، والتنقلات",
    "Organiser son travail autour des cures": "تنظيم العمل حول الدورات",
    "Avec des cures espacées, la forme varie souvent au cours du cycle : les jours qui suivent la cure sont les plus "
    "difficiles, puis l'énergie revient avant la cure suivante. Chaque personne a son propre rythme, que vous apprendrez à "
    "connaître après une ou deux cures.":
        "مع الدورات المتباعدة، تتغيّر الحالة غالبًا خلال الدورة: فالأيام التي تلي الدورة هي الأصعب، ثم تعود الطاقة قبل "
        "الدورة التالية. ولكل شخص وتيرته الخاصة، التي ستتعرّف عليها بعد دورة أو دورتين.",
    "Si possible, faites la cure en fin de semaine pour récupérer pendant le week-end.":
        "إن أمكن، اجعل الدورة في نهاية الأسبوع لتتعافى خلال العطلة الأسبوعية.",
    "Prévoyez du télétravail ou une charge réduite les jours qui suivent la cure.":
        "خطّط للعمل عن بُعد أو لعبء مخفَّف في الأيام التي تلي الدورة.",
    "Gardez les tâches importantes pour les jours où vous êtes en forme.":
        "احتفظ بالمهام المهمة للأيام التي تكون فيها في حالة جيدة.",
    "Les aménagements possibles": "التعديلات الممكنة",
    "horaires plus souples ou temps partiel ;": "مواقيت أكثر مرونة أو عمل بدوام جزئي؛",
    "télétravail certains jours ;": "العمل عن بُعد في بعض الأيام؛",
    "moins de déplacements et de réunions exigeantes ;": "تنقلات واجتماعات مرهقة أقل؛",
    "éviter les charges lourdes et les lieux très fréquentés quand les globules sont bas ;":
        "تجنّب الأحمال الثقيلة والأماكن المكتظة حين تكون الكريات منخفضة؛",
    "des pauses et un accès facile à l'eau et aux toilettes.": "فترات استراحة، وسهولة الوصول إلى الماء والمراحيض.",
    "Vous n'êtes pas obligé de détailler votre maladie à votre employeur. Votre médecin peut établir un certificat ou un "
    "arrêt de travail si nécessaire.":
        "لست ملزمًا بتفصيل مرضك لمشغّلك. ويمكن لطبيبك أن يحرّر شهادة أو رخصة مرضية عند الضرورة.",
    "Quand quitter le travail et appeler ?": "متى تغادر العمل وتتصل؟",
    "fièvre à 38 °C ou plus, ou frissons ;": "حمّى بدرجة 38 مئوية أو أكثر، أو قشعريرة؛",
    "essoufflement ou douleur dans la poitrine ;": "ضيق في التنفس أو ألم في الصدر؛",
    "saignement inhabituel ;": "نزيف غير معتاد؛",
    "vomissements ou diarrhée importants.": "تقيؤ أو إسهال شديد.",
    "Vous vous demandez si vous pouvez continuer à travailler ?": "تتساءل هل يمكنك مواصلة العمل؟",
    "Questions fréquentes sur le travail pendant la chimiothérapie": f"أسئلة شائعة حول {NOM}",
    "Souvent oui, surtout dans un emploi de bureau ou en télétravail, en adaptant l'emploi du temps au rythme des cures.":
        "غالبًا نعم، خاصة في وظيفة مكتبية أو في العمل عن بُعد، مع تكييف الجدول الزمني حسب وتيرة الدورات.",
    "Quels sont les jours les plus difficiles ?": "ما الأيام الأصعب؟",
    "En général les quelques jours qui suivent la cure. L'énergie revient ensuite avant la cure suivante.":
        "عمومًا الأيام القليلة التي تلي الدورة. ثم تعود الطاقة قبل الدورة التالية.",
    "Non. Vous pouvez côtoyer vos collègues, vos enfants et vos proches normalement.":
        "لا. يمكنك مخالطة زملائك وأطفالك وأقاربك بشكل طبيعي.",
    "Vous n'êtes pas obligé de détailler votre maladie. Un certificat médical suffit pour demander un aménagement ou un "
    "arrêt.":
        "لست ملزمًا بتفصيل مرضك. وتكفي شهادة طبية لطلب تعديل أو رخصة مرضية.",
    "Que faire si j'ai de la fièvre au travail ?": "ما العمل إذا أصابتني الحمّى في العمل؟",
    "Une fièvre à 38 °C ou plus pendant une chimiothérapie doit faire appeler rapidement le secrétariat ou aller aux "
    "urgences.":
        "الحمّى بدرجة 38 مئوية أو أكثر خلال العلاج الكيميائي تستوجب الاتصال بالكتابة بسرعة أو التوجّه إلى المستعجلات.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
