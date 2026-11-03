#!/usr/bin/env python3
"""
Audit STRICT : liste tous les mots latins ≥4 lettres en texte visible
qui ne sont PAS entre parenthèses + qui ne font pas partie de la whitelist
[WHO, ESMO, ESTRO, ASCO, NCCN, ESGO, ESP, EAU, FIGO, OMS] ou acronymes
médicaux internationaux courants.
"""
import re
import sys
from pathlib import Path

AR_DIR = Path(__file__).resolve().parent.parent / "ar"

# Whitelist : sociétés savantes et acronymes purs/codes
WHITELIST = {
    'WHO', 'ESMO', 'ESTRO', 'ASCO', 'NCCN', 'ESGO', 'ESP', 'EAU', 'OMS', 'FIGO',
    'SFRO', 'AFP', 'BRCA', 'BRCA1', 'BRCA2', 'HER2', 'EGFR', 'KRAS', 'ALK', 'ROS1',
    'MET', 'RET', 'NTRK', 'BRAF', 'MSI', 'MMR', 'PSA', 'PSMA', 'TKI', 'CDK',
    'PD', 'CPS', 'RCP', 'ALD', 'AMO', 'CNSS', 'CNOPS', 'ANAM', 'LDH', 'TSH',
    'NSE', 'HBP', 'HDR', 'LDR', 'HPV', 'EBV', 'NEM', 'TGNS', 'RTUV', 'TVNIM',
    'TVIM', 'TNM', 'IMRT', 'VMAT', 'SBRT', 'IGRT', 'IRM', 'TEP', 'FDG', 'NSCLC',
    'CBNPC', 'SCLC', 'CBPC', 'CHC', 'EPO', 'HRD', 'NSMP', 'POLE', 'NASH',
    'BCLC', 'TACE', 'SIRT', 'IMC', 'ROMA', 'PI-RADS', 'PARP', 'TNT', 'ICP',
    'LS', 'ES', 'ADN', 'NGS', 'ACE', 'TAP', 'GH', 'ACTH', 'ADC', 'MEK',
    'PACIFIC', 'IGF', 'B12', 'AXA', 'RMA', 'MGPAP', 'MAMDA', 'FAR', 'Saham',
    'Wafa', 'Atlanta', 'Mupras', 'Bricker', 'WhatsApp', 'Google', 'FAQ',
    'Bethesda', 'TI', 'UICC', 'AJCC', 'ICD', 'POLEmut', 'MMRd', 'dMMR',
    'Klinefelter', 'Lynch', 'Hippel', 'Lindau', 'Cushing', 'Whipple', 'Frottis',
    'Anapath', 'Adénocarcinome', 'Adénome', 'Maastricht', 'TORS', 'Ki67',
    'Sorbonne', 'Université', 'Institut', 'Curie', 'Pompidou', 'Salpêtrière',
    'Lausanne', 'CHUV', 'Roussy', 'Gustave', 'Hôpital', 'Hôpitaux', 'Bergonié',
    'Paris', 'France', 'Bouskoura', 'Casablanca', 'Khalifa', 'Mohammed',
    'Cancer', 'Cancers', 'Medicine', 'Oncology', 'Urology', 'Frontiers',
    'Neuro', 'Neuro-Oncology', 'Journal', 'American', 'European', 'Society',
    'French', 'Radiotherapy', 'Française', 'pulmonaire', 'thoracique',
    'pelvienne', 'pelvien', 'osseuses', 'cérébrales', 'vertébrales',
}

# Stage TNM patterns
STAGE = re.compile(r'^([IVX]+[a-zA-Z]?\d*|[pT]\d+[a-z]?\d*|N[0-3]?|M[0-1]?|G\d|R\d)$')


def strip_protected(c):
    c = re.sub(r'<script[^>]*>.*?</script>', '', c, flags=re.DOTALL | re.IGNORECASE)
    c = re.sub(r'<style[^>]*>.*?</style>', '', c, flags=re.DOTALL | re.IGNORECASE)
    c = re.sub(r'<[^>]+>', ' ', c)
    return c


def remove_parens_content(text):
    """Remove content inside ( ... ) which is glose."""
    result = []
    depth = 0
    for ch in text:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif depth == 0:
            result.append(ch)
    return ''.join(result)


def audit(path):
    content = path.read_text(encoding='utf-8')
    visible = strip_protected(content)
    # Remove text inside parentheses (glose française légitime)
    visible_no_parens = remove_parens_content(visible)

    word_pattern = re.compile(r'[A-Za-zÀ-ÿœŒæÆ\-]{4,}')
    violations = {}
    for m in word_pattern.finditer(visible_no_parens):
        w = m.group(0)
        if w in WHITELIST: continue
        if STAGE.match(w): continue
        if w.endswith('.html'): continue
        if w.lower() in {'http', 'https', 'www', 'com', 'name'}: continue
        violations[w] = violations.get(w, 0) + 1
    return violations


def main():
    if len(sys.argv) < 2:
        print("Usage: audit_strict.py <page>...")
        sys.exit(1)
    for p in sys.argv[1:]:
        path = AR_DIR / p
        if not path.exists():
            continue
        v = audit(path)
        if v:
            print(f"\n=== {p} ({sum(v.values())} mots latins ORPHELINS) ===")
            for w, n in sorted(v.items(), key=lambda x: -x[1])[:30]:
                print(f"  {n}× {w}")
        else:
            print(f"\n=== {p} ✅ ===")


if __name__ == "__main__":
    main()
