#!/usr/bin/env python3
"""
Phase 2 — Unify the mobile drawer markup across all pages.

For every HTML file (except 404.html):
  1. Locate the mobile drawer block — either
       <aside class="mob-drawer" ...>...</aside>
     or the legacy index-page form
       <div class="mob-drawer">...</div>
     wrapped inside a <div class="mob-ov" id="frDr"|"arDr">…</div>.
  2. Replace it with the canonical FR or AR template defined below.
  3. Pick the language by file name prefix (`ar-*` → AR, else FR).

The new template:
  - drops md-hot-stack
  - drops tel: / second-avis links inside the drawer
  - adds Hormonothérapie to Treatments sub
  - adds Patients internationaux to flat list
  - footer CTAs: [Prendre rendez-vous → contact.html] + [WhatsApp]

The wrapping <aside> tag is used uniformly to replace any prior wrapper.
The <div class="mob-overlay"> sibling is preserved if present, created if absent.
"""
from __future__ import annotations
import pathlib, re, sys
from textwrap import dedent

ROOT = pathlib.Path(__file__).resolve().parent

FR_DRAWER = (
    '<aside class=mob-drawer id=frDr role=navigation aria-label="Menu mobile">'
      '<div class=mob-drawer-h>'
        '<span class=md-name>Dr Rita Bentahila</span>'
        '<button class=mob-drawer-close aria-label=Fermer onclick=dClose()>✕</button>'
      '</div>'
      '<div class=md-section>Cancers traités</div>'
      '<div class=md-sub>'
        '<a href=cancer-sein-casablanca.html>Cancer du sein</a>'
        '<a href=cancer-prostate-casablanca.html>Cancer de la prostate</a>'
        '<a href=cancer-poumon-casablanca.html>Cancer du poumon</a>'
        '<a href=cancers-gynecologiques-casablanca.html>Cancers gynécologiques</a>'
        '<a href=cancers-orl-casablanca.html>Cancers ORL</a>'
        '<a href=cancers-digestifs-casablanca.html>Cancers digestifs</a>'
        '<a href=cancers-urologiques-casablanca.html>Cancers urologiques</a>'
        '<a href=tumeurs-cerebrales-casablanca.html>Tumeurs cérébrales</a>'
        '<a href=metastases-casablanca.html>Métastases</a>'
        '<a href=cancers-casablanca.html class=md-all>→ Voir tous les cancers</a>'
      '</div>'
      '<div class=md-section>Traitements</div>'
      '<div class=md-sub>'
        '<a href=radiotherapie-cancer-casablanca.html>Radiothérapie</a>'
        '<a href=radiotherapie-externe-casablanca.html>IMRT / VMAT</a>'
        '<a href=radiotherapie-stereotaxique-sbrt-casablanca.html>SBRT — stéréotaxique</a>'
        '<a href=radiotherapie-igrt-casablanca.html>IGRT — guidage imagerie</a>'
        '<a href=curietherapie-casablanca.html>Curiethérapie</a>'
        '<a href=chimiotherapie-casablanca.html>Chimiothérapie</a>'
        '<a href=immunotherapie-casablanca.html>Immunothérapie</a>'
        '<a href=therapies-ciblees-casablanca.html>Thérapies ciblées</a>'
        '<a href=hormonotherapie-casablanca.html>Hormonothérapie</a>'
        '<a href=traitements-cancer-casablanca.html class=md-all>→ Voir tous les traitements</a>'
      '</div>'
      '<ul class=md-flat>'
        '<li><a href=articles-cancer-casablanca.html>Guide patient</a></li>'
        '<li><a href=patients-internationaux.html>Patients internationaux</a></li>'
        '<li><a href=a-propos-casablanca.html>Le Dr Bentahila</a></li>'
        '<li><a href=faq-casablanca.html>FAQ</a></li>'
        '<li><a href=contact.html>Contact &amp; accès</a></li>'
        '<li><a href=ar-index.html class=md-lang hreflang=ar-MA>العربية</a></li>'
      '</ul>'
      '<div class=mob-drawer-cta>'
        '<a class=md-cta-rdv href=contact.html>Prendre rendez-vous</a>'
        '<a class=md-cta-wa href="https://wa.me/212694153190?text=Bonjour%20Dr%20Bentahila%2C%20je%20souhaite%20un%20rendez-vous." rel=noopener target=_blank>WhatsApp</a>'
      '</div>'
    '</aside>'
)

AR_DRAWER = (
    '<aside class=mob-drawer id=arDr dir=rtl role=navigation aria-label="قائمة محمولة">'
      '<div class=mob-drawer-h>'
        '<span class=md-name>د. غيثة بنتهيلة</span>'
        '<button class=mob-drawer-close aria-label=إغلاق onclick=dClose()>✕</button>'
      '</div>'
      '<div class=md-section>السرطانات</div>'
      '<div class=md-sub>'
        '<a href=ar-cancer-sein-casablanca.html>سرطان الثدي</a>'
        '<a href=ar-cancer-prostate-casablanca.html>سرطان البروستات</a>'
        '<a href=ar-cancer-poumon-casablanca.html>سرطان الرئة</a>'
        '<a href=ar-cancers-gynecologiques-casablanca.html>السرطانات النسائية</a>'
        '<a href=ar-cancers-orl-casablanca.html>سرطانات الأنف والحنجرة</a>'
        '<a href=ar-cancers-digestifs-casablanca.html>السرطانات الهضمية</a>'
        '<a href=ar-cancers-urologiques-casablanca.html>السرطانات البولية</a>'
        '<a href=ar-tumeurs-cerebrales-casablanca.html>أورام الدماغ</a>'
        '<a href=ar-metastases-casablanca.html>النقائل</a>'
        '<a href=ar-cancers-casablanca.html class=md-all>← جميع السرطانات</a>'
      '</div>'
      '<div class=md-section>العلاجات</div>'
      '<div class=md-sub>'
        '<a href=ar-radiotherapie-cancer-casablanca.html>العلاج الإشعاعي</a>'
        '<a href=ar-radiotherapie-externe-casablanca.html>IMRT / VMAT</a>'
        '<a href=ar-radiotherapie-stereotaxique-sbrt-casablanca.html>SBRT — التجسيمي</a>'
        '<a href=ar-radiotherapie-igrt-casablanca.html>IGRT — التوجيه بالتصوير</a>'
        '<a href=ar-curietherapie-casablanca.html>العلاج الكثبي</a>'
        '<a href=ar-chimiotherapie-casablanca.html>العلاج الكيميائي</a>'
        '<a href=ar-immunotherapie-casablanca.html>العلاج المناعي</a>'
        '<a href=ar-therapies-ciblees-casablanca.html>العلاجات الموجهة</a>'
        '<a href=ar-hormonotherapie-casablanca.html>العلاج الهرموني</a>'
        '<a href=ar-traitements-cancer-casablanca.html class=md-all>← جميع العلاجات</a>'
      '</div>'
      '<ul class=md-flat>'
        '<li><a href=ar-articles-cancer-casablanca.html>دليل المريض</a></li>'
        '<li><a href=patients-internationaux.html>المرضى الدوليون</a></li>'
        '<li><a href=ar-a-propos-casablanca.html>د. غيثة بنتهيلة</a></li>'
        '<li><a href=ar-faq-casablanca.html>الأسئلة الشائعة</a></li>'
        '<li><a href=ar-contact.html>الاتصال والوصول</a></li>'
        '<li><a href=index.html class=md-lang hreflang=fr-MA>Français</a></li>'
      '</ul>'
      '<div class=mob-drawer-cta>'
        '<a class=md-cta-rdv href=ar-contact.html>حجز موعد</a>'
        '<a class=md-cta-wa href="https://wa.me/212694153190?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%20%D8%AF%D9%83%D8%AA%D9%88%D8%B1%D8%A9%20%D8%A8%D9%86%D8%AA%D9%87%D9%8A%D9%84%D8%A9." rel=noopener target=_blank>واتساب</a>'
      '</div>'
    '</aside>'
)

# Regex: match any <aside class=mob-drawer ...>...</aside>
ASIDE_PAT = re.compile(r'<aside\b[^>]*\bclass\s*=\s*"?mob-drawer[^>]*>.*?</aside>', re.DOTALL)

# Fallback: legacy index pages used <div class=mob-ov id=frDr><div class=mob-ov-bg.../><div class=mob-drawer>...</div></div>
# We already migrated index.html to the aside form earlier, but keep this as a safety net.
LEGACY_PAT = re.compile(r'<div\b[^>]*\bclass\s*=\s*"?mob-ov[^>]*>.*?</div>\s*</div>', re.DOTALL)

# Detect AR by filename prefix or by <html dir="rtl">
def is_ar(path: pathlib.Path, text: str) -> bool:
    if path.name.startswith('ar-'):
        return True
    if re.search(r'<html\b[^>]*\bdir\s*=\s*"?rtl', text):
        return True
    return False

def main():
    files = sorted(ROOT.glob('*.html'))
    patched = unchanged = skipped = 0
    for p in files:
        if p.name == '404.html':
            skipped += 1; continue
        text = p.read_text(encoding='utf-8')
        new_drawer = AR_DRAWER if is_ar(p, text) else FR_DRAWER
        original_text = text
        if ASIDE_PAT.search(text):
            text = ASIDE_PAT.sub(lambda m: new_drawer, text, count=1)
        elif LEGACY_PAT.search(text):
            text = LEGACY_PAT.sub(lambda m: new_drawer, text, count=1)
        else:
            print(f"  no drawer found: {p.name}", file=sys.stderr)
            unchanged += 1; continue
        # Ensure exactly one drawer
        # If duplicates remain, keep only the first
        rest = text.split('</aside>', 1)
        if len(rest) > 1 and ASIDE_PAT.search(rest[1]):
            text = rest[0] + '</aside>' + ASIDE_PAT.sub('', rest[1], count=1)
        if text != original_text:
            p.write_text(text, encoding='utf-8')
            patched += 1
        else:
            unchanged += 1
    print(f"patched={patched} unchanged={unchanged} skipped={skipped}")

if __name__ == '__main__':
    main()
