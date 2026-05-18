# REFACTORING ROADMAP: Phases 2-5

## PHASE 1: CORRECTIONS CRITIQUES (In Progress)

### Status: 80% Complete
- [x] Hero section white space fix (index.html)
- [x] E-E-A-T credentials bar (FR + AR)
- [x] Facebook link replacement (9 files, all social occurrences)
- [x] Twitter tags (og:title, og:description, og:image) on 81 pages
- [x] cancer-sein-casablanca.html: Session count + detailed DIBH section
- [x] ar-cancer-sein-casablanca.html: Session count + detailed DIBH section (Arabic)
- [x] radiotherapie-prix-maroc-casablanca.html: DIBH section added
- [x] ar-radiotherapie-prix-maroc-casablanca.html: DIBH section added (Arabic)
- [ ] Google Maps official embeds (2 hospitals)
  - [ ] Cheikh Khalifa Casablanca: coordinates + iframe
  - [ ] Mohammed VI Bouskoura: coordinates + iframe
  - [ ] Update JSON-LD Physician schema with official locations
  - [ ] Update JSON-LD MedicalBusiness schema
  - [ ] Update contact sections on: index, a-propos, radiotherapie pages (FR + AR)
- [ ] RAMED → AMO replacement (ALL 83 FR pages + 41 AR pages = 124 total)
  - [ ] Replace text "RAMED" with "AMO (Assurance Maladie Obligatoire)"
  - [ ] Add comprehensive insurance provider list section
  - [ ] Create "Prise en charge financière" section on pricing pages
- [ ] Session count updates across ALL pages:
  - [ ] Breast cancer: "15 à 25" → "environ 15 séances"
  - [ ] SBRT: "3-5" → "5 séances"
  - [ ] Context about hypofractionnement

**Estimated time:** 3-4 hours (bulk regex + JSON-LD updates)

---

## PHASE 2: RESTRUCTURATION DU MENU CANCERS (40-50 new pages)

### Target: 64-80 new HTML files (FR + AR variants)

#### 2.1 – Cancer ORL (Ear, Nose, Throat)
**1 main page + 5 sub-types = 12 files (FR + AR)**
- [ ] cancer-orl-casablanca.html (main category page)
- [ ] ar-cancer-orl-casablanca.html
- [ ] cancer-cavite-buccale-casablanca.html (oral cavity)
- [ ] ar-cancer-cavite-buccale-casablanca.html
- [ ] cancer-oropharynx-casablanca.html
- [ ] ar-cancer-oropharynx-casablanca.html
- [ ] cancer-larynx-casablanca.html (larynx)
- [ ] ar-cancer-larynx-casablanca.html
- [ ] cancer-nasopharynx-casablanca.html
- [ ] ar-cancer-nasopharynx-casablanca.html
- [ ] cancer-thyroide-casablanca.html (thyroid)
- [ ] ar-cancer-thyroide-casablanca.html

#### 2.2 – Cancers Gynécologiques (Women's Cancers)
**1 main page + 5 sub-types = 12 files (FR + AR)**
- [ ] cancers-gynecologiques-casablanca.html (main)
- [ ] ar-cancers-gynecologiques-casablanca.html
- [ ] cancer-col-uterus-casablanca.html (cervical)
- [ ] ar-cancer-col-uterus-casablanca.html
- [ ] cancer-endometre-casablanca.html (endometrial)
- [ ] ar-cancer-endometre-casablanca.html
- [ ] cancer-ovaire-casablanca.html (ovarian)
- [ ] ar-cancer-ovaire-casablanca.html
- [ ] cancer-vulve-casablanca.html (vulvar)
- [ ] ar-cancer-vulve-casablanca.html
- [ ] cancer-vagin-casablanca.html (vaginal)
- [ ] ar-cancer-vagin-casablanca.html

#### 2.3 – Tumeurs Neurologiques (Brain Tumors)
**1 main page + 5 sub-types = 12 files (FR + AR)**
- [ ] tumeurs-cerebrales-casablanca.html (main - already exists, update)
- [ ] ar-tumeurs-cerebrales-casablanca.html (already exists, update)
- [ ] cancer-glioblastome-casablanca.html (GBM - replaces glioblastome-casablanca.html)
- [ ] ar-cancer-glioblastome-casablanca.html
- [ ] cancer-meningiome-casablanca.html (meningioma)
- [ ] ar-cancer-meningiome-casablanca.html
- [ ] cancer-gliomes-bas-grade-casablanca.html (low-grade gliomas)
- [ ] ar-cancer-gliomes-bas-grade-casablanca.html
- [ ] cancer-craniopharyngiome-casablanca.html (craniopharyngioma)
- [ ] ar-cancer-craniopharyngiome-casablanca.html
- [ ] cancer-metastases-cerebrales-casablanca.html (brain mets)
- [ ] ar-cancer-metastases-cerebrales-casablanca.html

#### 2.4 – Cancers Digestifs (GI Cancers)
**1 main page + 4-5 sub-types = 10-12 files (FR + AR)**
- [ ] cancers-digestifs-casablanca.html (main)
- [ ] ar-cancers-digestifs-casablanca.html
- [ ] cancer-rectum-casablanca.html (rectal)
- [ ] ar-cancer-rectum-casablanca.html
- [ ] cancer-oesophage-casablanca.html (esophageal)
- [ ] ar-cancer-oesophage-casablanca.html
- [ ] cancer-foie-casablanca.html (liver)
- [ ] ar-cancer-foie-casablanca.html
- [ ] cancer-pancreas-casablanca.html (pancreatic)
- [ ] ar-cancer-pancreas-casablanca.html
- [ ] cancer-colon-casablanca.html (colon - optional if distinct from rectum)
- [ ] ar-cancer-colon-casablanca.html

#### 2.5 – Cancers Urologiques (Urologic Cancers)
**1 main page + 3 sub-types = 8 files (FR + AR)**
- [ ] cancers-urologiques-casablanca.html (main)
- [ ] ar-cancers-urologiques-casablanca.html
- [ ] cancer-prostate-casablanca.html (already exists, review + update)
- [ ] ar-cancer-prostate-casablanca.html (already exists, review + update)
- [ ] cancer-rein-casablanca.html (renal)
- [ ] ar-cancer-rein-casablanca.html
- [ ] cancer-vessie-casablanca.html (bladder)
- [ ] ar-cancer-vessie-casablanca.html

#### 2.6 – Cancer du Poumon (Lung Cancer)
**1 main page + 2 sub-types = 6 files (FR + AR)**
- [ ] cancer-poumon-casablanca.html (already exists, review)
- [ ] ar-cancer-poumon-casablanca.html (already exists, review)
- [ ] cancer-poumon-nsclc-casablanca.html (non-small cell)
- [ ] ar-cancer-poumon-nsclc-casablanca.html
- [ ] cancer-poumon-sclc-casablanca.html (small cell)
- [ ] ar-cancer-poumon-sclc-casablanca.html

#### 2.7 – Métastases (Metastatic Disease)
**1 main page + 4 sub-types = 10 files (FR + AR)**
- [ ] metastases-casablanca.html (main)
- [ ] ar-metastases-casablanca.html
- [ ] metastases-osseuses-casablanca.html (already exists, review)
- [ ] ar-metastases-osseuses-casablanca.html (already exists, review)
- [ ] metastases-vertebrales-casablanca.html (spinal)
- [ ] ar-metastases-vertebrales-casablanca.html
- [ ] metastases-oligometastases-casablanca.html (oligomets)
- [ ] ar-metastases-oligometastases-casablanca.html
- [ ] metastases-cerebrales-casablanca.html (brain mets)
- [ ] ar-metastases-cerebrales-casablanca.html

#### 2.8 – Navigation Updates
- [ ] Update index.html cancer menu with new category links
- [ ] Update index.html Arabic cancer menu
- [ ] Update all internal breadcrumbs
- [ ] Update related-articles cocon linking across all pages
- [ ] Update JSON-LD breadcrumbs for new page hierarchy

**Estimated time:** 8-10 hours (template creation + bulk edits)

---

## PHASE 3: IMAGE INTEGRATION & CONTENT CREATION

### Images Received (Batch 1 of 5):
1. ✓ Cou/Throat (ORL anatomy)
2. ✓ Dos/Back (spine/metastases)
3. ✓ Hanche/Hip (orthopedic/metastases)
4. ✓ Colon (digestive cancer)

### Page Creation for Batch 1:
**16 new pages from 4 images (FR + AR pairs)**

#### Image 1: ORL (Cou/Throat)
- [ ] cancer-orl-casablanca.html (main ORL page) + image
- [ ] ar-cancer-orl-casablanca.html + image
- [ ] cancer-cavite-buccale-casablanca.html + image
- [ ] ar-cancer-cavite-buccale-casablanca.html + image

#### Image 2: Spine/Metastases (Dos/Back)
- [ ] metastases-vertebrales-casablanca.html + image
- [ ] ar-metastases-vertebrales-casablanca.html + image
- [ ] cancer-glioblastome-casablanca.html (neuro context) + image
- [ ] ar-cancer-glioblastome-casablanca.html + image

#### Image 3: Hip/Bone Mets (Hanche)
- [ ] metastases-osseuses-casablanca.html (update with image)
- [ ] ar-metastases-osseuses-casablanca.html (update with image)
- [ ] cancers-urologiques-casablanca.html (pelvic context) + image
- [ ] ar-cancers-urologiques-casablanca.html + image

#### Image 4: Colon/Digestive (Colon)
- [ ] cancer-colon-casablanca.html + image
- [ ] ar-cancer-colon-casablanca.html + image
- [ ] cancers-digestifs-casablanca.html (main digestive) + image
- [ ] ar-cancers-digestifs-casablanca.html + image

### Remaining Image Batches (3-5):
- [ ] Batch 2: Awaiting 5 images from user
- [ ] Batch 3: Awaiting 5 images from user
- [ ] Batch 4: Awaiting 5 images from user
- [ ] Batch 5: Awaiting 5 images from user (if needed)

**Estimated time per batch:** 3-4 hours (copy template + integrate image + adjust content)

---

## PHASE 4: PERFORMANCE OPTIMIZATION

### Core Web Vitals Targets:
- [ ] LCP (Largest Contentful Paint) < 2.0s
- [ ] CLS (Cumulative Layout Shift) < 0.1
- [ ] INP (Interaction to Next Paint) < 200ms

### Image Optimization:
- [ ] Convert all JPG/PNG to WebP with fallbacks
- [ ] Implement lazy loading: `<img loading="lazy">`
- [ ] Optimize img dimensions for mobile/desktop
- [ ] Create responsive `<picture>` elements for art direction

### Critical Rendering Path:
- [ ] Minify inline CSS (already mostly done)
- [ ] Defer non-critical scripts (CommonNinja)
- [ ] Async load fonts (already implemented)
- [ ] Preload critical images

### Testing:
- [ ] PageSpeed Insights audit (desktop + mobile)
- [ ] Lighthouse performance report
- [ ] Test on 4G mobile Morocco connection (simulate)
- [ ] Chrome DevTools throttling tests

**Estimated time:** 4-6 hours (depends on current baseline)

---

## PHASE 5: FINAL AUDIT & DELIVERY

### Content Audit:
- [ ] Verify all 80-100 new pages have:
  - [ ] Proper JSON-LD schemas (FAQPage, BreadcrumbList, MedicalWebPage)
  - [ ] hreflang tags (fr-MA, ar-MA, x-default)
  - [ ] OG + Twitter meta tags
  - [ ] Medical accuracy review (PubMed citations if needed)
  - [ ] E-E-A-T credentials visible
  - [ ] Related articles cocon linking

### SEO Audit:
- [ ] Google Search Console coverage check (no 404s, proper indexation)
- [ ] Keyword targeting verification (7 priority keywords)
- [ ] Competitor analysis update (vs. existing rankings)
- [ ] Backlink strategy (if applicable)
- [ ] Mobile-friendliness report (Google Mobile-Friendly Test)

### Technical Audit:
- [ ] Broken link checker (internal + external)
- [ ] 404 errors dashboard
- [ ] Security headers (HTTPS, CSP, X-Frame-Options)
- [ ] DNS/SSL certificate validity
- [ ] Sitemap.xml verification (if generated)

### Accessibility Audit:
- [ ] WCAG 2.1 Level AA compliance
- [ ] Axe DevTools scan
- [ ] Screen reader testing (Arabic + French)
- [ ] Keyboard navigation (RTL Arabic handling)
- [ ] Color contrast verification

### Documentation:
- [ ] Create before/after screenshot comparison
- [ ] Document all 80-100 pages created
- [ ] List images integrated and their sources
- [ ] Performance metrics baseline vs. optimized
- [ ] Competitive ranking predictions (1st position targets)
- [ ] SEO recommendations for future updates

### Deliverables:
- [ ] Final ZIP with all 124 FR + AR files
- [ ] Comprehensive audit report (PDF)
- [ ] Performance report (Lighthouse JSON export)
- [ ] Content inventory (CSV with all pages, keywords, schemas)
- [ ] Deployment checklist

**Estimated time:** 5-7 hours (reporting + final review)

---

## GRAND TOTAL ESTIMATE

| Phase | Files | Hours | Status |
|-------|-------|-------|--------|
| 1 | 124 (updates) | 3-4 | 80% |
| 2 | 60-80 (new) | 8-10 | Pending |
| 3 | 16 per batch | 3-4/batch | Pending (Batch 1) |
| 4 | All pages | 4-6 | Pending |
| 5 | All pages | 5-7 | Pending |
| **TOTAL** | **~180 files** | **~35-45 hours** | **In Progress** |

---

## NEXT IMMEDIATE ACTIONS (Today)

1. Complete Phase 1 critical items:
   - [ ] Google Maps embeds (2 hospitals)
   - [ ] RAMED → AMO replacement (bulk regex across all 124 files)
2. Provide user with completed checklist for sign-off
3. Await user confirmation + next image batch for Phase 3
