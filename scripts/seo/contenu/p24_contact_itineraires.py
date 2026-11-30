"""Contact : lien « Itinéraire Google Maps » pour l'Hôpital Cheikh Khalifa (même lien que l'accueil) et, pour les deux
hôpitaux, le lien sur sa propre ligne, entre l'adresse et « Lun – Ven · Sur rendez-vous »."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

ICONE = ('<svg viewbox="0 0 24 24" aria-hidden=true fill=none stroke=currentColor stroke-width=2>'
         '<path d="M3 11l18-8-8 18-2-8-8-2z"/></svg>')


def ligne(url):
    return f'<div class=rdv2-info-row>{ICONE}<span><a href="{url}" rel=noopener target=_blank>Itinéraire Google Maps</a></span></div>'


F = "contact.html"
s = lire(F)
s = remplacer(s, "<span>Casa Oum Rabii, Avenue Mohamed Taieb Naciri, <strong>Hay Hassani</strong></span></div>",
              "<span>Casa Oum Rabii, Avenue Mohamed Taieb Naciri, <strong>Hay Hassani</strong></span></div>"
              + ligne("https://maps.app.goo.gl/g7M7EaVAkp2cmW3i7"))
s = remplacer(s, '<span>Boulevard du Maghreb Arabe, Sidi Bernoussi, Casablanca · <a href="https://maps.app.goo.gl/Lnyy2DgucrrvQGXc9" '
                 "rel=noopener target=_blank>Itinéraire Google Maps</a></span></div>",
              "<span>Boulevard du Maghreb Arabe, Sidi Bernoussi, Casablanca</span></div>"
              + ligne("https://maps.app.goo.gl/Lnyy2DgucrrvQGXc9"))
ecrire(F, s)
print("ok", F)
