#!/usr/bin/env python3
"""Page arabe « Cancer de la prostate : venir de l'étranger » (ar/cancer-prostate-radiotherapie-maroc-afrique.html).

Usage : python3 scripts/arabe/prostate_etranger_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETAPES_ETRANGER_T, ETIQUETTES, ETRANGER_D, FRAGMENTS_GUIDE, GABARIT, GUIDE,  # noqa: E402
                           PATIENTS_INTERNATIONAUX, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-prostate-radiotherapie-maroc-afrique"
DATE = "2026-12-05"
NOM = "سرطان البروستاتا"
TITRE = "سرطان البروستاتا: العلاج بالدار البيضاء للقادمين من الخارج | د. غيثة بنتهيلة"
DESCRIPTION = ("سرطان البروستاتا: القدوم من الخارج (أوروبا، إفريقيا) للعلاج بالأشعة بالدار البيضاء. الملف الواجب إحضاره، "
               "ومدة الإقامة، والمتابعة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = ETAPES_ETRANGER_T + [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Cancer de la prostate</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ("<h1 class=\"pg-h1\">Cancer de la prostate : venir se faire traiter à Casablanca depuis l'étranger</h1>",
     '<h1 class="pg-h1">سرطان البروستاتا: القدوم من الخارج للعلاج بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Des patients vivant à l'étranger, Marocains du monde installés en Europe ou au Canada, ou "
     "patients du Sénégal, de Côte d'Ivoire, du Cameroun et d'autres pays d'Afrique, viennent à Casablanca pour la "
     "<strong>radiothérapie</strong> ou la <strong>curiethérapie</strong> de leur cancer de la prostate. La consultation a "
     "lieu à Casablanca : venez avec votre dossier médical complet. L'hormonothérapie et la surveillance du PSA peuvent "
     "ensuite se poursuivre dans votre pays, avec votre urologue. Selon votre situation, voir aussi le guide <a "
     "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> ou celui des <a "
     "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>",
     "<p class=\"pg-lead\">يأتي إلى الدار البيضاء مرضى يعيشون في الخارج، من مغاربة العالم المقيمين في أوروبا أو كندا، أو من "
     "مرضى قادمين من السنغال وكوت ديفوار والكاميرون وبلدان إفريقية أخرى، من أجل <strong>العلاج بالأشعة</strong> أو "
     "<strong>العلاج الإشعاعي الموضعي</strong> لسرطان البروستاتا. تجري الاستشارة بالدار البيضاء: أحضِر ملفك الطبي كاملًا. "
     "ويمكن بعد ذلك مواصلة العلاج الهرموني ومراقبة PSA في بلدك، مع طبيبك المختص في المسالك البولية. وحسب وضعك، راجع أيضًا "
     "دليل <a href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a> أو دليل <a "
     "href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>.</p>"),
    ('alt="Traitement du cancer de la prostate à Casablanca par le Dr Rita Bentahila, pour les patients venant de '
     'l\'étranger"',
     'alt="علاج سرطان البروستاتا بالدار البيضاء لدى الدكتورة غيثة بنتهيلة، للمرضى القادمين من الخارج"'),
    ("<p>Les symptômes, les examens et les traitements sont expliqués en détail sur la page <a "
     "href=\"cancer-prostate-casablanca\">cancer de la prostate</a>.</p>",
     "<p>الأعراض والفحوصات والعلاجات مشروحة بالتفصيل في صفحة <a href=\"cancer-prostate-casablanca\">سرطان "
     "البروستاتا</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation "
     "à Casablanca, réalise la radiothérapie et la curiethérapie de la prostate, prescrit l'hormonothérapie et organise le "
     "suivi avec votre urologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة بالدار البيضاء، وتُجري العلاج بالأشعة والعلاج الإشعاعي الموضعي للبروستاتا، وتصف العلاج الهرموني، وتنظّم "
     "المتابعة مع طبيبك المختص في المسالك البولية.</p>"),
    q("<span class=nw>Peut-on</span> venir à Casablanca uniquement pour la radiothérapie ?",
      "هل يمكن القدوم إلى الدار البيضاء من أجل العلاج بالأشعة فقط؟"),
    q("Combien de temps <span class=nw>faut-il</span> rester ?", "كم من الوقت يجب البقاء؟"),
    q("Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?", "هل يمكن أن تتم المتابعة في بلدي؟"),
    q("<span class=nw>Peut-on</span> avoir un avis avant de venir ?", "هل يمكن الحصول على رأي طبي قبل القدوم؟"),
]

D = {
    "les derniers résultats de PSA, avec les dates ;": "آخر نتائج PSA، مع تواريخها؛",
    "le compte rendu des biopsies de la prostate (anatomopathologie) ;": "تقرير خزعات البروستاتا (التشريح المرضي)؛",
    "l'IRM de la prostate et, si elles ont été faites, la scintigraphie osseuse ou le TEP-scanner, avec les images ;":
        "الرنين المغناطيسي للبروستاتا، والتصوير الومضاني للعظام أو التصوير المقطعي بالإصدار البوزيتروني إن أُجريا، مع الصور؛",
    "les traitements déjà reçus, notamment une hormonothérapie, avec les dates ;":
        "العلاجات التي تلقيتها، لا سيما العلاج الهرموني، مع التواريخ؛",
    "vos autres maladies et médicaments.": "أمراضك الأخرى وأدويتك.",
    "Radiothérapie de la prostate": "العلاج بالأشعة للبروستاتا",
    "D'une à six semaines selon le schéma proposé": "من أسبوع إلى ستة أسابيع حسب البروتوكول المقترح",
    "Quelques jours, parfois en complément d'une radiothérapie": "بضعة أيام، وأحيانًا مكمّلًا للعلاج بالأشعة",
    "Une hormonothérapie, quand elle est proposée, est souvent commencée avant la radiothérapie : elle peut parfois débuter "
    "dans votre pays, ce qui raccourcit le séjour.":
        "حين يُقترح العلاج الهرموني، يُبدأ غالبًا قبل العلاج بالأشعة: ويمكن أحيانًا أن يبدأ في بلدك، مما يقصّر مدة الإقامة.",
    "Au retour, vous recevez un compte rendu détaillé. Le PSA est contrôlé régulièrement dans votre pays. Les injections "
    "d'hormonothérapie se poursuivent avec votre urologue ou votre médecin.":
        "عند العودة، تتسلّم تقريرًا مفصّلًا. وتُراقَب نسبة PSA بانتظام في بلدك. وتتواصل حقن العلاج الهرموني مع طبيبك المختص "
        "في المسالك البولية أو طبيبك المعالج.",
    "Questions fréquentes": "أسئلة شائعة",
    "Oui. Le diagnostic et l'hormonothérapie peuvent être faits dans votre pays, et la radiothérapie à Casablanca.":
        "نعم. يمكن إجراء التشخيص والعلاج الهرموني في بلدك، والعلاج بالأشعة بالدار البيضاء.",
    "D'une à six semaines pour une radiothérapie, selon le schéma proposé. La durée exacte est indiquée lors de la "
    "consultation.":
        "من أسبوع إلى ستة أسابيع للعلاج بالأشعة، حسب البروتوكول المقترح. وتُحدَّد المدة الدقيقة خلال الاستشارة.",
    "Les PSA avec leurs dates, le compte rendu des biopsies, l'IRM de la prostate et les traitements déjà reçus.":
        "نتائج PSA مع تواريخها، وتقرير الخزعات، والرنين المغناطيسي للبروستاتا، والعلاجات التي تلقيتها.",
    "Oui. Le PSA est contrôlé dans votre pays et l'hormonothérapie se poursuit avec votre médecin.":
        "نعم. تُراقَب نسبة PSA في بلدك، ويتواصل العلاج الهرموني مع طبيبك.",
    "Non. Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à Casablanca, après "
    "vous avoir examiné. Le secrétariat vous indique les documents à apporter.":
        "لا. لا يُقدَّم أي رأي طبي عبر الهاتف أو واتساب: يُقرَّر العلاج خلال الاستشارة، بالدار البيضاء، بعد فحصك. وتخبرك "
        "الكتابة بالوثائق الواجب إحضارها.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE, **ETRANGER_D}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للبروستاتا"], anatomie="البروستاتا")})
