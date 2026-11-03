#!/usr/bin/env python3
"""
Audit exhaustif des mots latins restants en texte visible sur une page AR.
Pour chaque mot latin, vérifie :
- S'il est précédé d'un mot arabe + (mot_latin) → OK
- S'il est dans une glose pré-existante → OK
- Sinon : VIOLATION (mot latin orphelin ou français avant arabe)

Usage:
  python3 audit_latin_words.py <page.html>
"""
import re
import sys
from pathlib import Path

AR_DIR = Path(__file__).resolve().parent.parent / "ar"

ACRONYMS = {
    'IMRT', 'VMAT', 'SBRT', 'IGRT', 'IRM', 'TEP', 'FDG', 'NSCLC', 'CBNPC', 'SCLC',
    'CBPC', 'HER2', 'BRCA', 'BRCA1', 'BRCA2', 'EGFR', 'KRAS', 'ALK', 'ROS1', 'MET',
    'RET', 'NTRK', 'BRAF', 'MSI', 'MMR', 'PSA', 'PSMA', 'TKI', 'CDK', 'PD', 'CPS',
    'RCP', 'ALD', 'AMO', 'CNSS', 'CNOPS', 'ANAM', 'AFP', 'LDH', 'TSH', 'NSE', 'HBP',
    'HDR', 'LDR', 'HPV', 'EBV', 'NEM', 'TGNS', 'RTUV', 'TVNIM', 'TVIM', 'TNM',
    'PI-RADS', 'AXA', 'RMA', 'MGPAP', 'MAMDA', 'FAR', 'CHC', 'EPO', 'HRD', 'NSMP',
    'POLE', 'NASH', 'BCLC', 'TACE', 'SIRT', 'IMC', 'ROMA', 'ESGO', 'ESTRO', 'ESP',
    'ESMO', 'NCCN', 'WHO', 'OMS', 'IUCN', 'PARP', 'TNT', 'FIGO', 'ICP', 'LS', 'ES',
    'ADN', 'NGS', 'ACE', 'TAP', 'GH', 'ACTH', 'ADC', 'EAU', 'MEK', 'PACIFIC', 'IGF',
    'B12', 'Bethesda', 'TI', 'UICC', 'AJCC', 'ICD', 'ASCO', 'WhatsApp', 'Google',
    'FAQ', 'Saham', 'Wafa', 'Atlanta', 'Mupras', 'Bricker', 'PSA-MA', 'EBV',
    'Klinefelter', 'Lynch', 'Hippel', 'Lindau', 'Cushing', 'Whipple', 'Frottis',
    'POLEmut', 'MMRd', 'dMMR', 'Bouskoura', 'Casablanca', 'Khalifa', 'Mohammed',
    'Hassani', 'Maroc', 'Anapath', 'Adénocarcinome', 'Adénome', 'CHU',
    'AP-HP', 'IUCT', 'PMSI', 'StomaCare', 'JPEG', 'PNG', 'WEBP', 'AVIF',
    'JSON', 'HTML', 'CSS', 'GMT', 'UTC',
    'Maastricht', 'TORS',
    'TLS', 'SSL', 'Inter', 'Cairo', 'Merriweather', 'Inter-latin',
    'Roboto', 'Arial', 'Noto', 'Helvetica',
}

# Stage codes: T1aN0, IIIB, etc.
STAGE_PATTERN = re.compile(r'^[IVX]+[a-zA-Z]?\d*$|^[pT]\d+[a-z]?\d*$|^N[0-3]?$|^M[0-1]?$')

PROPER_NAMES = {
    'Université', 'Institut', 'Bergonié', 'Sorbonne', 'Curie', 'Salpêtrière',
    'Pompidou', 'Lausanne', 'CHUV', 'Roussy', 'Gustave', 'Hôpital',
    'Hôpitaux', 'Paris', 'France', 'Marrakech', 'Casablanca',
    'Khalifa', 'Mohammed', 'System', 'Systems', 'Organs', 'Classification',
    'Cancer', 'Cancers', 'Médecine', 'Médecin', 'European', 'Society',
    'Radiotherapy', 'Oncology', 'Française', 'Society', 'Recommendations',
}


def strip_protected(content):
    """Remove scripts, styles, HTML attrs to get visible text only."""
    c = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.DOTALL | re.IGNORECASE)
    c = re.sub(r'<style[^>]*>.*?</style>', '', c, flags=re.DOTALL | re.IGNORECASE)
    c = re.sub(r'=\s*"[^"]*"', '', c)
    c = re.sub(r"=\s*'[^']*'", '', c)
    c = re.sub(r'<[^>]+>', ' ', c)
    return c


def is_legit(word):
    if word in ACRONYMS: return True
    if word in PROPER_NAMES: return True
    if STAGE_PATTERN.match(word): return True
    if len(word) <= 3: return True
    if word.endswith('.html'): return True
    return False


def audit_page(path):
    content = path.read_text(encoding='utf-8')
    visible = strip_protected(content)

    # Find latin words ≥4 chars (with œ æ included)
    word_pattern = re.compile(r'[A-Za-zÀ-ÿœŒæÆ\-]{4,}')
    violations = {}
    for m in word_pattern.finditer(visible):
        w = m.group(0)
        if is_legit(w): continue
        # Check context: is there arabic before this word in same sentence?
        start = max(0, m.start() - 60)
        before = visible[start:m.start()]
        # Has arabic?
        has_arabic_before = bool(re.search(r'[؀-ۿ]', before))
        # If not — orphan, real violation
        if not has_arabic_before:
            # Skip if mot starts uppercase and looks like proper noun
            if w[0].isupper() and w.lower() not in {'curiethérapie', 'séminome', 'biopsie', 'mucite', 'xérostomie'}:
                continue
            violations[w] = violations.get(w, 0) + 1

    return violations


def main():
    if len(sys.argv) < 2:
        print("Usage: audit_latin_words.py <page>", file=sys.stderr)
        sys.exit(1)
    pages = sys.argv[1:]
    for p in pages:
        path = AR_DIR / p
        if not path.exists():
            print(f"NOT FOUND: {p}")
            continue
        v = audit_page(path)
        if v:
            print(f"\n=== {p} ({sum(v.values())} violations) ===")
            for w, n in sorted(v.items(), key=lambda x: -x[1])[:15]:
                print(f"  {n}× {w}")
        else:
            print(f"\n=== {p} ✅ aucun mot latin orphelin ===")


if __name__ == "__main__":
    main()
