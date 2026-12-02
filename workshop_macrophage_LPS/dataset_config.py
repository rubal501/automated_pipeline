"""
DATASET SETTINGS - the only file that differs between data sets
"""
TITLE = "Human monocyte-derived macrophages (4 donors) stimulated with LPS"
REFERENCE = "GEO GSE112372"
VALUES = "TPM"
TIME_UNIT = "hour"
MODEL_TIME_UNIT = 2                 # 2 hours = 1 model time unit (16 h -> 8 units)
BASELINE = "control"
TREATED = "LPS"

INPUT_NAME = "LPS"
INPUT_TARGETS = ["NFKB1", "RELA"]   # LPS -> TLR4 -> NF-kB
INPUT_ACTION = "raise"
TARGET_CRITERION = "NFKB_target"   # DoRothEA A-C targets of NFKB1 / RELA
KEYWORDS = ["inflamm", "nf-kappa", "toll", "tnf", "cytokine", "interleukin", "sepsis", "lipopolysacch", "immune"]

# ---- gene selection settings for this data set (step 1) ----
# LPS changes thousands of genes strongly, so we ask for a bigger change:
MIN_ABS_LOG2FC = 2.0                # >= 4-fold at some time point
ANOVA_FDR = 0.01
SELECTION_RULE = "all"
ROUTE = "dorothea_AC"               # step 3 network route
