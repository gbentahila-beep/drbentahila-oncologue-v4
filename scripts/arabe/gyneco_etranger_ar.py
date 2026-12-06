#!/usr/bin/env python3
"""Page arabe « Cancers gynécologiques : venir de l'étranger » (ar/cancers-gynecologiques-traitement-maroc-afrique.html).

Usage : python3 scripts/arabe/gyneco_etranger_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETAPES_ETRANGER_T_F, ETIQUETTES, ETRANGER_D_F, FRAGMENTS_GUIDE, GABARIT, GUIDE,  # noqa: E402
                           PATIENTS_INTERNATIONAUX, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancers-gynecologiques-traitement-maroc-afrique"
DATE = "2026-12-05"
NOM = "السرطانات النسائية"
TITRE = "السرطانات النسائية: العلاج بالدار البيضاء للقادمات من الخارج | د. غيثة بنتهيلة"
DESCRIPTION = ("السرطانات النسائية: القدوم من الخارج (أوروبا، إفريقيا) للعلاج بالأشعة أو العلاج الإشعاعي الموضعي بالدار البيضاء. "
               "الملف، والإقامة، والمتابعة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = ETAPES_ETRANGER_T_F + [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Cancers gynécologiques</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ("<h1 class=\"pg-h1\">Cancers gynécologiques : venir se faire traiter à Casablanca depuis l'étranger</h1>",
     '<h1 class="pg-h1">السرطانات النسائية: القدوم من الخارج للعلاج بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Des patientes vivant à l'étranger, Marocaines du monde installées en Europe ou au Canada, ou "
     "patientes venant de toute l'Afrique, viennent à Casablanca pour le traitement d'un cancer du <strong>col de "
     "l'utérus</strong>, de l'<strong>endomètre</strong>, de l'<strong>ovaire</strong>, de la <strong>vulve</strong> ou du "
     "<strong>vagin</strong>. Selon le cas, il s'agit d'une radiothérapie, souvent associée à une chimiothérapie, d'une "
     "<strong>curiethérapie</strong> ou d'un traitement médical. La consultation a lieu à Casablanca : venez avec votre "
     "dossier médical complet. Selon votre situation, voir aussi le guide <a href=\"marocains-du-monde-cancer-casablanca\">"
     "Marocains du monde (MRE)</a> ou celui des <a href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>",
     "<p class=\"pg-lead\">تأتي إلى الدار البيضاء مريضات يعشن في الخارج، من مغربيات العالم المقيمات في أوروبا أو كندا، أو "
     "من مريضات قادمات من مختلف أنحاء إفريقيا، لعلاج سرطان <strong>عنق الرحم</strong> أو <strong>بطانة الرحم</strong> أو "
     "<strong>المبيض</strong> أو <strong>الفرج</strong> أو <strong>المهبل</strong>. وحسب الحالة، يتعلق الأمر بالعلاج "
     "بالأشعة، الذي غالبًا ما يُقرن بالعلاج الكيميائي، أو <strong>بالعلاج الإشعاعي الموضعي</strong>، أو بعلاج دوائي. تجري "
     "الاستشارة بالدار البيضاء: أحضري ملفك الطبي كاملًا. وحسب وضعك، راجعي أيضًا دليل <a "
     "href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a> أو دليل <a "
     "href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>.</p>"),
    ('alt="Traitement des cancers gynécologiques à Casablanca par le Dr Rita Bentahila, pour les patientes venant de '
     'l\'étranger"',
     'alt="علاج السرطانات النسائية بالدار البيضاء لدى الدكتورة غيثة بنتهيلة، للمريضات القادمات من الخارج"'),
    ("<li>le compte rendu de l'examen gynécologique et, pour l'ovaire, le dosage du CA 125 ;</li>",
     "<li>تقرير الفحص النسائي، وبالنسبة للمبيض، تحليل الواسم <span class=nw><bdi>CA 125</bdi></span>؛</li>"),
    ("<p>Les symptômes, les examens et les traitements sont expliqués en détail sur la page <a "
     "href=\"cancers-gynecologiques-casablanca\">cancers gynécologiques</a> ; le déroulement des séances est décrit sur la "
     "page <a href=\"curietherapie-gynecologique-casablanca\">curiethérapie gynécologique</a>.</p>",
     "<p>الأعراض والفحوصات والعلاجات مشروحة بالتفصيل في صفحة <a href=\"cancers-gynecologiques-casablanca\">السرطانات "
     "النسائية</a>؛ أما سير الحصص فموصوف في صفحة <a href=\"curietherapie-gynecologique-casablanca\">العلاج الإشعاعي "
     "الموضعي النسائي</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation "
     "à Casablanca, réalise la radiothérapie et la curiethérapie gynécologique, prescrit la chimiothérapie et les autres "
     "traitements médicaux, et organise le suivi avec votre gynécologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة بالدار البيضاء، وتُجري العلاج بالأشعة والعلاج الإشعاعي الموضعي النسائي، وتصف العلاج الكيميائي والعلاجات "
     "الدوائية الأخرى، وتنظّم المتابعة مع طبيبك النسائي.</p>"),
    q("Combien de temps <span class=nw>faut-il</span> rester ?", "كم من الوقت يجب البقاء؟"),
    q("<span class=nw>Peut-on</span> faire la radiothérapie dans mon pays et la curiethérapie à Casablanca ?",
      "هل يمكن إجراء العلاج بالأشعة في بلدي والعلاج الإشعاعي الموضعي بالدار البيضاء؟"),
    q("Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?", "هل يمكن أن تتم المتابعة في بلدي؟"),
]

D = {
    "le compte rendu de la biopsie (anatomopathologie) et, si vous avez été opérée, le compte rendu d'opération ;":
        "تقرير الخزعة (التشريح المرضي)، وتقرير العملية الجراحية إذا كنتِ قد خضعتِ لها؛",
}
D.update({
    "l'IRM du bassin et, s'ils ont été faits, le scanner ou le TEP-scanner, avec les images ;":
        "التصوير بالرنين المغناطيسي للحوض، والفحص بالسكانير أو التصوير المقطعي بالإصدار البوزيتروني إن أُجريا، مع الصور؛",
    "une prise de sang récente, vos autres maladies et médicaments.": "تحليل دم حديث، وأمراضك الأخرى وأدويتك.",
    "Radiothérapie associée à une chimiothérapie, puis curiethérapie (col de l'utérus)":
        "العلاج بالأشعة مع العلاج الكيميائي، ثم العلاج الإشعاعي الموضعي (عنق الرحم)",
    "En général sept à huit semaines": "عمومًا من سبعة إلى ثمانية أسابيع",
    "Radiothérapie du bassin après l'opération (endomètre)": "العلاج بالأشعة للحوض بعد العملية الجراحية (بطانة الرحم)",
    "Environ cinq semaines": "خمسة أسابيع تقريبًا",
    "Une à trois semaines": "من أسبوع إلى ثلاثة أسابيع",
    "Curiethérapie vaginale seule (endomètre)": "العلاج الإشعاعي الموضعي المهبلي وحده (بطانة الرحم)",
    "Chimiothérapie (ovaire notamment)": "العلاج الكيميائي (لا سيما في سرطان المبيض)",
    "Plusieurs mois : parfois en alternance avec votre pays": "عدة أشهر: أحيانًا بالتناوب مع بلدك",
    "Pour le col de l'utérus, la radiothérapie et la curiethérapie doivent s'enchaîner sans interruption : le traitement est "
    "planifié dès le début et mieux vaut prévoir de rester à Casablanca jusqu'à la fin. La curiethérapie se fait sans "
    "hospitalisation.":
        "في سرطان عنق الرحم، يجب أن يتتابع العلاج بالأشعة والعلاج الإشعاعي الموضعي دون انقطاع: يُخطَّط للعلاج منذ البداية، "
        "ومن الأفضل توقّع البقاء بالدار البيضاء حتى نهايته. ويُجرى العلاج الإشعاعي الموضعي دون استشفاء.",
    "Au retour, vous recevez un compte rendu détaillé pour votre médecin et votre gynécologue. Les examens de contrôle "
    "(examen gynécologique, IRM ou scanner, prise de sang) peuvent souvent être faits dans votre pays. Après une "
    "curiethérapie, l'usage de dilatateurs vaginaux est souvent conseillé : les explications vous sont données avant le "
    "départ.":
        "عند العودة، تتسلّمين تقريرًا مفصّلًا لطبيبك ولطبيبك النسائي. ويمكن في الغالب إجراء فحوصات المراقبة (الفحص النسائي، "
        "والرنين المغناطيسي أو السكانير، وتحليل الدم) في بلدك. وبعد العلاج الإشعاعي الموضعي، يُنصح غالبًا باستعمال موسّعات "
        "مهبلية: تُقدَّم لك الشروح قبل السفر.",
    "Questions fréquentes": "أسئلة شائعة",
    "Quels cancers gynécologiques peuvent être traités à Casablanca ?": "ما السرطانات النسائية التي يمكن علاجها بالدار البيضاء؟",
    "Les cancers du col de l'utérus, de l'endomètre, de l'ovaire, de la vulve et du vagin, selon le traitement proposé.":
        "سرطانات عنق الرحم، وبطانة الرحم، والمبيض، والفرج، والمهبل، حسب العلاج المقترح.",
    "En général sept à huit semaines pour un cancer du col traité par radiothérapie, chimiothérapie et curiethérapie ; une "
    "à trois semaines pour une curiethérapie seule de l'endomètre.":
        "عمومًا من سبعة إلى ثمانية أسابيع لسرطان عنق الرحم المعالَج بالأشعة والعلاج الكيميائي والعلاج الإشعاعي الموضعي؛ "
        "ومن أسبوع إلى ثلاثة أسابيع للعلاج الإشعاعي الموضعي وحده لسرطان بطانة الرحم.",
    "Parfois, si les dates s'enchaînent sans retard : l'ensemble du traitement doit idéalement être terminé en sept à huit "
    "semaines. Cela se discute lors de la consultation.":
        "أحيانًا، إذا تتابعت المواعيد دون تأخير: يُفضَّل أن ينتهي العلاج كله في سبعة إلى ثمانية أسابيع. ويُناقَش ذلك خلال "
        "الاستشارة.",
    "Les comptes rendus de biopsie, d'opération et d'imagerie avec les images, en particulier l'IRM du bassin.":
        "تقارير الخزعة والعملية الجراحية والتصوير مع الصور، لا سيما الرنين المغناطيسي للحوض.",
})


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE, **ETRANGER_D_F}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانات الجهاز التناسلي الأنثوي"],
                                              associatedAnatomy=["عنق الرحم", "بطانة الرحم", "المبيض", "الفرج", "المهبل"])})
