"""À propos (Parcours et expertise) :
- H1 : retrait du tiret « — » entre « Dr Rita Bentahila » et « Oncologue Radiothérapeute à Casablanca » (déjà sur deux
  lignes) ; nom de la ProfilePage aligné sur le H1 ;
- photo : la légende passe SUR la photo, comme sur l'accueil (même composant h-portrait)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "a-propos-casablanca.html"
s = lire(F)
s = remplacer(s, "<h1 class=pg-h1>Dr Rita Bentahila <span class=ton>— Oncologue Radiothérapeute à Casablanca</span></h1>",
              "<h1 class=pg-h1>Dr Rita Bentahila <span class=ton>Oncologue Radiothérapeute à Casablanca</span></h1>")
s = remplacer(s, '"@type":"ProfilePage","@id":"https://drbentahila-oncologue.ma/a-propos-casablanca#webpage",'
                 '"url":"https://drbentahila-oncologue.ma/a-propos-casablanca","name":"Dr Rita Bentahila — Oncologue Radiothérapeute à Casablanca"',
              '"@type":"ProfilePage","@id":"https://drbentahila-oncologue.ma/a-propos-casablanca#webpage",'
              '"url":"https://drbentahila-oncologue.ma/a-propos-casablanca","name":"Dr Rita Bentahila Oncologue Radiothérapeute à Casablanca"')
s = remplacer(s, "<figure class=ap-photo>", "<figure class=h-portrait>")
s = remplacer(s, "<figcaption><span>Dr Rita Bentahila</span><span>Casablanca</span></figcaption>",
              "<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute à Casablanca</span></figcaption>")
ecrire(F, s)
print("ok", F)
