"""Nouvelle page (Google Ads, nov. 2026) : après une radiothérapie (récupération, suivi, vie quotidienne).
Requêtes couvertes : après radiothérapie, traitement après radiothérapie, post radiothérapie, sein après radiothérapie,
prostate après radiothérapie, douleurs après radiothérapie, fièvre après radiothérapie, radiothérapie dangereuse pour l'entourage.
Cohérent avec la page effets secondaires (pas de radioactivité en externe, soleil plusieurs mois, effets tardifs rares)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "apres-radiotherapie-casablanca",
    "date": "2026-11-30",
    "titre": "Après une radiothérapie : récupération, suivi et conseils",
    "description": "Après une radiothérapie : durée des effets, reprise des activités, suivi du sein et de la prostate, "
                   "signes qui doivent faire appeler.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Après une radiothérapie",
    "surtitre": "Guide patient",
    "h1": "Après une radiothérapie : récupération, suivi et vie quotidienne",
    "chapo": "<strong>La dernière séance est passée : la récupération commence.</strong> Les effets du traitement continuent "
             "souvent une à deux semaines, puis diminuent progressivement. Voici à quoi vous attendre dans les semaines et les mois "
             "qui suivent, comment se passe le suivi et quand il faut appeler.",
    "image": {"base": "faitgue-radiotherapie-casablanca", "avif": True, "alt": "Récupérer après une radiothérapie"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Les premières semaines</strong> : les effets peuvent encore augmenter un peu pendant une à deux semaines, puis "
            "ils diminuent. La peau guérit en général en quelques semaines.</li>"
            "<li><strong>La fatigue</strong> peut durer plusieurs semaines, parfois quelques mois : elle diminue progressivement.</li>"
            "<li><strong>Vous n'êtes pas radioactif</strong> après une radiothérapie externe : vous pouvez embrasser vos proches, y "
            "compris les enfants et les femmes enceintes.</li>"
            "<li><strong>Le suivi</strong> commence quelques semaines après la fin du traitement, puis s'espace.</li>"
            "<li><strong>Une fièvre, une plaie qui s'infecte ou une douleur nouvelle</strong> doivent faire appeler sans attendre.</li>"
            "</ul></div>"},
        {"id": "semaines", "court": "Les premières semaines", "titre": "Les premières semaines après la fin du traitement", "html":
            "<p>Les rayons continuent d'agir quelques jours après la dernière séance. Il est donc normal que la rougeur de la peau ou "
            "la gêne liée à la zone traitée soit encore marquée, voire un peu plus forte, pendant <strong>une à deux semaines</strong>. "
            "Ensuite, les choses s'améliorent :</p><ul>"
            "<li><strong>La peau</strong> : continuez les soins prescrits, une toilette douce et des vêtements amples. Elle guérit en "
            "quelques semaines ; elle peut rester un peu plus foncée ou plus ferme. Protégez la zone du soleil pendant plusieurs mois.</li>"
            '<li><strong>La fatigue</strong> : une activité physique douce chaque jour aide plus que le repos complet. Voir <a href="'
            'fatigue-radiotherapie-conseils-casablanca">nos conseils contre la fatigue</a>.</li>'
            "<li><strong>Les autres effets</strong> (bouche, gorge, vessie, intestin) diminuent eux aussi en quelques semaines. Gardez "
            'les conseils alimentaires tant qu\'ils sont utiles (<a href="radiotherapie-alimentation-casablanca">alimentation pendant '
            "la radiothérapie</a>).</li></ul>"},
        {"id": "quotidien", "court": "Reprendre ses activités", "titre": "Reprendre ses activités", "html":
            "<ul><li><strong>Le travail</strong> : selon la fatigue et le métier, souvent quelques semaines après la fin du traitement ; "
            "une reprise progressive est possible. Voir <a href=\"travailler-pendant-radiotherapie-casablanca\">travailler pendant une "
            "radiothérapie</a>.</li>"
            "<li><strong>Le sport</strong> : reprenez progressivement, en commençant par la marche. Évitez la piscine tant que la peau "
            "n'est pas complètement guérie.</li>"
            "<li><strong>La vie intime</strong> : elle peut reprendre dès que vous vous en sentez capable. Après une radiothérapie du "
            "bassin chez la femme, des dilatateurs et un lubrifiant aident à éviter que le vagin devienne plus étroit et plus sec : "
            "parlez-en en consultation.</li>"
            "<li><strong>Les voyages</strong> sont possibles ; emportez votre dernier compte rendu.</li></ul>"},
        {"id": "suivi", "court": "Le suivi", "titre": "Comment se passe le suivi ?", "html":
            "<p>Une première consultation a lieu en général <strong>quelques semaines après la fin</strong> du traitement, pour "
            "vérifier que les effets disparaissent. Ensuite, le suivi est régulier, le plus souvent tous les 3 à 6 mois les premières "
            "années, puis une fois par an. Il est organisé avec vos autres médecins (chirurgien, oncologue, médecin traitant).</p>"
            "<p>Les examens dépendent du cancer. Par exemple :</p><ul>"
            '<li><strong>Sein</strong> : un examen clinique et une mammographie chaque année. Après une radiothérapie, le sein peut '
            "rester un peu plus ferme, plus gonflé ou plus foncé pendant plusieurs mois : c'est fréquent et s'atténue avec le "
            'temps (<a href="cancer-sein-casablanca">cancer du sein</a>).</li>'
            "<li><strong>Prostate</strong> : un dosage du PSA tous les 3 à 6 mois au début. Le PSA baisse lentement, parfois sur un à "
            "deux ans, et une remontée passagère est possible : votre médecin interprète l'évolution sur plusieurs dosages. Des envies "
            "d'uriner plus fréquentes peuvent persister quelques semaines "
            '(<a href="cancer-prostate-casablanca">cancer de la prostate</a>).</li>'
            "<li><strong>Autres cancers</strong> : examen clinique et imagerie (scanner, IRM) au rythme prévu pour votre cancer.</li>"
            "</ul>"},
        {"id": "tardifs", "court": "Les effets tardifs", "titre": "Les effets qui peuvent apparaître plus tard", "html":
            "<p>Ils sont devenus rares grâce aux techniques actuelles, qui protègent mieux les organes voisins. Selon la zone, il peut "
            "s'agir d'une peau plus ferme, d'une bouche sèche, de troubles urinaires ou digestifs, ou d'une sécheresse vaginale. "
            "Ils peuvent apparaître des mois, voire des années après. Signalez tout symptôme nouveau et durable dans la zone "
            'traitée : la plupart se soignent. Voir <a href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la '
            "radiothérapie</a>.</p>"},
        {"id": "alerte", "court": "Quand appeler ?", "titre": "Quand appeler sans attendre ?", "html":
            "<ul><li>une fièvre au-dessus de 38,5 °C, surtout si vous recevez aussi une chimiothérapie ;</li>"
            "<li>une plaie de la peau qui suinte, s'étend ou sent mauvais ;</li>"
            "<li>une douleur nouvelle et forte, ou une douleur qui augmente au lieu de diminuer ;</li>"
            "<li>du sang dans les urines ou les selles, une diarrhée importante ;</li>"
            "<li>une impossibilité de manger ou de boire.</li></ul>"
            '<div class="cta-medical"><div><div>Un symptôme vous inquiète après votre radiothérapie ?</div><div>En cas d\'urgence, '
            "allez aux urgences. Sinon, contactez le secrétariat pour une consultation de suivi avec le Dr Rita Bentahila.</div></div>"
            '<a href="contact">Contact →</a></div>'},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Après la radiothérapie, elle assure "
        "votre suivi, traite les effets qui persistent et coordonne les examens avec vos autres médecins.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>Si vous habitez loin</strong> : les examens de contrôle peuvent souvent être faits près de chez vous ; un compte "
        "rendu détaillé est remis pour votre médecin.</li>"
        "<li><strong>À apporter</strong> aux consultations de suivi : vos derniers résultats d'examens et la liste de vos "
        "médicaments.</li></ul>",
    "faq": [
        ("Combien de temps durent les effets après une radiothérapie ?",
         "Ils peuvent encore augmenter un peu pendant une à deux semaines après la dernière séance, puis ils diminuent en quelques "
         "semaines. La fatigue peut durer plus longtemps, parfois quelques mois."),
        ("Suis-je dangereux pour mon entourage après une radiothérapie ?",
         "Non. Après une radiothérapie externe, vous n'êtes pas radioactif : vous pouvez être en contact avec vos proches, y compris "
         "les enfants et les femmes enceintes."),
        ("Quand reprendre le travail après une radiothérapie ?",
         "Cela dépend de la fatigue et de votre métier : souvent quelques semaines après la fin du traitement, parfois avec une "
         "reprise progressive."),
        ("Est-il normal d'avoir encore mal après une radiothérapie ?",
         "Une gêne dans la zone traitée est fréquente les premières semaines et diminue ensuite. Une douleur nouvelle, forte ou qui "
         "augmente doit être signalée sans attendre."),
        ("Comment se passe le suivi après une radiothérapie de la prostate ?",
         "Par un dosage du PSA tous les 3 à 6 mois au début. Le PSA baisse lentement, parfois sur un à deux ans ; une remontée "
         "passagère est possible et ne signifie pas forcément une récidive."),
        ("Le sein reste-t-il différent après une radiothérapie ?",
         "Il peut rester un peu plus ferme, plus gonflé ou plus foncé pendant plusieurs mois. C'est fréquent et cela s'atténue avec "
         "le temps. Le suivi comprend une mammographie chaque année."),
    ],
    "lexique": [
        ("Effet aigu", "effet qui apparaît pendant le traitement ou juste après, et qui disparaît en quelques semaines"),
        ("Effet tardif", "effet qui apparaît des mois ou des années après le traitement, devenu rare"),
        ("PSA", "protéine dosée dans le sang pour suivre un cancer de la prostate"),
        ("Fibrose", "tissu devenu plus ferme après une radiothérapie"),
        ("Dilatateur vaginal", "petit dispositif utilisé pour garder un vagin souple après une radiothérapie du bassin"),
    ],
    "sources": [
        ("Institut national du cancer (INCa) — Comprendre la radiothérapie, guide patients",
         "décrit les effets après le traitement et l'organisation du suivi."),
        ("SFRO — Informations pour les patients : après la radiothérapie",
         "donne les conseils de soins de la peau, de reprise des activités et de suivi."),
        ("ESMO — Recommandations de suivi après traitement (cancers du sein, de la prostate)",
         "fixent le rythme des consultations et des examens de contrôle."),
    ],
    "sujet": {"@type": "MedicalTherapy", "name": "Suivi après radiothérapie",
              "alternateName": ["Après une radiothérapie", "Récupération après radiothérapie"]},
    "precedent": ("Gérer la fatigue", "fatigue-radiotherapie-conseils-casablanca"),
    "suivant": ("Travailler pendant une radiothérapie", "travailler-pendant-radiotherapie-casablanca"),
    "liees": [("Article", "Effets secondaires de la radiothérapie", "effets-secondaires-radiotherapie-casablanca"),
              ("Article", "Gérer la fatigue", "fatigue-radiotherapie-conseils-casablanca"),
              ("Article", "Alimentation pendant la radiothérapie", "radiotherapie-alimentation-casablanca"),
              ("Article", "Travailler pendant une radiothérapie", "travailler-pendant-radiotherapie-casablanca"),
              ("Catégorie", "Radiothérapie", "radiotherapie-cancer-casablanca"),
              ("Article", "Dose et nombre de séances", "dose-radiotherapie-gray-seances")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
