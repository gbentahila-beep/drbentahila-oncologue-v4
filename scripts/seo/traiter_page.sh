#!/usr/bin/env bash
# Traite UNE page : normalise le JSON-LD, affiche le sujet, vérifie, montre le diff hors JSON-LD.
set -e
f="$1"
python3 scripts/seo/donnees_structurees.py "$f" --ecrire --json | python3 -c "
import sys,json;t=sys.stdin.read();print(t[:t.index('{')].rstrip());d=json.loads(t[t.index('{'):])
for n in d['@graph']:
    if n['@type'] not in ('Person','Hospital','FAQPage','BreadcrumbList') and not str(n.get('@id','')).endswith('#webpage'): print('  sujet:',json.dumps(n,ensure_ascii=False)[:500])
    if n['@type']=='BreadcrumbList': print('  ariane:',' > '.join(i['name'] for i in n['itemListElement']))
"
python3 scripts/seo/verifier_page.py "$f"
python3 scripts/seo/diff_hors_jsonld.py "$f" | grep -vxF -e '+[JSON-LD]' -e '-[JSON-LD]' -e '-<a href="index">' -e '+<a href="/">' | grep -v 'property=og:url>$' || true
