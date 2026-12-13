#!/usr/bin/env python3
"""Page arabe « Contact » (ar/contact.html).

Usage : python3 scripts/arabe/contact_ar.py && python3 scripts/arabe/langue.py

Le formulaire envoie au secrétariat les mêmes champs que la version française
(noms des champs et valeurs des listes en français) ; seuls les libellés affichés
sont en arabe, et l'objet du message indique « (AR) ».
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import NOM, SITE, TEL, chemins_absolus, communs, controle, entete, fil_ariane, remplacer  # noqa: E402

SLUG = "contact"
DATE = "2026-12-13"
TITRE = "الاتصال وحجز موعد — د. غيثة بنتهيلة، طبيبة الأورام بالدار البيضاء"
DESCRIPTION = ("احجز موعدًا في طب الأورام بالدار البيضاء مع الدكتورة غيثة بنتهيلة: متابعة شخصية، عبر واتساب أو "
               "الهاتف أو الاستمارة، وردّ سريع.")
H_HOP1 = "Hôpital Universitaire International Cheikh Khalifa Ibn Zaid"

T = [
    # héros
    ('<nav aria-label="Fil d\'Ariane" class=ct-bc><a href="/">Accueil</a><span aria-hidden=true>›</span> Contact & rendez-vous</nav>',
     '<nav aria-label="مسار التصفح" class=ct-bc><a href="/">الرئيسية</a><span aria-hidden=true>›</span> الاتصال وحجز موعد</nav>'),
    ("<span class=ct-eyebrow>Prendre rendez-vous</span><h1 class=ct-h1>Prendre <span class=nw>rendez-vous</span> en oncologie "
     "à <span>Casablanca</span></h1>",
     "<span class=ct-eyebrow>احجز موعدًا</span><h1 class=ct-h1>احجز موعدًا في طب الأورام <span>بالدار البيضاء</span></h1>"),
    ("<p class=ct-sub>Le <strong>Dr Rita Bentahila</strong> vous accompagne dans la prise en charge du cancer dans deux "
     "établissements de Casablanca, avec un <strong>suivi personnalisé</strong> à chaque étape.</p>",
     "<p class=ct-sub>ترافقك <strong>الدكتورة غيثة بنتهيلة</strong> في علاج السرطان داخل مؤسستين بالدار البيضاء، مع "
     "<strong>متابعة شخصية</strong> في كل مرحلة.</p>"),
    ("rel=noopener target=_blank>[svg] Écrire sur WhatsApp</a>", None),  # remplacé plus bas (icône)
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء"'),
    ("<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute</span></figcaption>",
     f"<figcaption><b>{NOM}</b><span>طبيبة الأورام والعلاج بالأشعة</span></figcaption>"),
    # établissements
    ("<span class=rdv2-eyebrow>Deux établissements</span><h2 class=rdv2-h2>Choisissez le lieu de <span>votre consultation</span></h2>",
     "<span class=rdv2-eyebrow>مؤسستان</span><h2 class=rdv2-h2>اختر مكان <span>استشارتك</span></h2>"),
    ("<p class=rdv2-lede>Le Dr Bentahila vous reçoit du <strong>lundi au vendredi</strong>, de 9 h à 17 h, sur rendez-vous. Choisissez "
     "l'établissement le plus proche de chez vous — l'équipe est joignable au même numéro pour les deux sites.</p>",
     "<p class=rdv2-lede>تستقبلك الدكتورة بنتهيلة من <strong>الاثنين إلى الجمعة</strong>، من 9 صباحًا إلى 5 مساءً، بموعد مسبق. اختر المؤسسة "
     "الأقرب إلى سكنك، ويمكن الاتصال بالفريق على الرقم نفسه للمؤسستين.</p>"),
    (" Réponse rapide WhatsApp</span>", " ردّ سريع عبر واتساب</span>"),
    (" Confidentialité garantie</span>", " سرية مضمونة</span>"),
    (" Approche humaine</span>", " مقاربة إنسانية</span>"),
    ("<div class=rdv2-card-tag>Casablanca · Hay Hassani</div><h3 class=rdv2-card-n>Hôpital Universitaire International "
     "Cheikh Khalifa Ibn Zaid</h3>",
     "<div class=rdv2-card-tag>الدار البيضاء · الحي الحسني</div><h3 class=rdv2-card-n>المستشفى الجامعي الدولي الشيخ "
     "خليفة بن زايد</h3>"),
    ("<p class=rdv2-card-hint>Consultations, radiothérapie et traitements médicaux du cancer, à Hay Hassani.</p>",
     "<p class=rdv2-card-hint>الاستشارات، والعلاج بالأشعة، والعلاجات الدوائية للسرطان، بالحي الحسني.</p>"),
    ('alt="Hôpital Universitaire International Cheikh Khalifa Ibn Zaid à Casablanca, où consulte et traite le Dr Rita Bentahila"',
     'alt="المستشفى الجامعي الدولي الشيخ خليفة بن زايد بالدار البيضاء، حيث تستقبل الدكتورة غيثة بنتهيلة مرضاها وتعالجهم"'),
    ("<span>Casa Oum Rabii, Avenue Mohamed Taieb Naciri, <strong>Hay Hassani</strong></span>",
     "<span>كازا أم الربيع، شارع محمد الطيب الناصري، <strong>الحي الحسني</strong></span>"),
    ("rel=noopener target=_blank>Itinéraire Google Maps</a>", "rel=noopener target=_blank>الاتجاهات على Google Maps</a>"),
    ("<span><strong>Lun – Ven · 9 h – 17 h</strong> · Sur rendez-vous</span>",
     "<span><strong>من الاثنين إلى الجمعة، من 9 صباحًا إلى 5 مساءً</strong> · بموعد مسبق</span>"),
    (f'title="{H_HOP1}"', 'title="المستشفى الجامعي الدولي الشيخ خليفة بن زايد"'),
    ("<div class=rdv2-card-tag>Sidi Bernoussi · Casablanca</div><h3 class=rdv2-card-n>Hôpital Général de Casablanca</h3>",
     "<div class=rdv2-card-tag>سيدي البرنوصي · الدار البيضاء</div><h3 class=rdv2-card-n>المستشفى العام بالدار البيضاء</h3>"),
    ("<p class=rdv2-card-hint>Clinique pluridisciplinaire à Sidi Bernoussi : consultations, radiothérapie et traitements "
     "médicaux du cancer.</p>",
     "<p class=rdv2-card-hint>مصحة متعددة التخصصات بسيدي البرنوصي: الاستشارات، والعلاج بالأشعة، والعلاجات الدوائية "
     "للسرطان.</p>"),
    ("alt=\"Façade de l'Hôpital Général de Casablanca (HGC) à Sidi Bernoussi, où consulte et traite le Dr Rita Bentahila\"",
     "alt=\"واجهة المستشفى العام بالدار البيضاء بسيدي البرنوصي، حيث تستقبل الدكتورة غيثة بنتهيلة مرضاها وتعالجهم\""),
    ("<span>Boulevard du Maghreb Arabe, Sidi Bernoussi, Casablanca</span>",
     "<span>شارع المغرب العربي، سيدي البرنوصي، الدار البيضاء</span>"),
    ('title="Hôpital Général de Casablanca"', 'title="المستشفى العام بالدار البيضاء"'),
    # formulaire
    ("<div class=se>Demander un rappel</div><h2 class=st><span class=nw>Laissez-nous</span> un message — on revient vers "
     "vous</h2><p class=sd>Décrivez brièvement votre situation. Le secrétariat médical vous répondra rapidement pour vous "
     "proposer un créneau adapté.</p>",
     "<div class=se>اطلب أن نتصل بك</div><h2 class=st>اترك لنا رسالة وسنعاود الاتصال بك</h2><p class=sd>صف حالتك "
     "باختصار. وستجيبك الكتابة الطبية بسرعة لتقترح عليك موعدًا مناسبًا.</p>"),
    ('aria-label="Formulaire de contact Dr Bentahila"', 'aria-label="استمارة الاتصال بالدكتورة بنتهيلة"'),
    ('<input value="Nouvelle demande RDV — Dr Bentahila (FR)" name=subject type=hidden>',
     '<input value="Nouvelle demande RDV — Dr Bentahila (AR)" name=subject type=hidden>'),
    ('<input value="Site drbentahila-oncologue.ma (FR)" name=from_name type=hidden>',
     '<input value="Site drbentahila-oncologue.ma (AR)" name=from_name type=hidden>'),
    ('<input value="https://drbentahila-oncologue.ma/contact.html?envoye=1" name=redirect type=hidden>',
     '<input value="https://drbentahila-oncologue.ma/ar/contact?envoye=1" name=redirect type=hidden>'),
    ("<div class=ct-form-t>Demande de rendez-vous</div><div class=ct-form-s>Renseignez les champs ci-dessous — votre demande "
     "reste strictement confidentielle.</div>",
     "<div class=ct-form-t>طلب موعد</div><div class=ct-form-s>املأ الخانات أسفله، وسيبقى طلبك سريًا تمامًا.</div>"),
    ('<label for=ct-prenom>Prénom <span aria-hidden=true class=req>*</span></label><input placeholder="Votre prénom"',
     '<label for=ct-prenom>الاسم الشخصي <span aria-hidden=true class=req>*</span></label><input placeholder="اسمك الشخصي"'),
    ('<label for=ct-nom>Nom <span aria-hidden=true class=req>*</span></label><input placeholder="Votre nom"',
     '<label for=ct-nom>الاسم العائلي <span aria-hidden=true class=req>*</span></label><input placeholder="اسمك العائلي"'),
    ("<label for=ct-tel>Téléphone <span aria-hidden=true class=req>*</span></label>",
     "<label for=ct-tel>الهاتف <span aria-hidden=true class=req>*</span></label>"),
    ("<label for=ct-email>Email</label>", "<label for=ct-email>البريد الإلكتروني</label>"),
    ("placeholder=votre.email@exemple.com", "placeholder=exemple@gmail.com"),
    ("<label for=ct-etab>Établissement préféré</label>", "<label for=ct-etab>المؤسسة المفضّلة</label>"),
    ("<option value=Indifférent>Indifférent</option>", "<option value=Indifférent>لا يهم</option>"),
    (f'<option value="{H_HOP1}">{H_HOP1}</option>',
     f'<option value="{H_HOP1}">المستشفى الجامعي الدولي الشيخ خليفة بن زايد</option>'),
    ('<option value="Hôpital Général de Casablanca">Hôpital Général de Casablanca</option>',
     '<option value="Hôpital Général de Casablanca">المستشفى العام بالدار البيضاء</option>'),
    ("<label for=ct-motif>Motif</label>", "<label for=ct-motif>سبب الطلب</label>"),
    ('<option value="Première consultation">Première consultation</option>',
     '<option value="Première consultation">استشارة أولى</option>'),
    ('<option value="Second avis oncologique">Second avis oncologique</option>',
     '<option value="Second avis oncologique">رأي طبي ثانٍ</option>'),
    ('<option value="Suivi de traitement">Suivi de traitement</option>',
     '<option value="Suivi de traitement">متابعة العلاج</option>'),
    ("<option value=Radiothérapie>Radiothérapie</option>", "<option value=Radiothérapie>العلاج بالأشعة</option>"),
    ("<option value=Autre>Autre</option>", "<option value=Autre>سبب آخر</option>"),
    ('<label for=ct-msg>Votre message</label><textarea placeholder="Décrivez brièvement votre situation, votre disponibilité, '
     'ou toute question..."',
     '<label for=ct-msg>رسالتك</label><textarea placeholder="صف باختصار حالتك، والأوقات التي تناسبك، أو أي سؤال..."'),
    ("<span>J'accepte d'être contacté(e) au sujet de ma demande. Mes données transitent par des prestataires techniques "
     "encadrés (détails dans la <a href=\"politique-confidentialite\" style=color:var(--sky);>politique de confidentialité</a>), "
     "restent strictement confidentielles, ne sont jamais partagées avec des tiers, et peuvent être supprimées sur simple "
     "demande à <a href=mailto:secretariat.drbentahila@gmail.com style=color:var(--sky);>secretariat.drbentahila@gmail.com</a> "
     "(conforme loi 09-08 Maroc / RGPD).</span>",
     "<span>أوافق على أن يتم الاتصال بي بخصوص طلبي. تمرّ بياناتي عبر مزوّدي خدمات تقنية مؤطَّرين (التفاصيل في <a "
     "href=\"politique-confidentialite\" style=color:var(--sky);>سياسة الخصوصية</a>)، وتبقى سرية تمامًا، ولا تُشارَك أبدًا "
     "مع أي طرف آخر، ويمكن حذفها بمجرد طلب إلى <a href=mailto:secretariat.drbentahila@gmail.com "
     "style=color:var(--sky);>secretariat.drbentahila@gmail.com</a> (وفق القانون المغربي 09-08 واللائحة الأوروبية "
     "RGPD).</span>"),
    ("<span class=ct-submit-lbl>Envoyer ma demande</span>", "<span class=ct-submit-lbl>أرسل طلبي</span>"),
    ("<div class=ct-note>Réponse rapide. Pour une urgence, privilégiez le <a href=tel:+212782426808 "
     "style=color:var(--accent);font-weight:600;>téléphone</a> ou ",
     "<div class=ct-note>ردّ سريع. في حالة الاستعجال، فضّل <a href=tel:+212782426808 "
     "style=color:var(--accent);font-weight:600;>الهاتف</a> أو "),
    ("<div class=ct-success-t>Votre demande a bien été reçue</div><div class=ct-success-s>Le secrétariat du Dr Bentahila vous "
     "recontacte sous 24h ouvrées. Pour une urgence, appelez le <a href=tel:+212782426808>",
     "<div class=ct-success-t>تم استلام طلبك</div><div class=ct-success-s>ستتصل بك كتابة الدكتورة بنتهيلة خلال 24 ساعة "
     "من أيام العمل. في حالة الاستعجال، اتصل بالرقم <a href=tel:+212782426808>"),
    ("<strong>L'envoi a échoué.</strong> Merci de réessayer ou de nous contacter au <a href=tel:+212782426808>",
     "<strong>تعذّر الإرسال.</strong> يُرجى إعادة المحاولة أو الاتصال بنا على الرقم <a href=tel:+212782426808>"),
    ("</a> ou par <a href=https://wa.me/", "</a> أو عبر <a href=https://wa.me/"),
    # encadrés
    (" Joindre le secrétariat</div>", " التواصل مع الكتابة</div>"),
    ("<span><strong>Lundi au vendredi, 9 h – 17 h</strong><br>Consultation sur rendez-vous</span>",
     "<span><strong>من الاثنين إلى الجمعة، من 9 صباحًا إلى 5 مساءً</strong><br>الاستشارة بموعد مسبق</span>"),
    (" Ce que nous demandons</div>", " الوثائق المطلوبة</div>"),
    ("<span>Comptes-rendus médicaux (biopsie)</span>", "<span>التقارير الطبية (الخزعة)</span>"),
    ("<span>Imagerie : IRM, scanner, TEP-scan</span>", "<span>التصوير: الرنين المغناطيسي، السكانير، التصوير المقطعي بالإصدار البوزيتروني (PET)</span>"),
    ("<span>Bilans biologiques récents</span>", "<span>التحاليل البيولوجية الحديثة</span>"),
    # questions pratiques
    ("<div class=se>Questions pratiques</div><h2 class=st>Avant votre premier <span class=nw>rendez-vous</span></h2><p "
     "class=sd>Quelques réponses pour préparer votre consultation sereinement.</p>",
     "<div class=se>أسئلة عملية</div><h2 class=st>قبل موعدك الأول</h2><p class=sd>بعض الأجوبة لتحضير استشارتك "
     "بطمأنينة.</p>"),
    ("<summary>Comment se passe la première consultation ?</summary> <div class=ct-faq-a>Le Dr Bentahila vous reçoit en "
     "consultation dédiée pour comprendre votre situation, étudier votre dossier (biopsie, imagerie, comptes-rendus) et "
     "répondre à toutes vos questions. Une prise en charge personnalisée vous est ensuite proposée.</div>",
     "<summary>كيف تجري الاستشارة الأولى؟</summary> <div class=ct-faq-a>تستقبلك الدكتورة بنتهيلة في استشارة مخصّصة "
     "لفهم وضعيتك، ودراسة ملفك (الخزعة، التصوير، التقارير)، والإجابة عن جميع أسئلتك. ثم يُقترح عليك تكفّل شخصي.</div>"),
    ("<summary>Quels documents apporter ?</summary> <div class=ct-faq-a>Apportez vos comptes-rendus médicaux, imageries (IRM, "
     "scanner, TEP), bilans biologiques récents et tout document utile (ordonnances, courriers médicaux). Si vous n'avez pas "
     "tout, on s'organise — le plus important reste de prendre rendez-vous.</div>",
     "<summary>ما هي الوثائق التي يجب إحضارها؟</summary> <div class=ct-faq-a>أحضر تقاريرك الطبية، وفحوصات التصوير "
     "(الرنين المغناطيسي، السكانير، PET)، والتحاليل البيولوجية الحديثة، وكل وثيقة مفيدة (الوصفات، الرسائل الطبية). "
     "وإذا لم تكن لديك كل الوثائق، سنتدبّر الأمر معًا، فالأهم هو حجز الموعد.</div>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> demander un second avis ?</span></summary> <div class=ct-faq-a>Oui. "
     "Le Dr Bentahila propose des <a href=second-avis-cancer-maroc>consultations de second avis</a> pour valider ou discuter "
     "une stratégie thérapeutique. Apportez l'ensemble de vos documents médicaux.</div>",
     "<summary>هل يمكنني طلب رأي طبي ثانٍ؟</summary> <div class=ct-faq-a>نعم. تقترح الدكتورة بنتهيلة <a "
     "href=second-avis-cancer-maroc>استشارات الرأي الطبي الثاني</a> للمصادقة على خطة علاجية أو مناقشتها. أحضر جميع "
     "وثائقك الطبية.</div>"),
    ("<summary><span class=q>Je suis hors Casablanca — comment préparer mon <span class=nw>rendez-vous</span> ?</span></summary> "
     "<div class=ct-faq-a>Prenez rendez-vous par téléphone, par WhatsApp ou avec le formulaire : le secrétariat vous indique "
     "les documents à apporter. Aucun avis médical n'est donné avant la consultation, qui a lieu à Casablanca.</div>",
     "<summary>أسكن خارج الدار البيضاء: كيف أحضّر موعدي؟</summary> <div class=ct-faq-a>احجز موعدًا بالهاتف أو عبر واتساب "
     "أو من خلال الاستمارة، وستخبرك الكتابة بالوثائق التي يجب إحضارها. لا يُعطى أي رأي طبي قبل الاستشارة، التي تتم "
     "بالدار البيضاء.</div>"),
]

# Script du formulaire (après le pied de page)
T_JS = [
    ("history.replaceState({},'','contact.html')", "history.replaceState({},'','/ar/contact')"),
    ("Envoi en cours…", "جارٍ الإرسال…"),
    ("{form:'contact_fr'}", "{form:'contact_ar'}"),
]


def main():
    fr = open(f"{SLUG}.html", encoding="utf-8").read()
    i = fr.index("<section class=ct-hero>")
    j = fr.index("<footer")
    c = fr[i:j].replace("&nbsp;", " ").replace("\xa0", " ").replace(" ", " ")
    for avant, apres in T:
        if apres is None:
            continue
        c = remplacer(c, avant, apres)
    c = remplacer(c, " Écrire sur WhatsApp</a>", " راسلنا على واتساب</a>")
    c = remplacer(c, " Email</a>", " البريد الإلكتروني</a>")
    c = remplacer(c, "class=\"rdv2-btn rdv2-btn-call\" href=tel:+212782426808>Appeler</a>",
                  "class=\"rdv2-btn rdv2-btn-call\" href=tel:+212782426808>اتصال</a>")
    c = communs(c)
    c = remplacer(c, "<a class=\"ctq ctq-call\" href=tel:+212782426808>", "<a class=\"ctq ctq-call\" dir=ltr href=tel:+212782426808>")
    c = chemins_absolus(c)
    controle(c, permis=("secretariat.drbentahila@gmail.com", "Google Maps"))
    c = "<main id=contenu>" + c + "</main>"
    pied = fr[j:]
    for avant, apres in T_JS:
        pied = remplacer(pied, avant, apres)
    head = entete(fr[:fr.index("<body")], SLUG, TITRE, DESCRIPTION, DATE,
                  image_alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء",
                  noeuds={"BreadcrumbList": fil_ariane(["الرئيسية", "الاتصال وحجز موعد"])})
    out = head + fr[fr.index("<body"):i] + c + pied
    open(f"ar/{SLUG}.html", "w", encoding="utf-8").write(out)
    print(f"ar/{SLUG}.html écrit")


if __name__ == "__main__":
    main()
