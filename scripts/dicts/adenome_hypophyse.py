"""Dictionnaire de traduction pour adenome-hypophyse-casablanca.html.

Ordre : phrases composées EN PREMIER, puis termes singuliers.
- "non fonctionnel" avant "fonctionnel"
- "macroadénome"/"microadénome" avant "adénome"
- "hypophysaire" avant "hypophyse"
- "selle turcique" avant "selle"
- "chiasma optique" avant "chiasma"
"""

DICT = [
    # Phrases composées d'abord
    ("chiasma optique", "التصالب البصري"),
    ("sinus caverneux", "الجيب الكهفي"),
    ("selle turcique", "السرج التركي"),
    ("maladie de Cushing", "داء كوشينغ"),
    ("syndrome de Cushing", "متلازمة كوشينغ"),
    ("hormone de croissance", "هرمون النمو"),
    ("agonistes dopaminergiques", "ناهضات الدوبامين"),
    ("trans-sphénoïdale", "عبر الوتدي"),
    ("tests dynamiques", "اختبارات ديناميكية"),
    ("acuité visuelle", "حدة البصر"),
    ("champ visuel", "المجال البصري"),
    ("non fonctionnel", "غير نشط"),
    ("non fonctionnels", "غير نشطين"),
    # Composés taille (avant 'adénome')
    ("macroadénome", "ورم كبير"),
    ("macroadénomes", "أورام كبيرة"),
    ("microadénome", "ورم صغير"),
    ("microadénomes", "أورام صغيرة"),
    # Termes simples spécifiques
    ("prolactinome", "ورم البرولاكتين"),
    ("prolactinomes", "أورام البرولاكتين"),
    ("hypopituitarisme", "قصور الغدة النخامية"),
    ("acromégalie", "ضخامة الأطراف"),
    ("endocrinologue", "طبيب الغدد"),
    ("endoscopique", "بالمنظار"),
    ("galactorrhée", "ثر اللبن"),
    ("aménorrhée", "انقطاع الطمث"),
    ("vergetures", "تشققات الجلد"),
    # 'hypophysaire' avant 'hypophyse'
    ("hypophysaires", "نخامية"),
    ("hypophysaire", "نخامي"),
    ("hypophyse", "الغدة النخامية"),
    # Sphénoïdale avant Sphénoïde
    ("sphénoïdale", "الوتدية"),
    ("sphénoïde", "الوتدي"),
    # 'adénome' après ses composés
    ("adénomes", "أورام غدية"),
    ("adénome", "ورم غدي"),
    # 'fonctionnel' après 'non fonctionnel'
    ("fonctionnels", "نشطين"),
    ("fonctionnel", "نشط"),
    # Autres
    ("radiochirurgie", "جراحة إشعاعية"),
    ("desmopressine", "ديزموبريسين"),
    ("cortisone", "الكورتيزون"),
    ("kystique", "كيسي"),
    ("excès", "فرط"),
    # 'selle' tout seul après 'selle turcique'
    ("selle", "السرج"),
]
