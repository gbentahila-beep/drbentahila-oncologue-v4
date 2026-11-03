#!/usr/bin/env python3
"""
Inverse les patterns `[mot français] ([texte arabe])` en `[texte arabe] ([mot français])`
selon la règle : darija D'ABORD, français entre parenthèses.

Skip :
- Acronymes/sigles internationaux (HER2, BRCA, IRM, SBRT, etc.)
- Noms propres (Université, Bergonié, etc.)
- Codes TNM (T1aN0, IIIB, etc.)
- Texte dans <script>, <style>, attributs HTML

Usage:
  python3 swap_fr_ar_order.py <page.html>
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
    'B12', 'Bethesda', 'TI', 'WHO', 'UICC', 'AJCC', 'ICD', 'ASCO',
}

# Noms propres / mots à ne PAS traiter (institutions, etc.)
PROPER_NAMES = {
    'Université', 'Institut', 'Bergonié', 'Sorbonne', 'Curie', 'Salpêtrière',
    'Pompidou', 'Lausanne', 'CHUV', 'Roussy', 'Gustave', 'Hôpital',
    'Hôpitaux', 'Paris', 'France', 'Maroc', 'Bouskoura', 'Casablanca',
    'Khalifa', 'Mohammed', 'System', 'Systems', 'Organs', 'Classification',
    'WHO', 'ESTRO', 'ESMO', 'ASCO', 'NCCN', 'ESGO',
}

# Stade/code patterns à skipper
STAGE_PATTERN = re.compile(r'^[IVX]+[a-z]?[A-Z]?\d*$|^[pT]\d+[a-z]?\d*$|^N[0-3]?$|^M[0-1]?$|^stade\s*\w*$')


def find_protected_ranges(content):
    ranges = []
    for m in re.finditer(r'<script[^>]*>.*?</script>', content, re.DOTALL | re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    for m in re.finditer(r'<style[^>]*>.*?</style>', content, re.DOTALL | re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    for m in re.finditer(r'=\s*"[^"]*"', content):
        ranges.append((m.start(), m.end()))
    for m in re.finditer(r"=\s*'[^']*'", content):
        ranges.append((m.start(), m.end()))
    ranges.sort()
    return ranges


def is_protected(pos, ranges):
    for s, e in ranges:
        if pos < s:
            return False
        if s <= pos < e:
            return True
    return False


def should_skip(fr_word):
    """Skip si acronyme, nom propre, code stade, mot trop court."""
    if len(fr_word) <= 3:
        return True
    if fr_word in ACRONYMS:
        return True
    if fr_word in PROPER_NAMES:
        return True
    if STAGE_PATTERN.match(fr_word):
        return True
    # Skip if mot commence par majuscule (probable nom propre)
    if fr_word[0].isupper() and not fr_word.lower() in {'mucite', 'biopsie', 'curiethérapie', 'séminome'}:
        # Cas spécial : on garde quelques minuscules courantes
        if fr_word not in {'Néovessie', 'Néoadjuvante', 'Néoadjuvant', 'Adjuvant', 'Cystectomie',
                          'Cystoscopie', 'Tumorectomie', 'Mammographie', 'Curiethérapie',
                          'Orchidectomie', 'Séminome', 'Anticorps', 'Biopsie', 'Hématurie',
                          'Bilharziose', 'Coelioscopie', 'Cryptorchidie'}:
            return True
    return False


def swap_page(path):
    content = path.read_text(encoding='utf-8')
    original = content

    # Pattern : un mot français suivi d'une parenthèse contenant de l'arabe
    # Format : `\bWORD ([ARABIC TEXT])` où WORD = lettres latines accentuées ≥4
    pattern = re.compile(r'\b([A-Za-zÀ-ÿœ\-]{4,})\s*\(([^()<>]{3,80}[؀-ۿ][^()<>]{0,80})\)')

    ranges = find_protected_ranges(content)
    swaps = []
    # On collecte tous matches valides
    matches = list(pattern.finditer(content))
    # Skip protected
    valid = []
    for m in matches:
        if is_protected(m.start(), ranges):
            continue
        fr_word = m.group(1)
        ar_text = m.group(2)
        if should_skip(fr_word):
            continue
        # Skip if arabic text contient une grande majorité d'autres mots latins (probablement énumération de marqueurs)
        latin_count = sum(1 for c in ar_text if c.isascii() and c.isalpha())
        arabic_count = sum(1 for c in ar_text if '؀' <= c <= 'ۿ')
        if latin_count > arabic_count:
            continue
        valid.append((m, fr_word, ar_text))

    # Apply swaps in reverse to preserve positions
    new_content = content
    for m, fr_word, ar_text in reversed(valid):
        original_str = m.group(0)
        swapped = f"{ar_text} ({fr_word})"
        new_content = new_content[:m.start()] + swapped + new_content[m.end():]
        swaps.append((fr_word, ar_text[:50]))

    if new_content != original:
        path.write_text(new_content, encoding='utf-8')
    return swaps


def main():
    if len(sys.argv) < 2:
        print("Usage: swap_fr_ar_order.py <page> | --all", file=sys.stderr)
        sys.exit(1)
    if sys.argv[1] == '--all':
        pages = sorted(AR_DIR.glob('*.html'))
    else:
        pages = [AR_DIR / sys.argv[1]]
    total_pages = 0
    total_swaps = 0
    for p in pages:
        if not p.exists():
            print(f"Not found: {p}", file=sys.stderr)
            continue
        swaps = swap_page(p)
        if swaps:
            total_pages += 1
            total_swaps += len(swaps)
            print(f"\n{p.name}: {len(swaps)} swaps")
            for fr, ar in swaps[:5]:
                print(f"  '{fr}' (...) → ... ({fr})")
    print(f"\n=== Total : {total_pages} pages, {total_swaps} swaps ===")


if __name__ == "__main__":
    main()
