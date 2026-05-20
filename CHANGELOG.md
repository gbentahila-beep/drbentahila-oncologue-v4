# CHANGELOG — drbentahila-oncologue.ma

Journal des modifications notables du site.

## 2026-05-19 — Suppression des superlatifs déontologiquement risqués

Conformément au Code de déontologie médicale marocain (interdiction de toute procédure de comparaison ou de classement), retrait des superlatifs revendiquant une supériorité personnelle ou institutionnelle. Les comparatifs cliniques (« meilleur pronostic », « meilleure tolérance », etc.) sont **conservés** : ce sont des faits médicaux comparatifs documentés, pas des revendications sur la praticienne.

### Modifications appliquées

| Fichier | Avant | Après | Motif |
|---|---|---|---|
| `index.html` | formée dans les meilleurs centres oncologiques européens : Institut Gustave Roussy, Institut Curie, Hôpital Européen Geo… | formée à l'Institut Gustave Roussy, l'Institut Curie, l'Hôpital Européen Georges-Pompidou, le CHUV Lausanne et l'Institu… | FAQPage JSON-LD — supprimer "meilleurs centres", citer les institutions |
| `index.html` | <h3 class="tc-t">Les meilleurs protocoles européens à Casablanca</h3>           <p>Vous êtes soigné selon les standards … | <h3 class="tc-t">Protocoles oncologiques aux standards européens</h3>           <p>Une pratique alignée sur les recomman… | Trust card visible (FR) — neutraliser le superlatif + référencer ESMO/ESTRO |
| `index.html` | <div class="ti-label">Formée dans les meilleurs centres oncologiques européens</div> | <div class="ti-label">Formée à l'Institut Gustave Roussy, l'Institut Curie, le CHUV Lausanne et l'Institut Bergonié</div… | Label "institutions de formation" — citer plutôt que qualifier |
| `index.html` | تُعالَجين وفق معايير أعرق المراكز الأورامية الأوروبية | تُعالَجين وفق معايير المراكز الأورامية الأوروبية (ESMO، ESTRO) | Hero AR — supprimer "أعرق" (le plus prestigieux) |
| `index.html` | تكوّنت في أعرق المراكز الأورامية الأوروبية | تكوّنت في معاهد غوستاف روسي وكوري وبرغونيي و CHUV لوزان | Label AR institutions — citer les noms |
| `a-propos-casablanca.html` | afin de prendre la meilleure décision thérapeutique pour chaque situation | afin de définir la stratégie thérapeutique la plus adaptée à chaque situation | a-propos — éviter la revendication "meilleure décision" |
| `a-propos-casablanca.html` | Docteur en médecine de la Sorbonne Université à Paris, ancienne interne des Hôpitaux de Paris (AP-HP), elle a été formée… | Docteur en médecine de la Sorbonne Université à Paris, ancienne interne des Hôpitaux de Paris (AP-HP), elle a été formée… | a-propos — citer les institutions plutôt que les qualifier |
| `a-propos-casablanca.html` | pour confronter les expertises et choisir la meilleure stratégie thérapeutique | pour confronter les expertises et définir la stratégie thérapeutique la plus adaptée | a-propos — éviter "meilleure stratégie" |
| `ar-a-propos-casablanca.html` | وقد تكوّنت في أفضل المراكز الأوروبية لعلاج الأورام | وقد تكوّنت في معهد غوستاف روسي ومعهد كوري والمستشفى الأوروبي جورج بومبيدو و CHUV لوزان ومعهد برغونيي | a-propos AR — citer les institutions |
| `cancer-sein-casablanca.html` | Cette technique, utilisée aux meilleurs centres oncologiques (Institut Gustave Roussy, Institut Curie), représente l'éta… | Cette technique, utilisée à l'Institut Gustave Roussy et à l'Institut Curie, représente l'état de l'art en radiothérapie… | cancer-sein — citer les centres au lieu de les qualifier |
| `ar-cancer-sein-casablanca.html` | هذه التقنية، المستخدمة في أفضل المراكز الأورام (معهد غوستاف روسي، معهد كوري)، تمثل أحدث ما توصلت إليه تقنيات الحماية الق… | هذه التقنية، المستخدمة في معهد غوستاف روسي ومعهد كوري، تمثل أحدث ما توصلت إليه تقنيات الحماية القلبية في العلاج الإشعاعي | cancer-sein AR — citer les centres |

### Stratégie SEO préservée

Plutôt que de qualifier les centres (« les meilleurs »), les noms d'institutions sont désormais cités explicitement (Institut Gustave Roussy, Institut Curie, CHUV Lausanne, Institut Bergonié, Hôpital Européen Georges-Pompidou). Les requêtes longue-traîne associées (« oncologue formée à Curie Casablanca », « radiothérapie standards européens », etc.) sont ainsi mieux servies sans revendication frontale.

### Conservés (faits cliniques comparatifs, pas des revendications personnelles)

- **meilleur pronostic** — cancer-larynx, cancer-oropharynx, cancers-orl — *Comparatif médical factuel (HPV+, localisation glottique)*
- **Meilleure qualité de vie / santé cardiovasculaire** — cancer-sein DIBH — *Outcome comparatif documenté de la technique DIBH*
- **un meilleur résultat esthétique** — cancer-sein JSON-LD FAQ — *Comparatif chirurgical (tumorectomie vs mastectomie)*
- **une meilleure préservation fonctionnelle et esthétique** — cancer-vulve — *Outcome comparatif des techniques modernes*
- **une bien meilleure tolérance que la chirurgie** — metastases-pulmonaires — *Comparatif clinique SBRT vs chirurgie*
- **un meilleur contrôle (schwannome)** — schwannome — *Outcome comparatif radiochirurgie vs chirurgie ouverte*
- **le meilleur relais (assistant social)** — radiotherapie-prix-maroc — *Tiers neutre — pas une revendication médicale*
- **la meilleure organisation** — travailler-pendant-radiotherapie — *Conseil pratique au patient — neutre*
- **une meilleure compréhension** — traitement-cancer-maroc — *Concerne la compréhension du patient*
- **dans les meilleures conditions possibles** — patients-africains, traitement-cancer-maroc — *Formule générique sans portée comparative*
- **Avis patient "oncologue d'exception" / "meilleures oncologues à Casablanca"** — index.html (#temoignages + JSON-LD Review) — *Contenu généré par l'utilisateur (Google Reviews authentiques) — falsifier serait illégal*
- **"الأفضل في منتصف الدورة"** — ar-cancer-sein-traitement — *Conseil de timing pour mammographie — médical neutre*
- **"رقم 1" (loi 131-13)** — ar-mentions-legales — *Référence à un numéro de loi — pas un ranking*

---

