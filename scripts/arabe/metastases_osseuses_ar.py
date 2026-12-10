#!/usr/bin/env python3
"""Page arabe « Métastases osseuses » (ar/metastases-osseuses-casablanca.html).

Usage : python3 scripts/arabe/metastases_osseuses_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (METASTASES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_metastases, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "metastases-osseuses-casablanca"
DATE = "2026-12-05"
NOM = "النقائل العظمية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: تخفيف الألم بالعلاج بالأشعة، والوقاية من الكسور، وعلاجات السرطان الأصلي. "
               "د. غيثة بنتهيلة.")
CH = "ما الذي تغيّره بالنسبة لك:"

T = [
    redige(mois(DATE)),
    fil_metastases("Métastases osseuses", NOM),
    ('<h1 class="pg-h1">Métastases osseuses à Casablanca : guide patient et options thérapeutiques</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى والخيارات العلاجية</h1>'),
    ('<p class="pg-lead">Métastases osseuses à Casablanca : soulager la douleur par la radiothérapie, prévenir les '
     "fractures, traitements du cancer d'origine.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: تخفيف الألم بالعلاج بالأشعة، والوقاية من الكسور، وعلاجات السرطان '
     "الأصلي.</p>"),
    ('alt="Prise en charge des métastases osseuses à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Des localisations dans les os d'un cancer qui a commencé ailleurs (sein, "
     "prostate, poumon, rein, thyroïde…). Ce n'est pas un cancer de l'os.</li>",
     "<li><strong>ما هي؟</strong> مواضع في العظام لسرطان بدأ في مكان آخر (الثدي، أو البروستاتا، أو الرئة، أو الكلية، أو "
     "الغدة الدرقية…). وليست سرطانًا للعظم.</li>"),
    ("<li><strong>Les objectifs</strong> : soulager la douleur, éviter les fractures et protéger la moelle épinière.</li>",
     "<li><strong>الأهداف</strong>: تخفيف الألم، وتجنّب الكسور، وحماية النخاع الشوكي.</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie soulage la douleur chez la majorité des patients ; s'y "
     "ajoutent les traitements du cancer d'origine et des médicaments qui renforcent l'os.</li>",
     "<li><strong>ما العلاجات؟</strong> يخفّف العلاج بالأشعة الألم لدى أغلب المرضى؛ وتُضاف إليه علاجات السرطان الأصلي "
     "وأدوية تقوّي العظم.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos imageries et le dossier de votre cancer.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات التصوير وملف سرطانك.</li>"),
    ('<div class="callout callout-urgence"><strong>Urgence :</strong> une faiblesse ou des fourmillements dans les jambes, '
     "des troubles pour uriner ou aller à la selle, chez une personne qui a des métastases osseuses, doivent faire "
     "consulter immédiatement aux urgences. Il peut s'agir d'une compression de la moelle épinière.</div>",
     '<div class="callout callout-urgence"><strong>حالة مستعجلة:</strong> ضعف أو تنميل في الساقين، أو اضطرابات في التبوّل '
     "أو التبرّز، لدى شخص لديه نقائل عظمية، تستوجب التوجّه فورًا إلى المستعجلات. فقد يتعلق الأمر بانضغاط النخاع "
     "الشوكي.</div>"),
    ('<p>La <a href="radiotherapie-externe-casablanca">radiothérapie</a> est le traitement de référence des métastases '
     "douloureuses. En une à quelques séances courtes, elle soulage la douleur chez la majorité des patients, en quelques "
     "jours à quelques semaines, pour plusieurs mois. Elle peut être refaite si besoin. Voir <a "
     'href="radiotherapie-palliative-casablanca">la radiothérapie palliative</a>.</p>',
     '<p><a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> هو العلاج المرجعي للنقائل المؤلمة. ففي جلسة واحدة '
     "إلى بضع جلسات قصيرة، يخفّف الألم لدى أغلب المرضى، في غضون بضعة أيام إلى بضعة أسابيع، ولعدة أشهر. ويمكن إعادته عند "
     'الحاجة. اطّلع على <a href="radiotherapie-palliative-casablanca">العلاج التلطيفي بالأشعة</a>.</p>'),
    ('<p>Quand les métastases sont peu nombreuses, la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     'stéréotaxique</a>, très précise, peut viser un contrôle durable (voir <a href="oligometastases-casablanca">'
     "oligométastases</a>).</p>",
     '<p>حين تكون النقائل قليلة العدد، يمكن ل<a href="radiotherapie-stereotaxique-sbrt-casablanca">لعلاج بالأشعة '
     'التجسيمي</a>، الدقيق جدًا، أن يستهدف سيطرة دائمة (انظر <a href="oligometastases-casablanca">النقائل القليلة</a>).'
     "</p>"),
    ('<p>Les traitements du cancer d\'origine (<a href="hormonotherapie-casablanca">hormonothérapie</a>, <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a>, <a href="immunotherapie-casablanca">immunothérapie</a>, <a '
     'href="therapies-ciblees-casablanca">thérapies ciblées</a>) agissent aussi sur les métastases. Des médicaments qui '
     "renforcent l'os réduisent le risque de fracture ; ils nécessitent un contrôle dentaire avant de commencer.</p>",
     '<p>تؤثر علاجات السرطان الأصلي (<a href="hormonotherapie-casablanca">العلاج الهرموني</a>، و<a '
     'href="chimiotherapie-casablanca">العلاج الكيميائي</a>، و<a href="immunotherapie-casablanca">العلاج المناعي</a>، و<a '
     'href="therapies-ciblees-casablanca">العلاجات الموجّهة</a>) في النقائل أيضًا. وتقلّل أدوية تقوّي العظم خطر الكسر؛ '
     "وتتطلب فحصًا للأسنان قبل البدء.</p>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>va-t-elle</span> vraiment soulager ma douleur ?</span>"
     "</summary>",
     "<summary>هل سيخفّف العلاج بالأشعة ألمي حقًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> continuer à marcher ?</span></summary>",
     "<summary>هل يمكنني مواصلة المشي؟</summary>"),
    ("<summary><span class=q>Quand <span class=nw>dois-je</span> consulter en urgence ?</span></summary>",
     "<summary>متى يجب أن أستشير بشكل مستعجل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre oncologue, votre "
     "chirurgien orthopédiste et les autres médecins qui suivent votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأورام، وجرّاح العظام، والأطباء الآخرين الذين "
     "يتابعون سرطانك.</p>"),
    ("<li><strong>À apporter :</strong> imageries récentes (scintigraphie, TEP-scanner, IRM ; images sur CD ou clé USB), "
     "comptes-rendus du cancer d'origine et des traitements en cours.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات التصوير الحديثة (التصوير الومضاني، والتصوير المقطعي بالإصدار "
     "البوزيتروني، والرنين المغناطيسي؛ الصور على قرص مدمج أو مفتاح USB)، وتقارير السرطان الأصلي والعلاجات الجارية.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une métastase osseuse ?</span></summary>",
     "<summary>ما هي النقيلة العظمية؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>soulage-t-elle</span> la douleur ?</span></summary>",
     "<summary>هل يخفّف العلاج بالأشعة الألم؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> vivre longtemps avec des métastases osseuses ?</span>"
     "</summary>",
     "<summary>هل يمكن العيش طويلًا مع نقائل عظمية؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Bone Health in Cancer Patients Clinical Practice Guidelines.</strong> Ce qui change pour vous : "
     "encadre l'utilisation des médicaments protecteurs de l'os et la surveillance.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لصحة العظام لدى مرضى السرطان.</strong> "
     f"{CH} تؤطّر استعمال الأدوية الحامية للعظم والمراقبة.</li>"),
    ("<li><strong>ESTRO — ACROP recommendations on stereotactic body radiotherapy for bone metastases.</strong> Ce qui "
     "change pour vous : cadre les indications de SBRT pour les oligométastases osseuses et la SBRT vertébrale.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): توصيات حول "
     f"العلاج بالأشعة التجسيمي للجسم في النقائل العظمية.</strong> {CH} تؤطّر دواعي العلاج بالأشعة التجسيمي (SBRT) "
     "للنقائل العظمية القليلة وللفقرات.</li>"),
    ("<li><strong>NCCN — Adult Cancer Pain Guidelines / Bone Cancer Guidelines.</strong> Ce qui change pour vous : "
     "actualise la stratégie de la radiothérapie antalgique et la prise en charge multimodale de la douleur.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات ألم السرطان لدى البالغين وإرشادات سرطان العظام."
     f"</strong> {CH} تحيّن استراتيجية العلاج بالأشعة المسكّن للألم والتكفّل متعدد الوسائل بالألم.</li>"),
    ("<li><strong>EAU / ESMO — Prostate Cancer Guidelines (sections métastases osseuses).</strong> Ce qui change pour "
     "vous : positionne les médicaments protecteurs de l'os et la radiothérapie dans la stratégie globale.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU) والجمعية الأوروبية لطب الأورام (ESMO): إرشادات سرطان "
     f"البروستاتا (أقسام النقائل العظمية).</strong> {CH} تحدّد مكانة الأدوية الحامية للعظم والعلاج بالأشعة في "
     "الاستراتيجية الشاملة.</li>"),
    ("<li><strong>SOFCOT — Recommandations sur la chirurgie des métastases osseuses des os longs.</strong> Ce qui change "
     "pour vous : cadre les critères de chirurgie préventive (score de Mirels) pour les os porteurs.</li>",
     "<li><strong>الجمعية الفرنسية لجراحة العظام والرضوض (SOFCOT): توصيات حول جراحة النقائل العظمية في العظام الطويلة."
     f"</strong> {CH} تؤطّر معايير الجراحة الوقائية (مقياس ميريلز) للعظام الحاملة لثقل الجسم.</li>"),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    "Métastases": METASTASES,
    "Comprendre les métastases osseuses": f"فهم {NOM}",
    "Les métastases osseuses se forment quand des cellules d'un cancer atteignent les os. Elles touchent le plus souvent "
    "la colonne vertébrale, le bassin, le fémur, les côtes et le crâne.":
        "تتكوّن النقائل العظمية حين تصل خلايا سرطان إلى العظام. وتصيب في الغالب العمود الفقري، والحوض، وعظم الفخذ، "
        "والأضلاع، والجمجمة.",
    "Les signes": "العلامات",
    "Une douleur osseuse qui persiste, notamment la nuit, une fracture survenue après un choc minime, ou parfois des "
    "signes de compression de la moelle épinière.":
        "ألم في العظم يستمر، خاصة في الليل، أو كسر يحدث بعد صدمة خفيفة، أو أحيانًا علامات انضغاط النخاع الشوكي.",
    "Scintigraphie osseuse ou TEP-scanner": "التصوير الومضاني للعظام أو التصوير المقطعي بالإصدار البوزيتروني",
    "Repérer toutes les zones osseuses atteintes": "تحديد جميع المناطق العظمية المصابة",
    "Scanner ou IRM de la zone douloureuse": "السكانير أو الرنين المغناطيسي للمنطقة المؤلمة",
    "Évaluer le risque de fracture ou de compression de la moelle": "تقييم خطر الكسر أو انضغاط النخاع",
    "Prise de sang (calcium, marqueurs)": "تحليل الدم (الكالسيوم، والواسمات)",
    "Rechercher un excès de calcium et suivre le cancer d'origine": "البحث عن زيادة الكالسيوم ومتابعة السرطان الأصلي",
    "Ces examens sont choisis selon le cancer d'origine et les symptômes.":
        "تُختار هذه الفحوصات حسب السرطان الأصلي والأعراض.",
    "La radiothérapie pour soulager": "العلاج بالأشعة لتخفيف الألم",
    "La radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "La chirurgie": "الجراحة",
    "Elle est proposée pour stabiliser un os fragilisé ou fracturé (souvent le fémur) ou pour décomprimer la moelle "
    "épinière. Une radiothérapie complète ensuite le traitement.":
        "تُقترح لتثبيت عظم ضعيف أو مكسور (غالبًا عظم الفخذ) أو لتخفيف الضغط عن النخاع الشوكي. ثم يُستكمل العلاج بعلاج "
        "بالأشعة.",
    "Les traitements médicaux": "العلاجات الدوائية",
    "Des métastases osseuses vous font souffrir ?": "هل تسبب لك النقائل العظمية الألم؟",
    "Chez la majorité des patients, oui. L'effet apparaît en quelques jours à quelques semaines et dure plusieurs mois. "
    "Les antalgiques sont poursuivis en attendant.":
        "لدى أغلب المرضى، نعم. ويظهر المفعول في غضون بضعة أيام إلى بضعة أسابيع ويدوم عدة أشهر. وتُواصَل المسكّنات في "
        "الأثناء.",
    "Oui, dans la plupart des cas. Si un os porteur (fémur, bassin, colonne) est fragilisé, des précautions ou une "
    "chirurgie de consolidation peuvent être conseillées.":
        "نعم، في معظم الحالات. وإذا كان عظم حامل لثقل الجسم (عظم الفخذ، أو الحوض، أو العمود الفقري) ضعيفًا، يمكن أن يُنصح "
        "باحتياطات أو بجراحة تقوية.",
    "Pourquoi un contrôle dentaire ?": "لماذا فحص الأسنان؟",
    "Les médicaments qui renforcent l'os peuvent, rarement, abîmer l'os de la mâchoire. Des dents en bon état réduisent "
    "ce risque.":
        "قد تضرّ الأدوية التي تقوّي العظم، في حالات نادرة، بعظم الفك. والأسنان السليمة تقلّل هذا الخطر.",
    "En cas de faiblesse ou de fourmillements des jambes, de troubles urinaires ou digestifs nouveaux, ou de douleur "
    "brutale après un choc minime.":
        "في حالة ضعف أو تنميل في الساقين، أو اضطرابات بولية أو هضمية جديدة، أو ألم مفاجئ بعد صدمة خفيفة.",
    "Une localisation dans un os d'un cancer qui a commencé ailleurs (sein, prostate, poumon, rein…). Ce n'est pas un "
    "cancer de l'os.":
        "موضع في عظم لسرطان بدأ في مكان آخر (الثدي، أو البروستاتا، أو الرئة، أو الكلية…). وليس سرطانًا للعظم.",
    "Oui, chez la majorité des patients, souvent en une à quelques séances seulement.":
        "نعم، لدى أغلب المرضى، وغالبًا في جلسة واحدة إلى بضع جلسات فقط.",
    "Combien de séances de radiothérapie ?": "كم عدد جلسات العلاج بالأشعة؟",
    "Souvent une seule ou quelques séances pour soulager la douleur ; davantage pour certaines situations.":
        "غالبًا جلسة واحدة أو بضع جلسات لتخفيف الألم؛ وأكثر في بعض الحالات.",
    "Oui, souvent, notamment dans les cancers du sein et de la prostate, grâce aux traitements actuels.":
        "نعم، غالبًا، خاصة في سرطانات الثدي والبروستاتا، بفضل العلاجات الحالية.",
    "Quels sont les signes d'urgence ?": "ما علامات الحالة المستعجلة؟",
    "Une faiblesse des jambes, des fourmillements, des troubles pour uriner ou aller à la selle : consultez "
    "immédiatement aux urgences.":
        "ضعف في الساقين، أو تنميل، أو اضطرابات في التبوّل أو التبرّز: توجّه فورًا إلى المستعجلات.",
    "Métastase osseuse": "النقيلة العظمية",
    "Localisation osseuse d'un cancer parti d'un autre organe": "موضع عظمي لسرطان انطلق من عضو آخر",
    "Scintigraphie osseuse": "التصوير الومضاني للعظام",
    "Examen qui cartographie l'ensemble du squelette": "فحص يرسم خريطة للهيكل العظمي بأكمله",
    "Oligométastases": "النقائل القليلة",
    "Petit nombre de métastases, accessible à un traitement local": "عدد صغير من النقائل، يمكن علاجه موضعيًا",
    "Métastases vertébrales": "النقائل الفقرية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", METASTASES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الآفات العظمية الثانوية"],
             possibleTreatment=["العلاج بالأشعة الخارجي المسكّن للألم",
                                "العلاج بالأشعة التجسيمي (SBRT)",
                                "جراحة العظام",
                                "الحقن بالإسمنت العظمي / رأب الفقرات",
                                "الأدوية الحامية للعظم",
                                "علاج جهازي مكيّف حسب السرطان الأصلي"],
             typicalTest=["التصوير الومضاني للعظام",
                          "الرنين المغناطيسي للعمود الفقري أو للمنطقة المستهدفة",
                          "السكانير الموجّه",
                          "التصوير المقطعي بالإصدار البوزيتروني",
                          "التحاليل البيولوجية (الكالسيوم، والفوسفات، ووظيفة الكلى)"])})
