#!/usr/bin/env python3
"""Page arabe « Curiethérapie » (ar/curietherapie-casablanca.html).

Usage : python3 scripts/arabe/curietherapie_ar.py && python3 scripts/arabe/langue.py
         && python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "curietherapie-casablanca"
DATE = "2026-12-05"
NOM = "العلاج الإشعاعي الموضعي"
TITRE = "العلاج الإشعاعي الموضعي بالدار البيضاء: سرطانات الرحم والبروستاتا"
DESCRIPTION = (f"{NOM} عالي الجرعة بالدار البيضاء: عنق الرحم، وبطانة الرحم، والبروستاتا. مراحل العلاج، والآثار، "
               "والتكفّل. د. غيثة بنتهيلة.")
CG = "curietherapie-gynecologique-casablanca"
CP = "curietherapie-prostate-casablanca"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Curiethérapie (brachythérapie)</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     f'{NOM} (البراكيثيرابي)</nav>'),
    ('<h1 class="pg-h1">Curiethérapie (brachythérapie) à Casablanca : col, endomètre, prostate</h1>',
     f'<h1 class="pg-h1">{NOM} (البراكيثيرابي) بالدار البيضاء: عنق الرحم، وبطانة الرحم، والبروستاتا</h1>'),
    ('<p class="pg-lead"><strong>La curiethérapie est une radiothérapie « de l\'intérieur ».</strong> Le Dr Rita Bentahila '
     "la réalise à haut débit à Casablanca, pour les cancers du col de l'utérus, de l'endomètre et de la prostate.</p>",
     f'<p class="pg-lead"><strong>{NOM} علاج بالأشعة «من الداخل».</strong> تُجريه د. غيثة بنتهيلة بجرعة عالية '
     "بالدار البيضاء، لعلاج سرطانات عنق الرحم وبطانة الرحم والبروستاتا.</p>"),
    ('alt="Curiethérapie (brachythérapie) à Casablanca par Dr Rita Bentahila"',
     f'alt="{NOM} بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ("<strong>Pourquoi ?</strong>", "<strong>لماذا؟</strong>"),
    ("<li><strong>À haut débit</strong> (la plus fréquente) : la source est introduite quelques minutes puis retirée. Vous "
     "n'êtes pas radioactif après la séance.</li>",
     "<li><strong>بجرعة عالية</strong> (الطريقة الأكثر شيوعًا): يُدخَل المصدر لبضع دقائق ثم يُسحب. ولا تصبح مشعًّا بعد "
     "الجلسة.</li>"),
    ("<li><strong>Par grains permanents</strong> (pour certains cancers de la prostate) : de minuscules grains sont laissés "
     "en place et perdent progressivement leur activité. Le Dr Bentahila pratique, elle, la curiethérapie à haut "
     "débit.</li>",
     "<li><strong>بالحبيبات الدائمة</strong> (لبعض سرطانات البروستاتا): تُترك حبيبات صغيرة جدًا في مكانها وتفقد نشاطها "
     f"تدريجيًا. أما الدكتورة بنتهيلة فتمارس {NOM} بجرعة عالية.</li>"),
    ('data-label="Place de la curiethérapie"', 'data-label="دور العلاج الإشعاعي الموضعي"'),
    ('<td data-label="Cancer"><a href="cancer-col-uterus-casablanca">Col de l\'utérus</a></td>',
     '<td data-label="السرطان"><a href="cancer-col-uterus-casablanca">عنق الرحم</a></td>'),
    ('<td data-label="Cancer"><a href="cancer-endometre-casablanca">Endomètre</a></td>',
     '<td data-label="السرطان"><a href="cancer-endometre-casablanca">بطانة الرحم</a></td>'),
    ('<td data-label="Cancer"><a href="cancer-prostate-casablanca">Prostate</a></td>',
     '<td data-label="السرطان"><a href="cancer-prostate-casablanca">البروستاتا</a></td>'),
    ("Essentielle en fin de traitement, après la radiothérapie et la chimiothérapie. <a "
     f'href="{CG}">La curiethérapie gynécologique en détail</a>',
     f'أساسي في نهاية العلاج، بعد العلاج بالأشعة والعلاج الكيميائي. <a href="{CG}">تفاصيل العلاج الإشعاعي الموضعي النسائي</a>'),
    ("Après la chirurgie, pour réduire le risque de récidive au fond du vagin. <a "
     f'href="{CG}">La curiethérapie gynécologique en détail</a>',
     f'بعد الجراحة، لتقليل خطر عودة المرض في عمق المهبل. <a href="{CG}">تفاصيل العلاج الإشعاعي الموضعي النسائي</a>'),
    (f'Seule ou associée à la radiothérapie externe. <a href="{CP}">La curiethérapie de la prostate en détail</a>',
     f'وحده أو مع العلاج بالأشعة الخارجية. <a href="{CP}">تفاصيل العلاج الإشعاعي الموضعي للبروستاتا</a>'),
    (f'<p>Pour le détail, voir la <a href="{CG}">curiethérapie gynécologique (col de l\'utérus, endomètre)</a> et la <a '
     f'href="{CP}">curiethérapie de la prostate</a>.</p>',
     f'<p>للتفاصيل، اطّلع على <a href="{CG}">العلاج الإشعاعي الموضعي النسائي (عنق الرحم، وبطانة الرحم)</a> و<a '
     f'href="{CP}">العلاج الإشعاعي الموضعي للبروستاتا</a>.</p>'),
    ("<li><strong>La pose de l'applicateur</strong> : selon le cancer, en consultation ou sous anesthésie.</li>",
     "<li><strong>وضع المِطباق</strong>: حسب نوع السرطان، خلال الاستشارة أو تحت التخدير.</li>"),
    ("<li><strong>L'imagerie de planification</strong> : un scanner ou une IRM avec l'applicateur en place, pour calculer "
     "la dose au millimètre.</li>",
     "<li><strong>تصوير التخطيط</strong>: سكانير أو تصوير بالرنين المغناطيسي والمِطباق في مكانه، لحساب الجرعة بدقة "
     "المليمتر.</li>"),
    ("<li><strong>L'irradiation</strong> : quelques minutes, dans une salle protégée ; l'équipe vous surveille en "
     "permanence.</li>",
     "<li><strong>التشعيع</strong>: بضع دقائق، في قاعة محمية؛ ويراقبك الفريق طوال الوقت.</li>"),
    ("<li><strong>Le retrait</strong> de l'applicateur, puis le retour à domicile le plus souvent.</li>",
     "<li><strong>سحب</strong> المِطباق، ثم العودة إلى المنزل في أغلب الأحيان.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose l'indication de la "
     "curiethérapie, réalise la planification et coordonne ce traitement avec la radiothérapie externe et les autres "
     "traitements de votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تقرّر دواعي "
     f"{NOM}، وتُنجز التخطيط، وتنسّق هذا العلاج مع العلاج بالأشعة الخارجية وباقي علاجات سرطانك.</p>"),
    ("<li><strong>Où :</strong> consultations à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général "
     "de Casablanca (Sidi Bernoussi). La curiethérapie est réalisée à l'Hôpital Cheikh Khalifa ; pour les patients suivis à "
     "l'Hôpital Général, dans une clinique partenaire.</li>",
     "<li><strong>أين:</strong> الاستشارات في المستشفى الجامعي الدولي الشيخ خليفة وفي المستشفى العام بالدار البيضاء (سيدي "
     f"البرنوصي). ويُجرى {NOM} في مستشفى الشيخ خليفة، وبالنسبة للمرضى المتابَعين في المستشفى العام، في مصحة "
     "شريكة.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la curiethérapie ?</span></summary>",
     f"<summary>ما هو {NOM}؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-ce</span> douloureux ?</span></summary>", "<summary>هل هو مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif après la séance ?</span></summary>",
     "<summary>هل أصبح مشعًّا بعد الجلسة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> être hospitalisé ?</span></summary>",
     "<summary>هل يجب المبيت في المستشفى؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل به؟</summary>"),
    # sources
    ("<li><strong>GEC-ESTRO Handbook of Brachytherapy.</strong> Ce qui change pour vous : référence européenne, cadre les "
     "indications, les modalités et les contraintes dosimétriques par site.</li>",
     "<li><strong>دليل البراكيثيرابي للمجموعة الأوروبية للعلاج الموضعي (GEC-ESTRO).</strong> ما الذي تغيّره بالنسبة لك: "
     "مرجع أوروبي يؤطّر دواعي العلاج وطرقه وحدود الجرعات حسب الموضع.</li>"),
    ("<li><strong>ESTRO ACROP / GEC-ESTRO — Recommandations sur curiethérapie gynécologique (col, endomètre).</strong> Ce "
     "qui change pour vous : standardisent l'utilisation de l'imagerie pour la planification, indispensables "
     "aujourd'hui.</li>",
     "<li><strong>توصيات <span class=nw><bdi>ESTRO ACROP / GEC-ESTRO</bdi></span> حول العلاج الإشعاعي الموضعي النسائي (عنق الرحم، وبطانة "
     "الرحم).</strong> ما الذي تغيّره بالنسبة لك: توحّد استعمال التصوير في التخطيط، وهو أمر لا غنى عنه اليوم.</li>"),
    ("<li><strong>NCCN Guidelines — Cervical Cancer, Endometrial Cancer, Prostate Cancer.</strong> Ce qui change pour vous "
     ": les recommandations majeures incluent la curiethérapie comme étape clé.</li>",
     "<li><strong>إرشادات الشبكة الوطنية الشاملة للسرطان (NCCN): سرطان عنق الرحم، وسرطان بطانة الرحم، وسرطان "
     f"البروستاتا.</strong> ما الذي تغيّره بالنسبة لك: تدرج التوصيات الكبرى {NOM} كمرحلة أساسية.</li>"),
    ("<li><strong>ABS — American Brachytherapy Society Guidelines.</strong> Ce qui change pour vous : référence pour la "
     "curiethérapie de prostate (LDR et HDR).</li>",
     "<li><strong>الجمعية الأمريكية للبراكيثيرابي (ABS): الإرشادات.</strong> ما الذي تغيّره بالنسبة لك: مرجع للعلاج "
     "الإشعاعي الموضعي للبروستاتا (بجرعة منخفضة أو عالية).</li>"),
    ("<li><strong>ESTRO / EORTC — Recommandations sur curiethérapie ORL et du sein.</strong> Ce qui change pour vous : "
     "cadrent les indications très sélectionnées.</li>",
     "<li><strong>توصيات <span class=nw><bdi>ESTRO / EORTC</bdi></span> حول العلاج الإشعاعي الموضعي للأنف والأذن والحنجرة وللثدي.</strong> ما "
     "الذي تغيّره بالنسبة لك: تؤطّر دواعي العلاج المنتقاة بعناية.</li>"),
    # précédent / suivant
    ('<span class="pnl">Précédent</span>IGRT</div>', '<span class="pnl">السابق</span>العلاج الموجَّه بالصور (IGRT)</div>'),
]

# Liens posés dans le texte français par p44 (audit SEO, déc. 2026) : retirés avant la traduction,
# puis reposés dans la page arabe en relançant scripts/seo/contenu/p44_liens_texte_pages_isolees.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo", "contenu"))
from p44_liens_texte_pages_isolees import delier  # noqa: E402

T[:0] = delier(SLUG)

D = {
    # l'essentiel
    "Une radiothérapie « de contact » : la source de rayons est placée à l'intérieur du corps, au contact ou dans la "
    "tumeur.": "علاج بالأشعة «بالملامسة»: يوضع مصدر الأشعة داخل الجسم، ملامسًا للورم أو بداخله.",
    "Elle délivre une dose élevée sur la tumeur en épargnant très bien les organes voisins.":
        "يوجّه جرعة عالية إلى الورم مع حماية جيدة جدًا للأعضاء المجاورة.",
    "Surtout le col de l'utérus, l'endomètre, la prostate, et parfois le sein, le vagin ou certains cancers de la bouche.":
        "خاصة عنق الرحم، وبطانة الرحم، والبروستاتا، وأحيانًا الثدي أو المهبل أو بعض سرطانات الفم.",
    "Quelques séances, parfois sous anesthésie, souvent sans hospitalisation.":
        "بضع جلسات، أحيانًا تحت التخدير، وغالبًا دون مبيت في المستشفى.",
    "Oui, comme la radiothérapie : selon votre couverture, après accord préalable de votre caisse.":
        "نعم، مثل العلاج بالأشعة: حسب تغطيتك، بعد موافقة مسبقة من صندوقك.",
    # comment
    "Comment fonctionne la curiethérapie": f"كيف يعمل {NOM}",
    "Au lieu d'envoyer les rayons depuis une machine à distance, la curiethérapie place une petite source radioactive au "
    "plus près de la tumeur, grâce à un applicateur (un cylindre ou une petite sonde) ou à de fines aiguilles. Comme la "
    "dose diminue très vite avec la distance, la tumeur reçoit une dose élevée tandis que les organes voisins sont "
    "protégés.":
        f"بدل إرسال الأشعة من جهاز عن بُعد، يضع {NOM} مصدرًا مشعًّا صغيرًا في أقرب نقطة من الورم، بواسطة مِطباق "
        "(أسطوانة أو مسبار صغير) أو إبر دقيقة. ولأن الجرعة تنخفض بسرعة كبيرة مع المسافة، يتلقى الورم جرعة عالية بينما "
        "تبقى الأعضاء المجاورة محمية.",
    "Deux façons de faire": "طريقتان",
    # pour quels cancers
    "Place de la curiethérapie": "دور العلاج الإشعاعي الموضعي",
    "Sein, vagin, bouche, peau": "الثدي، والمهبل، والفم، والجلد",
    "Dans certaines situations": "في بعض الحالات",
    # déroulement
    "Selon le cancer, ces séances sont répétées quelques fois, sur une à quelques semaines.":
        "حسب نوع السرطان، تتكرر هذه الجلسات بضع مرات، على مدى أسبوع إلى بضعة أسابيع.",
    # effets
    "Les effets secondaires": "الآثار الجانبية",
    "Ils sont le plus souvent limités et dépendent de la zone : irritation locale, envies fréquentes d'uriner ou gêne au "
    "niveau du rectum, passagères. Pour les cancers gynécologiques, une sécheresse ou un rétrécissement du vagin peuvent "
    "apparaître : des soins locaux et des exercices simples (dilatateurs) permettent de les prévenir et de préserver la vie "
    "intime.":
        "تكون في أغلب الأحيان محدودة وتتوقف على المنطقة: تهيّج موضعي، ورغبة متكررة في التبول أو انزعاج على مستوى "
        "المستقيم، بشكل عابر. وبالنسبة للسرطانات النسائية، قد يظهر جفاف أو تضيّق في المهبل: وتسمح العناية الموضعية "
        "وتمارين بسيطة (الموسِّعات) بالوقاية منهما والحفاظ على الحياة الحميمة.",
    "Une curiethérapie vous a été proposée ?": f"هل اقتُرح عليك {NOM}؟",
    # questions fréquentes
    "Une radiothérapie interne : la source de rayons est placée au contact ou à l'intérieur de la tumeur, pour la traiter "
    "avec précision en protégeant les organes voisins.":
        "علاج بالأشعة داخلي: يوضع مصدر الأشعة ملامسًا للورم أو بداخله، لعلاجه بدقة مع حماية الأعضاء المجاورة.",
    "La pose de l'applicateur peut être inconfortable ; elle se fait si besoin sous anesthésie. L'irradiation elle-même est "
    "indolore.":
        "قد يكون وضع المِطباق مزعجًا، ويُجرى تحت التخدير عند الحاجة. أما التشعيع نفسه فهو غير مؤلم.",
    "Non. Le Dr Bentahila pratique la curiethérapie à haut débit : la source est retirée à la fin de chaque séance, et "
    "aucune précaution n'est nécessaire avec vos proches.":
        f"لا. تمارس الدكتورة بنتهيلة {NOM} بجرعة عالية: يُسحب المصدر في نهاية كل جلسة، ولا حاجة لأي احتياط مع "
        "أقاربك.",
    "Combien de séances ?": "كم عدد الجلسات؟",
    "Selon le cancer, de quelques séances à une dizaine environ, sur une à quelques semaines.":
        "حسب نوع السرطان، من بضع جلسات إلى عشر جلسات تقريبًا، على مدى أسبوع إلى بضعة أسابيع.",
    "Le plus souvent non. Une courte hospitalisation est parfois nécessaire quand une anesthésie est réalisée.":
        "في أغلب الأحيان لا. ويكون المبيت القصير ضروريًا أحيانًا عند إجراء تخدير.",
    "Oui, comme la radiothérapie : accord préalable de votre caisse, taux selon votre couverture. La reconnaissance en ALD, "
    "à demander, réduit le reste à charge.":
        "نعم، مثل العلاج بالأشعة: موافقة مسبقة من صندوقك، ونسبة تكفّل حسب تغطيتك. والاعتراف بالمرض المزمن طويل الأمد، "
        "الذي يجب طلبه، يقلّص المبلغ الباقي على عاتقك.",
    # lexique
    "Radiothérapie qui agit de l'intérieur du corps (synonyme : brachythérapie)":
        "علاج بالأشعة يعمل من داخل الجسم (مرادفه: البراكيثيرابي)",
    "Applicateur": "المِطباق",
    "Dispositif placé dans la cavité (vagin, utérus, œsophage, etc.) qui guide la source radioactive":
        "أداة توضع في التجويف (المهبل، والرحم، والمريء، إلخ) وتوجّه المصدر المشع",
    "Grains": "الحبيبات",
    "Petites sources radioactives permanentes implantées dans la prostate (LDR)":
        "مصادر مشعة صغيرة دائمة تُزرع في البروستاتا (بجرعة منخفضة)",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", f"{NOM} (البراكيثيرابي)"],
         permis=("ESTRO ACROP / GEC-ESTRO", "ESTRO / EORTC"),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie(f"{NOM} (البراكيثيرابي)",
                                              ["HDR", "LDR", "العلاج الإشعاعي الموضعي الخلالي",
                                               "العلاج الإشعاعي الموضعي داخل التجويف"])})
