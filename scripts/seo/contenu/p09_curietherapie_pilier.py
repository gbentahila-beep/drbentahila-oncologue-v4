"""Étape 5 — page pilier « Curiethérapie » : page mère des deux nouvelles pages (gynécologique, prostate).
Titre/H1 validés, pratique réelle du Dr (haut débit ; Cheikh Khalifa sur place, clinique partenaire pour l'Hôpital Général),
liens vers les nouvelles pages (tableau, paragraphe, pages liées, « Suivant »), FAQ « radioactif » corrigée."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq_reponse  # noqa: E402

F = "curietherapie-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Curiethérapie à Casablanca : guide patient | Dr Bentahila"
NOUVEAU_TITRE = "Curiethérapie à Casablanca : col, endomètre, prostate"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Curiethérapie (brachythérapie) à Casablanca : guide patient, modalités et indications"
NOUVEAU_H1 = "Curiethérapie (brachythérapie) à Casablanca : col, endomètre, prostate"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Curiethérapie à haut débit à Casablanca : col de l'utérus, endomètre, prostate. Déroulement, effets, "
                   "prise en charge. Dr Rita Bentahila.")
s = remplacer(s,
    '<p class="pg-lead">Curiethérapie à Casablanca : radiothérapie interne pour le col de l\'utérus, l\'endomètre, la prostate. Déroulement et effets.</p>',
    '<p class="pg-lead"><strong>La curiethérapie est une radiothérapie « de l\'intérieur ».</strong> Le Dr Rita Bentahila la réalise '
    "à haut débit à Casablanca, pour les cancers du col de l'utérus, de l'endomètre et de la prostate.</p>")

s = remplacer(s,
    "<li><strong>Par grains permanents</strong> (pour certains cancers de la prostate) : de minuscules grains sont laissés en place et perdent progressivement leur activité.</li>",
    "<li><strong>Par grains permanents</strong> (pour certains cancers de la prostate) : de minuscules grains sont laissés en place et perdent "
    "progressivement leur activité. Le Dr Bentahila pratique, elle, la curiethérapie à haut débit.</li>")

s = remplacer(s,
    '<td data-label="Place de la curiethérapie">Essentielle en fin de traitement, après la radiothérapie et la chimiothérapie</td>',
    '<td data-label="Place de la curiethérapie">Essentielle en fin de traitement, après la radiothérapie et la chimiothérapie. '
    '<a href="curietherapie-gynecologique-casablanca">En savoir plus</a></td>')
s = remplacer(s,
    '<td data-label="Place de la curiethérapie">Après la chirurgie, pour réduire le risque de récidive au fond du vagin</td>',
    '<td data-label="Place de la curiethérapie">Après la chirurgie, pour réduire le risque de récidive au fond du vagin. '
    '<a href="curietherapie-gynecologique-casablanca">En savoir plus</a></td>')
s = remplacer(s,
    '<td data-label="Place de la curiethérapie">Seule ou associée à la radiothérapie externe</td>',
    '<td data-label="Place de la curiethérapie">Seule ou associée à la radiothérapie externe. '
    '<a href="curietherapie-prostate-casablanca">En savoir plus</a></td>')
s = remplacer(s,
    '<td data-label="Place de la curiethérapie">Dans certaines situations</td></tr></tbody></table></div></section>',
    '<td data-label="Place de la curiethérapie">Dans certaines situations</td></tr></tbody></table></div>'
    '<p>Pour le détail, voir la <a href="curietherapie-gynecologique-casablanca">curiethérapie gynécologique (col de l\'utérus, endomètre)</a> '
    'et la <a href="curietherapie-prostate-casablanca">curiethérapie de la prostate</a>.</p></section>')

s = remplacer(s,
    "<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa (Casablanca) "
    "et Hôpital Général de Casablanca (Sidi Bernoussi).</li>",
    "<li><strong>Où :</strong> consultations à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général de Casablanca "
    "(Sidi Bernoussi). La curiethérapie est réalisée à l'Hôpital Cheikh Khalifa ; pour les patients suivis à l'Hôpital Général, "
    "dans une clinique partenaire.</li>")

s = faq_reponse(s, "Suis-je radioactif après la séance ?",
                "Non. Le Dr Bentahila pratique la curiethérapie à haut débit : la source est retirée à la fin de chaque séance, "
                "et aucune précaution n'est nécessaire avec vos proches.")

s = remplacer(s,
    '<a class="rel-card" href="traitements-cancer-casablanca"><span class="rel-card-label">Catégorie</span><span class="rel-card-title">Traitements du cancer</span></a>',
    '<a class="rel-card" href="curietherapie-gynecologique-casablanca"><span class="rel-card-label">Traitement</span><span class="rel-card-title">Curiethérapie gynécologique</span></a>')
s = remplacer(s,
    '<a class="rel-card" href="radiotherapie-igrt-casablanca"><span class="rel-card-label">Traitement</span><span class="rel-card-title">Radiothérapie guidée par l\'image</span></a>',
    '<a class="rel-card" href="curietherapie-prostate-casablanca"><span class="rel-card-label">Traitement</span><span class="rel-card-title">Curiethérapie de la prostate</span></a>')
s = remplacer(s,
    '<a class="pnb pnb-r" href="traitements-cancer-casablanca"><div><span class="pnl">Suivant</span>Traitements du cancer</div>',
    '<a class="pnb pnb-r" href="curietherapie-gynecologique-casablanca"><div><span class="pnl">Suivant</span>Curiethérapie gynécologique</div>')

ecrire(F, s)
print("ok", F)
