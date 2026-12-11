"""Sources vérifiables : pour chaque nom de source affiché (balise <strong> de la liste « Sources »),
la référence publiée (citation courte, année, DOI) ou le site officiel de l'organisme.

Références vérifiées sur PubMed (DOI) en décembre 2026. Les sites officiels sont des pages d'accueil
ou des pages de rubrique stables. Utilisé par p50_sources_verifiables.py.
"""
P = {}
def A(cit, an, doi): return {"cit": cit, "an": an, "doi": doi}


def S(url, libelle, an=""): return {"url": url, "lib": libelle, "an": an}
ESMO_SEIN = A("Loibl S et al. Ann Oncol 2024;35:159-182", "2024", "10.1016/j.annonc.2023.11.016")
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines Breast Cancer."] = ESMO_SEIN
P["ESMO — Breast Cancer Clinical Practice Guidelines (sections hormonothérapie)."] = ESMO_SEIN
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Cervical Cancer."] = A("Lorusso D et al. ESMO Open 2026;11:108364", "2026", "10.1016/j.esmoop.2026.108364")
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : High-Grade Gliomas."] = A("Stupp R et al. Ann Oncol 2014;25 Suppl 3:iii93-101", "2014", "10.1093/annonc/mdu050")
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Localized and Metastatic Colon Cancer."] = A("Argilés G et al. Ann Oncol 2020;31:1291-1305", "2020", "10.1016/j.annonc.2020.06.022")
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Non-Small Cell Lung Cancer."] = A("Zer A et al. Ann Oncol 2025;36:1245-1262", "2025", "10.1016/j.annonc.2025.08.003")
ESMO_PROST = A("Walz J et al. Ann Oncol 2026;37:453-469", "2026", "10.1016/j.annonc.2025.12.009")
P["ESMO / EAU — Prostate Cancer Clinical Practice Guidelines."] = ESMO_PROST
OS = A("Coleman R et al. Ann Oncol 2020;31:1650-1663", "2020", "10.1016/j.annonc.2020.07.019")
P["ESMO — Bone Health in Cancer Patients Clinical Practice Guidelines."] = OS
P["ESMO — Bone health in cancer, recommandations de pratique clinique (2020)."] = OS
P["ESMO — Bone Sarcomas: ESMO–EURACAN–GENTURIS–ERN PaedCan Clinical Practice Guideline."] = A("Strauss SJ et al. Ann Oncol 2021;32:1520-1536", "2021", "10.1016/j.annonc.2021.08.1995")
P["ESMO — Soft Tissue and Visceral Sarcomas: ESMO–EURACAN–GENTURIS Clinical Practice Guideline."] = A("Gronchi A et al. Ann Oncol 2021;32:1348-1365", "2021", "10.1016/j.annonc.2021.07.006")
P["ESMO — Endometrial Cancer Clinical Practice Guidelines."] = A("Oaknin A et al. Ann Oncol 2022;33:860-877", "2022", "10.1016/j.annonc.2022.05.009")
ESMO_GASTRO = A("Al-Batran SE et al. Ann Oncol 2026;37:1585-1602", "2026", "10.1016/j.annonc.2026.09.015")
P["ESMO — Gastric Cancer Clinical Practice Guidelines."] = ESMO_GASTRO
P["ESMO — Oesophageal Cancer Clinical Practice Guidelines."] = ESMO_GASTRO
P["ESMO — Hepatocellular Carcinoma Clinical Practice Guidelines."] = A("Vogel A et al. Ann Oncol 2025;36:491-506", "2025", "10.1016/j.annonc.2025.02.006")
P["ESMO — Newly Diagnosed and Relapsed Epithelial Ovarian Cancer Clinical Practice Guidelines."] = A("González-Martín A et al. Ann Oncol 2023;34:833-848", "2023", "10.1016/j.annonc.2023.07.011")
P["ESMO — Rectal Cancer Clinical Practice Guidelines."] = A("Hofheinz RD et al. Ann Oncol 2025;36:1007-1024", "2025", "10.1016/j.annonc.2025.05.528")
P["ESMO — Renal Cell Carcinoma Clinical Practice Guidelines."] = A("Powles T et al. Ann Oncol 2024;35:692-706", "2024", "10.1016/j.annonc.2024.05.537")
P["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : Small Cell Lung Cancer."] = A("Dingemans AMC et al. Ann Oncol 2021;32:839-853", "2021", "10.1016/j.annonc.2021.03.207")
P["ESMO — Testicular Seminoma and Non-Seminoma Clinical Practice Guidelines."] = A("Oldenburg J et al. Ann Oncol 2022;33:362-375", "2022", "10.1016/j.annonc.2022.01.002")
P["ESMO — Pancreatic Cancer Clinical Practice Guidelines."] = A("Conroy T et al. Ann Oncol 2023;34:987-1002", "2023", "10.1016/j.annonc.2023.08.009")
P["ESMO — Recommandations sur le séquençage des tumeurs (NGS)."] = A("Mosele MF et al. Ann Oncol 2024;35:588-606", "2024", "10.1016/j.annonc.2024.04.005")
P["ESMO — Nasopharyngeal Carcinoma Clinical Practice Guidelines."] = A("Bossi P et al. Ann Oncol 2021;32:452-465", "2021", "10.1016/j.annonc.2020.12.007")
TCC = A("Machiels JP et al. Ann Oncol 2020;31:1462-1475", "2020", "10.1016/j.annonc.2020.07.011")
P["ESMO — Squamous Cell Carcinoma of the Head and Neck Clinical Practice Guidelines."] = TCC
P["ESMO — Squamous Cell Carcinoma of the Oral Cavity Clinical Practice Guidelines."] = TCC
P["ESMO — Management of Toxicities from Immunotherapy."] = A("Haanen J et al. Ann Oncol 2022;33:1217-1238", "2022", "10.1016/j.annonc.2022.10.001")
P["ESMO — Thyroid Cancer Clinical Practice Guidelines."] = A("Filetti S et al. Ann Oncol 2019;30:1856-1883", "2019", "10.1093/annonc/mdz400")
P["ESMO — Prise en charge de la douleur du cancer chez l'adulte, recommandations (2018)."] = A("Fallon M et al. Ann Oncol 2018;29 Suppl 4:iv166-iv191", "2018", "10.1093/annonc/mdy152")
FATIGUE = A("Fabi A et al. Ann Oncol 2020;31:713-723", "2020", "10.1016/j.annonc.2020.02.016")
VULVE = A("Oonk MHM et al. Int J Gynecol Cancer 2023;33:1023-1043", "2023", "10.1136/ijgc-2023-004486")
P["ESGO / ESTRO / ESP — Vulvar Cancer Guidelines (2023)."] = VULVE
VAGIN = A("Nout RA et al. Int J Gynecol Cancer 2023;33:1185-1202", "2023", "10.1136/ijgc-2023-004695")
P["ESGO / ESTRO / ESP — Guidelines for the management of patients with vaginal cancer (2023)."] = VAGIN
ENDO25 = A("Concin N et al. Lancet Oncol 2025;26:e423-e435", "2025", "10.1016/S1470-2045(25)00167-6")
# NCCN publié dans JNCCN (versions résumées) : Vaginal Cancer v2.2026
NCCN_VAGIN = A("Abu-Rustum NR et al. J Natl Compr Canc Netw 2026;24:101-126", "2026", "10.6004/jnccn.2026.0011")
P["NCCN — Vaginal Cancer Guidelines."] = NCCN_VAGIN
COL = A("Cibula D et al. Int J Gynecol Cancer 2023;33:649-666", "2023", "10.1136/ijgc-2023-004429")
P["ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer du col de l'utérus (2023)."] = COL
ENDO21 = A("Concin N et al. Int J Gynecol Cancer 2021;31:12-39", "2021", "10.1136/ijgc-2020-002230")
P["ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer de l'endomètre (2021)."] = ENDO21
P["ESGO / ESTRO / ESP — Guidelines for the management of patients with endometrial carcinoma (2020-2023)."] = ENDO21
P["ESGO — Quality Indicators for Ovarian Cancer Surgery."] = A("Fotopoulou C et al. Int J Gynecol Cancer 2020;30:436-440", "2020", "10.1136/ijgc-2020-001248")
ANTIEMET = A("Herrstedt J et al. Support Care Cancer 2023;32:57", "2023", "10.1007/s00520-023-08219-y")
J = "J Natl Compr Canc Netw"
def N(cit, an, doi): return A(cit.replace("JNCCN", J), an, doi)
NC = {
 "sein": N("Gradishar WJ et al. JNCCN 2026;24 (version 4.2026)", "2026", "10.6004/jnccn.2026.0033"),
 "snc": N("Nabors LB et al. JNCCN 2020;18:1537-1570", "2020", "10.6004/jnccn.2020.0052"),
 "col": N("Abu-Rustum NR et al. JNCCN 2025;23:549-573", "2025", "10.6004/jnccn.2025.0057"),
 "colon": N("Benson AB et al. JNCCN 2024;22 (version 3.2024)", "2024", "10.6004/jnccn.2024.0029"),
 "cbnpc": N("Riely GJ et al. JNCCN 2026;24 (version 4.2026)", "2026", "10.6004/jnccn.2026.0017"),
 "prostate": N("Spratt DE et al. JNCCN 2025;23:469-493", "2025", "10.6004/jnccn.2025.0052"),
 "cpc": N("Ganti AKP et al. JNCCN 2021;19:1441-1464", "2021", "10.6004/jnccn.2021.0058"),
 "douleur": N("Swarm RA et al. JNCCN 2025;23 (version 2.2025)", "2025", "10.6004/jnccn.2025.0032"),
 "vessie": N("Flaig TW et al. JNCCN 2026;24:186-203", "2026", "10.6004/jnccn.2026.0022"),
 "os": N("Biermann JS et al. JNCCN 2025;23 (version 2.2025)", "2025", "10.6004/jnccn.2025.0017"),
 "oeso": N("Ajani JA et al. JNCCN 2023;21:393-422", "2023", "10.6004/jnccn.2023.0019"),
 "estomac": N("Ajani JA et al. JNCCN 2025;23:169-191", "2025", "10.6004/jnccn.2025.0022"),
 "orl": N("Pfister DG et al. JNCCN 2020;18:873-898", "2020", "10.6004/jnccn.2020.0031"),
 "foie": N("Benson AB et al. JNCCN 2021;19:541-565", "2021", "10.6004/jnccn.2021.0022"),
 "rein": N("Motzer RJ et al. JNCCN 2022;20:71-90", "2022", "10.6004/jnccn.2022.0001"),
 "ovaire": N("Armstrong DK et al. JNCCN 2021;19:191-226", "2021", "10.6004/jnccn.2021.0007"),
 "pancreas": N("Ko AH et al. JNCCN 2026;24 (version 4.2026)", "2026", "10.6004/jnccn.2026.0046"),
 "rectum": N("Benson AB et al. JNCCN 2022;20:1139-1167", "2022", "10.6004/jnccn.2022.0051"),
 "stm": N("von Mehren M et al. JNCCN 2022;20:815-833", "2022", "10.6004/jnccn.2022.0035"),
 "testicule": N("Gilligan T et al. JNCCN 2019;17:1529-1554", "2019", "10.6004/jnccn.2019.0058"),
 "thyroide": N("Haddad RI et al. JNCCN 2022;20:925-951", "2022", "10.6004/jnccn.2022.0040"),
 "uterus": N("Abu-Rustum N et al. JNCCN 2023;21:181-209", "2023", "10.6004/jnccn.2023.0006"),
 "vulve": N("Abu-Rustum NR et al. JNCCN 2024;22:117-135", "2024", "10.6004/jnccn.2024.0013"),
}
for k, v in {
 "NCCN (National Comprehensive Cancer Network) — Breast Cancer Guidelines.": "sein",
 "NCCN — Breast Cancer / Prostate Cancer Guidelines.": "sein",
 "NCCN (National Comprehensive Cancer Network) — Central Nervous System Cancers.": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (adénomes hypophysaires).": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (craniopharyngiomes).": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (gliomes).": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (méningiomes).": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (métastases cérébrales).": "snc",
 "NCCN — Central Nervous System Cancers Guidelines (schwannomes).": "snc",
 "NCCN (National Comprehensive Cancer Network) — Cervical Cancer Guidelines.": "col",
 "NCCN Guidelines — Cervical Cancer, Endometrial Cancer, Prostate Cancer.": "col",
 "NCCN (National Comprehensive Cancer Network) — Colon Cancer Guidelines.": "colon",
 "NCCN (National Comprehensive Cancer Network) — NSCLC Guidelines.": "cbnpc",
 "NCCN — Non-Small Cell Lung Cancer / Site-Specific Metastasis Guidelines.": "cbnpc",
 "NCCN (National Comprehensive Cancer Network) — Prostate Cancer Guidelines.": "prostate",
 "NCCN (National Comprehensive Cancer Network) — Small Cell Lung Cancer Guidelines.": "cpc",
 "NCCN — Adult Cancer Pain Guidelines / Bone Cancer Guidelines.": "douleur",
 "NCCN — Adult Cancer Pain Guidelines / Central Nervous System Cancers (sections compression médullaire).": "douleur",
 "NCCN — Bladder Cancer Guidelines.": "vessie",
 "NCCN — Bone Cancer Clinical Practice Guidelines in Oncology.": "os",
 "NCCN — Esophageal and Esophagogastric Junction Cancers Guidelines.": "oeso",
 "NCCN — Gastric Cancer Guidelines.": "estomac",
 "NCCN — Head and Neck Cancers Guidelines (section Nasopharynx).": "orl",
 "NCCN — Head and Neck Cancers Guidelines.": "orl",
 "NCCN — Hepatobiliary Cancers Guidelines.": "foie",
 "NCCN — Kidney Cancer Guidelines.": "rein",
 "NCCN — Ovarian Cancer Including Fallopian Tube Cancer and Primary Peritoneal Cancer Guidelines.": "ovaire",
 "NCCN — Pancreatic Adenocarcinoma Guidelines.": "pancreas",
 "NCCN — Rectal Cancer Guidelines.": "rectum",
 "NCCN — Soft Tissue Sarcoma Clinical Practice Guidelines in Oncology.": "stm",
 "NCCN — Testicular Cancer Guidelines.": "testicule",
 "NCCN — Thyroid Carcinoma Guidelines.": "thyroide",
 "NCCN — Uterine Neoplasms Clinical Practice Guidelines in Oncology.": "uterus",
 "NCCN — Uterine Neoplasms Guidelines.": "uterus",
 "NCCN — Vulvar Cancer Guidelines.": "vulve",
}.items():
    P[k] = NC[v]
GLIOME = A("Weller M et al. Nat Rev Clin Oncol 2021;18:170-186", "2021", "10.1038/s41571-020-00447-z")
P["EANO (European Association of Neuro-Oncology) — Guidelines on Glioblastoma."] = GLIOME
P["EANO — European Association of Neuro-Oncology Guidelines on the diagnosis and treatment of adult diffuse gliomas."] = GLIOME
P["EANO — European Association of Neuro-Oncology Guidelines on the diagnosis and treatment of meningiomas."] = A("Goldbrunner R et al. Neuro Oncol 2021;23:1821-1834", "2021", "10.1093/neuonc/noab150")
SV = A("Goldbrunner R et al. Neuro Oncol 2020;22:31-45", "2020", "10.1093/neuonc/noz153")
P["EANO — European Association of Neuro-Oncology Guidelines on vestibular schwannomas."] = SV
P["EANO — European Association of Neuro-Oncology Guidelines (SRS cérébrale, schwannome)."] = SV
P["EANO — European Association of Neuro-Oncology Guidelines on brain metastases."] = A("Le Rhun E et al. Ann Oncol 2021;32:1332-1347", "2021", "10.1016/j.annonc.2021.07.016")
GBM_RT = A("Niyazi M et al. Radiother Oncol 2023;184:109663", "2023", "10.1016/j.radonc.2023.109663")
P["ESTRO (European Society for Radiotherapy and Oncology) — Glioma Consensus."] = GBM_RT
P["ESTRO — Recommendations on target volume delineation for glioma radiotherapy."] = GBM_RT
RACHIS = A("Guckenberger M et al. Radiother Oncol 2024;190:109966", "2024", "10.1016/j.radonc.2023.109966")
P["ESTRO — ACROP guidelines on stereotactic body radiotherapy for spinal metastases."] = RACHIS
P["ESTRO — ACROP recommendations on stereotactic body radiotherapy for bone metastases."] = RACHIS
SBRT17 = A("Guckenberger M et al. Radiother Oncol 2017;124:11-17", "2017", "10.1016/j.radonc.2017.05.012")
P["ESTRO — ACROP guidelines on stereotactic body radiotherapy (SBRT pulmonaire, hépatique, vertébrale, oligométastases)."] = SBRT17
P["ESTRO — Recommandations sur la radiothérapie stéréotaxique extracrânienne."] = SBRT17
P["ESTRO (European Society for Radiotherapy and Oncology) — Lung Cancer Consensus."] = A("Nestle U et al. Radiother Oncol 2018;127:1-5", "2018", "10.1016/j.radonc.2018.02.023")
P["ESTRO (European Society for Radiotherapy and Oncology) — SCLC Consensus."] = A("Le Pechoux C et al. Radiother Oncol 2020;152:89-95", "2020", "10.1016/j.radonc.2020.07.012")
P["ESTRO (European Society for Radiotherapy and Oncology) — Prostate Consensus."] = A("Salembier C et al. Radiother Oncol 2018;127:49-61", "2018", "10.1016/j.radonc.2018.01.014")
P["ESTRO — ACROP guidelines on target volume delineation for nasopharyngeal cancers."] = A("Tang LL et al. Lancet Oncol 2025;26:e477-e487", "2025", "10.1016/S1470-2045(25)00326-2")
P["ESTRO — ACROP guidelines on target volume delineation for rectal cancer."] = A("Chiloiro G et al. Clin Transl Radiat Oncol 2026;58:101131", "2026", "10.1016/j.ctro.2026.101131")
HAUTDIG = A("Valentini V et al. Radiother Oncol 2021;164:92-97", "2021", "10.1016/j.radonc.2021.08.026")
P["ESTRO — Recommendations on target volume delineation for gastric cancer radiotherapy."] = HAUTDIG
P["ESTRO — Recommendations on target volume delineation for oesophageal cancer."] = HAUTDIG
P["ESTRO — Target volume delineation for pancreatic cancer radiotherapy."] = A("Brunner TB et al. Radiother Oncol 2021;154:60-69", "2021", "10.1016/j.radonc.2020.07.052")
BASECRANE = A("Combs SE et al. Radiother Oncol 2021;156:80-94", "2021", "10.1016/j.radonc.2020.11.014")
for k in ["ESTRO — Recommendations on radiotherapy for craniopharyngiomas.",
          "ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for meningiomas.",
          "ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for pituitary adenomas.",
          "ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for vestibular schwannomas."]:
    P[k] = BASECRANE
P["ESTRO / EORTC — Recommandations sur curiethérapie ORL et du sein."] = A("Guinot JL et al. Radiother Oncol 2024;201:110533", "2024", "10.1016/j.radonc.2024.110533")
P["GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie de prostate à haut débit."] = A("Henry A et al. Radiother Oncol 2022;167:244-251", "2022", "10.1016/j.radonc.2021.12.047")
GYNBT = A("Schmid MP et al. Radiother Oncol 2020;145:36-44", "2020", "10.1016/j.radonc.2019.11.005")
P["ESTRO (European Society for Radiotherapy and Oncology) / GEC-ESTRO — Cervical Cancer Consensus."] = GYNBT
P["ESTRO ACROP / GEC-ESTRO — Recommandations sur curiethérapie gynécologique (col, endomètre)."] = GYNBT
P["GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie gynécologique guidée par l'image."] = GYNBT
P["ESTRO (European Society for Radiotherapy and Oncology) — Breast Cancer Consensus."] = A("Offersen BV et al. Radiother Oncol 2015;114:3-10", "2015", "10.1016/j.radonc.2014.11.030")
ORLVOL = A("Grégoire V et al. Oral Oncol 2018;87:131-137", "2018", "10.1016/j.oraloncology.2018.10.034")
P["ESTRO — ACROP guidelines on target volume delineation for head and neck cancers."] = ORLVOL
P["ESTRO — ACROP guidelines on target volume delineation for head and neck."] = ORLVOL
P["ESTRO — ACROP guidelines on target volume delineation for laryngeal cancers."] = ORLVOL
STMRT = A("Roohani S et al. Radiother Oncol 2026;220:111535", "2026", "10.1016/j.radonc.2026.111535")
P["ESTRO — Recommendations on Radiotherapy for Bone and Soft Tissue Sarcomas."] = STMRT
P["ESTRO — Recommendations on Radiotherapy for Soft Tissue Sarcomas."] = STMRT
P["ESTRO — Recommandations sur l'IGRT et l'adaptive radiotherapy."] = A("Ghadjar P et al. Radiother Oncol 2019;141:5-13", "2019", "10.1016/j.radonc.2019.08.027")
OLIGO = A("Guckenberger M et al. Lancet Oncol 2020;21:e18-e28", "2020", "10.1016/S1470-2045(19)30718-1")
P["ESTRO (European Society for Radiotherapy and Oncology) — Oligometastatic Disease Consensus."] = OLIGO
P["ESTRO / EORTC — Recommandations sur la stratégie oligométastases."] = OLIGO
P["EORTC / OligoCare — Cadre de référence européen pour l'évaluation des stratégies oligométastatiques."] = OLIGO
P["ASTRO — Radiothérapie palliative des métastases osseuses, recommandations (mise à jour 2024)."] = A("Alcorn S et al. Pract Radiat Oncol 2024;14:377-397", "2024", "10.1016/j.prro.2024.04.018")
P["ASTRO — Stereotactic Body Radiation Therapy for Oligometastatic Cancer (Clinical Practice Guideline)."] = A("Iyengar P et al. Pract Radiat Oncol 2023;13:393-412", "2023", "10.1016/j.prro.2023.04.004")
P["ASTRO — Whole brain radiation therapy with hippocampal avoidance guidelines."] = A("Gondi V et al. Pract Radiat Oncol 2022;12:265-282", "2022", "10.1016/j.prro.2022.02.003")
SBRTP = A("Videtic GMM et al. Pract Radiat Oncol 2017;7:295-301", "2017", "10.1016/j.prro.2017.04.014")
P["ASTRO — Clinical Practice Guidelines on SBRT."] = SBRTP
P["ASTRO — Guideline on Stereotactic Body Radiation Therapy (SBRT)."] = SBRTP
P["ASTRO — Guidelines on IGRT."] = A("Potters L et al. Int J Radiat Oncol Biol Phys 2010;76:326-332", "2010", "10.1016/j.ijrobp.2009.09.042")
P["Ferrell BR et al. Integration of palliative care into standard oncology care : ASCO clinical practice guideline update. J Clin Oncol 2017."] = A("Ferrell BR et al. J Clin Oncol 2017;35:96-112", "2017", "10.1200/JCO.2016.70.1474")
P["Haviland JS et al. The UK Standardisation of Breast Radiotherapy (START) trials. Lancet Oncol 2013."] = A("Haviland JS et al. Lancet Oncol 2013;14:1086-1094", "2013", "10.1016/S1470-2045(13)70386-3")
P["Murray Brunt A et al. FAST-Forward trial. Lancet 2020."] = A("Murray Brunt A et al. Lancet 2020;395:1613-1626", "2020", "10.1016/S0140-6736(20)30932-6")
P["Dearnaley D et al. CHHiP trial. Lancet Oncol 2016."] = A("Dearnaley D et al. Lancet Oncol 2016;17:1047-1060", "2016", "10.1016/S1470-2045(16)30102-4")
P["Étude PORTEC-2 (The Lancet, 2010)."] = A("Nout RA et al. Lancet 2010;375:816-823", "2010", "10.1016/S0140-6736(09)62163-2")
P["ASCO — Recommendations on PARP Inhibitors in Advanced Ovarian Cancer."] = A("Tew WP et al. J Clin Oncol 2020;38:3468-3493", "2020", "10.1200/JCO.20.01924")
P["ASCO — Recommendations on locally advanced nasopharyngeal carcinoma."] = A("Chen YP et al. J Clin Oncol 2021;39:840-859", "2021", "10.1200/JCO.20.03237")
P["ASCO — Recommendations on locally advanced rectal cancer."] = A("Scott AJ et al. J Clin Oncol 2024;42:3355-3375", "2024", "10.1200/JCO.24.01160")
P["ASCO — Society for Immunotherapy of Cancer (SITC) guidelines."] = A("Schneider BJ et al. J Clin Oncol 2021;39:4073-4126", "2021", "10.1200/JCO.21.01440")
P["ASCO — Recommendations on management of HPV-related oropharyngeal cancer."] = A("Holsinger FC et al. J Clin Oncol 2025;43:1369-1392", "2025", "10.1200/JCO-24-02755")
P["ASCO — Recommendations on larynx preservation."] = A("ASCO. J Oncol Pract 2006;2:258-261", "2006", "10.1200/JOP.2006.2.5.258")
P["ASCO — Bone Health and Hormonal Therapies Guidelines."] = A("Shapiro CL et al. J Clin Oncol 2019;37:2916-2946", "2019", "10.1200/JCO.19.01696")
P["ASCO — Society for Clinical Oncology — Précision en oncologie."] = A("Chakravarty D et al. J Clin Oncol 2022;40:1231-1258", "2022", "10.1200/JCO.21.02767")
P["EASL — Clinical Practice Guidelines on the Management of Hepatocellular Carcinoma."] = A("EASL. J Hepatol 2025;82:315-374", "2025", "10.1016/j.jhep.2024.08.028")
P["ENETS — Guidelines for Pancreatic Neuroendocrine Tumours."] = A("Kos-Kudła B et al. J Neuroendocrinol 2023;35:e13343", "2023", "10.1111/jne.13343")
P["RANO — Response Assessment in Neuro-Oncology criteria for low-grade gliomas."] = A("van den Bent MJ et al. Lancet Oncol 2011;12:583-593", "2011", "10.1016/S1470-2045(11)70057-2")
P["MASCC / ISOO — Multinational Association of Supportive Care in Cancer."] = A("Elad S et al. Cancer 2020;126:4423-4431", "2020", "10.1002/cncr.33100")
PROST26 = A("Cornford P et al. Eur Urol 2026;90:254-269", "2026", "10.1016/j.eururo.2026.04.013")
P["EAU (European Association of Urology) — Guidelines on Prostate Cancer."] = PROST26
P["EAU – EANM – ESTRO – ESUR – ISUP – SIOG — Recommandations européennes sur le cancer de la prostate."] = PROST26
P["EAU — Recommandations sur SBRT prostatique."] = PROST26
P["EAU / ESMO — Prostate Cancer Guidelines (sections métastases osseuses)."] = A("Tilki D et al. Eur Urol 2026;90:270-290", "2026", "10.1016/j.eururo.2026.04.014")
P["SOSG / SINS — Spinal Instability Neoplastic Score (Fisher et al.)."] = A("Fisher CG et al. Spine 2010;35:E1221-E1229", "2010", "10.1097/BRS.0b013e3181e16ae2")
P["ATA (American Thyroid Association) — Management Guidelines for Differentiated Thyroid Cancer."] = A("Haugen BR et al. Thyroid 2016;26:1-133", "2016", "10.1089/thy.2015.0020")
P["OMS / Maastricht VI consensus on Helicobacter pylori."] = A("Malfertheiner P et al. Gut 2022;71:1724-1762", "2022", "10.1136/gutjnl-2022-327745")
P["St Gallen Consensus Conference on Early Breast Cancer."] = A("Curigliano G et al. Ann Oncol 2023;34:970-986", "2023", "10.1016/j.annonc.2023.08.017")
P["ASPEN / ESPEN — Recommandations nutritionnelles en oncologie digestive."] = A("Muscaritoli M et al. Clin Nutr 2021;40:2898-2913", "2021", "10.1016/j.clnu.2021.02.005")
P["ABS / GEC-ESTRO — Recommendations on vaginal brachytherapy."] = A("Small W Jr et al. Brachytherapy 2012;11:58-67", "2012", "10.1016/j.brachy.2011.08.005")
P["Basu P. et al., <em>International Journal of Cancer</em>, 2018"] = A("Basu P et al. Int J Cancer 2018;143:3273-3280", "2018", "10.1002/ijc.31749")
GLOBO22 = A("Filho AM et al. Int J Cancer 2025;156:1336-1346", "2025", "10.1002/ijc.35278")
GLOBO24 = A("Sung H et al. CA Cancer J Clin 2026;76:e70090", "2026", "10.3322/caac.70090")
ESPEN21 = A("Muscaritoli M et al. Clin Nutr 2021;40:2898-2913", "2021", "10.1016/j.clnu.2021.02.005")
ESPEN17 = A("Arends J et al. Clin Nutr 2017;36:11-48", "2017", "10.1016/j.clnu.2016.07.015")
MTC = A("Wells SA Jr et al. Thyroid 2015;25:567-610", "2015", "10.1089/thy.2014.0335")

# --- Compléments (décembre 2026) ---
P["ETA (European Thyroid Association) — Guidelines on Medullary Thyroid Cancer."] = A("Elisei R et al. Eur Thyroid J 2013;1:216-231", "2013", "10.1159/000346174")
P["ESMO — Bladder Cancer Clinical Practice Guidelines."] = A("Powles T et al. Ann Oncol 2022;33:244-258", "2022", "10.1016/j.annonc.2021.11.012")
P["EAU — European Association of Urology Guidelines on Non-Muscle-Invasive Bladder Cancer (TVNIM)."] = A("Gontero P et al. Eur Urol 2024;86:531-549", "2024", "10.1016/j.eururo.2024.07.027")
P["EAU — Guidelines on Muscle-Invasive and Metastatic Bladder Cancer (TVIM)."] = A("van der Heijden MS et al. Eur Urol 2025;87:582-600", "2025", "10.1016/j.eururo.2025.02.019")
P["EAU — European Association of Urology Guidelines on Renal Cell Carcinoma."] = A("Bex A et al. Eur Urol 2025;87:683-696", "2025", "10.1016/j.eururo.2025.02.020")
P["EAU — European Association of Urology Guidelines on Testicular Cancer."] = A("Patrikidou A et al. Eur Urol 2026;90:163-174", "2026", "10.1016/j.eururo.2026.03.021")
P["EAU"] = PROST26
CCAFU = A("Ploussard G et al. Fr J Urol 2024;34:102717", "2024", "10.1016/j.fjurol.2024.102717")
P["Association Française d'Urologie (AFU)"] = CCAFU
P["Association française d'urologie (CCAFU) — Recommandations françaises sur le cancer de la prostate."] = CCAFU
P["EASL — Clinical Practice Guidelines on Intrahepatic Cholangiocarcinoma."] = A("EASL-ILCA. J Hepatol 2023;79:181-208", "2023", "10.1016/j.jhep.2023.03.010")
P["RANO — Response Assessment in Neuro-Oncology criteria for meningiomas."] = A("Huang RY et al. Neuro Oncol 2019;21:26-36", "2019", "10.1093/neuonc/noy137")
P["ASCO — Recommendations on management of head and neck cancers."] = A("Yilmaz E et al. J Clin Oncol 2023;41:1132-1146", "2023", "10.1200/JCO.22.02328")
P["AAPM — Task Group reports on IGRT (TG-104, TG-179 notamment)."] = A("Bissonnette JP et al. Med Phys 2012;39:1946-1963", "2012", "10.1118/1.3690466")
P["SFRO — RECORAD, recommandations françaises de radiothérapie et de curiethérapie (2022)."] = A("Hannoun-Lévi JM et al. Cancer Radiother 2022;26:29-33", "2022", "10.1016/j.canrad.2021.09.003")
SNC21 = A("Louis DN et al. Neuro Oncol 2021;23:1231-1251", "2021", "10.1093/neuonc/noab106")
P["OMS / WHO Classification of Tumours of the Central Nervous System (5e édition, 2021)."] = SNC21
P["OMS / WHO Classification of Tumors of the Central Nervous System (2021)."] = SNC21
P["OMS / WHO Classification of Tumours of the Central Nervous System (5<sup>e</sup> édition, 2021)."] = SNC21
P["Ervik M, Laversanne M, Lam F, Colombet M, Ferlay J, Filho AM, Bray F (2026). Global Cancer Observatory : Cancer Today (estimations 2024, version 1.0), fiche Maroc. Centre international de recherche sur le cancer, Lyon."] = S("https://gco.iarc.who.int/today", "gco.iarc.who.int/today", "2026")
P["Sung H, Filho AM, Laversanne M et al. (2026). Global cancer statistics 2024 : GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. CA Cancer J Clin. doi:10.3322/caac.70090."] = GLOBO24
P["Filho AM, Laversanne M, Ferlay J et al. (2025). The GLOBOCAN 2022 cancer estimates : data sources, methods, and a snapshot of the cancer burden worldwide. Int J Cancer 156(7):1336-46. doi:10.1002/ijc.35278."] = GLOBO22
P["MASCC / ESMO"] = ANTIEMET
P["ESPEN"] = ESPEN21
P["OMS / WHO — Cervical Cancer Elimination Initiative."] = S("https://www.who.int/initiatives/cervical-cancer-elimination-initiative", "who.int", "2020")

# Sites officiels (organismes, guides pour les patients, référentiels mis à jour en continu)
INCA = S("https://www.cancer.fr", "cancer.fr")
ESMO_G = S("https://www.esmo.org/guidelines", "esmo.org/guidelines")
ESMO_P = S("https://www.esmo.org/Patients/Patient-Guides", "esmo.org")
NCCN_G = S("https://www.nccn.org/guidelines/category_1", "nccn.org/guidelines")
ASCO_S = S("https://www.asco.org", "asco.org")
CANCERNET = S("https://www.cancer.net", "cancer.net (ASCO)")
SFRO_S = S("https://www.sfro.fr", "sfro.fr")
ESTRO_S = S("https://www.estro.org", "estro.org")
OMS_CLASS = S("https://tumourclassification.iarc.who.int", "tumourclassification.iarc.who.int")
for k in ["Institut National du Cancer (INCa)",
          "Institut national du cancer (INCa) — Comprendre la radiothérapie, guide patients.",
          "Institut national du cancer (INCa) — Comprendre la chimiothérapie, guide patients."]:
    P[k] = INCA
for k in ["ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines.",
          "ESMO — Recommandations de suivi après traitement (cancers du sein, de la prostate).",
          "ESMO — Recommandations de pratique clinique (cancers du sein, du côlon, du rectum, de l'estomac, du poumon).",
          "ESMO — Clinical Practice Guidelines (référentiels par cancer).",
          "ESMO — Clinical Practice Guidelines (sections oligométastases par cancer)."]:
    P[k] = ESMO_G
for k in ["NCCN — National Comprehensive Cancer Network Guidelines.",
          "NCCN — Cancer Guidelines (sections immunothérapie).",
          "NCCN — Guidelines par cancer (sections métastases et oligométastases).",
          "NCCN — Cancer Guidelines (sections radiothérapie par cancer).",
          "NCCN — Cancer Guidelines (sections radiothérapie avec IGRT par cancer).",
          "NCCN — Cancer Guidelines (sections SBRT par cancer).",
          "NCCN — Cancer Guidelines (sections thérapies ciblées)."]:
    P[k] = NCCN_G
P["NCCN"] = S("https://www.nccn.org/patientresources/patient-resources/guidelines-for-patients", "nccn.org")
P["ASCO (American Society of Clinical Oncology) — Recommendations."] = ASCO_S
for k in ["ASCO — Educational Resources on Chondrosarcoma.", "ASCO — Educational Resources on Soft Tissue Sarcomas.",
          "ASCO — Recommendations and Educational Resources on Bone Sarcomas.", "ASCO — Educational Resources on Ewing Sarcoma.",
          "ASCO — Educational Resources on Uterine Sarcomas."]:
    P[k] = CANCERNET
for k in ["OMS / WHO Classification of Head and Neck Tumours (5e édition).",
          "OMS / WHO — Classification of Tumours of the Digestive System.",
          "OMS / WHO Classification of Female Genital Tumours (5e édition).",
          "OMS / WHO Classification of Tumours of the Digestive System (5e édition).",
          "OMS / WHO Classification of Tumors of the Lung (5e édition).",
          "OMS / WHO — Classification of Tumours of the Urinary System and Male Genital Organs.",
          "OMS / WHO Classification of Tumours of the Urinary System (5e édition).",
          "OMS / WHO — Classification of Tumours of the Breast.",
          "WHO Classification of Tumours of the Urinary System and Male Genital Organs (5e édition).",
          "OMS / WHO Classification of Endocrine and Neuroendocrine Tumours (5e édition).",
          "WHO Classification of Tumours of the Urinary System (5e édition, 2022).",
          "OMS / WHO Classification of Tumours of Soft Tissue and Bone (5e édition).",
          "OMS / WHO Classification of Tumours of Endocrine Organs (5e édition, 2022).",
          "WHO Classification of Tumours — éditions récentes."]:
    P[k] = OMS_CLASS
for k in ["SFRO — Informations pour les patients : après la radiothérapie.", "SFRO",
          "SFRO — Société Française de Radiothérapie Oncologique — recommandations."]:
    P[k] = SFRO_S
for k in ["ESTRO", "ESTRO — European Society for Radiotherapy and Oncology Guidelines.", "GEC-ESTRO Handbook of Brachytherapy."]:
    P[k] = ESTRO_S
P["ASTRO — American Society for Radiation Oncology Guidelines."] = S("https://www.astro.org", "astro.org")
P["ABS — American Brachytherapy Society Guidelines."] = S("https://www.americanbrachytherapy.org", "americanbrachytherapy.org")
P["ICRU — International Commission on Radiation Units — rapports."] = S("https://www.icru.org", "icru.org")
P["EONS — European Oncology Nursing Society — recommandations sur la gestion des chambres implantables et des soins de support."] = S("https://cancernurse.eu", "cancernurse.eu")
P["SOFCOT — Recommandations sur la chirurgie des métastases osseuses des os longs."] = S("https://www.sofcot.fr", "sofcot.fr")
P["EANS — European Association of Neurosurgical Societies, Spine section guidelines."] = S("https://www.eans.org", "eans.org")
P["Haute Autorité de Santé (HAS)"] = S("https://www.has-sante.fr", "has-sante.fr")
P["NICE"] = S("https://www.nice.org.uk/guidance/ng12", "nice.org.uk/guidance/ng12", "2015")
P["Ministère de la Santé du Maroc"] = S("https://www.sante.gov.ma", "sante.gov.ma")
P["CNSS"] = S("https://www.cnss.ma", "cnss.ma")
P["ACR"] = S("https://www.acr.org", "acr.org")
P["ESC"] = S("https://www.escardio.org", "escardio.org")
P["Centre International de Recherche sur le Cancer (CIRC)"] = S("https://cancer-code-europe.iarc.who.int", "cancer-code-europe.iarc.who.int")
P["Organisation Mondiale de la Santé (OMS)"] = S("https://www.who.int/health-topics/cancer", "who.int")

# Même nom affiché, référence différente selon la page (clé « page|nom »)
P["fatigue-radiotherapie-conseils-casablanca|ESMO"] = FATIGUE
P["radiotherapie-apres-chirurgie-casablanca|ESMO"] = ESMO_G
P["ESMO"] = ESMO_P  # guides pour les patients (autres pages)

# Sources mal intitulées (document inexistant sous ce nom) : remplacées par le document vérifié
# le plus proche. ancien nom affiché -> (nouveau nom FR, nouveau nom AR, référence)
# Nouvelles pages de décembre 2026 (Ramadan et traitement, lymphœdème du bras) : références vérifiées sur PubMed
P["Zeeneldin AA et al. — Fasting among Muslim cancer patients during the holy month of Ramadan (Annals of Saudi Medicine, 2012)."] = A("Zeeneldin AA et al. Ann Saudi Med 2012;32:243-249", "2012", "10.5144/0256-4947.2012.243")
P["Zeeneldin AA et al. — Does fasting during Ramadan trigger non-adherence to oral hormonal therapy in breast cancer patients? (Journal of the Egyptian National Cancer Institute, 2012)."] = A("Zeeneldin AA et al. J Egypt Natl Canc Inst 2012;24:133-137", "2012", "10.1016/j.jnci.2012.06.003")
P["ESPEN — Practical guideline: Clinical Nutrition in cancer (2021)."] = A("Muscaritoli M et al. Clin Nutr 2021;40:2898-2913", "2021", "10.1016/j.clnu.2021.02.005")
P["DiSipio T et al. — Incidence of unilateral arm lymphoedema after breast cancer: a systematic review and meta-analysis (Lancet Oncology, 2013)."] = A("DiSipio T et al. Lancet Oncol 2013;14:500-515", "2013", "10.1016/S1470-2045(13)70076-7")
P["ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 1: Definitions, Assessments, Education (2017)."] = A("McLaughlin SA et al. Ann Surg Oncol 2017;24:2818-2826", "2017", "10.1245/s10434-017-5982-4")
P["ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 2: Preventive and Therapeutic Options (2017)."] = A("McLaughlin SA et al. Ann Surg Oncol 2017;24:2827-2835", "2017", "10.1245/s10434-017-5964-6")
P["Schmitz KH et al. — Weight lifting in women with breast-cancer-related lymphedema (New England Journal of Medicine, 2009)."] = A("Schmitz KH et al. N Engl J Med 2009;361:664-673", "2009", "10.1056/NEJMoa0810118")

RENOMMER = {
    "Endocrine Society / European Society of Endocrinology — Guidelines on the management of pituitary adenomas.": (
        "European Society of Endocrinology — Clinical Practice Guidelines for aggressive pituitary tumours and carcinomas (2018).",
        "الجمعية الأوروبية لطب الغدد الصماء (ESE): إرشادات الممارسة السريرية للأورام النخامية العدوانية وسرطانات الغدة النخامية (2018).",
        A("Raverot G et al. Eur J Endocrinol 2018;178:G1-G24", "2018", "10.1530/EJE-17-0796")),
    "EANO — European Association of Neuro-Oncology Guidelines on pituitary tumors.": (
        "Pituitary Society — International Consensus Statement on prolactin-secreting pituitary adenomas (2023).",
        "جمعية الغدة النخامية (Pituitary Society): بيان إجماع دولي حول الأورام الغدية النخامية المفرزة للبرولاكتين (2023).",
        A("Petersenn S et al. Nat Rev Endocrinol 2023;19:722-740", "2023", "10.1038/s41574-023-00886-5")),
    "EANO — European Association of Neuro-Oncology Guidelines on craniopharyngiomas.": (
        "National UK guidelines for the management of paediatric craniopharyngioma (2023).",
        "الإرشادات الوطنية البريطانية للتكفّل بالورم القحفي البلعومي لدى الأطفال (2023).",
        A("Gan HW et al. Lancet Diabetes Endocrinol 2023;11:694-706", "2023", "10.1016/S2213-8587(23)00162-6")),
    "Endocrine Society / ESPE — Clinical practice guidelines on hypopituitarism and craniopharyngioma follow-up.": (
        "Endocrine Society — Hormonal Replacement in Hypopituitarism in Adults, Clinical Practice Guideline (2016).",
        "جمعية الغدد الصماء (Endocrine Society): إرشادات التعويض الهرموني في قصور الغدة النخامية لدى البالغين (2016).",
        A("Fleseriu M et al. J Clin Endocrinol Metab 2016;101:3888-3921", "2016", "10.1210/jc.2016-2118")),
    "ESTRO — Recommendations on stereotactic radiotherapy for primary renal cell carcinoma.": (
        "ISRS — Stereotactic body radiotherapy for primary renal cell carcinoma, practice guideline (2024).",
        "الجمعية الدولية للجراحة الإشعاعية (ISRS): إرشادات العلاج بالأشعة التجسيمي لسرطان الخلايا الكلوية الأولي (2024).",
        A("Siva S et al. Lancet Oncol 2024;25:e18-e28", "2024", "10.1016/S1470-2045(23)00513-2")),
    "ESTRO — Guidelines on radiotherapy for seminoma.": (
        "German Clinical Practice Guideline — Germ Cell Tumours of the Testes, Part II: treatment (2021).",
        "الإرشادات السريرية الألمانية حول أورام الخلايا الجرثومية في الخصية، الجزء الثاني: العلاج (2021).",
        A("Kliesch S et al. Urol Int 2021;105:181-191", "2021", "10.1159/000511245")),
    "ESMO — Vulvar and Vaginal Cancer Clinical Practice Guidelines.": (
        "FIGO Cancer Report 2021 — Cancer of the vagina.",
        "تقرير الاتحاد الدولي لأمراض النساء والتوليد (FIGO) حول السرطان 2021: سرطان المهبل.",
        A("Adams TS et al. Int J Gynaecol Obstet 2021;155 Suppl 1:19-27", "2021", "10.1002/ijgo.13867")),
    "ESTRO — Recommendations on bladder preservation by chemoradiation.": (
        "AUA / ASCO / SUO — Treatment of Non-Metastatic Muscle-Invasive Bladder Cancer (mise à jour 2024).",
        "الجمعيات الأمريكية لجراحة المسالك البولية وطب الأورام وأورام المسالك البولية (AUA / ASCO / SUO): علاج سرطان المثانة الغازي للعضلة غير المنتشر (تحديث 2024).",
        A("Holzbeierlein J et al. J Urol 2024;212:3-10", "2024", "10.1097/JU.0000000000003981")),
    "ESMO — Vulvar Cancer Clinical Practice Guidelines.": (
        "FIGO Cancer Report 2021 — Cancer of the vulva.",
        "تقرير الاتحاد الدولي لأمراض النساء والتوليد (FIGO) حول السرطان 2021: سرطان الفرج.",
        A("Olawaiye AB et al. Int J Gynaecol Obstet 2021;155 Suppl 1:7-18", "2021", "10.1002/ijgo.13881")),
    "ASCO — Recommendations on management of vulvar cancer.": (
        "BGCS — Vulval cancer guidelines, update on recommendations for practice (2023).",
        "الجمعية البريطانية لسرطانات النساء (BGCS): إرشادات سرطان الفرج، تحديث توصيات الممارسة (2023).",
        A("Morrison J et al. Eur J Obstet Gynecol Reprod Biol 2024;292:210-238", "2024", "10.1016/j.ejogrb.2023.11.013")),
    "Société Française de Préservation de la Fertilité — recommandations.": (
        "ASCO — Fertility Preservation in People With Cancer, guideline update (2025).",
        "الجمعية الأمريكية لطب الأورام السريري (ASCO): الحفاظ على الخصوبة لدى المصابين بالسرطان، تحديث الإرشادات (2025).",
        A("Su HI et al. J Clin Oncol 2025;43:1488-1515", "2025", "10.1200/JCO-24-02782")),
    "WHO — Cadre de remboursement des traitements anticancéreux innovants dans les systèmes de santé émergents.": (
        "OMS / WHO — Liste modèle des médicaments essentiels (24e liste, 2025).",
        "منظمة الصحة العالمية (WHO): القائمة النموذجية للأدوية الأساسية (القائمة الرابعة والعشرون، 2025).",
        S("https://www.who.int/groups/expert-committee-on-selection-and-use-of-essential-medicines/essential-medicines-lists", "who.int", "2025")),
    "ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for brain metastases.": (
        "ASCO / SNO / ASTRO — Treatment for Brain Metastases, guideline (2022).",
        "الجمعية الأمريكية لطب الأورام السريري وجمعية أورام الأعصاب والجمعية الأمريكية لعلاج الأورام بالأشعة (ASCO / SNO / ASTRO): إرشادات علاج النقائل الدماغية (2022).",
        A("Vogelbaum MA et al. J Clin Oncol 2022;40:492-516", "2022", "10.1200/JCO.21.02314")),
    "ESMO — Clinical Practice Guidelines: Oligometastatic Disease.": (
        "ESTRO / EORTC — Consensus on characterisation and classification of oligometastatic disease (2020).",
        "الجمعية الأوروبية للعلاج بالأشعة والأورام والمنظمة الأوروبية لأبحاث وعلاج السرطان (ESTRO / EORTC): إجماع حول توصيف وتصنيف المرض قليل النقائل (2020).",
        OLIGO),
    "EORTC — Standards d'imagerie pulmonaire en oncologie.": (
        "RECIST 1.1 (EORTC) — Critères d'évaluation de la réponse des tumeurs solides en imagerie.",
        "معايير RECIST 1.1 (EORTC): معايير تقييم استجابة الأورام الصلبة بالتصوير.",
        A("Eisenhauer EA et al. Eur J Cancer 2009;45:228-247", "2009", "10.1016/j.ejca.2008.10.026")),
    "ESMO — Uterine Sarcomas Clinical Practice Guidelines.": (
        "ESMO — Soft Tissue and Visceral Sarcomas Clinical Practice Guideline (sarcomes utérins inclus).",
        "الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للساركوما الرخوة والحشوية (بما فيها ساركوما الرحم).",
        A("Gronchi A et al. Ann Oncol 2021;32:1348-1365", "2021", "10.1016/j.annonc.2021.07.006")),
    "ESGO–ESTRO–ESP — Guidelines for the Management of Patients with Endometrial Carcinoma (with section on uterine sarcomas).": (
        "ESGO–ESTRO–ESP — Guidelines for the Management of Patients with Endometrial Carcinoma (2021).",
        "الجمعية الأوروبية لأورام النساء والجمعية الأوروبية للعلاج بالأشعة والأورام والجمعية الأوروبية لعلم الأمراض (ESGO–ESTRO–ESP): إرشادات التكفّل بمريضات سرطان بطانة الرحم (2021).",
        ENDO21),
    "Manchester International Consensus on Vestibular Schwannoma Management.": (
        "Congress of Neurological Surgeons — Guidelines on the Treatment of Adults With Vestibular Schwannomas (2018).",
        "مؤتمر جرّاحي الأعصاب (CNS): إرشادات علاج البالغين المصابين بالأورام الشفانية الدهليزية (2018).",
        A("Olson JJ et al. Neurosurgery 2018;82:129-134", "2018", "10.1093/neuros/nyx586")),
    "ASCO — Recommendations on adjuvant therapy for endometrial cancer.": (
        "ESGO / ESTRO / ESP — Guidelines for the management of patients with endometrial carcinoma, update 2025.",
        "الجمعية الأوروبية لأورام النساء والجمعية الأوروبية للعلاج بالأشعة والأورام والجمعية الأوروبية لعلم الأمراض (ESGO / ESTRO / ESP): إرشادات التكفّل بمريضات سرطان بطانة الرحم، تحديث 2025.",
        ENDO25),
    "ESGO / ESTRO / ESP — Guidelines for the management of patients with vaginal cancer (2023).": (
        "ESTRO / ESGO / SIOPe — Guidelines for the management of patients with vaginal cancer (2023).",
        "الجمعية الأوروبية للعلاج بالأشعة والأورام والجمعية الأوروبية لأورام النساء والجمعية الأوروبية لأورام الأطفال "
        "(<span class=nw><bdi>ESTRO / ESGO / SIOPe</bdi></span>): إرشادات التكفّل بمريضات سرطان المهبل (2023).",
        VAGIN),
    "SFRO — RECORAD, recommandations françaises de radiothérapie (2022).": (
        "SFRO — RecoRad, recommandations françaises de radiothérapie (4e édition, 2025).",
        "الجمعية الفرنسية لعلاج الأورام بالأشعة (SFRO): RecoRad، التوصيات الفرنسية للعلاج بالأشعة (الطبعة الرابعة، 2025).",
        A("Latorzeff I et al. Cancer Radiother 2025;29:104762", "2025", "10.1016/j.canrad.2025.104762")),
    "Sung H, Filho AM, Laversanne M et al. (2026). Global cancer statistics 2024 : GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. CA Cancer J Clin. doi:10.3322/caac.70090.": (
        "Sung H, Filho AM, Laversanne M et al. (2026). Global cancer statistics 2024 : GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries.",
        "<span class=nw><bdi>Sung H, Filho AM, Laversanne M et al.</bdi></span> (2026). إحصاءات السرطان العالمية 2024: تقديرات GLOBOCAN للإصابة والوفيات عبر العالم لـ34 سرطانًا في 186 بلدًا.",
        GLOBO24),
    "Filho AM, Laversanne M, Ferlay J et al. (2025). The GLOBOCAN 2022 cancer estimates : data sources, methods, and a snapshot of the cancer burden worldwide. Int J Cancer 156(7):1336-46. doi:10.1002/ijc.35278.": (
        "Filho AM, Laversanne M, Ferlay J et al. (2025). The GLOBOCAN 2022 cancer estimates : data sources, methods, and a snapshot of the cancer burden worldwide.",
        "<span class=nw><bdi>Filho AM, Laversanne M, Ferlay J et al.</bdi></span> (2025). تقديرات GLOBOCAN 2022 للسرطان: مصادر البيانات، والمناهج، ولمحة عن عبء السرطان عبر العالم.",
        GLOBO22),
    "EORTC / OligoCare — Cadre de référence européen pour l'évaluation des stratégies oligométastatiques.": (
        "EORTC / ESTRO (consortium OligoCare) — Recommandations de consensus sur la radiothérapie stéréotaxique des métastases associée à une thérapie ciblée ou une immunothérapie (2023).",
        "المنظمة الأوروبية لأبحاث وعلاج السرطان والجمعية الأوروبية للعلاج بالأشعة والأورام (EORTC / ESTRO، اتحاد <span class=nw><bdi>OligoCare</bdi></span>): توصيات إجماع حول العلاج بالأشعة التجسيمي للنقائل المقرون بعلاج موجّه أو علاج مناعي (2023).",
        A("Kroeze SGC et al. Lancet Oncol 2023;24:e121-e132", "2023", "10.1016/S1470-2045(22)00752-5")),
}

# Pages laissées telles quelles : titres revus le 9 décembre et page internationale (point 5 de l'audit)
EXCLUES = {"ganglion-gonfle-cancer-casablanca", "radiotherapie-alimentation-casablanca",
           "radiotherapie-vs-chimiotherapie-casablanca", "toux-persistante-cancer-casablanca",
           "marocains-du-monde-cancer-casablanca"}
