#!/usr/bin/env python3
"""Retire les phrases sur le règlement de la consultation (demande du Dr Bentahila, nov. 2026) et le paragraphe
« Prise en charge » du bloc « Le rôle du Dr Bentahila », déjà présent dans l'essentiel et la FAQ."""
import glob
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from outils_pages import lire, ecrire  # noqa: E402

REMPLACEMENTS = [
    # bloc « rôle » : puce Prise en charge entière
    (r"<li><strong>Prise en charge :</strong> la consultation se règle sur place.*?</li>", ""),
    # paragraphe « Consultations et traitements à ... » : phrase finale sur la prise en charge
    (r" La consultation se règle sur place ; les traitements sont couverts selon votre caisse \([^)]*\) après accord "
     r"préalable, et la reconnaissance en ALD réduit la part restant à votre charge\.", ""),
    # FAQ « Comment fonctionne la prise en charge » (visible et données structurées)
    (r"La consultation se règle sur place ; le médecin remplit la feuille de soins de votre mutuelle pour le "
     r"remboursement\. ", ""),
    # FAQ accueil, parcours
    (r"La consultation se règle sur place ; le médecin remplit la feuille de soins de votre mutuelle\. ", ""),
    # FAQ générale
    (r"La consultation se règle sur place et vous est remboursée selon votre couverture : le médecin remplit la "
     r"feuille de soins\. ", ""),
    # pages de prix : FAQ « Dois-je avancer les frais ? »
    (r" La consultation, elle, se règle sur place ; le médecin remplit la feuille de soins de votre mutuelle( pour le "
     r"remboursement)?\.", ""),
    (r"Non pour la radiothérapie : ", "Non : "),
    (r"Non pour la chimiothérapie : ", "Non : "),
    # pages de prix : lignes « Consultation » des tableaux et étapes
    (r'<tr><td data-label="[^"]*">Consultation</td><td data-label="[^"]*">Réglée sur place.*?</td></tr>', ""),
    (r" Elle se règle sur place\.", ""),
    # parcours (puce informations pratiques)
    (r"consultation réglée sur place \(le médecin remplit la feuille de soins de votre mutuelle\) ; radiothérapie",
     "radiothérapie"),
    # arabe
    (r'<tr><td data-label="[^"]*">الاستشارة</td><td data-label="[^"]*">تُؤدّى في عين المكان.*?</td></tr>', ""),
    (r" أما الاستشارة، فتُؤدّى في عين المكان، ويملأ الطبيب ورقة العلاج الخاصة بتعاضديتك( لاسترجاع المصاريف)?\.", ""),
    (r"لا بالنسبة للعلاج بالأشعة: ", "لا: "),
    (r"لا بالنسبة للعلاج الكيميائي: ", "لا: "),
    (r" وتُؤدّى في عين المكان\.", ""),
    (r"الاستشارة تُؤدّى في عين المكان؛ والعلاجات", "العلاجات"),
]


def main():
    for f in sorted(glob.glob("*.html") + glob.glob("ar/*.html")):
        s = lire(f)
        o = s
        for motif, repl in REMPLACEMENTS:
            s = re.sub(motif, repl, s, flags=re.S)
        # contact : la question sur le remboursement de la consultation disparaît
        s = re.sub(r"<details><summary>La consultation est-elle remboursée \?</summary>.*?</details>", "", s,
                   flags=re.S)
        if s != o:
            ecrire(f, s)
            print("modifié", f)


if __name__ == "__main__":
    main()
