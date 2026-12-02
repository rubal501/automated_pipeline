"""
DATASET SETTINGS - the only file that differs between data sets
"""
TITLE = "Osteoarthritis synovial fibroblasts (3 donors) stimulated with TNF 1 ng/ml"
REFERENCE = "Slowikowski et al. 2020, PNAS; GEO GSE129486"
VALUES = "TPM"
TIME_UNIT = "hour"
MODEL_TIME_UNIT = 3                 # 3 hours = 1 model time unit (24 h -> 8 units)
BASELINE = "unstimulated"
TREATED = "TNF"

INPUT_NAME = "TNF"
INPUT_TARGETS = ["NFKB1", "RELA", "RELB"]   # TNF activates NF-kB
INPUT_ACTION = "raise"
TARGET_CRITERION = "NFKB_target"   # DoRothEA A-C targets of NFKB1 / RELA / RELB
KEYWORDS = ["arthritis", "rheumat", "osteo", "tnf", "nf-kappa", "inflamm", "cytokine", "chemokine", "interleukin"]

# ---- gene selection settings for this data set (step 1) ----
# Donor-to-donor variation is large, so we accept smaller and less certain changes.
MIN_ABS_LOG2FC = 0.58               # >= 1.5-fold
ANOVA_FDR = 0.2
SELECTION_RULE = "all"
ROUTE = "omnipath_consensus"        # step 3: DoRothEA A-C alone leaves a 2-gene model
