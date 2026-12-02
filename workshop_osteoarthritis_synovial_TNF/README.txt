WORKSHOP: From a time course to a mechanistic gene-network model
================================================================
DATA SET:  Osteoarthritis synovial fibroblasts (3 donors) stimulated with TNF 1 ng/ml
SOURCE:    Slowikowski et al. 2020, PNAS; GEO GSE129486
INPUT:     TNF -> raises the activity of NFKB1, RELA, RELB
TIME:      hours 0 (3), 2 (3), 4 (3), 6 (3), 8 (3), 10 (3), 12 (3), 18 (3), 24 (3)   (time point (number of samples))

Everything needed is in this folder - no download, no internet.
The step files are THE SAME for every data set of the workshop; only
dataset_config.py and data/ differ. Compare your results with the other groups!

Install once:   pip install -r requirements.txt
Run in order:   jupyter lab, then run each notebook (Run All):
                step0_prepare_data.ipynb
                step1_gene_selection.ipynb
                ... up to step9_cytoscape_files.ipynb
(hill_model.py is used by steps 6 and 8; you do not run it yourself.)

STEP  SCRIPT                        WHAT IT DOES                                              MAIN OUTPUT
0     step0_prepare_data.ipynb      time-0 + treated samples, log2 values, PCA                 qc_pca.png
1     step1_gene_selection.ipynb    time-dependent genes, clusters, criteria                   candidates.csv, selection_plot.png
                                    DNB / Top1000 / NFKB_target, selection rule
2     step2_enrichment.ipynb        KEGG + GO BP (offline), disease terms in red;              enrichment_plot.png, annotated_genes.txt
                                    unannotated genes removed
3     step3_signed_network.ipynb    prior-knowledge network; source AND target in our list     network_edges.csv, network_plot.png
4     step4_pruning.ipynb           remove genes with no input or no output, repeat -> core    core_edges.csv, pruning_plot.png
5     step5_kernel_reduction.ipynb  collapse pass-through genes (sign rule) -> model           model_edges.csv, model_network.png
6     step6_build_model.ipynb       Hill ODEs; the input changes the activity of its genes     model_equations.txt
7     step7_model_data.ipynb        ln change vs time 0 and replicate noise per model gene     model_data.png
8     step8_fit_model.ipynb         global + local optimisation, R2, withdrawal, knockouts     fit_plot.png, knockout_heatmap.png
9     step9_cytoscape_files.ipynb   tables for Cytoscape (network, core, model)                cytoscape_*.csv

REFERENCE RESULTS (settings as shipped)
  candidates 1,341 -> annotated 1,154 -> network 346 genes / 1,325 edges
  -> core 37 -> MODEL 20 genes / 138 edges:
     BHLHE40 DDIT3 EGR1 ERG JUNB MYC NFATC1 NFKB1 NFKB2 PPARD PPARGC1A REL RELA RELB SRF STAT1 STAT4 STAT5A STAT6 TRIM22
  Fit: 20 genes, 275 parameters, 160 data points; BEST chi2 = 252.0  (1.58 per data point); about 118 s.

SETTINGS FOR THIS DATA SET (dataset_config.py)
  step 1: MIN_ABS_LOG2FC = 0.58, ANOVA_FDR = 0.2, SELECTION_RULE = "all"
  step 3: ROUTE = "omnipath_consensus"
  input : INPUT_TARGETS = ['NFKB1', 'RELA', 'RELB'], INPUT_ACTION = "raise"
  Change them, rerun from that step and see how the network and the model change.

THINGS TO TRY
  step 1  SELECTION_RULE "all" / "any" / "strict"; thresholds; drop a criterion
  step 3  ROUTE: dorothea_AC, dorothea_AD_omnipath, omnipath_consensus, collectri, dorothea_AE
  step 5  N_ORDERS, LITERATURE_EDGES
  step 6  INPUT_TARGETS / INPUT_ACTION in dataset_config.py (where and how the input acts)
  step 8  GLOBAL_SAMPLES, LOCAL_STARTS, MAX_NFEV (how much global / local optimisation)
  NOTE: the model has about as many parameters as data points (or more). A good fit shows
  the network CAN produce the data; it does not pin down each parameter.

DATA FILES (data/)
  expression.csv.gz         gene x sample expression (TPM)
  samples.csv               sample, condition, time, replicate
  input_target_genes.csv    known targets of the input's transcription factor (NFKB_target)
  dorothea_hs_AE.csv.gz     DoRothEA regulons A-E (Bioconductor dorothea 1.14.1)
  omnipath_transcriptional.csv.gz   OmniPath transcriptional interactions
  KEGG_2021_Human.gmt.gz, GO_Biological_Process_2023.gmt.gz   gene sets (Enrichr)

CYTOSCAPE (https://cytoscape.org)
  File > Import > Network from File -> cytoscape_edges_model.csv (sign = Interaction Type)
  File > Import > Table from File   -> cytoscape_nodes.csv (key = gene)
