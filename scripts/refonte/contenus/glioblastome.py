from _modele_a import page_a, FAQ_ALD

NOM = "le glioblastome"
CONTENT = page_a(
    fichier="glioblastome-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Une tumeur maligne qui naît dans le cerveau. C'est une maladie sérieuse, "
        "mais un traitement bien conduit permet souvent de la contrôler pendant une période prolongée.",
        "<strong>Quels traitements ?</strong> La chirurgie quand elle est possible, puis une radiothérapie associée à "
        "une chimiothérapie en comprimés.",
        "<strong>Pourquoi chaque patient est différent ?</strong> L'âge, l'état général, l'étendue de l'opération et "
        "le profil de la tumeur guident le traitement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, compte-rendu "
        "d'opération et d'analyse) à Casablanca.",
    ],
    comprendre=(
        "<p>Le glioblastome est la tumeur maligne la plus fréquente qui naît dans le cerveau chez l'adulte. Il se "
        "développe à partir des cellules qui soutiennent les neurones.</p>"
        "<h3>Les signes</h3>"
        "<p>Maux de tête inhabituels, crises d'épilepsie, faiblesse d'un côté du corps, troubles du langage, de la "
        "vision ou du comportement. Ils s'installent souvent en quelques semaines.</p>"
        "<h3>Le profil de la tumeur</h3>"
        "<p>L'IRM fait suspecter le diagnostic, mais seule l'analyse d'un fragment de la tumeur (obtenu par "
        "l'opération ou une biopsie) le confirme. Cette analyse étudie aussi certains marqueurs de la tumeur, qui "
        "indiquent notamment sa sensibilité à la chimiothérapie.</p>"
    ),
    examens=[
        ["IRM du cerveau", "Voir la tumeur, sa taille et sa position"],
        ["Opération ou biopsie", "Confirmer le diagnostic et analyser la tumeur"],
        ["Analyse des marqueurs de la tumeur", "Prévoir sa sensibilité à la chimiothérapie"],
        ["IRM après l'opération", "Mesurer ce qui reste de la tumeur avant la radiothérapie"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Quand elle est possible sans risque important pour les fonctions du cerveau, le neurochirurgien retire la "
        "tumeur le plus complètement possible. Sinon, une biopsie permet d'obtenir le diagnostic.</p>"
        "<h3>La radiothérapie et la chimiothérapie</h3>"
        "<p>Quelques semaines après l'opération commence le traitement de référence : une "
        "<a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> du cerveau, en séances quotidiennes pendant "
        "environ 6 semaines, associée à une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> en comprimés. La "
        "chimiothérapie est ensuite poursuivie seule pendant plusieurs mois.</p>"
        "<p>Pour les personnes âgées ou fatiguées, un traitement plus court est souvent proposé.</p>"
        "<h3>Les soins de support</h3>"
        "<p>Des médicaments peuvent réduire le gonflement autour de la tumeur ou prévenir les crises d'épilepsie. La "
        "kinésithérapie, l'orthophonie et un soutien psychologique font partie de la prise en charge.</p>"
        "<h3>En cas de récidive</h3>"
        "<p>Plusieurs options peuvent être discutées : nouvelle opération, nouvelle radiothérapie très précise, "
        "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> ou chimiothérapie, selon la situation.</p>"
    ),
    quotidien=[
        ("Vais-je perdre mes capacités intellectuelles ?",
         "La tumeur et la radiothérapie peuvent affecter la mémoire, la concentration ou l'humeur. Les techniques "
         "modernes limitent ces effets, et un accompagnement cognitif peut être proposé."),
        ("Vais-je perdre mes cheveux ?",
         "Oui, dans la zone traitée par la radiothérapie. Ils repoussent souvent, en partie ou complètement, dans les "
         "mois qui suivent."),
        ("Puis-je conduire ?",
         "En cas de crise d'épilepsie ou de troubles de la vision ou de la force, la conduite est déconseillée. Parlez-en "
         "avec votre médecin."),
        ("Comment soutenir mon proche ?",
         "La maladie touche toute la famille. Un soutien psychologique et social peut être proposé aux proches, à "
         "toutes les étapes."),
    ],
    faq=[
        ("Le glioblastome se soigne-t-il ?",
         "Il ne se guérit généralement pas, mais le traitement associant chirurgie, radiothérapie et chimiothérapie "
         "permet souvent de contrôler la maladie pendant une période prolongée, en préservant la qualité de vie."),
        ("Combien de temps dure la radiothérapie ?",
         "En général environ 6 semaines, du lundi au vendredi. Un schéma plus court est proposé aux personnes âgées "
         "ou fatiguées."),
        ("Pourquoi analyser les marqueurs de la tumeur ?",
         "Ils renseignent sur la sensibilité de la tumeur à la chimiothérapie et aident à choisir le traitement le plus "
         "adapté."),
        ("La chimiothérapie se prend-elle à la maison ?",
         "Oui, il s'agit de comprimés, pris pendant la radiothérapie puis par cures de quelques jours chaque mois."),
        ("Que faire en cas de récidive ?",
         "Plusieurs options sont discutées selon la situation : nouvelle opération, nouvelle radiothérapie, thérapie "
         "ciblée ou chimiothérapie."),
        FAQ_ALD(NOM),
    ],
    coordination="votre neurochirurgien, votre neurologue et les autres médecins qui vous suivent",
    apporter="IRM avant et après l'opération (avec les images sur CD ou clé USB), comptes-rendus d'opération et "
             "d'analyse, liste de vos médicaments",
    cta_titre="On vient de vous annoncer un glioblastome ?",
    description="Glioblastome à Casablanca : signes, IRM, chirurgie, radiothérapie et chimiothérapie, soins de "
                "support. Prise en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
)
