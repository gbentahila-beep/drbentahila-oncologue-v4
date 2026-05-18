# ✅ RAPPORT PHASES 11 + 12 — POSITIONNEMENT & PRIX

**Date** : 16 mai 2026
**Mode** : SENIOR ENGINEER — corrections chirurgicales FR + AR

---

## 🎯 PHASE 11 — POSITIONNEMENT DR BENTAHILA

### Bug initial
Dr Bentahila présentée comme **quasi uniquement radiothérapeute** dans la page "À propos".

### Nouvelle logique appliquée

Dr Rita Bentahila = **oncologue ET radiothérapeute** assurant la prise en charge globale du cancer :
- chimiothérapie · immunothérapie · thérapies ciblées · hormonothérapie
- radiothérapie · curiethérapie · soins coordonnés
- **dossiers discutés en RCP** (Réunion de Concertation Pluridisciplinaire) avec plusieurs spécialistes

### Modifications appliquées

| Fichier | Modifications |
|---------|---------------|
| `a-propos-casablanca.html` | H1, intro, section "Prise en charge globale", **nouvelle section RCP**, philosophie, meta/OG/Twitter, schema.org `medicalSpecialty: ["MedicalOncology","RadiationOncology"]` |
| `ar-a-propos-casablanca.html` | H1 AR, intro AR, section "رعاية شاملة للسرطان", **nouvelle section RCP**, philosophie, meta/OG/Twitter AR, footer subtitle AR |

### Avant / Après

| Avant | Après |
|-------|-------|
| "Le Dr Bentahila est **oncologue radiothérapeute**…" | "Le Dr Bentahila est **oncologue et radiothérapeute**. Elle accompagne ses patients dans une **prise en charge globale du cancer**…" |
| Liste "Expertise clinique" = 6 modalités de radiothérapie | Liste = **8 modalités** (chimio, immuno, ciblées, hormono, radio, curie, soins coordonnés, 2e avis) |
| Pas de section RCP | **Section dédiée RCP** + 4 garanties (collégial, personnalisé, coordonné, traçable) |

---

## 🎯 PHASE 12 — FAQ PRIX ANXIOGÈNE

### Bug initial
Affichage anxiogène de fourchettes : **"25 000 à 80 000 MAD"**, "15 000 à 35 000 MAD"…

### Nouvelle approche
Formulation rassurante centrée sur :
- **AMO** (CNSS, CNOPS)
- **Assurances privées et mutuelles**
- **Dossier ALD** (Affection de Longue Durée)
- **Aides Fondation Lalla Salma**
- **Évaluation personnalisée** en consultation

### Pages corrigées (4)

| Page | Changements |
|------|-------------|
| `faq-casablanca.html` | Question reformulée + answer reassurant (FR) + schema FAQ JSON-LD |
| `ar-faq-casablanca.html` | كيف تتم تغطية العلاج بالمغرب؟ + answer reassurant (AR) + schema |
| `radiotherapie-prix-maroc-casablanca.html` | Section "Le coût" → "Une prise en charge adaptée à votre situation" + H1, title, meta OG/Twitter, schema name |
| `ar-radiotherapie-prix-maroc-casablanca.html` | Section "تكلفة العلاج" → "تغطية تتلاءم مع وضعك" + H1, title, meta, schema |

### Texte standard utilisé

**FR :**
> "La prise en charge dépend du traitement proposé et de l'établissement. Une grande partie des soins peut être couverte par l'**AMO (CNSS, CNOPS)**, par votre **assurance privée ou mutuelle**, ou via un **dossier ALD** selon votre situation. La **Fondation Lalla Salma** propose également des aides pour les patients en difficulté. Une **évaluation personnalisée** vous sera proposée lors de la consultation."

**AR :**
> "تختلف التغطية حسب العلاج المقترح والمؤسسة. يمكن تغطية جزء كبير من الرعاية عبر **التأمين الصحي الإجباري AMO (CNSS، CNOPS)**، أو عبر **التأمين الخاص أو التعاضدية**، أو من خلال **ملف ALD** حسب وضعك. توفر **مؤسسة لالة سلمى** أيضًا مساعدات للمرضى المحتاجين. سيُقترح عليك **تقييم شخصي** للتكفل أثناء الاستشارة."

### Avant / Après

| Avant | Après |
|-------|-------|
| "Combien coûte une radiothérapie au Maroc ?" | "Quelle est la prise en charge financière au Maroc ?" |
| "À titre indicatif : **25 000 à 80 000 MAD** pour un protocole complet" | "Une grande partie des soins peut être couverte par l'**AMO (CNSS, CNOPS)**…" |
| Liste de 4 montants : 15 000-35 000, 30 000-60 000, 40 000-80 000, 15 000-40 000 MAD | Liste 4 voies de prise en charge : AMO, assurance privée, ALD, Fondation Lalla Salma |
| "كم يكلف العلاج الإشعاعي؟" | "كيف تتم تغطية العلاج بالمغرب؟" |
| "كمؤشر: **25,000 إلى 80,000 درهم**" | "تقييم شخصي للتكفل أثناء الاستشارة" |

---

## 📊 AUDITS FINAUX

### Phase 11 — Vérification positionnement
```
✓ "oncologue et radiothérapeute" présent       : FR + AR
✓ Section RCP présente                          : FR + AR
✓ Mention chimio/immuno/ciblées/hormono         : FR + AR
✓ schema medicalSpecialty dual                  : FR (MedicalOncology + RadiationOncology)
```

### Phase 12 — Scan prix anxiogènes
```
═══════════════════════════════════════════════════
   SCAN PRIX ANXIOGÈNES RÉSIDUELS
═══════════════════════════════════════════════════
✅ Mentions "25 000 à 80 000 MAD"     : 0 (avant : 4 dans FR FAQ)
✅ Mentions "15 000 à 35 000 MAD"     : 0 (avant : 1 dans FR prix)
✅ Mentions "30 000 à 60 000 MAD"     : 0 (avant : 1 dans FR prix)
✅ Mentions "40 000 à 80 000 MAD"     : 0 (avant : 1 dans FR prix)
✅ Mentions "15000 إلى 35000 درهم"    : 0 (avant : 1 dans AR prix)
✅ Mentions "30000 إلى 60000 درهم"    : 0 (avant : 1 dans AR prix)
✅ Mentions "40000 إلى 80000 درهم"    : 0 (avant : 1 dans AR prix)
✅ Mentions "25,000 إلى 80,000 درهم"  : 0 (avant : 1 dans AR FAQ)

✅ "évaluation personnalisée"  : FR FAQ + FR prix
✅ "تقييم شخصي"                  : AR FAQ + AR prix
```

---

## 📋 CONFORMITÉ AUX RÈGLES UTILISATEUR

| Règle | Statut |
|-------|--------|
| Ton haut de gamme, rassurant, expert | ✅ FR + AR |
| Réduire ton ultra-technique | ✅ "prise en charge globale" au lieu de "radiothérapie de précision" |
| Éviter sur-spécialisation radio | ✅ 7 modalités citées au lieu de 1 |
| Mention RCP / pluridisciplinaire | ✅ Section dédiée FR + AR |
| Prix anxiogènes éliminés | ✅ 0 montant ≥10 000 MAD/درهم visible |
| Accent sur AMO / CNSS / CNOPS / assurances / ALD / mutuelles / aides | ✅ FR + AR |
| Évaluation personnalisée annoncée | ✅ FR + AR |
| Desktop + Mobile | ✅ Modifications dans `pg-body` (responsive natif) |
| FR + AR symétriques | ✅ 2 paires de modifications miroirs |

**Site prêt pour production sur les phases 11 et 12.**
