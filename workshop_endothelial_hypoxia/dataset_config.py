"""
DATASET SETTINGS - the only file that differs between data sets
"""
TITLE = "Pulmonary microvascular endothelial cells in hypoxia"
REFERENCE = "GEO GSE53510"
VALUES = "RPKM"
TIME_UNIT = "hour"
MODEL_TIME_UNIT = 6                 # 6 hours = 1 model time unit (48 h -> 8 units)
BASELINE = "normoxia"
TREATED = "hypoxia"

INPUT_NAME = "hypoxia"
INPUT_TARGETS = ["HIF1A", "EPAS1"]  # low oxygen stabilises HIF-1a / HIF-2a
INPUT_ACTION = "raise"
TARGET_CRITERION = "HIF_target"    # DoRothEA A-C targets of HIF1A / EPAS1
KEYWORDS = ["hypoxia", "hif", "angiogen", "vascular", "endothel", "glycoly", "oxygen", "pulmonary"]

# ---- gene selection settings for this data set (step 1) ----
MIN_ABS_LOG2FC = 1.0                # >= 2-fold
ANOVA_FDR = 0.05
SELECTION_RULE = "all"
ROUTE = "dorothea_AC"               # step 3 network route
