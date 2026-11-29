# Plan de refonte du contenu — drbentahila-oncologue.ma

*Préparé le 28 novembre 2026. Ce document sert de feuille de route : rien n'est encore modifié sur le site.*

---

## 1. Ce qu'on a constaté

| Constat | Chiffre |
|---|---|
| Pages en français | **101** |
| Pages en arabe (`/ar/`) | **91**, reliées depuis 100 pages FR (menu + bouton « العربية » + balises hreflang) et présentes dans le sitemap |
| Longueur moyenne d'une page | **~2 200 mots** (jusqu'à 3 700) : c'est l'équivalent de 8 à 10 pages A4 |
| Pages « pathologie » construites sur le même gabarit | **48 pages de 14 à 15 sections**, presque toujours dans le même ordre |
| Blocs répétés à l'identique sur presque chaque page | « Le rôle de l'oncologue-radiothérapeute », « Votre parcours en 4 étapes », « Ce que la consultation permet de décider », « Informations pratiques », cas cliniques |
| Phrases abîmées par un ancien remplacement automatique | **34 répétitions repérées** sur 18 pages, par ex. *« chimiothérapie adjuvante par chimiothérapie ou chimiothérapie »*, *« immunothérapie (immunothérapie) »*. Les noms de protocoles d'origine (FOLFOX, etc.) ont été remplacés par le mot générique, d'où des phrases qui ne veulent plus rien dire |

**Pourquoi la Dr Bentahila trouve les pages « trop pleines et incompréhensibles » :**
1. Trop de sections : le patient ne sait pas où trouver sa réponse.
2. La même information apparaît 3 ou 4 fois sur une page (résumé, puis « En résumé », puis « Ce que la consultation permet », puis la FAQ).
3. Le vocabulaire technique arrive trop tôt (RAS, BRAF, MSI, pTNM dès le début).
4. Les phrases cassées décrites ci-dessus.

---

## 2. Ce qu'on ne touche pas (protection du référencement Google)

Ces éléments sont la base du positionnement actuel. **La refonte les garde tels quels, ou les améliore sans les supprimer :**

| Élément | Règle |
|---|---|
| **Adresses des pages (URL)** | Aucune ne change. Si une page est fusionnée avec une autre, redirection 301 obligatoire. |
| **Balise `<title>` et H1** | On garde le mot-clé principal + « Casablanca ». On peut raccourcir la formulation. |
| **Méta-description** | On la réécrit seulement si elle est plus claire (moins de 155 caractères). |
| **Données structurées (JSON-LD)** | On les garde : MedicalWebPage, Physician, FAQPage, BreadcrumbList. On les **met à jour** pour qu'elles correspondent au texte visible (Google pénalise un écart). |
| **Signaux YMYL / E-E-A-T** (santé = sujet sensible pour Google) | Sur chaque page : auteur nommé (Dr Rita Bentahila, oncologue-radiothérapeute), **date de mise à jour réelle**, mention « relu par », sources scientifiques (ESMO, NCCN, INCa, HAS…), lien vers la page « À propos ». |
| **Maillage interne** | Chaque page garde ses liens vers le hub parent et 3 à 5 pages sœurs. |
| **Déontologie** | Pas de superlatifs, pas de promesses de résultat, pas de comparaison avec d'autres médecins (règles déjà appliquées en mai 2026, voir CHANGELOG). |

> **Moins de mots, est-ce que ça fait perdre des positions ?** Non, si le sujet reste entièrement couvert. Google évalue si la page répond à la question, pas sa longueur. Une page de 1 500 mots claire bat une page de 3 000 mots redondante. On mesure quand même : relevé Search Console avant la refonte, puis 4 et 8 semaines après chaque vague.

---

## 3. Retrait des pages arabes

**Objectif :** l'arabe disparaît du site et du menu, **sans créer d'erreurs 404 ni perdre le « jus » SEO** que ces pages ont accumulé.

| Étape | Action |
|---|---|
| 1 | Retirer le bouton « العربية » du menu (desktop + mobile) sur les 101 pages FR. |
| 2 | Retirer les balises `hreflang="ar"` (garder seulement `fr` + `x-default`). |
| 3 | Retirer les 91 URL `/ar/…` du `sitemap.xml`, puis le renvoyer à Google. |
| 4 | Ajouter dans `_redirects` une **redirection 301 de chaque page arabe vers sa page française équivalente** (`/ar/cancer-sein-casablanca` → `/cancer-sein-casablanca`), plus les anciennes adresses `/ar-…`. |
| 5 | Supprimer le dossier `ar/` et le `Allow: /ar/` du `robots.txt`. |
| 6 | Supprimer les scripts de traduction arabe devenus inutiles (`scripts/`, `_html_bak_phase2/`…). |
| 7 | Search Console : vérifier sur 2 à 4 semaines que les URL `/ar/` sortent de l'index. |

*Pourquoi rediriger plutôt que supprimer ?* Une redirection 301 transmet à la page française les liens et l'ancienneté des pages arabes. Une suppression sèche (erreur 404) les perdrait.

---

## 4. Les modèles de pages

On passe de « une page = 14 sections » à **6 gabarits courts**, chacun adapté au type de question du patient.

**Règles communes à tous les modèles :**
- **En-tête de confiance** : « Rédigé par le Dr Rita Bentahila, oncologue-radiothérapeute · Mis à jour le JJ/MM/AAAA ».
- **« L'essentiel en 30 secondes »** : un encadré de 4 à 5 puces maximum en haut de page. Le patient qui ne lit que cela a sa réponse.
- **Phrases courtes**, un terme technique expliqué à sa première apparition, puis plus jamais redéfini.
- **Un seul encart « Prendre rendez-vous »** (milieu de page) + le bouton fixe. Aujourd'hui il y en a 3 ou 4.
- **Les blocs répétés** (rôle du médecin, parcours, informations pratiques) sont remplacés par **un seul encart court standard**, identique partout, avec un lien vers « À propos » et « Contact ».
- **FAQ de 5 à 6 questions** maximum, sans reprendre ce qui est déjà dans la page.
- **Sources** : 3 à 5 références, en liste simple.

### Modèle A — Pathologie (ex. *Cancer du sein*)
Objectif : **1 400 à 1 800 mots, 7 sections** (au lieu de ~2 700 mots et 14 sections).

| # | Section | Contenu | Ce que ça remplace |
|---|---|---|---|
| — | H1 + en-tête de confiance | | |
| — | L'essentiel en 30 secondes | Est-ce grave ? Quels traitements ? Pris en charge (ALD/AMO) ? Première étape ? | « Vous venez d'apprendre… » + « En résumé » |
| 1 | Comprendre ce cancer | Ce que c'est, les types principaux, le stade expliqué simplement | « Comprendre le diagnostic » |
| 2 | Les examens et à quoi ils servent | **Tableau** : examen, à quoi il sert, délai | « Examens » + « Pourquoi le bilan prend plusieurs jours » |
| 3 | Les traitements selon la situation | Localisé / avancé / métastatique, avec liens vers les pages traitement | « Traitements disponibles » + « Pourquoi les traitements diffèrent » |
| 4 | Vos questions de tous les jours | Cheveux, travail, fertilité, hérédité… (4 à 5 réponses courtes) | « Inquiétudes fréquentes » |
| 5 | Votre prise en charge avec le Dr Bentahila | Encart standard : rôle, RCP, 2 hôpitaux, couverture AMO/CNSS/CNOPS, bouton RDV | 5 sections : rôle, parcours, consultation, infos pratiques, couverture |
| 6 | Questions fréquentes | 5 à 6 questions (balisées FAQPage) | FAQ actuelle (8 à 12 questions) |
| 7 | Sources et pages liées | | 2 sections actuelles |

Les **cas cliniques anonymisés** : à retirer ou à réduire à un seul exemple court. C'est à la Dr de décider (voir §7).

### Modèle B — Traitement / technique (ex. *Chimiothérapie, SBRT*)
Objectif : **1 500 à 2 000 mots, 7 sections.**
H1 → L'essentiel → 1. Comment ça marche → 2. Pour quels cancers → 3. Déroulement concret (avant / pendant / après, en frise) → 4. Effets secondaires et comment les gérer (tableau) → 5. Encart prise en charge → 6. FAQ → 7. Sources et pages liées.

### Modèle C — Article pratique / symptôme (ex. *Toux persistante, Prix de la radiothérapie*)
Objectif : **900 à 1 300 mots, 5 à 6 sections.**
H1 sous forme de question → **Réponse directe en 2 à 3 phrases** (c'est elle que Google reprend en extrait) → 1. Explication → 2. Quand s'inquiéter / quand consulter (encadré d'alerte) → 3. Que faire concrètement → 4. Encart prise en charge → 5. FAQ (4 à 5) → Pages liées.
Pour les pages de symptômes : un avertissement clair « ce symptôme a le plus souvent une cause bénigne » (exigence YMYL : ne pas inquiéter inutilement).

### Modèle D — Page carrefour (ex. *Cancers digestifs, Traitements*)
Objectif : **500 à 800 mots.** Introduction de 3 lignes → **grille de cartes** (une par sous-page, avec 1 phrase) → Encart prise en charge → FAQ (3 à 4).

### Modèle E — Patients venant d'ailleurs (Afrique, international, second avis)
Objectif : **1 000 à 1 400 mots.** Angle **uniquement logistique** : envoyer son dossier, délais, visa, hébergement, coûts, suivi à distance. Le contenu médical n'y est pas répété : la page renvoie vers les pages pathologie (sinon Google y voit des doublons).

### Modèle F — Pages institutionnelles
Accueil, À propos, Contact, FAQ, pages légales : refonte au cas par cas (voir tableau).

---

## 5. Plan page par page

**Vagues :** 0 = technique (arabe + phrases cassées) · 1 = pilotes, à valider par la Dr · 2 = pathologies · 3 = traitements · 4 = articles · 5 = hubs, pages Afrique, pages institutionnelles · — = rien à faire à part retirer le lien arabe.

### Modèle A — Pathologie (39 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/adenome-hypophyse-casablanca` | 2965 | 14 | 2 |  |
| 2 | `/cancer-cavite-buccale-casablanca` | 2873 | 14 | 2 |  |
| 3 | `/cancer-col-uterus-casablanca` | 2463 | 14 | 2 | 2 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 4 | `/cancer-colon-casablanca` | 2510 | 14 | 2 | 5 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 5 | `/cancer-endometre-casablanca` | 2362 | 14 | 2 |  |
| 6 | `/cancer-estomac-casablanca` | 2881 | 14 | 2 |  |
| 7 | `/cancer-foie-casablanca` | 3117 | 14 | 2 |  |
| 8 | `/cancer-larynx-casablanca` | 2927 | 14 | 2 |  |
| 9 | `/cancer-nasopharynx-casablanca` | 3012 | 14 | 2 |  |
| 10 | `/cancer-oesophage-casablanca` | 2963 | 14 | 2 |  |
| 11 | `/cancer-oropharynx-casablanca` | 2918 | 14 | 2 |  |
| 12 | `/cancer-ovaire-casablanca` | 2629 | 14 | 2 | 2 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 13 | `/cancer-pancreas-casablanca` | 3031 | 14 | 2 |  |
| 14 | `/cancer-poumon-nsclc-casablanca` | 2358 | 14 | 2 |  |
| 15 | `/cancer-poumon-sclc-casablanca` | 2544 | 14 | 2 |  |
| 16 | `/cancer-prostate-casablanca` | 2377 | 14 | 2 |  |
| 17 | `/cancer-rectum-casablanca` | 3067 | 14 | 2 | 3 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 18 | `/cancer-rein-casablanca` | 2961 | 14 | 2 |  |
| 19 | `/cancer-sein-casablanca` | 2284 | 14 | 1 (pilote) | PILOTE du modèle A |
| 20 | `/cancer-testicule-casablanca` | 3141 | 14 | 2 |  |
| 21 | `/cancer-thyroide-casablanca` | 2932 | 14 | 2 |  |
| 22 | `/cancer-vagin-casablanca` | 2435 | 14 | 2 |  |
| 23 | `/cancer-vessie-casablanca` | 3121 | 14 | 2 |  |
| 24 | `/cancer-vulve-casablanca` | 2460 | 14 | 2 |  |
| 25 | `/chondrosarcome-casablanca` | 2814 | 15 | 2 |  |
| 26 | `/craniopharyngiome-casablanca` | 3050 | 14 | 2 |  |
| 27 | `/glioblastome-casablanca` | 2491 | 14 | 2 |  |
| 28 | `/gliomes-bas-grade-casablanca` | 2884 | 14 | 2 |  |
| 29 | `/liposarcome-casablanca` | 2809 | 15 | 2 |  |
| 30 | `/meningiome-casablanca` | 2925 | 14 | 2 |  |
| 31 | `/metastases-cerebrales-casablanca` | 2951 | 14 | 2 |  |
| 32 | `/metastases-osseuses-casablanca` | 3211 | 14 | 2 |  |
| 33 | `/metastases-pulmonaires-casablanca` | 2252 | 14 | 2 |  |
| 34 | `/metastases-vertebrales-casablanca` | 3236 | 14 | 2 |  |
| 35 | `/oligometastases-casablanca` | 3027 | 14 | 2 |  |
| 36 | `/osteosarcome-casablanca` | 2834 | 15 | 2 |  |
| 37 | `/sarcome-ewing-casablanca` | 2799 | 15 | 2 |  |
| 38 | `/sarcome-uterin-casablanca` | 2779 | 15 | 2 |  |
| 39 | `/schwannome-casablanca` | 2941 | 14 | 2 |  |

### Modèle B — Traitement / technique (8 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/chimiotherapie-casablanca` | 3486 | 15 | 1 (pilote) | PILOTE du modèle B |
| 2 | `/curietherapie-casablanca` | 3450 | 15 | 3 |  |
| 3 | `/hormonotherapie-casablanca` | 3527 | 15 | 3 |  |
| 4 | `/immunotherapie-casablanca` | 3526 | 15 | 3 |  |
| 5 | `/radiotherapie-externe-casablanca` | 3637 | 15 | 3 |  |
| 6 | `/radiotherapie-igrt-casablanca` | 3276 | 15 | 3 |  |
| 7 | `/radiotherapie-stereotaxique-sbrt-casablanca` | 3426 | 15 | 3 |  |
| 8 | `/therapies-ciblees-casablanca` | 3718 | 15 | 3 |  |

### Modèle C — Article pratique / symptôme (23 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/cancer-prostate-symptomes-casablanca` | 1770 | 9 | 4 |  |
| 2 | `/depistage-cancer-sein-casablanca` | 1833 | 9 | 4 |  |
| 3 | `/douleur-thoracique-oncologue-casablanca` | 1802 | 9 | 4 |  |
| 4 | `/effets-secondaires-chimiotherapie-casablanca` | 1825 | 8 | 4 |  |
| 5 | `/effets-secondaires-radiotherapie-casablanca` | 1818 | 8 | 4 | Recoupe fatigue-radiotherapie-conseils : liens croisés clairs |
| 6 | `/essoufflement-fatigue-cancer-casablanca` | 1802 | 9 | 4 |  |
| 7 | `/fatigue-radiotherapie-conseils-casablanca` | 1999 | 10 | 4 |  |
| 8 | `/ganglion-gonfle-cancer-casablanca` | 1687 | 10 | 4 |  |
| 9 | `/perte-poids-cancer-casablanca` | 1749 | 9 | 4 |  |
| 10 | `/prevention-cancer-casablanca` | 1998 | 8 | 4 |  |
| 11 | `/prix-chimiotherapie-casablanca-maroc` | 2476 | 10 | 4 |  |
| 12 | `/quand-consulter-oncologue-casablanca` | 1776 | 9 | 4 |  |
| 13 | `/radiotherapie-alimentation-casablanca` | 2456 | 10 | 4 |  |
| 14 | `/radiotherapie-apres-chirurgie-casablanca` | 2362 | 10 | 4 |  |
| 15 | `/radiotherapie-deroulement-seance-casablanca` | 1832 | 7 | 4 |  |
| 16 | `/radiotherapie-ou-se-faire-traiter-casablanca` | 1866 | 8 | 4 |  |
| 17 | `/radiotherapie-prix-maroc-casablanca` | 1911 | 8 | 4 |  |
| 18 | `/radiotherapie-vs-chimiotherapie-casablanca` | 2265 | 10 | 4 |  |
| 19 | `/symptomes-cancer-poumon-casablanca` | 1708 | 9 | 4 |  |
| 20 | `/symptomes-cancer-sein-casablanca` | 1630 | 8 | 4 |  |
| 21 | `/toux-persistante-cancer-casablanca` | 1781 | 10 | 1 (pilote) | PILOTE du modèle C |
| 22 | `/travailler-pendant-chimiotherapie-casablanca` | 1772 | 11 | 4 |  |
| 23 | `/travailler-pendant-radiotherapie-casablanca` | 1321 | 8 | 4 | Jumelle de travailler-pendant-chimiotherapie : même gabarit |

### Modèle D — Page carrefour (hub) (13 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/articles-cancer-casablanca` | 753 | 5 | 5 |  |
| 2 | `/cancer-poumon-casablanca` | 1070 | 4 | 5 |  |
| 3 | `/cancers-casablanca` | 1138 | 12 | 5 |  |
| 4 | `/cancers-digestifs-casablanca` | 1108 | 4 | 1 (pilote) | PILOTE du modèle D |
| 5 | `/cancers-gynecologiques-casablanca` | 959 | 4 | 5 |  |
| 6 | `/cancers-orl-casablanca` | 1013 | 4 | 5 |  |
| 7 | `/cancers-urologiques-casablanca` | 1056 | 4 | 5 |  |
| 8 | `/metastases-casablanca` | 1096 | 4 | 5 |  |
| 9 | `/radiotherapie-cancer-casablanca` | 1315 | 7 | 5 | Recouvre radiotherapie-externe : clarifier (hub ≠ technique) |
| 10 | `/sarcome-casablanca` | 1133 | 4 | 5 |  |
| 11 | `/traitements-cancer-casablanca` | 637 | 6 | 5 |  |
| 12 | `/traitements-medicaux-cancer-casablanca` | 723 | 7 | 5 | Recoupe traitements-cancer : fusion possible (301) |
| 13 | `/tumeurs-cerebrales-casablanca` | 1093 | 4 | 5 |  |

### Modèle E — Patients venant d'ailleurs (Afrique / international) (10 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/cancer-prostate-radiotherapie-maroc-afrique` | 1943 | 5 | 5 | Doublon partiel avec cancer-prostate : angle « venir de l'étranger » uniquement |
| 2 | `/cancer-uterus-gynecologique-radiotherapie-maroc` | 2343 | 5 | 5 | Recouvre col/endomètre : angle Afrique uniquement ; 4 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 3 | `/cancers-digestifs-traitement-maroc-afrique` | 2199 | 5 | 5 | 6 répétitions de mots à corriger (ex. « chimiothérapie ou chimiothérapie ») |
| 4 | `/continuite-soins-cancer-maroc-afrique` | 2142 | 5 | 5 |  |
| 5 | `/patients-africains-cancer-maroc` | 2007 | 5 | 5 |  |
| 6 | `/patients-internationaux` | 469 | 1 | 5 | Très courte (469 mots), recoupe patients-africains : fusion possible (301) |
| 7 | `/radiotherapie-stereotaxique-sbrt-metastases-maroc` | 2201 | 5 | 5 | Doublon partiel avec la page SBRT : différencier ou fusionner (selon Search Console) |
| 8 | `/second-avis-cancer-maroc` | 1827 | 7 | 5 |  |
| 9 | `/traitement-cancer-maroc` | 1776 | 3 | 5 |  |
| 10 | `/traitement-cancer-sein-maroc-patientes-afrique` | 1882 | 5 | 5 | Recouvre cancer-sein : angle Afrique uniquement |

### Modèle F — Pages institutionnelles (8 pages)

| # | Page (URL inchangée) | Mots actuels | Sections H2 | Vague | Remarques |
|---|---|---|---|---|---|
| 1 | `/404` | 70 | 1 | — | Retirer le lien arabe uniquement |
| 2 | `/a-propos-casablanca` | 795 | 7 | 5 | Page E-E-A-T clé : diplômes, institutions, n° d'inscription à l'Ordre |
| 3 | `/contact` | 662 | 3 | 5 |  |
| 4 | `/faq-casablanca` | 4293 | 15 | 5 | 49 questions : regrouper par thème, sommaire cliquable |
| 5 | `/index` | 1284 | 6 | 5 | Accueil : alléger, garder avis Google + FAQ |
| 6 | `/mentions-legales` | 448 | 8 | — |  |
| 7 | `/politique-confidentialite` | 833 | 10 | — |  |
| 8 | `/politique-cookies` | 448 | 6 | — |  |
---

## 6. Déroulé et validation

| Vague | Contenu | Validation par la Dr Bentahila |
|---|---|---|
| **0 — Technique** | Retrait de l'arabe (§3) + correction des 34 phrases cassées + relevé Search Console de référence | Non (purement technique) |
| **1 — Pilotes** | 1 page par modèle : Cancer du sein (A), Chimiothérapie (B), Toux persistante (C), Cancers digestifs (D) | **Oui, indispensable** : la Dr relit et ajuste le ton. Le modèle validé devient la règle pour la suite. |
| **2 — Pathologies** | 38 pages restantes du modèle A, par familles (sein/gynéco → digestif → ORL → uro → poumon → cerveau → sarcomes → métastases) | Relecture médicale par famille (5 à 8 pages par envoi) |
| **3 — Traitements** | 7 pages B | Relecture médicale |
| **4 — Articles** | 22 pages C | Relecture médicale |
| **5 — Hubs, Afrique, institutionnel** | D, E, F + décision sur les fusions éventuelles | Relecture + arbitrage des fusions |
| **6 — Contrôle** | Search Console à 4 et 8 semaines, comparaison avec la référence, corrections | Bilan partagé |

**Règle de sécurité médicale :** chaque page réécrite est **relue et validée par la Dr Bentahila avant mise en ligne**. La date « Mis à jour le » n'est changée qu'après sa validation.

---

## 7. Décisions prises (28/11/2026)

| Sujet | Décision |
|---|---|
| Cas cliniques anonymisés | **Retirés** de toutes les pages (fait) |
| RCP / concertation / décision collégiale | **Toutes les références retirées** (fait) |
| Noms de molécules et protocoles | **Rester générique** : chimiothérapie, immunothérapie, thérapie ciblée, hormonothérapie. Le site sert à s'informer, pas à choisir son traitement (noms de molécules retirés ; reste à simplifier dans les réécritures les cibles techniques type anti-EGFR, PARP…) |
| Prix | **Prise en charge uniquement** (aucun montant n'était affiché, rien à retirer) |
| Fusion de pages | **Acceptée si elle améliore le SEO**, à décider avec les données Search Console |
| Numéro d'inscription à l'Ordre | **Ne pas l'afficher** |
| Search Console | Accès en cours de mise en place |

## 8. Avancement (branche `claude/refonte-contenu`)

- [x] Vague 0 : arabe retiré du menu (5 pages AR à fort trafic conservées et relues, les autres en 301 vers le FR), sauvegardes publiées supprimées, cas cliniques et RCP retirés, molécules génériques, emojis retirés
- [x] Vague 1 : 4 pilotes réécrits et **validés par la Dr Bentahila** (Cancer du sein, Chimiothérapie, Toux persistante, Cancers digestifs)
- [x] Lieux : Bouskoura remplacé par l'Hôpital Général de Casablanca (Sidi Bernoussi), photos des deux établissements
- [x] Avis Google retirés de toutes les pages sauf Accueil et À propos
- [x] Fusions (301 + liens + sitemap) : SBRT métastases → SBRT ; continuité des soins → patients africains ; utérus Afrique → cancers gynécologiques
- [x] Modèle A : toutes les pages pathologie
- [x] Modèle B : radiothérapie externe, IGRT, stéréotaxie, curiethérapie, hormonothérapie, immunothérapie, thérapies ciblées
- [x] Modèle C : tous les articles (dont « radiothérapie vs chimiothérapie », titre recentré sur « différence »)
- [x] Modèle D : toutes les pages carrefour (répertoires Cancers et Guides patients : textes des cartes simplifiés)
- [x] Modèle E : patients africains, patients internationaux, guide pratique, sein / prostate / digestifs depuis l'Afrique (angle logistique)
- [x] Modèle F : Accueil, À propos, Contact (retouches), FAQ (réécrite, 35 questions en 6 rubriques) ; pages légales inchangées
- [ ] **Relecture par la Dr Bentahila** des pages réécrites hors pilotes, puis mise à jour de leur date « Mis à jour en … »
- [ ] Vague 6 : contrôle Search Console (4 à 8 semaines après mise en ligne)

Outil : `scripts/refonte/build_page.py` + un fichier de contenu par page dans `scripts/refonte/contenus/`
(gabarits `_modele_a.py`, `_modele_d.py`, `_modele_e.py`). Le script se termine par `verifier_liens.py`.
