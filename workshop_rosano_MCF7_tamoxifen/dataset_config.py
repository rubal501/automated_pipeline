"""
DATASET SETTINGS - the only file that differs between data sets
"""
TITLE = "MCF-7 breast cancer cells in 100 nM 4-hydroxytamoxifen"
REFERENCE = "Rosano et al. 2024, Cancer Discovery; GEO GSE234171"
VALUES = "TPM"                      # TPM / CPM / RPKM (any 'per million' scale)
TIME_UNIT = "day"
MODEL_TIME_UNIT = 7                 # data time units per model time unit (7 days = 1 week)
BASELINE = "pre_treatment"          # condition of the time-0 samples
TREATED = "tamoxifen"               # condition to model (other choice here: "oestrogen_deprived")

INPUT_NAME = "tamoxifen"            # the drug / hormone / environment
INPUT_TARGETS = ["ESR1"]            # gene(s) whose ACTIVITY the input changes (never removed)
INPUT_ACTION = "lower"              # "lower" (blocker, inhibitor) or "raise" (stimulus)
TARGET_CRITERION = "ESR1_target"    # name of the step 1 criterion from data/input_target_genes.csv
KEYWORDS = ["breast", "estrogen", "oestrogen", "cell cycle", "p53", "e2f", "myc", "dna replication"]

# ---- gene selection settings for this data set (step 1) ----
MIN_ABS_LOG2FC = 1.0                # >= 2-fold
ANOVA_FDR = 0.05
SELECTION_RULE = "all"
ROUTE = "dorothea_AC"               # step 3 network route
