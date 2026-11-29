#!/usr/bin/env python3
"""Corrige les textes sur la prise en charge financière (règles fournies par le Dr Bentahila, novembre 2026).

Règles :
- consultation : réglée sur place, feuille de soins de la mutuelle remplie par le médecin, pas d'accord préalable ;
- radiothérapie et chimiothérapie : accord préalable envoyé avant le début, taux selon la couverture
  (CNSS, qui gère l'AMO, CNOPS, FAR, mutuelle privée ou complémentaire), pas d'avance de frais une fois l'accord obtenu ;
- ALD : demande à faire auprès de la caisse ; réduit la part restant à charge (en général 5 % contre 30 %) ;
- radiothérapie externe : les techniques IMRT et VMAT peuvent entraîner un supplément, parfois remboursé par
  les mutuelles privées ou complémentaires (pas de supplément pour la curiethérapie ni la stéréotaxie) ;
- certaines thérapies ciblées ou hormonothérapies ne sont pas prises en charge ;
- immunothérapie : pas prise en charge, demande à l'ANAM possible.

Usage : python3 scripts/design/prise_en_charge.py  (traite toutes les pages françaises)
"""
import glob
import json
import re

CAISSES = "CNSS, CNOPS, FAR ou mutuelle privée"

EST_GENERAL = ("<li><strong>Est-ce pris en charge ?</strong> En grande partie, selon votre couverture ("
               + CAISSES + "), après accord préalable de votre caisse. La reconnaissance en affection de longue durée "
               "(ALD), à demander, réduit fortement la part restant à votre charge.</li>")

EST_SPECIFIQUE = {
    "radiotherapie-externe-casablanca.html":
        EST_GENERAL.replace("</li>", " En radiothérapie externe, les techniques IMRT et VMAT peuvent entraîner un "
                                     "supplément, parfois remboursé par les mutuelles privées ou complémentaires.</li>"),
    "chimiotherapie-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Oui, selon votre couverture (" + CAISSES + "), après un "
        "accord préalable envoyé avant la première séance : vous n'avancez pas les frais. La reconnaissance en ALD, à "
        "demander, réduit la part restant à votre charge.</li>",
    "hormonotherapie-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Cela dépend du médicament : certaines hormonothérapies sont "
        "couvertes par votre caisse, d'autres ne le sont pas. Votre médecin vous le précise avant de commencer.</li>",
    "immunotherapie-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Non, l'immunothérapie n'est pas prise en charge par les "
        "caisses. Une demande peut être faite auprès de l'ANAM (Agence nationale de l'assurance maladie).</li>",
    "therapies-ciblees-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Cela dépend du médicament : certaines thérapies ciblées sont "
        "couvertes après accord préalable, d'autres ne sont pas prises en charge. Votre médecin vous le précise avant "
        "de commencer.</li>",
    "curietherapie-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Oui, comme la radiothérapie : selon votre couverture, après "
        "accord préalable de votre caisse.</li>",
    "radiotherapie-igrt-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Le guidage par l'image fait partie du traitement de "
        "radiothérapie et suit les mêmes règles : accord préalable, taux selon votre couverture.</li>",
    "radiotherapie-stereotaxique-sbrt-casablanca.html":
        "<li><strong>Est-ce pris en charge ?</strong> Comme la radiothérapie classique, après accord préalable de "
        "votre caisse.</li>",
}

PEC = ("<li><strong>Prise en charge :</strong> la consultation se règle sur place et le médecin remplit la feuille "
       "de soins de votre mutuelle. La radiothérapie et la chimiothérapie sont couvertes selon votre caisse ("
       + CAISSES + "), après un accord préalable demandé avant le début du traitement : vous n'avancez pas les "
       "frais. Si votre cancer est reconnu en affection de longue durée (ALD), une demande à faire auprès de votre "
       "caisse, la part restant à votre charge est fortement réduite. Le secrétariat vous aide à préparer les "
       "demandes.</li>")
PEC_CHIMIO = PEC.replace("</li>", " Voir <a href=\"prix-chimiotherapie-casablanca-maroc\">la prise en charge de la "
                                  "chimiothérapie</a>.</li>")

PARA_SUITE = ("La consultation se règle sur place ; les traitements sont couverts selon votre caisse (" + CAISSES
              + ") après accord préalable, et la reconnaissance en ALD réduit la part restant à votre charge.")

Q_ANCIENNE = "Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?"
Q_NOUVELLE = "Comment fonctionne la prise en charge (CNSS, CNOPS, mutuelles) ?"
R_NOUVELLE = ("La consultation se règle sur place ; le médecin remplit la feuille de soins de votre mutuelle pour le "
              "remboursement. Pour la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée "
              "à votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR ou mutuelle privée) avant le début du traitement : "
              "une fois l'accord obtenu, vous n'avancez pas les frais et vous réglez seulement la part restant à "
              "votre charge. La reconnaissance en affection de longue durée (ALD), à demander à votre caisse, réduit "
              "fortement cette part : en général 5 % du tarif avec l'ALD, contre 30 % sans, selon les caisses. "
              "Certaines techniques ou certains médicaments peuvent rester en partie à votre charge : le secrétariat "
              "vous renseigne avant de commencer.")

META_ANCIEN = "Prise en charge AMO, CNSS, CNOPS."
META_NOUVEAU = "Prise en charge CNSS, CNOPS, mutuelles."
META_ANCIEN_2 = "et prise en charge AMO, CNSS, CNOPS."
META_NOUVEAU_2 = "et prise en charge CNSS, CNOPS."


def json_maj(s):
    def maj(m):
        d = json.loads(m.group(2))
        change = [False]

        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "Question" and x.get("name") == Q_ANCIENNE:
                    x["name"] = Q_NOUVELLE
                    x["acceptedAnswer"]["text"] = R_NOUVELLE
                    change[0] = True
                for k, v in list(x.items()):
                    if isinstance(v, str) and (META_ANCIEN in v or META_ANCIEN_2 in v):
                        x[k] = v.replace(META_ANCIEN_2, META_NOUVEAU_2).replace(META_ANCIEN, META_NOUVEAU)
                        change[0] = True
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
        if not change[0]:
            return m.group(0)
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return re.sub(r'(<script[^>]*type=application/ld\+json[^>]*>)(.*?)</script>', maj, s, flags=re.S)


def traiter(f):
    s = open(f, encoding="utf-8").read()
    o = s
    est = EST_SPECIFIQUE.get(f, EST_GENERAL)
    s = re.sub(r"<li><strong>Est-ce pris en charge\s*\?</strong>.*?</li>", lambda m: est, s, flags=re.S)
    if f != "a-propos-casablanca.html":
        pec = PEC_CHIMIO if f == "chimiotherapie-casablanca.html" else PEC
        s = re.sub(r"<li><strong>Prise en charge\s*:\s*</strong>.*?</li>", lambda m: pec, s, flags=re.S)
    # paragraphe « Consultations et traitements à ... » suivi d'une phrase sur la prise en charge
    s = re.sub(r"(<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa[^<]*?"
               r"\(Sidi Bernoussi\)\.) (?:Prise en charge par l'AMO[^<]*|Le [^<]*\(ALD\)[^<]*)</p>",
               lambda m: m.group(1) + " " + PARA_SUITE + "</p>", s)
    # question de FAQ visible
    s = re.sub(r'(<details class="acc-it"(?: open="")?><summary>)' + re.escape(Q_ANCIENNE)
               + r'(</summary><div class="acc-body">).*?(</div></details>)',
               lambda m: m.group(1) + Q_NOUVELLE + m.group(2) + R_NOUVELLE + m.group(3), s, flags=re.S)
    s = s.replace(META_ANCIEN_2, META_NOUVEAU_2).replace(META_ANCIEN, META_NOUVEAU)
    s = json_maj(s)
    if s != o:
        open(f, "w", encoding="utf-8").write(s)
        return True
    return False


if __name__ == "__main__":
    n = sum(traiter(f) for f in sorted(glob.glob("*.html")))
    print(n, "pages modifiées")
