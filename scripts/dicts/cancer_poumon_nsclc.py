"""Dict cancer poumon NSCLC. Ordre composé→simple, pluriels AVANT singuliers."""

DICT = [
    # Composés
    ("Métastases cérébrales", "نقائل دماغية"),
    ("métastases cérébrales", "نقائل دماغية"),
    ("Kinésithérapie respiratoire", "ترويض التنفس"),
    ("kinésithérapie respiratoire", "ترويض التنفس"),
    ("thérapie ciblée", "علاج موجه"),
    ("Thérapie ciblée", "علاج موجه"),
    # Simples — pluriels avant singuliers
    ("métastases", "نقائل"),
    ("lobectomie", "استئصال فص من الرئة"),
    ("segmentectomie", "استئصال قطعة"),
    ("transthoracique", "عبر الصدر"),
    ("bronchique", "قصبي"),
    ("germinale", "وراثية"),
    ("Mutations", "طفرات"),
    ("mutations", "طفرات"),
    ("Mutation", "طفرة"),
    ("mutation", "طفرة"),
    ("cérébrales", "دماغية"),
    ("amiante", "الأسبست"),
    ("radon", "الرادون"),
    # Anapath déjà connu, on garde
]
