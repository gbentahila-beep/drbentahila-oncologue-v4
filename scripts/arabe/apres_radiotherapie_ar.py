#!/usr/bin/env python3
"""Page arabe « Après une radiothérapie » (ar/apres-radiotherapie-casablanca.html).

Usage : python3 scripts/arabe/apres_radiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "apres-radiotherapie-casablanca"
DATE = "2026-12-05"
NOM = "ما بعد العلاج بالأشعة"
TITRE = f"{NOM}: التعافي والمتابعة والنصائح"
DESCRIPTION = (f"{NOM}: مدة الآثار، واستئناف الأنشطة، ومتابعة الثدي والبروستاتا، والعلامات التي تستدعي "
               "الاتصال بالطبيب.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Après une '
     "radiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Après une radiothérapie : récupération, suivi et vie quotidienne</h1>',
     f'<h1 class="pg-h1">{NOM}: التعافي، والمتابعة، والحياة اليومية</h1>'),
    ('<p class="pg-lead"><strong>La dernière séance est passée : la récupération commence.</strong> Les effets du traitement '
     "continuent souvent une à deux semaines, puis diminuent progressivement. Voici à quoi vous attendre dans les semaines "
     "et les mois qui suivent, comment se passe le suivi et quand il faut appeler.</p>",
     '<p class="pg-lead"><strong>انتهت الجلسة الأخيرة: وبدأ التعافي.</strong> تستمر آثار العلاج غالبًا أسبوعًا إلى '
     "أسبوعين، ثم تخفّ تدريجيًا. إليك ما تتوقعه في الأسابيع والأشهر التالية، وكيف تجري المتابعة، ومتى يجب الاتصال "
     "بالطبيب.</p>"),
    ('alt="Récupérer après une radiothérapie"', 'alt="التعافي بعد العلاج بالأشعة"'),
    # l'essentiel
    ("<li><strong>Les premières semaines</strong> : les effets peuvent encore augmenter un peu pendant une à deux semaines, "
     "puis ils diminuent. La peau guérit en général en quelques semaines.</li>",
     "<li><strong>الأسابيع الأولى</strong>: قد تزداد الآثار قليلًا لمدة أسبوع إلى أسبوعين، ثم تخفّ. ويشفى الجلد عادة في "
     "بضعة أسابيع.</li>"),
    ("<li><strong>La fatigue</strong> peut durer plusieurs semaines, parfois quelques mois : elle diminue "
     "progressivement.</li>",
     "<li><strong>التعب</strong> قد يدوم عدة أسابيع، وأحيانًا بضعة أشهر: ويخفّ تدريجيًا.</li>"),
    ("<li><strong>Vous n'êtes pas radioactif</strong> après une radiothérapie externe : vous pouvez embrasser vos proches, y "
     "compris les enfants et les femmes enceintes.</li>",
     "<li><strong>لا تصبح مشعًّا</strong> بعد العلاج بالأشعة الخارجية: يمكنك معانقة أقاربك، بمن فيهم الأطفال والنساء "
     "الحوامل.</li>"),
    ("<li><strong>Le suivi</strong> commence quelques semaines après la fin du traitement, puis s'espace.</li>",
     "<li><strong>المتابعة</strong> تبدأ بعد بضعة أسابيع من نهاية العلاج، ثم تتباعد.</li>"),
    ("<li><strong>Une fièvre, une plaie qui s'infecte ou une douleur nouvelle</strong> doivent faire appeler sans "
     "attendre.</li>",
     "<li><strong>الحمى، أو جرح يلتهب، أو ألم جديد</strong> تستدعي الاتصال بالطبيب دون انتظار.</li>"),
    # premières semaines
    ("<p>Les rayons continuent d'agir quelques jours après la dernière séance. Il est donc normal que la rougeur de la peau "
     "ou la gêne liée à la zone traitée soit encore marquée, voire un peu plus forte, pendant <strong>une à deux "
     "semaines</strong>. Ensuite, les choses s'améliorent :</p>",
     "<p>تواصل الأشعة تأثيرها بضعة أيام بعد الجلسة الأخيرة. لذلك من الطبيعي أن يبقى احمرار الجلد أو الانزعاج المرتبط "
     "بالمنطقة المعالَجة واضحًا، بل أشد قليلًا، لمدة <strong>أسبوع إلى أسبوعين</strong>. ثم تتحسن الأمور:</p>"),
    ("<li><strong>La peau</strong> : continuez les soins prescrits, une toilette douce et des vêtements amples. Elle guérit "
     "en quelques semaines ; elle peut rester un peu plus foncée ou plus ferme. Protégez la zone du soleil pendant "
     "plusieurs mois.</li>",
     "<li><strong>الجلد</strong>: واصل العناية الموصوفة، والاغتسال اللطيف، والملابس الواسعة. ويشفى في بضعة أسابيع؛ وقد "
     "يبقى أدكن قليلًا أو أكثر صلابة. احمِ المنطقة من الشمس لعدة أشهر.</li>"),
    ("<li><strong>La fatigue</strong> : une activité physique douce chaque jour aide plus que le repos complet. Voir <a "
     'href="fatigue-radiotherapie-conseils-casablanca">nos conseils contre la fatigue</a>.</li>',
     "<li><strong>التعب</strong>: النشاط البدني الخفيف كل يوم يساعد أكثر من الراحة التامة. اطّلع على <a "
     'href="fatigue-radiotherapie-conseils-casablanca">نصائحنا لمواجهة التعب</a>.</li>'),
    ("<li><strong>Les autres effets</strong> (bouche, gorge, vessie, intestin) diminuent eux aussi en quelques semaines. "
     "Gardez les conseils alimentaires tant qu'ils sont utiles (<a href=\"radiotherapie-alimentation-casablanca\">alimentation "
     "pendant la radiothérapie</a>).</li>",
     "<li><strong>الآثار الأخرى</strong> (الفم، والحلق، والمثانة، والأمعاء) تخفّ هي أيضًا في بضعة أسابيع. حافظ على "
     'النصائح الغذائية ما دامت مفيدة (<a href="radiotherapie-alimentation-casablanca">التغذية خلال العلاج '
     "بالأشعة</a>).</li>"),
    # reprendre
    ("<li><strong>Le travail</strong> : selon la fatigue et le métier, souvent quelques semaines après la fin du traitement ; "
     'une reprise progressive est possible. Voir <a href="travailler-pendant-radiotherapie-casablanca">travailler pendant '
     "une radiothérapie</a>.</li>",
     "<li><strong>العمل</strong>: حسب التعب والمهنة، غالبًا بعد بضعة أسابيع من نهاية العلاج؛ ويمكن الاستئناف تدريجيًا. "
     'اطّلع على <a href="travailler-pendant-radiotherapie-casablanca">العمل خلال العلاج بالأشعة</a>.</li>'),
    ("<li><strong>Le sport</strong> : reprenez progressivement, en commençant par la marche. Évitez la piscine tant que la "
     "peau n'est pas complètement guérie.</li>",
     "<li><strong>الرياضة</strong>: استأنفها تدريجيًا، بدءًا بالمشي. وتجنّب المسبح ما دام الجلد لم يشفَ تمامًا.</li>"),
    ("<li><strong>La vie intime</strong> : elle peut reprendre dès que vous vous en sentez capable. Après une radiothérapie du "
     "bassin chez la femme, des dilatateurs et un lubrifiant aident à éviter que le vagin devienne plus étroit et plus sec "
     ": parlez-en en consultation.</li>",
     "<li><strong>الحياة الحميمة</strong>: يمكن استئنافها متى شعرت بالقدرة على ذلك. وبعد علاج الحوض بالأشعة لدى المرأة، "
     "تساعد الموسِّعات والمُزلِّق على تجنّب تضيّق المهبل وجفافه: تحدّثي عن ذلك خلال الاستشارة.</li>"),
    ("<li><strong>Les voyages</strong> sont possibles ; emportez votre dernier compte rendu.</li>",
     "<li><strong>السفر</strong> ممكن؛ واحمل معك آخر تقرير طبي.</li>"),
    # suivi
    ("<p>Une première consultation a lieu en général <strong>quelques semaines après la fin</strong> du traitement, pour "
     "vérifier que les effets disparaissent. Ensuite, le suivi est régulier, le plus souvent tous les 3 à 6 mois les "
     "premières années, puis une fois par an. Il est organisé avec vos autres médecins (chirurgien, oncologue, médecin "
     "traitant).</p>",
     "<p>تُجرى أول استشارة عادة <strong>بعد بضعة أسابيع من نهاية</strong> العلاج، للتحقق من زوال الآثار. ثم تصبح المتابعة "
     "منتظمة، غالبًا كل 3 إلى 6 أشهر في السنوات الأولى، ثم مرة في السنة. وتُنظَّم مع أطبائك الآخرين (الجرّاح، وطبيب "
     "الأورام، والطبيب المعالج).</p>"),
    ("<li><strong>Sein</strong> : un examen clinique et une mammographie chaque année. Après une radiothérapie, le sein peut "
     "rester un peu plus ferme, plus gonflé ou plus foncé pendant plusieurs mois : c'est fréquent et s'atténue avec le "
     'temps (<a href="cancer-sein-casablanca">cancer du sein</a>).</li>',
     "<li><strong>الثدي</strong>: فحص سريري وتصوير الثدي بالأشعة (الماموغرافيا) كل سنة. وبعد العلاج بالأشعة، قد يبقى "
     "الثدي أكثر صلابة أو انتفاخًا أو أدكن لونًا لعدة أشهر: وهذا شائع ويخفّ مع الوقت (<a "
     'href="cancer-sein-casablanca">سرطان الثدي</a>).</li>'),
    ("<li><strong>Prostate</strong> : un dosage du PSA tous les 3 à 6 mois au début. Le PSA baisse lentement, parfois sur un "
     "à deux ans, et une remontée passagère est possible : votre médecin interprète l'évolution sur plusieurs dosages. Des "
     'envies d\'uriner plus fréquentes peuvent persister quelques semaines (<a href="cancer-prostate-casablanca">cancer de '
     "la prostate</a>).</li>",
     "<li><strong>البروستاتا</strong>: تحليل مستضد البروستاتا (PSA) كل 3 إلى 6 أشهر في البداية. وينخفض ببطء، أحيانًا على "
     "مدى سنة إلى سنتين، وقد يحدث ارتفاع عابر: ويفسّر طبيبك التطور بناءً على عدة تحاليل. وقد تستمر الرغبة المتكررة في "
     'التبول بضعة أسابيع (<a href="cancer-prostate-casablanca">سرطان البروستاتا</a>).</li>'),
    ("<li><strong>Autres cancers</strong> : examen clinique et imagerie (scanner, IRM) au rythme prévu pour votre "
     "cancer.</li>",
     "<li><strong>السرطانات الأخرى</strong>: فحص سريري وتصوير (السكانير، والرنين المغناطيسي) حسب الوتيرة المقررة "
     "لسرطانك.</li>"),
    ("<p>Ils sont devenus rares grâce aux techniques actuelles, qui protègent mieux les organes voisins. Selon la zone, il "
     "peut s'agir d'une peau plus ferme, d'une bouche sèche, de troubles urinaires ou digestifs, ou d'une sécheresse "
     "vaginale. Ils peuvent apparaître des mois, voire des années après. Signalez tout symptôme nouveau et durable dans la "
     'zone traitée : la plupart se soignent. Voir <a href="effets-secondaires-radiotherapie-casablanca">les effets '
     "secondaires de la radiothérapie</a>.</p>",
     "<p>أصبحت نادرة بفضل التقنيات الحالية، التي تحمي الأعضاء المجاورة بشكل أفضل. وحسب المنطقة، قد يتعلق الأمر بجلد أكثر "
     "صلابة، أو جفاف الفم، أو اضطرابات بولية أو هضمية، أو جفاف المهبل. وقد تظهر بعد أشهر، بل بعد سنوات. أبلغ عن كل عرض "
     "جديد ومستمر في المنطقة المعالَجة: فأغلبها قابل للعلاج. اطّلع على <a "
     'href="effets-secondaires-radiotherapie-casablanca">الآثار الجانبية للعلاج بالأشعة</a>.</p>'),
    # prise en charge
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Après la radiothérapie, elle "
     "assure votre suivi, traite les effets qui persistent et coordonne les examens avec vos autres médecins.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بعد العلاج "
     "بالأشعة، تتولى متابعتك، وتعالج الآثار المستمرة، وتنسّق الفحوصات مع أطبائك الآخرين.</p>"),
    ("<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général "
     "de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي).</li>"),
    ("<li><strong>Si vous habitez loin</strong> : les examens de contrôle peuvent souvent être faits près de chez vous ; un "
     "compte rendu détaillé est remis pour votre médecin.</li>",
     "<li><strong>إذا كنت تسكن بعيدًا</strong>: يمكن غالبًا إجراء فحوصات المراقبة قرب منزلك؛ ويُسلَّم تقرير مفصّل "
     "لطبيبك.</li>"),
    ("<li><strong>À apporter</strong> aux consultations de suivi : vos derniers résultats d'examens et la liste de vos "
     "médicaments.</li>",
     "<li><strong>ما يجب إحضاره</strong> إلى استشارات المتابعة: آخر نتائج فحوصاتك وقائمة أدويتك.</li>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Suis-je</span> dangereux pour mon entourage après une radiothérapie "
     "?</span></summary>", "<summary>هل أشكّل خطرًا على محيطي بعد العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q><span class=nw>Est-il</span> normal d'avoir encore mal après une radiothérapie "
     "?</span></summary>", "<summary>هل من الطبيعي أن أشعر بالألم بعد العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q>Le sein <span class=nw>reste-t-il</span> différent après une radiothérapie ?</span></summary>",
     "<summary>هل يبقى الثدي مختلفًا بعد العلاج بالأشعة؟</summary>"),
    # sources
    ("<li><strong>Institut national du cancer (INCa) — Comprendre la radiothérapie, guide patients.</strong> Ce qui change "
     "pour vous : décrit les effets après le traitement et l'organisation du suivi.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa): فهم العلاج بالأشعة، دليل المرضى.</strong> ما الذي تغيّره بالنسبة "
     "لك: يصف الآثار بعد العلاج وتنظيم المتابعة.</li>"),
    ("<li><strong>SFRO — Informations pour les patients : après la radiothérapie.</strong> Ce qui change pour vous : donne "
     "les conseils de soins de la peau, de reprise des activités et de suivi.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO): معلومات للمرضى حول ما بعد العلاج بالأشعة.</strong> "
     "ما الذي تغيّره بالنسبة لك: تقدّم نصائح العناية بالجلد واستئناف الأنشطة والمتابعة.</li>"),
    ("<li><strong>ESMO — Recommandations de suivi après traitement (cancers du sein, de la prostate).</strong> Ce qui change "
     "pour vous : fixent le rythme des consultations et des examens de contrôle.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): توصيات المتابعة بعد العلاج (سرطان الثدي، وسرطان "
     "البروستاتا).</strong> ما الذي تغيّره بالنسبة لك: تحدّد وتيرة الاستشارات وفحوصات المراقبة.</li>"),
]

D = {
    "Les premières semaines": "الأسابيع الأولى",
    "Reprendre ses activités": "استئناف الأنشطة",
    "Le suivi": "المتابعة",
    "Les effets tardifs": "الآثار المتأخرة",
    "Quand appeler ?": "متى أتصل؟",
    "Les premières semaines après la fin du traitement": "الأسابيع الأولى بعد نهاية العلاج",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Les examens dépendent du cancer. Par exemple :": "تتوقف الفحوصات على نوع السرطان. على سبيل المثال:",
    "Les effets qui peuvent apparaître plus tard": "الآثار التي قد تظهر لاحقًا",
    "Quand appeler sans attendre ?": "متى تتصل دون انتظار؟",
    "une fièvre à 38 °C ou plus, surtout si vous recevez aussi une chimiothérapie ;":
        "حمى بدرجة 38 مئوية أو أكثر، خاصة إذا كنت تتلقى أيضًا علاجًا كيميائيًا؛",
    "une plaie de la peau qui suinte, s'étend ou sent mauvais ;": "جرح في الجلد يرشح أو يتّسع أو تنبعث منه رائحة كريهة؛",
    "une douleur nouvelle et forte, ou une douleur qui augmente au lieu de diminuer ;":
        "ألم جديد وشديد، أو ألم يزداد بدل أن يخفّ؛",
    "du sang dans les urines ou les selles, une diarrhée importante ;": "دم في البول أو البراز، أو إسهال شديد؛",
    "une impossibilité de manger ou de boire.": "عدم القدرة على الأكل أو الشرب.",
    "Un symptôme vous inquiète après votre radiothérapie ?": "هل يقلقك عرض ما بعد علاجك بالأشعة؟",
    # questions fréquentes
    "Combien de temps durent les effets après une radiothérapie ?": "كم تدوم الآثار بعد العلاج بالأشعة؟",
    "Ils peuvent encore augmenter un peu pendant une à deux semaines après la dernière séance, puis ils diminuent en "
    "quelques semaines. La fatigue peut durer plus longtemps, parfois quelques mois.":
        "قد تزداد قليلًا لمدة أسبوع إلى أسبوعين بعد الجلسة الأخيرة، ثم تخفّ في بضعة أسابيع. وقد يدوم التعب مدة أطول، "
        "أحيانًا بضعة أشهر.",
    "Non. Après une radiothérapie externe, vous n'êtes pas radioactif : vous pouvez être en contact avec vos proches, y "
    "compris les enfants et les femmes enceintes.":
        "لا. بعد العلاج بالأشعة الخارجية، لا تصبح مشعًّا: يمكنك أن تكون على اتصال بأقاربك، بمن فيهم الأطفال والنساء "
        "الحوامل.",
    "Quand reprendre le travail après une radiothérapie ?": "متى أستأنف العمل بعد العلاج بالأشعة؟",
    "Cela dépend de la fatigue et de votre métier : souvent quelques semaines après la fin du traitement, parfois avec une "
    "reprise progressive.":
        "يتوقف ذلك على التعب وعلى مهنتك: غالبًا بعد بضعة أسابيع من نهاية العلاج، وأحيانًا باستئناف تدريجي.",
    "Une gêne dans la zone traitée est fréquente les premières semaines et diminue ensuite. Une douleur nouvelle, forte ou "
    "qui augmente doit être signalée sans attendre.":
        "الانزعاج في المنطقة المعالَجة شائع في الأسابيع الأولى ثم يخفّ. أما الألم الجديد أو الشديد أو الذي يزداد فيجب "
        "الإبلاغ عنه دون انتظار.",
    "Comment se passe le suivi après une radiothérapie de la prostate ?": "كيف تجري المتابعة بعد علاج البروستاتا بالأشعة؟",
    "Par un dosage du PSA tous les 3 à 6 mois au début. Le PSA baisse lentement, parfois sur un à deux ans ; une remontée "
    "passagère est possible et ne signifie pas forcément une récidive.":
        "بتحليل مستضد البروستاتا (PSA) كل 3 إلى 6 أشهر في البداية. وينخفض ببطء، أحيانًا على مدى سنة إلى سنتين؛ وقد يحدث "
        "ارتفاع عابر لا يعني بالضرورة عودة المرض.",
    "Il peut rester un peu plus ferme, plus gonflé ou plus foncé pendant plusieurs mois. C'est fréquent et cela s'atténue "
    "avec le temps. Le suivi comprend une mammographie chaque année.":
        "قد يبقى أكثر صلابة أو انتفاخًا أو أدكن لونًا لعدة أشهر. وهذا شائع ويخفّ مع الوقت. وتشمل المتابعة تصوير الثدي "
        "بالأشعة كل سنة.",
    # lexique
    "Effet aigu": "الأثر الحاد",
    "effet qui apparaît pendant le traitement ou juste après, et qui disparaît en quelques semaines":
        "أثر يظهر خلال العلاج أو بعده مباشرة، ويختفي في بضعة أسابيع",
    "Effet tardif": "الأثر المتأخر",
    "effet qui apparaît des mois ou des années après le traitement, devenu rare":
        "أثر يظهر بعد أشهر أو سنوات من العلاج، وقد أصبح نادرًا",
    "PSA": "مستضد البروستاتا (PSA)",
    "protéine dosée dans le sang pour suivre un cancer de la prostate": "بروتين يُقاس في الدم لمتابعة سرطان البروستاتا",
    "Fibrose": "التليّف",
    "tissu devenu plus ferme après une radiothérapie": "نسيج أصبح أكثر صلابة بعد العلاج بالأشعة",
    "Dilatateur vaginal": "الموسِّع المهبلي",
    "petit dispositif utilisé pour garder un vagin souple après une radiothérapie du bassin":
        "أداة صغيرة تُستعمل للحفاظ على ليونة المهبل بعد علاج الحوض بالأشعة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("المتابعة بعد العلاج بالأشعة", [NOM, "التعافي بعد العلاج بالأشعة"])})
