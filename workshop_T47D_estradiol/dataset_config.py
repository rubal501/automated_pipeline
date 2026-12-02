"""
DATASET SETTINGS - the only file that differs between data sets
"""
TITLE = "T47D breast cancer cells treated with 10 nM estradiol"
REFERENCE = "GEO GSE245120 (oestrogen response timing)"
VALUES = "CPM"
TIME_UNIT = "hour"
MODEL_TIME_UNIT = 1                 # 1 hour = 1 model time unit (8 h -> 8 units)
BASELINE = "vehicle"
TREATED = "estradiol"

INPUT_NAME = "estradiol"
INPUT_TARGETS = ["ESR1"]            # estradiol switches the oestrogen receptor ON
INPUT_ACTION = "raise"
TARGET_CRITERION = "ESR1_target"   # ESR1 ChIP-seq targets
KEYWORDS = ["breast", "estrogen", "oestrogen", "steroid", "cell cycle", "e2f", "myc", "proliferation"]

# ---- gene selection settings for this data set (step 1) ----
# A short (8 h) experiment with 2 replicates: few genes pass the default cut-offs.
MIN_ABS_LOG2FC = 0.58               # >= 1.5-fold
ANOVA_FDR = 0.1
SELECTION_RULE = "all"
ROUTE = "dorothea_AD_omnipath"      # step 3: DoRothEA A-D gives enough feedback here
