# 🔍 AUDIT HOMEPAGE — drbentahila-oncologue.ma

**Date** : 17 mai 2026
**Périmètre** : `index.html` (2 236 lignes — FR + AR sur la même page)
**Statut** : AUDIT uniquement, AUCUNE modification effectuée.

---

## 1️⃣ ARCHITECTURE ACTUELLE

### 1.1 Cartographie FR (lignes 698–1360)

| # | Section | Lignes | Contenu | Verdict |
|---|---------|------:|---------|---------|
| 1 | `#hero` | 19 | Photo + H1 + 2 CTA (RDV / En savoir plus) | ✅ structure OK, CTA à enrichir |
| 2 | `#apropos` | 28 | Bio + 6 highlights + 4 tags + 5 publications | ⚠️ dense, à alléger |
| 3 | `#pourquoi` | 20 | 3 cards (Formation, Techniques, Approche humaine) | ✅ bon |
| 4 | `#cancers` | 106 | **11 cards** (8 catégories + Glioblastome + Second avis + Prévention) | ⚠️ surcharge, Glioblastome doublon |
| 5 | `#traitements` | 70 | 7 cards | ✅ OK |
| 6 | `#faq` (#1) | 6 | Mini-FAQ 10 questions ultra-courtes | ❌ DOUBLON avec FAQ #2 |
| 7 | `#articles` | 175 | **21 cards articles** | ❌ trop sur homepage |
| 8 | `#temoignages` | 96 | GBP score 5,0 + 6 vrais avis (refait phase 16) | ✅ premium |
| 9 | `#galerie` | 17 | Embed Instagram Elfsight | ❌ chargement externe, faible conversion |
| 10 | `#contact` | 87 | 2 onglets hôpitaux + iframe Maps + form Netlify | ✅ riche mais long |
| 11 | `#faq` (#2) | 32 | 6 questions développées | ⚠️ ID dupliqué avec #6 |

**TOTAL : 663 lignes de HTML pour la section FR** + scroll très long.

### 1.2 Cartographie AR (lignes 1516–2096)

| # | Section | Présent ? | Notes |
|---|---------|:---------:|-------|
| 1 | `#ar-hero` | ✅ | |
| 2 | `#ar-about` | ✅ | |
| 3 | `#ar-pourquoi` | **❌** | **MANQUE** vs FR |
| 4 | `#ar-cancers` | ✅ | 11 cards comme FR |
| 5 | `#ar-traitements` | ✅ | 7 cards |
| 6 | `#ar-faq-mini` | **❌** | **MANQUE** (cohérent avec doublon FR) |
| 7 | `#ar-articles` | ✅ | 21 articles (identique FR) |
| 8 | `#ar-temoignages` | ✅ | refait phase 16 |
| 9 | `#ar-galerie` | **❌** | **MANQUE** (acceptable si on retire) |
| 10 | `#ar-contact` | ✅ | |
| 11 | `#ar-faq` | ✅ | |

**ASYMÉTRIE FR/AR : 11 sections FR vs 8 AR.**

### 1.3 Bugs structurels critiques

| Bug | Sévérité | Impact |
|-----|:--------:|--------|
| **2 sections avec `id="faq"`** | 🔴 critique | HTML invalide (doublon ID), `<a href="#faq">` ambigu, scroll-to-id imprévisible |
| **Glioblastome** comme card dans `#cancers` | 🟡 moyenne | Duplique "Tumeurs neurologiques", crée bruit visuel |
| **Asymétrie FR/AR** (pourquoi, faq mini) | 🟡 moyenne | UX AR moins riche, EEAT incomplet pour le public arabophone |
| **21 cards articles** sur homepage | 🟡 moyenne | Surcharge cognitive, scroll inutile, performance |
| **`<a href="#contact">` dans hero** | 🟢 faible | Le contact est tout en bas → scroll de 2000+ pixels |

---

## 2️⃣ ANALYSE CONVERSION PATIENT (test des 5 secondes)

| Question patient | Réponse visible ? | Temps de compréhension |
|------------------|:----:|------------------------|
| **Qui est le Dr Bentahila ?** | ✅ H1 hero clair | ~2 s |
| **Où consulter ?** | ✅ "Cheikh Khalifa & Bouskoura" dans hero | ~3 s |
| **Quels cancers ?** | ⚠️ section `#cancers` est à ~25 % du scroll | nécessite scroll |
| **Comment prendre RDV ?** | ⚠️ bouton "Prendre RDV" présent mais pointe vers `#contact` (tout en bas) | nécessite scroll long |
| **Comment demander un 2ᵉ avis ?** | ❌ caché parmi 11 cards de `#cancers` | difficile à trouver |

**VERDICT** : 3/5 réponses immédiates · 2/5 nécessitent du scroll · le **second avis** (offre stratégique) est invisible au-dessus du fold.

### 2.1 Boutons CTA évalués

| CTA | Localisation | Visibilité | Conversion |
|-----|-------------|:----------:|:----------:|
| **Prendre rendez-vous** hero | au-dessus du fold | ✅ | 🟢 fort |
| **En savoir plus** hero | au-dessus du fold | ✅ | 🔴 faible (générique) |
| Tél hero (sec-cta) | mid-scroll | ⚠️ | 🟢 fort |
| WhatsApp FAB | flottant | ✅ permanent | 🟢 fort |
| WhatsApp dans topbar | top | ✅ ajouté phase 15 | 🟢 fort |
| Bouton GBP "Laisser un avis" | bas | ⚠️ | 🟢 pour SEO |

**Manque** : aucun CTA "second avis" prominent · pas de bouton "WhatsApp" dans le hero principal.

---

## 3️⃣ ANALYSE SEO HOMEPAGE — À NE PAS CASSER

### 3.1 Éléments critiques (intouchables)

| Élément | Statut actuel | Risque si modifié |
|---------|---------------|-------------------|
| **H1 unique** | "Dr Rita Bentahila — Oncologue Radiothérapeute à Casablanca" | 🔴 perte ranking si modifié |
| **H2 piliers** | 10 H2 (Dr Rita, Pourquoi, Cancers, Traitements, FAQ, Articles, Témoignages, Galerie, RDV, FAQ) | 🟡 OK de réduire (FAQ ×2) mais garder l'essentiel |
| **Mots-clés locaux** | Casablanca, Bouskoura, Hôpital Cheikh Khalifa, Hôpital Mohammed VI, Maroc | 🔴 doivent rester présents densité ≥3 |
| **EEAT** | Sorbonne, Curie, Gustave Roussy, AP-HP, ESTRO, 7 publications | 🔴 ne pas trim sous 5 institutions de référence |
| **Schema.org** | 6 blocs JSON-LD valides (Physician + aggregateRating + 6 Reviews + MedicalBusiness + WebSite + 2 FAQPage + ItemList) | 🔴 ne pas casser |
| **Maillage interne** | ~105 liens internes (cancers, traitements, articles, AR↔FR) | 🟡 conserver la majorité |
| **Cocon sémantique** | Cancers → sous-types | Traitements → variantes | Symptômes → cancers | 🔴 préserver le flux |
| **FAQ SEO** | 2 schemas FAQPage (un mini, un complet) | 🟡 fusionner en 1 schema enrichi |
| **Cards images alt** | Tous avec alt SEO localisé | ✅ |
| **hreflang fr-MA / ar-MA / x-default** | Présent | ✅ |
| **canonical** | OK | ✅ |
| **Open Graph + Twitter Card** | Complets | ✅ |

### 3.2 Pages stratégiques (linkées depuis homepage — à conserver les liens)

1. `cancer-sein-casablanca.html` ★ (1er cancer Maroc)
2. `cancer-prostate-casablanca.html`
3. `second-avis-cancer-maroc.html` ★ (offre premium)
4. `radiotherapie-externe-casablanca.html`
5. `radiotherapie-stereotaxique-sbrt-casablanca.html`
6. `curietherapie-casablanca.html`
7. `chimiotherapie-casablanca.html`
8. `prevention-cancer-casablanca.html`
9. `faq-casablanca.html`
10. `a-propos-casablanca.html`

---

## 4️⃣ ANALYSE UX MOBILE + DESKTOP

### 4.1 Surcharge cognitive

```
Cards totales à parcourir sur homepage :
  Cancers      : 11 cards
  Traitements  :  7 cards
  Articles     : 21 cards
  ────────────────────────
  TOTAL        : 39 cards
+ FAQ mini     : 10 questions
+ FAQ complète :  6 questions
+ 6 témoignages Google
+ formulaire contact
+ 2 onglets hôpitaux + 2 iframes Maps
```

**Verdict** : surcharge sévère. Une homepage premium médicale = **8 sections max, ≤ 25 cards visibles, ≤ 1 FAQ**.

### 4.2 Longueur excessive

- Scroll desktop : ~7 800 px (≈ 7 écrans 1080p)
- Scroll mobile : ~14 000 px (≈ 17 écrans iPhone)
- Time-to-bottom : ~45 s de scroll continu

→ Le **contact** (objectif final) est atteint après 80 % du scroll. **Trop tard.**

### 4.3 Répétitions / duplications

- **2 sections `#faq`** (HTML invalide)
- **Glioblastome** dans `#cancers` ET dans navbar dropdown (Tumeurs neurologiques)
- **Second avis** dans `#cancers` (perdu) ET dans navbar (en haut)
- **3 mentions** "Prendre rendez-vous" (hero, sec-cta milieu, contact) → bon pour conversion mais le 2ᵉ est faible (sec-cta après pourquoi)
- **Liens Cheikh Khalifa** apparaissent 7× dans le HTML

### 4.4 Hiérarchie visuelle

Actuelle :
```
HERO (fort)
↓ scroll
À propos (dense — bio + 6 highlights + 5 publications)
↓ scroll
Pourquoi (3 cards — bon)
↓ scroll
Cancers (11 cards — diluant)
↓ scroll
Traitements (7 cards)
↓ scroll
FAQ mini (faible signal)
↓ scroll
Articles (21 cards — surcharge !)
↓ scroll
Témoignages (premium, bien)
↓ scroll
Galerie IG (chargement externe, faible)
↓ scroll
Contact (87 lignes)
↓ scroll
FAQ complète (doublon !)
↓
Footer
```

**Problème** : l'attention décroît sur les 21 cards articles, puis remonte sur témoignages, puis re-déraille sur Instagram. Pas linéaire.

### 4.5 Sections faibles conversion

| Section | Score conversion | Pourquoi |
|---------|:----------------:|----------|
| Hero | 9/10 | CTA visible, image forte |
| À propos | 7/10 | EEAT mais dense |
| Pourquoi consulter | 8/10 | 3 piliers clairs |
| Cancers | 6/10 | Trop de cards, second-avis noyé |
| Traitements | 7/10 | Bon |
| FAQ mini | 3/10 | Doublon, contenu très basique |
| **Articles** | **4/10** | **21 cards = bruit** |
| Témoignages | 9/10 | Refait phase 16, premium |
| **Galerie IG** | **2/10** | **Embed externe, scroll mort** |
| Contact | 7/10 | Long mais utile |
| FAQ complète | 7/10 | Bon mais ID dupliqué |

---

## 5️⃣ BENCHMARK IMPLICITE — Homepage médicale premium

### 5.1 Standards observés (Gustave Roussy, Institut Curie, Cleveland Clinic, Memorial Sloan-Kettering)

| Critère | Standard premium | drbentahila actuel | Écart |
|---------|------------------|---------------------|------:|
| Sections sur homepage | 6–8 | 11 (FR) / 8 (AR) | +3 |
| Cards visibles totales | 15–25 | 39 | +14 |
| Hero CTA prominents | 1–2 forts | 2 (RDV + En savoir plus) | OK |
| Témoignages position | mid-scroll (~40%) | bas (~75%) | trop bas |
| FAQ | 1 section (5–8 questions) | 2 sections | doublon |
| Articles sur homepage | 3–6 highlights | 21 cards | trop |
| Galerie IG | absente ou footer | section dédiée | inutile |
| Parcours patient | obligatoire (4 étapes) | absent | manque |
| Bandeau confiance (5★ Google, awards) | au-dessus du fold | absent | manque |
| CTA second avis dédié | bouton premium | noyé dans cards | manque |
| Footer | dense mais structuré | dense (4 cols ft-grid) | OK |
| Vidéo / animation hero | parfois | image statique | OK pour médecine sobre |

### 5.2 Best-practices manquants

1. ❌ Pas de **strip de confiance** sous le hero (Google 5★ · X patients · 7 publications · ESTRO member)
2. ❌ Pas de **bloc "Votre parcours en 4 étapes"** (Consultation → RCP → Traitement → Suivi)
3. ❌ Pas de **bloc dédié second avis** avec CTA premium (offre stratégique invisible)
4. ❌ Pas de **proof social rapide** au-dessus du fold (témoignages descendent trop bas)
5. ❌ Pas de **vidéo de présentation** Dr Bentahila (optionnel, mais standard premium)

---

## 🎯 PLAN D'ACTION HOMEPAGE — détaillé

### 🟥 SECTIONS À SUPPRIMER (3)

| # | Section | Raison | Impact SEO |
|---|---------|--------|-----------|
| S1 | **FAQ #1 mini** (lignes 948–953) | Doublon HTML `id="faq"` invalide, contenu trivial déjà couvert par FAQ #2 | nul (FAQ #2 conserve le schema) |
| S2 | **Galerie Instagram** (1225–1241) + `#ar-galerie` (absent) | Embed Elfsight externe + lourd · 0 conversion · 2/10 score | nul (lien IG conservé dans topbar + footer) |
| S3 | **Card Glioblastome** dans `#cancers` (1 card sur 11) | Doublon avec "Tumeurs neurologiques" (qui contient déjà glioblastome en sous-type) | nul (la page reste accessible via dropdown navbar + `tumeurs-cerebrales`) |

### 🟧 SECTIONS À SIMPLIFIER (5)

| # | Section | Action | Avant | Après |
|---|---------|--------|------:|------:|
| Si1 | **Articles** | Garder 6 articles "phares" + lien "Voir tous les articles →" | 21 cards | 6 cards |
| Si2 | **Cancers** | Retirer Glioblastome + sortir Second avis et Prévention dans blocs CTA dédiés | 11 cards | 8 cards (catégories pures) |
| Si3 | **À propos** | Trim publications (5 → 3 phares) + alléger les 6 highlights (garder 4) | 28 lignes | ~20 lignes |
| Si4 | **Pourquoi consulter** | Réduire les listes (6 items → 5 items max chacune) | 3 cards × 6 items | 3 cards × 5 items |
| Si5 | **FAQ #2** | Garder, réduire à 5 questions, supprimer doublons avec FAQ mini | 6 questions | 5 questions |

### 🟦 SECTIONS À DÉPLACER (3)

| # | Section | Position actuelle | Position cible |
|---|---------|-------------------|----------------|
| D1 | **Témoignages GBP** | après articles (~75% scroll) | **mid-scroll** (~45% — après Pourquoi consulter) — proof social rapide |
| D2 | **CTA Second avis** | noyé dans `#cancers` card | **bloc dédié** entre Hero et À propos (très haut, premium) |
| D3 | **Contact** | tout en bas | conserver mais ajouter **CTA rapide en haut** "📞 Prendre RDV" sticky ou hero |

### 🟩 SECTIONS À GARDER (intactes ou quasi)

| # | Section | Raison |
|---|---------|--------|
| G1 | **Hero** | Structure SEO + H1 critique · juste enrichir CTA avec WhatsApp |
| G2 | **À propos** (allégé) | EEAT crucial : Sorbonne, Curie, Gustave Roussy, AP-HP, ESTRO, publications |
| G3 | **Pourquoi consulter** | 3 piliers UX clairs |
| G4 | **Cancers** (épuré) | Pilier SEO maillage interne |
| G5 | **Traitements** | 7 cards = bon |
| G6 | **Témoignages GBP** | Refait phase 16, premium |
| G7 | **Contact** | Détails hôpitaux + form Netlify (fonctionnel) |
| G8 | **FAQ #2** | Schema FAQPage SEO crucial |
| G9 | **Footer** | Maillage interne ft-grid OK |

### 🟪 SECTIONS À AJOUTER (4)

| # | Nouvelle section | Position | Bénéfice |
|---|------------------|----------|----------|
| A1 | **Strip de confiance** (5,0★ Google · 9 avis · Cheikh Khalifa · Bouskoura · ESTRO · 7+ publications) | sous le hero, fin pleine largeur | Proof immédiat au-dessus du fold |
| A2 | **Bloc CTA Second avis** dédié | entre hero et apropos | Mise en avant offre premium · conversion forte |
| A3 | **Parcours patient en 4 étapes** (Consultation → RCP → Traitement → Suivi) | entre Pourquoi consulter et Cancers | Rassurance · différenciateur premium |
| A4 | **Sections AR manquantes** : `#ar-pourquoi` + `#ar-parcours` + `#ar-second-avis-cta` + `#ar-strip-confiance` | symétrie FR/AR | Parité UX/SEO arabophone |

---

## 🧭 ORDRE FINAL CIBLE PROPOSÉ

### Version FR
```
1.  HERO                               [garder + WhatsApp CTA]
2.  STRIP DE CONFIANCE                 [NOUVEAU]
3.  CTA SECOND AVIS                    [NOUVEAU bloc premium]
4.  À PROPOS                           [alléger]
5.  POURQUOI CONSULTER                 [alléger listes]
6.  PARCOURS PATIENT 4 ÉTAPES          [NOUVEAU]
7.  CANCERS PRIS EN CHARGE             [11 → 8 cards, retirer Glioblastome]
8.  TRAITEMENTS                        [garder 7]
9.  TÉMOIGNAGES GOOGLE                 [DÉPLACER ici depuis bas]
10. ARTICLES & GUIDES                  [21 → 6 cards + lien "voir tous"]
11. CONTACT 2 HÔPITAUX                 [garder]
12. FAQ COMPLÈTE                       [garder 5 questions, supprimer FAQ mini]
13. FOOTER                             [garder]
```

### Version AR — mêmes 13 sections en miroir

---

## 📊 IMPACT ATTENDU APRÈS REFONTE

| Indicateur | Avant | Après refonte | Δ |
|-----------|------:|--------------:|---:|
| Sections FR | 11 | 13 (mais 3 sont retirées et 4 ajoutées) | +2 net |
| Cards totales sur homepage | 39 | ~19 | **–51%** |
| Lignes HTML section FR | 663 | ~520 | **–22%** |
| Scroll mobile (estimé) | 14 000 px | ~9 500 px | **–32%** |
| Time-to-2nd-avis-CTA | scroll long | au-dessus du fold | ✅ |
| Time-to-témoignages | ~75% scroll | ~45% scroll | ✅ |
| ID HTML duplicates | 2 (`id="faq"`) | 0 | ✅ |
| Asymétrie FR/AR | 11 vs 8 | 13 vs 13 | ✅ |
| Embed externes lourds | 1 (Elfsight IG) | 0 | ✅ perf |
| H1 / EEAT / Schema | intacts | intacts | ✅ SEO préservé |

---

## ⚠️ POINTS DE VIGILANCE AVANT MODIFICATIONS

1. **Schema FAQPage** : si on supprime la FAQ mini, vérifier qu'aucun schema JSON-LD ne pointe vers ses questions
2. **Liens internes** : `<a href="#galerie">` ou `<a href="#faq">` (mini) à auditer avant suppression
3. **Sitemap.xml** : aucun impact (pas d'URL touchée)
4. **Tests Lighthouse** : faire un avant/après pour mesurer le gain de perf (suppression embed Elfsight)
5. **A/B test mental** : Position Second avis ↑ entre hero/apropos vs cancers — décider en concertation
6. **Témoignages** : leur remontée à mid-scroll renforce conversion mais doit être validée (la nouvelle position devient un atout majeur)
7. **Articles supprimés (15)** : leurs pages restent en ligne et accessibles via nav · juste retirer de homepage
8. **Mobile prio** : tester structure cible sur iPhone 12 / Galaxy S22 avant déploiement

---

## ✅ RÉCAPITULATIF EN UNE PHRASE

> Homepage actuelle = **wall of cards** (39 cards, 11 sections FR, 2 FAQ dupliqués, IG inutile, second avis noyé).
> Cible = **homepage premium narrative** (≤25 cards, structure médicale en 13 sections claires, second avis prominent, témoignages mid-scroll, parcours patient ajouté, parité AR).

**Prochaine étape** : valider ce plan avec l'utilisateur avant d'exécuter chaque section (S1→S3 puis Si1→Si5 puis D1→D3 puis A1→A4).
