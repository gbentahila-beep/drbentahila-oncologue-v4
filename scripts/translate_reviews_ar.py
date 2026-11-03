#!/usr/bin/env python3
"""
Étape A : traduit les 2 avis Google patients en darija sur toutes les pages AR.

Remplacements effectués :
  1. Texte avis 1 (FR → darija)
  2. Texte avis 2 (FR → darija)
  3. "Patient vérifié" → "مريض موثق"
  4. "Lire plus" → "قرا المزيد"
  5. dir="ltr" → dir="rtl" (sur blocs gr-review uniquement)
  6. text-align:left → text-align:right (sur blocs gr-review uniquement)
  7. Mini logo Google : right:auto;left:1.1rem → left:auto;right:1.1rem

Idempotent : si le texte est déjà traduit, ne change rien.
"""

import re
from pathlib import Path

AR_DIR = Path(__file__).resolve().parent.parent / "ar"

REVIEW_1_FR = "Franchement une chance d'avoir un médecin de ce calibre à Casablanca ! Professionnelle, humaine et à l'écoute. Le suivi et l'équipe est impeccable. Merci pour tout 🙏🙏"
REVIEW_1_AR = "بصراحة عندنا الشانس باش لقينا طبيبة فهاد المستوى فالدار البيضاء ! محترفة، إنسانية وكاتسمع للمريض. المتابعة والفريق ممتازين. شكرا على كلشي 🙏🙏"

REVIEW_2_FR = "Docteur Bentahila est une oncologue d'exception, très humaine et surtout très patiente avec les personnes âgées. Mon père est entré de très bonnes mains pour son cancer de la vessie. MERCI pour votre dévouement"
REVIEW_2_AR = "الدكتورة بنتهيلة طبيبة استثنائية فمجال السرطان، إنسانية بزاف وخصوصا صبورة بزاف مع الناس الكبار. الوالد ديالي كان فأياد أمينة لعلاج سرطان المثانة ديالو. شكرا بزاف على تفانيك"


def transform_review_block(block: str) -> str:
    """Transforme un seul bloc <article class='gr-review ...'>"""
    out = block
    # dir/align: ne toucher QUE dans la balise <article ...>
    out = re.sub(
        r'(<article class="gr-review[^"]*"[^>]*?)dir="ltr"',
        r'\1dir="rtl"',
        out,
    )
    out = re.sub(
        r'(<article class="gr-review[^"]*"[^>]*?)style="text-align:left"',
        r'\1style="text-align:right"',
        out,
    )
    # mini google logo positionnement
    out = out.replace(
        'style="right:auto;left:1.1rem"',
        'style="left:auto;right:1.1rem"',
    )
    # nom et bouton
    out = out.replace("Patient vérifié", "مريض موثق")
    out = out.replace("Lire plus", "قرا المزيد")
    # textes d'avis
    out = out.replace(REVIEW_1_FR, REVIEW_1_AR)
    out = out.replace(REVIEW_2_FR, REVIEW_2_AR)
    return out


def process_file(path: Path) -> int:
    """Retourne le nombre de blocs transformés."""
    content = path.read_text(encoding="utf-8")
    pattern = re.compile(r'<article class="gr-review[^>]*>.*?</article>', re.DOTALL)
    blocks = pattern.findall(content)
    if not blocks:
        return 0
    new_content = content
    changed = 0
    for block in blocks:
        new_block = transform_review_block(block)
        if new_block != block:
            new_content = new_content.replace(block, new_block, 1)
            changed += 1
    if new_content != content:
        path.write_text(new_content, encoding="utf-8")
    return changed


def main():
    files = sorted(AR_DIR.glob("*.html"))
    total_files_modified = 0
    total_blocks_changed = 0
    for f in files:
        n = process_file(f)
        if n > 0:
            total_files_modified += 1
            total_blocks_changed += n
            print(f"  {f.name}: {n} blocs transformés")
    print(f"\n=== Résumé ===")
    print(f"Fichiers modifiés : {total_files_modified}")
    print(f"Blocs avis traduits : {total_blocks_changed}")


if __name__ == "__main__":
    main()
