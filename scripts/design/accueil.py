#!/usr/bin/env python3
"""Reconstruit le corps de la page d'accueil avec le nouveau design.

Usage : python3 scripts/design/accueil.py SOURCE.html index.html
SOURCE est la version actuelle de index.html (avant design). Le <head>, le menu,
le tiroir mobile et le pied de page viennent de SOURCE ; le contenu est réécrit.
Titre, méta description, canonical et H1 restent identiques (contrôlé).
"""
import html
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from appliquer_design import traiter_head, traiter_commun, SVG_CAL, SVG_WA, WA  # noqa: E402

TEL = "+212782426808"
TEL_AFF = "+212 7 82 42 68 08"


def ico(d, plein=False):
    if plein:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{d}"/></svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')


I_TEL = ico('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 '
            '2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 '
            '2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2z"/>')
I_HOP = ico('<path d="M4 21V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v16M2 21h20M12 7v6M9 10h6M9 21v-4h6v4"/>')
I_CAP = ico('<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>')
I_DUO = ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_ETO = ico("M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z", plein=True)
I_DOC = ico('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>')
I_AVIS = ico('<path d="M9 11l3 3 8-8"/><path d="M20 12v6a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/>')
I_RAY = ico('<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 '
            '7 17M17 7l2.1-2.1"/>')
I_MONDE = ico('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>')
I_COEUR = ico('<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 '
              '0-7.8z"/>')
I_LIEN = ico('<path d="M5 12h14M13 6l6 6-6 6"/>')
I_PIN = ico('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')

FAQ = [
    ("Qui est le Dr Rita Bentahila ?",
     "Le Dr Rita Bentahila est oncologue-radiothérapeute à Casablanca. Docteur en médecine et spécialiste en "
     "oncologie-radiothérapie de Sorbonne Université, elle a fait son internat à l'Institut Gustave Roussy, à "
     "l'Institut Curie, à l'Hôpital Européen Georges-Pompidou, à l'Hôpital Saint-Louis, à la Pitié-Salpêtrière et au "
     "CHUV de Lausanne, puis a exercé à l'Institut Bergonié de Bordeaux. Elle réalise la radiothérapie et prescrit les "
     "traitements médicaux du cancer."),
    ("Où consulte le Dr Bentahila à Casablanca ?",
     "À l'Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani) et à l'Hôpital Général de "
     "Casablanca (Sidi Bernoussi), du lundi au vendredi, sur rendez-vous."),
    ("Quels cancers prend-elle en charge ?",
     "Les cancers de l'adulte : sein, prostate, poumon, cancers gynécologiques, ORL, digestifs et urologiques, tumeurs "
     "cérébrales, sarcomes et métastases."),
    ("Quels traitements propose-t-elle ?",
     "La radiothérapie sous toutes ses formes (externe, stéréotaxique, guidée par l'image, curiethérapie) et les "
     "traitements médicaux (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie), en lien avec votre "
     "chirurgien et vos autres médecins."),
    ("Comment prendre rendez-vous ?",
     f"Par téléphone au {TEL_AFF}, par WhatsApp au même numéro ou avec le formulaire de la page contact. Le "
     "secrétariat vous propose un créneau et vous indique les documents à apporter."),
    ("Que faut-il apporter à la première consultation ?",
     "Le compte rendu de biopsie, les examens d'imagerie avec les images (CD ou clé USB), les comptes rendus "
     "d'opération s'il y en a eu, une prise de sang récente et la liste de vos médicaments."),
    ("Le traitement est-il pris en charge ?",
     "La radiothérapie et la chimiothérapie sont prises en charge selon votre caisse (CNSS, CNOPS, FAR ou mutuelle privée), après accord préalable et sans avance de frais. La reconnaissance en ALD, à demander, réduit fortement la part restant à votre charge."),
    ("Puis-je demander un second avis ?",
     "Oui. Le Dr Bentahila relit votre dossier complet et vous dit si le traitement proposé lui paraît adapté ou s'il "
     "peut être discuté."),
    ("Je viens d'un autre pays : comment faire ?",
     "Envoyez votre dossier avant le voyage : il peut être étudié à distance pour préparer votre séjour à Casablanca."),
]
FAQ_LIENS = {
    "Puis-je demander un second avis ?": ("second-avis-cancer-maroc", "En savoir plus sur le second avis"),
    "Je viens d'un autre pays : comment faire ?": ("patients-internationaux", "Patients venant de l'étranger"),
    "Le traitement est-il pris en charge ?": ("radiotherapie-prix-maroc-casablanca", "Coût et prise en charge"),
}

AVIS = [
    ("M", "Docteur Bentahila est une oncologue d'exception, très humaine et surtout très patiente avec les personnes "
          "âgées. Mon père est entré de très bonnes mains pour son cancer de la vessie. MERCI pour votre dévouement", None),
    ("K", "Franchement une chance d'avoir un médecin de ce calibre à Casablanca ! Professionnelle, humaine et à "
          "l'écoute. Le suivi et l'équipe est impeccable. Merci pour tout", None),
    ("S", "Je ne remercierai jamais assez le Dr Rita Bentahila pour la prise en charge de mon papa. Nous étions très "
          "inquiets, mais son approche nous a immédiatement rassurés. Ayant vécu en France, j'avais une certaine "
          "exigence sur la qualité des soins et le suivi médical. J'ai été impressionnée de retrouver à Casablanca la "
          "même rigueur, le même professionnalisme et les protocoles de pointe qu'en Europe. Le Dr Bentahila est une "
          "oncologue d'une grande humanité qui prend le temps d'expliquer chaque étape du traitement. C'est une chance "
          "d'avoir une telle expertise au Maroc. Merci encore pour tout ce que vous faites pour nos parents.", None),
    ("M", "Franchement lah i3tik saha docteur Bentahila pour votre professionnalisme. C'est pas facile de trouver une "
          "oncologue aussi humaine à Casablanca. Elle m'a beaucoup aidé pour mon cancer et les séances de "
          "radiothérapie. Lah ijazik bikhir pour votre accueil et votre sourire.", None),
    ("A", "Je recommande vivement le Dr Bentahila. C'est sans doute l'une des meilleures oncologues à Casablanca. Après "
          "avoir été suivie à Paris, j'ai retrouvé ici la même rigueur scientifique alliée à une dimension humaine et "
          "une écoute rares. Le Dr explique très clairement les protocoles de radiothérapie et de soins, ce qui est "
          "très rassurant dans ce parcours difficile. Une expertise précieuse pour les patients au Maroc.", None),
    ("H", "تبارك الله على الدكتورة غيثة بنتهيلة، من أفضل أخصائيي أمراض السرطان في الدار البيضاء. تعامل إنساني راقي "
          "وشرح دقيق كيطمئن المريض. كدير تتبع ممتاز في العلاج بالأشعة (radiothérapie) في المصحة. كنصح بها أي واحد "
          "محتاج خبرة وكفاءة وحسن الإنصات.", "ar"),
]

CANCERS = [
    ("cancer-sein-casablanca", "Cancer du sein", "Chirurgie conservatrice, radiothérapie, traitements médicaux"),
    ("cancer-prostate-casablanca", "Cancer de la prostate", "Radiothérapie, curiethérapie, hormonothérapie"),
    ("cancer-poumon-casablanca", "Cancer du poumon", "Non à petites cellules · À petites cellules"),
    ("cancers-gynecologiques-casablanca", "Cancers gynécologiques", "Col de l'utérus · Endomètre · Ovaire · Vulve · Vagin"),
    ("cancers-digestifs-casablanca", "Cancers digestifs", "Côlon · Rectum · Estomac · Œsophage · Foie · Pancréas"),
    ("cancers-orl-casablanca", "Cancers ORL", "Bouche · Larynx · Pharynx · Cavum · Thyroïde"),
    ("cancers-urologiques-casablanca", "Cancers urologiques", "Vessie · Rein · Testicule"),
    ("tumeurs-cerebrales-casablanca", "Tumeurs cérébrales", "Glioblastome · Méningiome · Métastases cérébrales"),
    ("metastases-casablanca", "Métastases", "Osseuses · Vertébrales · Cérébrales · Pulmonaires"),
    ("sarcome-casablanca", "Sarcomes", "Tumeurs rares des os et des tissus mous"),
]


VIGNETTES = {'cancer-sein-casablanca': 'cancer-du-sein-maroc', 'cancer-prostate-casablanca': 'cancer-de-prostate-casablanca', 'cancer-poumon-casablanca': 'cancer-poumon-casablanca', 'cancers-gynecologiques-casablanca': 'cancer-gynecologique-casablanca', 'cancers-digestifs-casablanca': 'cancer-digestif-casablanca', 'cancers-orl-casablanca': 'cancer-ORL-casablanca', 'cancers-urologiques-casablanca': 'cancers-urologiques-casablanca', 'tumeurs-cerebrales-casablanca': 'tumeur-cerebrale-casablanca', 'metastases-casablanca': 'metastase-casablanca', 'sarcome-casablanca': 'sarcome-casablanca'}


def e(t):
    return html.escape(t, quote=False)


def corps():
    wa_btn = f'<a class="btn btn-wa" href="{WA}" rel=noopener target=_blank>{SVG_WA}WhatsApp</a>'
    rdv_btn = f'<a class="btn btn-p" href=contact>{SVG_CAL}Prendre rendez-vous</a>'

    hero = f'''<section class=h-hero><div class="ds-wrap h-hero-in"><div>
<span class=eyebrow>Oncologue-radiothérapeute · Casablanca</span>
<h1 class=hero-t>Dr Rita <span class=ton>Bentahila</span> <span class=h1-role>Oncologue et Radiothérapeute à Casablanca</span></h1>
<p class=h-promesse>Prise en charge de tous les cancers solides : <strong>sein</strong>, <strong>prostate</strong>, <strong>poumon</strong>, <strong>digestifs</strong>, <strong>gynécologiques</strong>, <strong>ORL</strong>, <strong>urologiques</strong>, <strong>tumeurs cérébrales</strong> et <strong>métastases</strong> — à l'<strong>Hôpital Cheikh Khalifa</strong> et à l'<strong>Hôpital Général de Casablanca</strong> (Sidi Bernoussi).</p>
<div class=btns>{rdv_btn}{wa_btn}<a class=h-tel href=tel:{TEL}>{I_TEL}{TEL_AFF}</a></div>
<p class=h-second>Déjà un diagnostic ? <a href=second-avis-cancer-maroc>Demander un second avis</a></p>
<ul class=h-preuves>
<li>{I_HOP}Hôpital Cheikh Khalifa et Hôpital Général de Casablanca</li>
<li>{I_CAP}Formée à Paris : Sorbonne, Institut Curie, Gustave Roussy</li>
<li>{I_ETO}Avis patients : 5,0 sur Google</li>
</ul></div>
<figure class=h-portrait><picture><source type=image/webp srcset="dr-rita-bentahila-portrait-480.webp 480w, dr-rita-bentahila-portrait.webp 960w" sizes="(min-width:961px) 470px, 90vw"><img src=dr-rita-bentahila-portrait.jpg alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca" width=960 height=1200 fetchpriority=high decoding=async></picture>
<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute</span></figcaption></figure>
</div></section>'''

    situations = [
        ("contact", I_DOC, "On vient de vous annoncer un cancer",
         "Vous avez un compte rendu de biopsie et beaucoup de questions. Une consultation pour comprendre votre maladie "
         "et les traitements possibles.", "Prendre rendez-vous"),
        ("second-avis-cancer-maroc", I_AVIS, "Vous souhaitez un second avis",
         "Un traitement vous a été proposé et vous voulez être sûr qu'il est le bon. Le Dr Bentahila relit votre "
         "dossier complet.", "Demander un second avis"),
        ("radiotherapie-cancer-casablanca", I_RAY, "On vous a prescrit une radiothérapie",
         "Le déroulement des séances, les effets à attendre, la prise en charge : ce qu'il faut savoir avant de "
         "commencer.", "Comprendre la radiothérapie"),
        ("patients-internationaux", I_MONDE, "Vous venez d'un autre pays",
         "Patients d'Afrique et d'ailleurs : votre dossier peut être étudié avant le voyage pour préparer votre séjour "
         "à Casablanca.", "Préparer votre venue"),
    ]
    sit = "".join(f'<a class=situ href={h}><span class=situ-ico>{i}</span><h3>{t}</h3><p>{d}</p>'
                  f'<span class=lien>{l} →</span></a>' for h, i, t, d, l in situations)
    sec_situ = f'''<section class=sec><div class=ds-wrap><div class=sec-tete><span class=eyebrow>Par où commencer</span>
<h2>Vous êtes dans l'une de ces situations ?</h2></div><div class=g4>{sit}</div>
<p class=sec-pied>Un symptôme vous inquiète ? <a href=quand-consulter-oncologue-casablanca>Quand consulter un oncologue</a></p></div></section>'''

    etapes = [
        ("Vous prenez contact", "Par téléphone, WhatsApp ou formulaire. Le secrétariat vous propose un rendez-vous et "
                                "vous dit quoi apporter."),
        ("Vous rassemblez votre dossier", "Biopsie, imageries, comptes rendus, prise de sang. S'il manque un document, "
                                          "on s'organise."),
        ("La consultation", "Le Dr Bentahila étudie votre dossier, vous examine et vous explique avec des mots simples "
                            "les traitements possibles. Vous repartez avec un plan clair."),
        ("Le traitement et le suivi", "Radiothérapie et traitements médicaux sont organisés à Casablanca, en lien avec "
                                      "votre chirurgien et votre médecin traitant. Les demandes d'accord préalable et d'ALD sont "
                                      "préparées avec vous."),
    ]
    et = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in etapes)
    sec_etapes = f'''<section class="sec sec-nuit"><div class=ds-wrap><div class=sec-tete-ligne><div class=sec-tete><span class="eyebrow eyebrow-clair">Votre première consultation</span>
<h2>Comment se passe votre prise en charge</h2></div>{rdv_btn.replace("btn btn-p", "btn btn-blanc")}</div>
<ol class="etapes g4">{et}</ol></div></section>'''

    pourquoi = f'''<section class="sec sec-blanc"><div class="ds-wrap pq">
<figure class=pq-photo><picture><source srcset=dr-bentahila-dosimetrie.webp type=image/webp><img src=dr-bentahila-dosimetrie.jpg alt="Le Dr Rita Bentahila valide le plan de traitement d'une radiothérapie (dosimétrie)" width=893 height=1200 loading=lazy decoding=async></picture>
<figcaption>Validation d'un plan de radiothérapie : chaque traitement est calculé et vérifié avant la première séance.</figcaption></figure>
<div><span class=eyebrow>Votre accompagnement</span><h2>Vous n'êtes pas seul face à la maladie.</h2>
<blockquote class=citation><p>« Quand on vous annonce un cancer, le plus important est de <strong>savoir que vous êtes soutenu et écouté</strong>. Je prends le temps de vous expliquer chaque étape, et chaque décision est prise <strong>avec vous</strong>. »</p><span class=cit-sign>Dr Rita Bentahila · Oncologue Radiothérapeute</span></blockquote>
<ul class=faits>
<li><span class=n>{I_CAP}</span><div><h3>Une expertise scientifique internationale</h3><p>Une pratique médicale fondée sur les recommandations des sociétés savantes internationales (ESMO, ESTRO, NCCN).</p></div></li>
<li><span class=n>{I_DUO}</span><div><h3>Un interlocuteur unique pour coordonner vos soins</h3><p>Qu'il s'agisse de traitements médicaux (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie) ou de radiothérapie de précision, vous gardez <strong>un repère fixe</strong> qui centralise et supervise l'ensemble de votre parcours.</p></div></li>
<li><span class=n>{I_COEUR}</span><div><h3>Du temps pour vous, à chaque consultation</h3><p>Parce que l'angoisse naît de l'inconnu, nous prenons le temps nécessaire pour traduire le jargon médical en mots simples, analyser vos examens et répondre à <strong>toutes vos questions</strong>, sans jamais presser la consultation.</p></div></li>
</ul>
<p class=formations-t>Diplômée de la Sorbonne, formée aux Hôpitaux de Paris, à l'Institut Gustave Roussy, l'Institut Curie, l'Hôpital Européen Georges-Pompidou, l'Hôpital de la Pitié-Salpêtrière, le CHUV Lausanne et l'Institut Bergonié</p>
<div class=formations><span>Sorbonne Université</span><span>Institut Curie</span><span>Gustave Roussy</span><span>AP-HP</span><span>Institut Bergonié</span><span>CHUV Lausanne</span><span>Hôpital Saint-Louis</span></div>
<p class=pq-lien><a class=btn-lien href=a-propos-casablanca>Voir le parcours du Dr Bentahila</a></p>
</div></div></section>'''

    ks = "".join(f'<a class="k k-photo" href={h}><span class=k-img><picture><source srcset={VIGNETTES[h]}.webp '
                 f'type=image/webp><img src={VIGNETTES[h]}.jpg alt="" width=320 height=200 loading=lazy '
                 f'decoding=async></picture></span><b>{t}</b><small>{d}</small><span class=k-fl aria-hidden=true>'
                 f'{I_LIEN}</span></a>' for h, t, d in CANCERS)
    sec_cancers = f'''<section class=sec><div class=ds-wrap><div class=sec-tete-ligne><div class=sec-tete><span class=eyebrow>Cancers traités</span>
<h2>Cancers pris en charge</h2><p>Choisissez votre cancer pour découvrir les examens, les traitements et le déroulement de la prise en charge.</p></div>
<a class="btn btn-o" href=cancers-casablanca>Voir tous les cancers</a></div><div class=k-grid>{ks}</div></div></section>'''

    trt = [
        ("radiotherapie-cancer-casablanca", "Radiothérapie",
         "Radiothérapie externe, stéréotaxique, guidée par l'image, curiethérapie : un traitement local précis et "
         "indolore."),
        ("traitements-medicaux-cancer-casablanca", "Traitements médicaux",
         "Chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie : ils agissent dans tout le corps."),
        ("second-avis-cancer-maroc", "Second avis oncologique",
         "Confirmation ou ajustement de votre plan de traitement par un oncologue-radiothérapeute."),
    ]
    tl = "".join(f'<a class=trt href={h}><div><b>{t}</b><p>{d}</p></div><span aria-hidden=true>{I_LIEN}</span></a>'
                 for h, t, d in trt)
    sec_trt = f'''<section class="sec sec-blanc"><div class="ds-wrap trt-in">
<div><span class=eyebrow>Traitements</span><h2>Quel traitement pour votre situation ?</h2>
<p class=trt-intro>Deux grandes familles de traitements, souvent associées. Le choix est fait <strong>avec vous</strong>, selon votre cas.</p>
<div class=trt-liste>{tl}</div><p class=pq-lien><a class=btn-lien href=traitements-cancer-casablanca>Voir tous les traitements en détail</a></p></div>
<figure class=trt-photo><picture><source type=image/webp srcset="dr-bentahila-curietherapie-bloc-720.webp 720w, dr-bentahila-curietherapie-bloc.webp 1200w" sizes="(min-width:961px) 560px, 100vw"><img src=dr-bentahila-curietherapie-bloc.jpg alt="Le Dr Rita Bentahila réalise une curiethérapie au bloc opératoire, à Casablanca" width=1200 height=896 loading=lazy decoding=async></picture>
<figcaption>Curiethérapie au bloc opératoire : le traitement est guidé en direct par l'échographie.</figcaption></figure>
</div></section>'''

    av = ""
    for ini, txt, lang in AVIS:
        attrs = ' dir=rtl lang=ar' if lang else ""
        av += (f'<figure class=avis><span class=etoiles aria-label="5 étoiles sur 5">★★★★★</span>'
               f'<blockquote{attrs}>{e(txt)}</blockquote><figcaption><span class=ini aria-hidden=true>{ini}</span>'
               f'Avis Google</figcaption></figure>')
    sec_avis = f'''<section class=sec id=temoignages><div class=ds-wrap><div class=sec-tete-ligne><div class=sec-tete><span class=eyebrow>Avis patients</span>
<h2>Ce que disent les patients sur Google</h2></div><div class=avis-tete><span class=avis-note>5,0</span><span><span class=etoiles aria-label="Note de 5 sur 5">★★★★★</span><br><small>Note moyenne sur Google</small></span></div></div>
<div class=avis-grid>{av}</div></div></section>'''

    guides = [
        ("symptomes-cancer-sein-casablanca", "Cancer du sein", "Symptômes du cancer du sein : les signes à ne pas ignorer"),
        ("quand-consulter-oncologue-casablanca", "Consultation", "Quand consulter un oncologue ?"),
        ("effets-secondaires-radiotherapie-casablanca", "Effets secondaires",
         "Effets secondaires de la radiothérapie : à quoi s'attendre"),
        ("radiotherapie-prix-maroc-casablanca", "Prise en charge", "Coût de la radiothérapie : CNSS, CNOPS et mutuelles"),
    ]
    gl = "".join(f'<a class=guide href={h}><small>{c}</small><b>{t}</b></a>' for h, c, t in guides)
    sec_guides = f'''<section class="sec sec-blanc"><div class=ds-wrap><div class=sec-tete-ligne><div class=sec-tete><span class=eyebrow>Guides patients</span>
<h2>L'essentiel à savoir avant votre consultation</h2><p>Les réponses claires aux questions les plus fréquentes.</p></div>
<a class="btn btn-o" href=articles-cancer-casablanca>Voir tous les guides patients</a></div><div class=guides>{gl}</div></div></section>'''

    lieux = f'''<section class=sec id=contact><div class=ds-wrap><div class=sec-tete><span class=eyebrow>Lieux de consultation</span>
<h2>Deux établissements à Casablanca</h2><p>Consultations du <strong>lundi au vendredi</strong>, sur rendez-vous. Un seul numéro pour les deux sites : <a href=tel:{TEL}>{TEL_AFF}</a>.</p></div>
<div class=lieux>
<article class=lieu><picture><source srcset=hopital-cheikh-khalifa-casablanca.webp type=image/webp><img src=hopital-cheikh-khalifa-casablanca.jpg alt="Hôpital Universitaire International Cheikh Khalifa Ibn Zaid à Casablanca, où consulte et traite le Dr Rita Bentahila" width=1000 height=500 loading=lazy decoding=async></picture>
<div class=lieu-c><span class=eyebrow>Hay Hassani</span><h3>Hôpital Universitaire International Cheikh Khalifa Ibn Zaid</h3><p>Consultations, radiothérapie et traitements médicaux du cancer.</p><p class=adr>{I_PIN}Bd Mohamed Taïeb Naciri, Hay Hassani, Casablanca</p>
<div class=btns><a class="btn btn-p" href=contact>Prendre rendez-vous</a><a class="btn btn-o" href=https://maps.app.goo.gl/g7M7EaVAkp2cmW3i7 rel=noopener target=_blank>Itinéraire</a></div></div></article>
<article class=lieu><picture><source srcset=hopital-general-casablanca-sidi-bernoussi.webp type=image/webp><img src=hopital-general-casablanca-sidi-bernoussi.jpg alt="Façade de l'Hôpital Général de Casablanca (HGC) à Sidi Bernoussi, où consulte et traite le Dr Rita Bentahila" width=1000 height=500 loading=lazy decoding=async></picture>
<div class=lieu-c><span class=eyebrow>Sidi Bernoussi</span><h3>Hôpital Général de Casablanca</h3><p>Consultations, radiothérapie et traitements médicaux du cancer.</p><p class=adr>{I_PIN}Boulevard du Maghreb Arabe, Sidi Bernoussi, Casablanca</p>
<div class=btns><a class="btn btn-p" href=contact>Prendre rendez-vous</a><a class="btn btn-o" href=https://maps.app.goo.gl/Lnyy2DgucrrvQGXc9 rel=noopener target=_blank>Itinéraire</a></div></div></article>
</div></div></section>'''

    fq = ""
    for k, (q, a) in enumerate(FAQ):
        lien = FAQ_LIENS.get(q)
        plus = f' <a href={lien[0]}>{lien[1]}</a>' if lien else ""
        fq += (f'<details class=acc-it{" open" if k == 0 else ""}><summary>{e(q)}</summary>'
               f'<div class=acc-body><p>{e(a)}{plus}</p></div></details>')
    sec_faq = f'''<section class="sec sec-blanc" id=faq><div class="ds-wrap faq-h"><div class=sec-tete><span class=eyebrow>Questions fréquentes</span>
<h2>Vos questions avant de prendre rendez-vous</h2></div><div class=acc-list>{fq}</div>
<p class=sec-pied><a href=faq-casablanca>Toutes les questions fréquentes</a></p></div></section>'''

    bande = f'''<section class=sec><div class=ds-wrap><div class=bande><div><h2>Parlons de votre dossier</h2>
<p>Le secrétariat vous répond du lundi au vendredi et vous propose un rendez-vous à Casablanca.</p></div>
<div class=btns>{rdv_btn.replace("btn btn-p", "btn btn-blanc")}{wa_btn}</div></div></div></section>'''

    return ("<main id=contenu class=accueil>" + hero + sec_situ + sec_etapes + pourquoi + sec_cancers + sec_trt
            + sec_avis + sec_guides + lieux + sec_faq + bande + "</main>")


def jsonld(body_json):
    """Met à jour la FAQ du JSON-LD (identique à la FAQ visible) et retire la note agrégée avec un nombre d'avis."""
    def maj(m):
        d = json.loads(m.group(2))

        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "FAQPage":
                    x["mainEntity"] = [{"@type": "Question", "name": q,
                                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]
                x.pop("aggregateRating", None)
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return re.sub(r'(<script[^>]*type=application/ld\+json[^>]*>)(.*?)</script>', maj, body_json, flags=re.S)


def construire(src, dst):
    s = open(src, encoding="utf-8").read()
    b = s.index("<body")
    head = traiter_head(s[:b])
    corps_debut = s.index(">", b) + 1
    shell = s.index("<div id=fr-shell>")
    jsons = jsonld(s[corps_debut:shell])
    fin_shell = s.index("<div id=fr-site>")
    entete = traiter_commun(s[shell:fin_shell])
    f0, f1 = s.index("<footer"), s.index("</footer>") + len("</footer>")
    pied = traiter_commun(s[f0:f1])
    fab = (f'<a aria-label="Contacter le Dr Bentahila sur WhatsApp" href="{WA}" class=wa-fab rel=noopener '
           f'target=_blank>{SVG_WA}</a>')
    n = head + s[b:corps_debut] + jsons + entete + corps() + pied + fab + "</body></html>"
    # contrôles : titre, description, canonical, H1 inchangés
    for motif in [r"<title>.*?</title>", r'<meta content="[^"]*" name=description>', r'<link rel="canonical"[^>]*>']:
        assert re.search(motif, s).group(0) == re.search(motif, n).group(0), motif
    # le tiret avant « Oncologue » a été retiré à la demande du client (nov. 2026) : comparaison sans tiret
    h1 = lambda x: " ".join(re.sub(r"<[^>]+>|—", " ", re.search(r"<h1[^>]*>(.*?)</h1>", x, re.S).group(1)).split())
    assert h1(s) == h1(n), (h1(s), h1(n))
    open(dst, "w", encoding="utf-8").write(n)
    print("ok", dst)


if __name__ == "__main__":
    construire(sys.argv[1], sys.argv[2])
