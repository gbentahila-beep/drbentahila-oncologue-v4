#!/usr/bin/env python3
"""Page arabe « Cancer du poumon à petites cellules » (ar/cancer-poumon-sclc-casablanca.html).

Usage : python3 scripts/arabe/cancer_poumon_sclc_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-poumon-sclc-casablanca"
DATE = "2026-12-05"
POUMON = "سرطان الرئة"
COURT = "صغير الخلايا"
NOM = f"{POUMON} {COURT}"
TITRE = f"{NOM} بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: المرحلة المحدودة أو الممتدة، والعلاج الكيميائي، والعلاج بالأشعة، والعلاج "
               "المناعي. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancer-poumon-casablanca">Cancer du poumon</a> › À '
     "petites cellules</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancer-poumon-casablanca">{POUMON}</a> › {COURT}</nav>'),
    ('<h1 class="pg-h1">Cancer du poumon à petites cellules (CBPC) à Casablanca : guide patient et options de '
     "traitement</h1>",
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du poumon à petites cellules à Casablanca : stade limité ou étendu, chimiothérapie, '
     "radiothérapie, immunothérapie. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: المرحلة المحدودة أو الممتدة، والعلاج الكيميائي، والعلاج بالأشعة، '
     "والعلاج المناعي. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Cancer du poumon CBPC à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est une forme qui évolue vite, mais qui répond souvent très bien au "
     "traitement au début.</li>",
     "<li><strong>هل هو خطير؟</strong> هو شكل يتطور بسرعة، لكنه يستجيب غالبًا بشكل جيد جدًا للعلاج في البداية.</li>"),
    ("<li><strong>Quels traitements ?</strong> Chimiothérapie, associée à la radiothérapie quand la maladie est limitée au "
     "thorax, ou à l'immunothérapie quand elle est plus étendue.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج الكيميائي، مقرونًا بالعلاج بالأشعة حين يكون المرض محصورًا في الصدر، أو "
     "بالعلاج المناعي حين يكون أكثر امتدادًا.</li>"),
    ("<li><strong>Faut-il agir vite ?</strong> Oui : le bilan et le début du traitement doivent s'enchaîner en une à deux "
     "semaines.</li>",
     "<li><strong>هل يجب التصرف بسرعة؟</strong> نعم: يجب أن يتتابع الفحص الشامل وبدء العلاج في غضون أسبوع إلى "
     "أسبوعين.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (scanner, biopsie) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بملفك (السكانير، والخزعة) بالدار البيضاء.</li>"),
    ("<li><strong>Stade limité</strong> : la maladie reste dans une partie du thorax qui peut être traitée par "
     "radiothérapie.</li>",
     "<li><strong>المرحلة المحدودة</strong>: يبقى المرض في جزء من الصدر يمكن علاجه بالأشعة.</li>"),
    ("<li><strong>Stade étendu</strong> : la maladie s'est étendue plus loin.</li>",
     "<li><strong>المرحلة الممتدة</strong>: امتد المرض إلى أبعد من ذلك.</li>"),
    ('<p>Le traitement associe une <a href="chimiotherapie-casablanca">chimiothérapie</a> et une <a '
     'href="radiotherapie-externe-casablanca">radiothérapie</a> du thorax, données en même temps, sur quelques semaines. '
     "Le but est la guérison.</p>",
     '<p>يجمع العلاج بين <a href="chimiotherapie-casablanca">العلاج الكيميائي</a> و<a '
     'href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> للصدر، يُعطيان في الوقت نفسه، على مدى بضعة أسابيع. '
     "والهدف هو الشفاء.</p>"),
    ('<p>Le traitement associe une chimiothérapie et une <a href="immunotherapie-casablanca">immunothérapie</a>, puis '
     "l'immunothérapie est poursuivie seule. Une radiothérapie du thorax peut être ajoutée chez certains patients.</p>",
     '<p>يجمع العلاج بين العلاج الكيميائي و<a href="immunotherapie-casablanca">العلاج المناعي</a>، ثم يُواصَل العلاج '
     "المناعي وحده. ويمكن إضافة علاج بالأشعة للصدر لدى بعض المرضى.</p>"),
    ("<summary><span class=q>Pourquoi <span class=nw>faut-il</span> commencer si vite ?</span></summary>",
     "<summary>لماذا يجب البدء بهذه السرعة؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q>La radiothérapie du cerveau <span class=nw>affecte-t-elle</span> la mémoire ?</span>"
     "</summary>",
     "<summary>هل يؤثر العلاج بالأشعة للدماغ على الذاكرة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre pneumologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأمراض التنفسية والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de scanner, d'IRM et de biopsie (avec les images sur CD ou clé "
     "USB), derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير السكانير، والرنين المغناطيسي، والخزعة (مع الصور على قرص مدمج أو مفتاح "
     "USB)، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le cancer du poumon à petites cellules <span class=nw>est-il</span> grave ?</span></summary>",
     f"<summary>هل {NOM} خطير؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> que la radiothérapie préventive du cerveau ?</span>"
     "</summary>",
     "<summary>ما هو العلاج الوقائي بالأشعة للدماغ؟</summary>"),
    ("<summary><span class=q>La chirurgie <span class=nw>est-elle</span> possible ?</span></summary>",
     "<summary>هل الجراحة ممكنة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Small Cell Lung "
     "Cancer.</strong> Ce que ça change : encadre la radio-chimiothérapie concomitante en LS, l'indication de l'ICP et "
     "l'intégration de l'immunothérapie en ES.</li>",
     f"<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان الرئة صغير الخلايا.</strong> "
     f"{CHANGE} تؤطّر العلاج الكيميائي الإشعاعي المتزامن في المرحلة المحدودة، ودواعي العلاج الوقائي بالأشعة للدماغ، "
     "وإدماج العلاج المناعي في المرحلة الممتدة.</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Small Cell Lung Cancer Guidelines.</strong> Ce que ça "
     "change : actualise les schémas hyperfractionnés vs normofractionnés, les options de 2e ligne (chimiothérapie de 2e "
     "ligne) et le rôle de la radiothérapie de consolidation thoracique en ES.</li>",
     f"<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الرئة صغير الخلايا.</strong> {CHANGE} تحيّن "
     "البروتوكولات المفرطة التجزئة مقابل العادية التجزئة، وخيارات الخط الثاني (العلاج الكيميائي من الخط الثاني)، ودور "
     "العلاج بالأشعة التعزيزي للصدر في المرحلة الممتدة.</li>"),
    ("<li><strong>ASCO (American Society of Clinical Oncology) — Recommendations.</strong> Ce que ça change : précise les "
     "indications de la chimio-immunothérapie en 1ère ligne et l'utilité de la maintenance par immunothérapie.</li>",
     f"<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات.</strong> {CHANGE} تحدّد دواعي العلاج الكيميائي "
     "المناعي في الخط الأول وجدوى العلاج المناعي الاستمراري.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — SCLC Consensus.</strong> Ce que ça change : "
     "encadre les volumes cibles, les contraintes dosimétriques œsophagiennes et l'utilisation des techniques modernes "
     "(IMRT, protection hippocampique pour l'ICP).</li>",
     f"<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول سرطان الرئة صغير الخلايا.</strong> "
     f"{CHANGE} تؤطّر الأحجام المستهدفة، وحدود الجرعة على المريء، واستعمال التقنيات الحديثة (IMRT، وحماية الحُصين أثناء "
     "العلاج الوقائي للدماغ).</li>"),
    ("<li><strong>OMS / WHO Classification of Tumors of the Lung (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature des tumeurs neuro-endocrines pulmonaires utilisée dans votre compte-rendu.</li>",
     f"<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرئة (الطبعة الخامسة).</strong> {CHANGE} توحّد تسمية "
     "الأورام العصبية الصماوية الرئوية المستعملة في تقريرك.</li>"),
]

D = {
    "Cancer du poumon": POUMON,
    "Comprendre le cancer du poumon à petites cellules": f"فهم {NOM}",
    "Le cancer du poumon à petites cellules représente environ 15 % des cancers du poumon. Il est presque toujours lié au "
    "tabac. Il grossit vite, mais il est aussi très sensible à la chimiothérapie et à la radiothérapie.":
        f"يمثل {NOM} نحو 15 % من سرطانات الرئة. وهو مرتبط بالتدخين في جميع الحالات تقريبًا. ينمو بسرعة، لكنه أيضًا حساس "
        "جدًا للعلاج الكيميائي والعلاج بالأشعة.",
    "Deux situations": "حالتان",
    "Ce classement simple guide tout le traitement.": "يوجّه هذا التصنيف البسيط العلاج كله.",
    "Scanner du thorax et de l'abdomen": "سكانير الصدر والبطن",
    "Mesurer l'étendue de la maladie": "قياس امتداد المرض",
    "Biopsie": "الخزعة",
    "Confirmer le type de cancer": "تأكيد نوع السرطان",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Rechercher une atteinte du cerveau, fréquente dans ce cancer": "البحث عن إصابة الدماغ، الشائعة في هذا السرطان",
    "TEP-scanner": "التصوير المقطعي بالإصدار البوزيتروني",
    "Préciser l'étendue de la maladie, selon la situation": "تحديد امتداد المرض، حسب الحالة",
    "Stade limité": "المرحلة المحدودة",
    "Stade étendu": "المرحلة الممتدة",
    "La radiothérapie préventive du cerveau": "العلاج الوقائي بالأشعة للدماغ",
    "Ce cancer touche souvent le cerveau. Après une bonne réponse au traitement, une radiothérapie préventive du cerveau, "
    "ou une surveillance par IRM régulière, est discutée avec vous.":
        "يصيب هذا السرطان الدماغ في كثير من الأحيان. وبعد استجابة جيدة للعلاج، تُناقَش معك إمكانية علاج وقائي بالأشعة "
        "للدماغ، أو مراقبة بالرنين المغناطيسي المنتظم.",
    "En cas de récidive": "في حالة الانتكاس",
    "D'autres traitements médicaux sont possibles, choisis selon le délai écoulé et votre état de santé. La radiothérapie "
    "peut soulager un symptôme.":
        "علاجات دوائية أخرى ممكنة، تُختار حسب المدة المنقضية وحالتك الصحية. ويمكن للعلاج بالأشعة تخفيف بعض الأعراض.",
    "Parce que ce cancer évolue rapidement. Commencer tôt permet de profiter de sa bonne sensibilité au traitement.":
        "لأن هذا السرطان يتطور بسرعة. والبدء مبكرًا يتيح الاستفادة من حساسيته الجيدة للعلاج.",
    "Oui, avec la chimiothérapie utilisée. La chute est le plus souvent complète, mais les cheveux repoussent quelques "
    "mois après la fin du traitement.":
        "نعم، مع العلاج الكيميائي المستعمل. ويكون التساقط في الغالب كاملًا، لكن الشعر ينمو من جديد بعد بضعة أشهر من نهاية "
        "العلاج.",
    "Une fatigue et de légers troubles de la mémoire sont possibles. Les techniques modernes réduisent ces effets. Le "
    "bénéfice et les risques sont discutés avec vous.":
        "قد يحدث تعب واضطرابات خفيفة في الذاكرة. وتقلّل التقنيات الحديثة من هذه الآثار. وتُناقَش معك الفائدة والمخاطر.",
    "Oui : l'arrêt améliore la tolérance et l'efficacité des traitements. Un accompagnement vous est proposé.":
        "نعم: يحسّن التوقف تحمّل العلاجات وفعاليتها. وتُقترح عليك مرافقة.",
    "C'est une forme agressive, mais très sensible au traitement au début. Au stade limité, l'association chimiothérapie "
    "et radiothérapie vise la guérison.":
        "هو شكل عدواني، لكنه حساس جدًا للعلاج في البداية. وفي المرحلة المحدودة، يهدف الجمع بين العلاج الكيميائي والعلاج "
        "بالأشعة إلى الشفاء.",
    "Quelle est la différence avec l'autre cancer du poumon ?": "ما الفرق بينه وبين النوع الآخر من سرطان الرئة؟",
    "Il évolue plus vite, se traite surtout par chimiothérapie, radiothérapie et immunothérapie, et rarement par "
    "chirurgie.":
        "يتطور بسرعة أكبر، ويُعالَج أساسًا بالعلاج الكيميائي والعلاج بالأشعة والعلاج المناعي، ونادرًا بالجراحة.",
    "Pourquoi une IRM du cerveau ?": "لماذا الرنين المغناطيسي للدماغ؟",
    "Parce que ce cancer atteint souvent le cerveau, parfois sans symptôme. L'IRM permet de le savoir et d'adapter le "
    "traitement.":
        "لأن هذا السرطان يصيب الدماغ في كثير من الأحيان، وأحيانًا دون أعراض. ويتيح الرنين المغناطيسي معرفة ذلك وتكييف "
        "العلاج.",
    "Une radiothérapie à faible dose du cerveau, proposée après une bonne réponse, pour réduire le risque de métastases "
    "cérébrales. Une surveillance par IRM est une alternative.":
        "علاج بالأشعة بجرعة منخفضة للدماغ، يُقترح بعد استجابة جيدة، لتقليل خطر النقائل الدماغية. والمراقبة بالرنين "
        "المغناطيسي بديل عنه.",
    "Rarement, seulement pour de très petites tumeurs sans atteinte des ganglions.":
        "نادرًا، وفقط في حالة الأورام الصغيرة جدًا دون إصابة العقد اللمفاوية.",
    "métastases": "النقائل",
    "cellules cancéreuses qui se sont propagées dans d'autres organes (foie, cerveau, os)":
        "خلايا سرطانية انتشرت إلى أعضاء أخرى (الكبد، والدماغ، والعظام)",
    "examen d'imagerie qui visualise l'activité métabolique des cellules cancéreuses dans tout le corps":
        "فحص تصويري يُظهر النشاط الأيضي للخلايا السرطانية في الجسم كله",
    "immunothérapie": "العلاج المناعي",
    "traitement qui stimule les défenses naturelles pour qu'elles attaquent les cellules cancéreuses":
        "علاج يحفّز الدفاعات الطبيعية لكي تهاجم الخلايا السرطانية",
    "CBNPC": "سرطان الرئة غير صغير الخلايا",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", POUMON, COURT],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["سرطانة الرئة صغيرة الخلايا"],
             possibleTreatment=["العلاج الكيميائي الإشعاعي المتزامن (المرحلة المحدودة)",
                                "العلاج الوقائي بالأشعة للدماغ",
                                "العلاج الكيميائي",
                                "العلاج المناعي المقرون بالعلاج الكيميائي (المرحلة الممتدة)",
                                "العلاج بالأشعة للدماغ كاملًا في حالة النقائل الدماغية",
                                "العلاج الكيميائي من الخط الثاني"],
             typicalTest=["سكانير الصدر والبطن والحوض",
                          "خزعة قصبية أو عبر جدار الصدر",
                          "التصوير المقطعي بالإصدار البوزيتروني (تقييم الامتداد)",
                          "الرنين المغناطيسي للدماغ بشكل منهجي",
                          "الواسمات العصبية الصماوية (NSE، الكروموغرانين A)"])})
