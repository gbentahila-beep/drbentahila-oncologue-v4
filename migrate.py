#!/usr/bin/env python3
"""
migrate.py — Migration AR : /ar-xxx.html  →  /ar/xxx[.html]

Usage:
    python3 migrate.py                 # DRY-RUN (rapport seul, ne touche rien)
    python3 migrate.py --apply         # exécution réelle
    python3 migrate.py --apply --only phase_2_html

Sortie: migration-report.txt
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
DOMAIN = "drbentahila-oncologue.ma"

# ---------------------------------------------------------------------------
# Pattern principal : matche `ar-<slug>` UNIQUEMENT en contexte URL.
# Préfixe = / ou = ou " ou ' (caractères qui précèdent une URL/attribut).
# Slug   = lettres min, chiffres, tirets.
# Ext    = .html optionnel.
# Lookahead = caractère qui termine une URL.
# Refuse `ar-MA` (uppercase) → ne matche pas hreflang etc.
URL_PATTERN = re.compile(
    r"(?P<prefix>[/=\"'])ar-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)(?P<ext>\.html)?(?=[\s'\"<>?#&)]|$)"
)


def replace_url(match):
    prefix = match.group("prefix")
    slug = match.group("slug")
    ext = match.group("ext") or ""
    # Cas spécial : ar-index → /ar/ (extensionless homepage)
    target = "/ar/" if slug == "index" else f"/ar/{slug}{ext}"
    # Quand le préfixe est déjà `/`, on remplace le slash existant
    # (sinon on doublerait : /ar-x → //ar/x)
    if prefix == "/":
        return target
    return f"{prefix}{target}"


def rewrite_text(text):
    """Applique les remplacements. Retourne (nouveau_texte, n_remplacements)."""
    return URL_PATTERN.subn(replace_url, text)


def log(report, msg=""):
    print(msg)
    report.write(msg + "\n")


# ---------------------------------------------------------------------------
# PHASES

def phase_0_audit(report, apply):
    log(report, "\n=== PHASE 0 : Audit pré-migration ===")
    ar_files = sorted(p.name for p in ROOT.glob("ar-*.html"))
    log(report, f"  Fichiers ar-*.html à la racine : {len(ar_files)}")
    ar_dir = ROOT / "ar"
    if ar_dir.exists():
        existing = sorted(p.name for p in ar_dir.glob("*.html"))
        log(report, f"  ⚠️  Dossier ar/ existe déjà ({len(existing)} fichiers)")
        log(report, "      → phase 1 sautera les fichiers déjà migrés")
    # Détecte les conflits de nom : ar-X.html et X.html existent tous deux à la racine
    conflicts = []
    for f in ar_files:
        sibling = f[3:]
        if (ROOT / sibling).exists():
            # OK c'est normal (FR existe), conflit serait si /ar/sibling existait déjà ailleurs
            pass
    return {"ar_files": ar_files}


def phase_1_move(ctx, report, apply):
    log(report, "\n=== PHASE 1 : Déplacement des fichiers ===")
    ar_dir = ROOT / "ar"
    if apply:
        ar_dir.mkdir(exist_ok=True)

    moved, skipped = 0, 0
    for fname in ctx["ar_files"]:
        src = ROOT / fname
        new_name = fname[3:]  # supprime "ar-"
        dst = ar_dir / new_name

        if not src.exists():
            log(report, f"  SKIP {fname} (source absente)")
            skipped += 1
            continue

        if dst.exists():
            log(report, f"  SKIP {fname} → ar/{new_name} (déjà migré)")
            skipped += 1
            continue

        log(report, f"  MOVE {fname}  →  ar/{new_name}")
        if apply:
            try:
                subprocess.run(
                    ["git", "mv", str(src.relative_to(ROOT)), str(dst.relative_to(ROOT))],
                    check=True, cwd=ROOT, capture_output=True, text=True,
                )
            except subprocess.CalledProcessError:
                # Fallback : si pas tracké git, déplacer manuellement
                shutil.move(str(src), str(dst))
        moved += 1

    log(report, f"\n  Total : {moved} déplacés, {skipped} sautés")


def phase_2_html(ctx, report, apply):
    log(report, "\n=== PHASE 2 : Réécriture liens HTML ===")
    ar_dir = ROOT / "ar"
    html_files = sorted(ROOT.glob("*.html"))
    if ar_dir.exists():
        html_files += sorted(ar_dir.glob("*.html"))

    total_repl, total_files = 0, 0
    for path in html_files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="latin-1")
        new_text, n = rewrite_text(text)
        if n > 0:
            log(report, f"  {path.relative_to(ROOT)} : {n} remplacements")
            total_repl += n
            total_files += 1
            if apply:
                path.write_text(new_text, encoding="utf-8")
    log(report, f"\n  Total : {total_repl} remplacements dans {total_files} fichiers")


def phase_3_assets(ctx, report, apply):
    log(report, "\n=== PHASE 3 : Sitemap + JS ===")
    assets = ["sitemap.xml", "cookie-consent.js", "js/drawer.js"]
    for asset in assets:
        path = ROOT / asset
        if not path.exists():
            log(report, f"  {asset} : introuvable, skip")
            continue
        text = path.read_text(encoding="utf-8")
        new_text, n = rewrite_text(text)
        log(report, f"  {asset} : {n} remplacements")
        if apply and n > 0:
            path.write_text(new_text, encoding="utf-8")


def phase_4_redirects(ctx, report, apply):
    log(report, "\n=== PHASE 4 : Redirects (.htaccess + _redirects) ===")

    # ----- .htaccess -----
    htaccess = ROOT / ".htaccess"
    if htaccess.exists():
        text = htaccess.read_text(encoding="utf-8")
        backup = ROOT / ".htaccess.bak"
        if apply and not backup.exists():
            backup.write_text(text, encoding="utf-8")
            log(report, "  Backup créé : .htaccess.bak")

        new_apache_block = (
            "# === Arabic subdirectory routing — POST-MIGRATION /ar/ ===\n"
            "# Homepage AR : /ar-index[.html] → /ar/\n"
            "RewriteRule ^ar-index\\.html$ /ar/ [R=301,L]\n"
            "RewriteRule ^ar-index$ /ar/ [R=301,L]\n"
            "# Pages internes avec .html\n"
            "RewriteRule ^ar-(.+)\\.html$ /ar/$1.html [R=301,L]\n"
            "# Pages internes extensionless (canonical)\n"
            "RewriteRule ^ar-([a-z0-9-]+)$ /ar/$1 [R=301,L]\n"
        )
        # Match: contiguous lines that are either AR-related comments OR RewriteRule ^ar...
        old_block = re.compile(
            r"(?:#[^\n]*(?:[Aa]rabic|/ar|ar-|hreflang)[^\n]*\n|RewriteRule \^ar[^\n]*\n)+",
        )
        new_text, n = old_block.subn(new_apache_block, text, count=1)
        if n == 0:
            log(report, "  ⚠️  .htaccess : bloc AR non trouvé (sera ajouté en fin de fichier)")
            new_text = text.rstrip() + "\n\n" + new_apache_block + "\n"
        else:
            log(report, "  .htaccess : bloc routing AR remplacé")
        if apply:
            htaccess.write_text(new_text, encoding="utf-8")

    # ----- _redirects (Netlify) -----
    redirects = ROOT / "_redirects"
    if redirects.exists():
        text = redirects.read_text(encoding="utf-8")
        backup = ROOT / "_redirects.bak"
        if apply and not backup.exists():
            backup.write_text(text, encoding="utf-8")
            log(report, "  Backup créé : _redirects.bak")

        new_netlify_block = (
            "# === Arabic subdirectory routing — POST-MIGRATION /ar/ ===\n"
            "# Homepage AR : sert /ar/index.html sans redirect (rewrite 200)\n"
            "/ar/                /ar/index.html                                   200\n"
            "/ar                 /ar/                                             301!\n"
            "# Legacy homepage\n"
            "/ar-index.html      /ar/                                             301!\n"
            "/ar-index           /ar/                                             301!\n"
            "# Pages internes : /ar-xxx[.html] → /ar/xxx[.html]\n"
            "/ar-*.html          /ar/:splat.html                                  301!\n"
            "/ar-*               /ar/:splat                                       301!\n"
        )
        # Match: contiguous lines that are either AR-related comments OR /ar... rules
        old_block = re.compile(
            r"(?:#[^\n]*(?:[Aa]rab|/ar|ar-|hreflang)[^\n]*\n|/ar[^\n]*\n)+",
        )
        new_text, n = old_block.subn(new_netlify_block, text, count=1)
        if n == 0:
            log(report, "  ⚠️  _redirects : bloc AR non trouvé (sera ajouté en fin de fichier)")
            new_text = text.rstrip() + "\n\n" + new_netlify_block + "\n"
        else:
            log(report, "  _redirects : bloc routing AR remplacé")
        if apply:
            redirects.write_text(new_text, encoding="utf-8")


def phase_5_validate(ctx, report, apply):
    log(report, "\n=== PHASE 5 : Validation post-migration ===")
    if not apply:
        log(report, "  (skip en DRY-RUN)")
        return

    files = sorted(ROOT.glob("*.html"))
    ar_dir = ROOT / "ar"
    if ar_dir.exists():
        files += sorted(ar_dir.glob("*.html"))
    files += [ROOT / "sitemap.xml"]
    for js in ["cookie-consent.js", "js/drawer.js"]:
        p = ROOT / js
        if p.exists():
            files.append(p)

    # Re-utilise le même pattern que la réécriture pour la validation
    suspects = []
    for path in files:
        if not path.exists():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="latin-1")
        for m in URL_PATTERN.finditer(text):
            suspects.append(f"{path.relative_to(ROOT)} : {m.group()}")

    if suspects:
        log(report, f"  ⚠️  {len(suspects)} occurrences AR résiduelles détectées :")
        for s in suspects[:30]:
            log(report, f"    {s}")
        if len(suspects) > 30:
            log(report, f"    ... et {len(suspects) - 30} autres")
    else:
        log(report, "  ✅ 0 occurrence AR résiduelle")


PHASES = {
    "phase_0_audit": phase_0_audit,
    "phase_1_move": phase_1_move,
    "phase_2_html": phase_2_html,
    "phase_3_assets": phase_3_assets,
    "phase_4_redirects": phase_4_redirects,
    "phase_5_validate": phase_5_validate,
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="Exécute réellement (sinon dry-run)")
    ap.add_argument("--only", choices=list(PHASES.keys()), help="Ne joue qu'une phase")
    args = ap.parse_args()

    if not (ROOT / "sitemap.xml").exists():
        sys.exit("❌ sitemap.xml introuvable — lancer depuis la racine du projet")

    mode = "APPLY" if args.apply else "DRY-RUN"
    report_path = ROOT / "migration-report.txt"

    with report_path.open("w", encoding="utf-8") as report:
        log(report, f"# Migration AR — Rapport ({mode})")
        log(report, f"# Racine : {ROOT}")

        ctx = phase_0_audit(report, args.apply)

        if args.only:
            phases_to_run = [args.only]
        else:
            phases_to_run = ["phase_1_move", "phase_2_html", "phase_3_assets",
                             "phase_4_redirects", "phase_5_validate"]

        for name in phases_to_run:
            if name == "phase_0_audit":
                continue
            PHASES[name](ctx, report, args.apply)

        log(report, f"\n=== FIN ({mode}) ===")

    print(f"\n✅ Rapport : {report_path}")
    print(f"Mode : {mode}")
    if not args.apply:
        print("Pour exécuter réellement : python3 migrate.py --apply")


if __name__ == "__main__":
    main()
