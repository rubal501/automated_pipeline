WORKSHOP: From transcriptome to a mechanistic gene-network model
=================================================================
Example data: GSE58135, 42 ER+ breast tumours vs 30 normal breast tissues next to them.

Install once:   pip install -r requirements.txt
Put every script and data file in ONE folder and then open `jupyter lab`
and run each notebook (Run All) in order:
    step0_make_samples_file.ipynb
    step1_gene_selection.ipynb
    ... up to step9

STEP  SCRIPT                        WHAT IT DOES                                         MAIN OUTPUT
0     step0_make_samples_file.ipynb sample groups (filled in for GSE58135)               samples.csv
1     step1_gene_selection.ipynb    selection criteria TOP_DE / TOP_VAR / EXTRA (union)  candidates.csv, volcano_plot.png
2     step2_signed_network.ipynb    OmniPath + DoRothEA, consensus direction and sign    network_edges.csv, network_plot.png
3     step3_enrichment.ipynb        KEGG + GO BP (Enrichr), gene modules                 enrichment_*.csv, gene_modules.csv
4     step4_pruning.ipynb           iterative removal of inputs/outputs -> core          core_edges.csv, core_plot.png
5     step5_kernel_reduction.ipynb  collapse messengers (sign rules) -> model network    model_edges.csv, reduction_summary.csv
6     step6_build_model.ipynb       Hill / inverse-Hill ODEs, input u                    model_equations.txt, model_simulation.png
7     step7_model_data.ipynb        Normal / Tumor data on a 0-1 scale                   model_data.csv
8     step8_fit_model.ipynb         fit parameters, RMSE, knockout predictions           fit_results.csv, knockout_heatmap.png
9     step9_cytoscape_files.ipynb   tables for Cytoscape (network, core, model)          cytoscape_*.csv

The reduction:  candidates  ->  network  ->  core  ->  model
(step 5 prints the numbers and saves them in reduction_summary.csv)

DATA YOU DOWNLOAD (https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE58135)
  GSE58135_raw_counts_GRCh38.p13_NCBI.tsv.gz   "Series RNA-seq raw counts matrix"
  Human.GRCh38.p13.annot.tsv.gz                "Human gene annotation table"
  Zipped (.gz) or unzipped (.tsv) both work.

INTERNET IS NEEDED FOR
  step 2  downloads OmniPath once (omnipath_interactions.tsv, a few minutes)
  step 3  sends the gene list to Enrichr (https://maayanlab.cloud/Enrichr)

OPTIONAL
  extra_genes.txt   one gene per line (e.g. ESR1, PGR) to always include as candidates

SETTINGS TO PLAY WITH (top of each script)
  step 1  N_TOP_DE, N_TOP_VAR, FDR_CUTOFF, LOG2FC_CUTOFF   -> more/fewer candidates
  step 2  DATASETS, DOROTHEA_LEVELS                          -> stricter/looser network
  step 6  INPUT_GENES, K, N_HILL                             -> model input and shape
  step 8  REFINE_STEPS, VMAX_RANGE, K_RANGE                  -> fitting

CYTOSCAPE (https://cytoscape.org)
  File > Import > Network from File  -> cytoscape_edges_model.csv
  File > Import > Table from File    -> cytoscape_nodes.csv (key = gene)
