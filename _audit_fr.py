#!/usr/bin/env python3
"""Audit complet des pages FR (mêmes règles que AR)."""
import re, json, glob

# Règles éditoriales FR
RULES = {
    'Dose RT (Gy)':         r'\b\d+\s?[Gg]y\b',
    'Séances chiffrées':    r'(?:\(\d+\s+séances?\)|\d+\s+à\s+\d+\s+séances?|\d+\s+séances\s+seulement|\b\d+\s+fractions?)',
    'DEXA':                 r'\bDEXA\b',
    'DIBH':                 r'\bDIBH\b',
    'SAMU':                 r'\b(?:SAMU|appeler le 15)\b',
    'Groupes de parole':    r'groupes? de parole',
    'Assistante sociale':   r'assistante sociale',
    'Neuropsychologique':   r'neuropsychologique',
    'Rééducation cognitive':r'rééducation cognitive',
    'Lalla Salma':          r'Lalla Salma',
    'Emoji ✅⚠️🚨':         r'[✅⚠🚨]',
    'procedureType JSON-LD':r'"procedureType"',
    'PatientsAudience':     r'"PatientsAudience"',
    'Molécules chimio':     r'\b(?:bevacizumab|olaparib|pembrolizumab|nivolumab|carboplatine|cisplatine|paclitaxel|docétaxel|trastuzumab|cetuximab|panitumumab|capécitabine|gemcitabine|fluorouracile|5-FU|oxaliplatine|irinotécan)\b',
    'Cabinet (→ secrétariat)': r'\bcabinet\b',
    'Acronyme TORS': r'\bTORS\b',
}

# FR pages seulement (pas ar-, pas 404)
fr_pages = sorted([f for f in glob.glob('*.html') if not f.startswith('ar-') and f != '404.html'])

issues_by_rule = {}
issues_by_page = {}

for f in fr_pages:
    t = open(f).read()
    page_issues = []
    for rule, pat in RULES.items():
        matches = list(re.finditer(pat, t))
        if matches:
            # Filtres faux positifs
            if rule == 'Séances chiffrées':
                real = []
                for m in matches:
                    s = max(0, m.start()-50); e = min(len(t), m.end()+30)
                    ctx = t[s:e]
                    if any(k in ctx for k in ['portions', 'fruits', 'légumes', 'verres', 'par jour', 'fois par']):
                        continue
                    real.append(m)
                matches = real
            if rule == 'Cabinet (→ secrétariat)':
                # exclure noms de fichiers / JSON-LD Cabinet du Dr
                real = []
                for m in matches:
                    s = max(0, m.start()-30); e = min(len(t), m.end()+30)
                    ctx = t[s:e]
                    if 'cabinet-oncologue' in ctx or 'src=cabinet' in ctx or 'srcset=cabinet' in ctx:
                        continue
                    real.append(m)
                matches = real
            if rule == 'Molécules chimio':
                real = []
                for m in matches:
                    s = max(0, m.start()-50); e = min(len(t), m.end()+30)
                    ctx = t[s:e]
                    # ignorer "OncoLogic"
                    real.append(m)
                matches = real
            if not matches: continue
            issues_by_rule[rule] = issues_by_rule.get(rule, 0) + len(matches)
            page_issues.append((rule, len(matches), matches[0].group(0) if matches else ''))
    if page_issues:
        issues_by_page[f] = page_issues

# JSON-LD validity
jld_errors = 0
for f in fr_pages:
    t = open(f).read()
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.+?)</script>', t, re.S):
        try: json.loads(m.group(1))
        except: jld_errors += 1

print(f'=== Audit FR (100 pages) ===')
print(f'Pages avec issues : {len(issues_by_page)} / {len(fr_pages)}')
print(f'JSON-LD invalides : {jld_errors}')
print()
print('=== Issues par règle ===')
for rule, n in sorted(issues_by_rule.items(), key=lambda x: -x[1]):
    print(f'  {n:5d}x  {rule}')
print()
print('=== Détail par page ===')
for f, issues in sorted(issues_by_page.items()):
    print(f'\n  📄 {f}')
    for rule, n, sample in issues:
        print(f'      • {rule}: {n}x (ex: {sample[:50]})')
