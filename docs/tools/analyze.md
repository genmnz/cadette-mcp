# 📊 Sequence analysis

_Everything else a bench scientist asks of a sequence._

122 tools. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. How to call any of them: [protocol](../protocol.md). All sections: [index](README.md).

## Contents

| Tool | What it answers |
|---|---|
| [`account_measured_bands`](#account_measured_bands) | Which predicted fragment does each measured band account for, and what is missing? |
| [`analyze_flow_cytometry`](#analyze_flow_cytometry) | How many events fall in each gated population of this FCS file, and what are their per-channel intensities? |
| [`analyze_flow_cytometry_ploidy`](#analyze_flow_cytometry_ploidy) | What are the cell-cycle phases and DNA content in this DNA-stained sample? |
| [`analyze_microscopy_image`](#analyze_microscopy_image) | How many nuclei, cells and spots are in this image, how big and bright is each, and where does the measured protein sit? |
| [`analyze_microscopy_volume`](#analyze_microscopy_volume) | How many nuclei are in this stack, where is each, and how big and bright is it? |
| [`analyze_rt_pcr`](#analyze_rt_pcr) | Does this primer pair span an exon junction, and would genomic DNA amplify too? |
| [`analyze_single_cells`](#analyze_single_cells) | What groups of cells are in these samples, which genes mark each one, and what kind of cell is it? |
| [`assign_vdj`](#assign_vdj) | Which germline V, D and J genes did this read rearrange, where are its framework and CDR regions, and is it productive? |
| [`auto_gate_flow_cytometry`](#auto_gate_flow_cytometry) | Where would openCyto place its automated gates on these two channels, and how many events fall on each side? |
| [`batch_flow_cytometry`](#batch_flow_cytometry) | How does each population change across samples, and between groups of samples? |
| [`blast_project_sequences`](#blast_project_sequences) | Which of this project's own records carry this span, with what E-values? |
| [`blast_search`](#blast_search) | Which public sequences resemble this one, with what E-values? |
| [`build_blast_hit_network`](#build_blast_hit_network) | At this identity cut-off, how many groups do these hits fall into? |
| [`build_cgmlst_scheme`](#build_cgmlst_scheme) | Which loci do these genomes define, and which of them does nearly every genome carry? |
| [`calibrate_flow_cytometry_beads`](#calibrate_flow_cytometry_beads) | Which bead population is each event, and how does each channel map to MEF? |
| [`call_cgmlst_alleles`](#call_cgmlst_alleles) | Which allele does each strain carry at each locus of this scheme, and why has a locus none? |
| [`characterize_gate_response`](#characterize_gate_response) | What are this gate's ymin, ymax, K and n, measured rather than assumed? |
| [`check_assay_decay`](#check_assay_decay) | How often do a published assay's oligos mismatch the genomes circulating now, and where in each oligo do the mismatches sit? |
| [`check_flow_cytometry_quality`](#check_flow_cytometry_quality) | Which stretches of this acquisition were unstable, and which events should be removed? |
| [`check_library_coverage`](#check_library_coverage) | Was the library we designed the library we screened? |
| [`check_primer_specificity`](#check_primer_specificity) | Do these primer pairs make products off their template, and which pair ranks best by it? |
| [`check_rows`](#check_rows) | Does every row of this table satisfy the rule, and which rows broke it? |
| [`classify_flow_cytometry_events`](#classify_flow_cytometry_events) | Which population would a model trained on the gated ones assign each event to, or where does the density put a 2-D gate? |
| [`cluster_flow_cytometry_events`](#cluster_flow_cytometry_events) | Which clusters do the events of this population form, and how large is each? |
| [`cluster_flow_cytometry_flowsom`](#cluster_flow_cytometry_flowsom) | Which cell populations does FlowSOM find in this file, and how large is each? |
| [`cluster_flow_cytometry_spade`](#cluster_flow_cytometry_spade) | Which cell populations does SPADE find in this file, and how are they related? |
| [`collect_ebi_job`](#collect_ebi_job) | What did this EMBL-EBI job find, or is it still running? |
| [`combine_scan_replicates`](#combine_scan_replicates) | What is this variant's score across the replicates, and which variants differ from the wild type? |
| [`compare_antibodies`](#compare_antibodies) | How do these antibodies' heavy (or light) variable domains differ position by position, and how do their lengths, pI, charge, hydropathy, extinction and CDR charge compare? |
| [`compare_genomes`](#compare_genomes) | Which stretches and genes do these genomes share, which are inverted or missing, and which genomes are most alike? |
| [`compare_interfaces`](#compare_interfaces) | Does this model complex put its chains together the way the native complex does, interface by interface, and how good is it by the CAPRI criteria? |
| [`compare_metabolite_groups`](#compare_metabolite_groups) | Which ions differ between these groups of samples, and do the samples separate at all? |
| [`compare_microscopy_images`](#compare_microscopy_images) | How do nucleus count, protein location and spots change from image to image? |
| [`compare_strain_profiles`](#compare_strain_profiles) | How many loci separate these strains, and which strain is each one closest to? |
| [`compare_targets`](#compare_targets) | Of these genes, which is further along as a drug target, and on whose evidence? |
| [`compile_target_dossier`](#compile_target_dossier) | Is this gene worth pursuing as a drug target, and on whose evidence? |
| [`correct_flow_cytometry_batches_cycombine`](#correct_flow_cytometry_batches_cycombine) | Where must each cell move so that the batches agree within every group of similar cells, without a control sample? |
| [`correct_metabolite_drift`](#correct_metabolite_drift) | How much of the variation in this table is the instrument, and what is left without it? |
| [`define_clones`](#define_clones) | Which of these rearrangements descend from the same original V(D)J recombination, and at what distance was that decided? |
| [`describe_microscopy_image`](#describe_microscopy_image) | What is in this image file, and is it fit to measure? |
| [`describe_single_cell_file`](#describe_single_cell_file) | What is in this single-cell file, and what can an analysis of it start from? |
| [`enzyme_cut_counts`](#enzyme_cut_counts) | How many times does each enzyme cut this molecule? |
| [`estimate_cytof_spillover`](#estimate_cytof_spillover) | How much does each metal channel of this mass cytometry panel spill into the others? |
| [`estimate_detection_limits`](#estimate_detection_limits) | How few copies does this qPCR assay detect reliably, and how few can it still count? |
| [`estimate_dn_ds`](#estimate_dn_ds) | How fast have these coding sequences changed at amino-acid-altering sites relative to silent ones, pair by pair? |
| [`estimate_flow_cytometry_scale`](#estimate_flow_cytometry_scale) | Which transform parameters does this data itself support? |
| [`estimate_pool_pin_pis`](#estimate_pool_pin_pis) | Is each gene's within-sample diversity skewed toward amino-acid changes (πN/πS > 1) or away from them (purifying selection)? |
| [`estimate_spectra_from_controls`](#estimate_spectra_from_controls) | What spectral signatures do these single-stain controls imply? |
| [`estimate_spillover_from_controls`](#estimate_spillover_from_controls) | What spillover matrix do these compensation controls imply? |
| [`extract_autofluorescence_spectra`](#extract_autofluorescence_spectra) | Which autofluorescence profiles does this unstained sample hold? |
| [`filter_items`](#filter_items) | Which rows of this table meet the condition, and how many were dropped? |
| [`find_common_substructure`](#find_common_substructure) | What is the largest substructure all of these molecules share? |
| [`find_genes`](#find_genes) | Where are the protein-coding, tRNA, tmRNA and other non-coding RNA genes on this unannotated prokaryotic sequence? |
| [`find_insertion_sequences`](#find_insertion_sequences) | Which insertion sequences does this record carry, of which families, where exactly do they start and end, and which are whole enough to move? |
| [`find_metabolite_features`](#find_metabolite_features) | Which ions are in these LC-MS runs, at what mass and retention time, and how much of each is in every sample? |
| [`find_orfs`](#find_orfs) | Which open reading frames does this molecule carry, on both strands? |
| [`find_primer_snps`](#find_primer_snps) | Which known dbSNP variants sit under these primers, and how far is each from the 3' end? |
| [`find_repeats`](#find_repeats) | Where does this sequence repeat itself: which stems can fold back, which stretches are palindromic across a loop, which are tandem arrays of a period, which stretches occur again elsewhere in the same orientation, whe… |
| [`fit_dose_response`](#fit_dose_response) | What dose gives half the effect, and how sure is that number? |
| [`fit_enzyme_kinetics`](#fit_enzyme_kinetics) | What are Vmax, Km and the inhibition constant, and which mechanism do these rates support? |
| [`fit_flow_cytometry_cell_cycle`](#fit_flow_cytometry_cell_cycle) | What share of these DNA-stained cells is in G1, S and G2/M? |
| [`fit_flow_cytometry_compass`](#fit_flow_cytometry_compass) | Which cytokine combinations respond to stimulation in each subject, and how polyfunctional is the response? |
| [`fit_flow_cytometry_proliferation`](#fit_flow_cytometry_proliferation) | How many divisions have these dye-labeled cells gone through, and what share sits in each generation? |
| [`fit_flow_cytometry_trajectory`](#fit_flow_cytometry_trajectory) | Which developmental paths run through these clusters, and how far along each path is every event? |
| [`fit_growth_curves`](#fit_growth_curves) | How fast is this culture growing, after what lag, and where does it level off? |
| [`fit_thermal_shift`](#fit_thermal_shift) | At what temperature does this protein melt, and how far does the ligand move it? |
| [`flow_cytometry_kinetics`](#flow_cytometry_kinetics) | How does this channel change over the acquisition, and what are its peak, slope and area in each time range? |
| [`fold_rna`](#fold_rna) | What is the minimum-free-energy secondary structure of this sequence, and its free energy? |
| [`fragment_ions`](#fragment_ions) | Which theoretical fragment ions does this peptide give, at each charge? |
| [`gc_content`](#gc_content) | What is this sequence's GC fraction, overall or along a sliding window? |
| [`genotype_pca`](#genotype_pca) | What population structure do these genotypes show in their principal components, and how many components stand above noise? |
| [`helm_oligo`](#helm_oligo) | What is this modified oligo, strand by strand, and how do its strands pair? |
| [`hmm_build`](#hmm_build) | What profile HMM does hmmbuild make of this alignment, and with what E-value statistics? |
| [`hmm_search`](#hmm_search) | How well does each sequence score against this profile HMM, where does the model match, and does it clear the family’s own gathering cutoff? |
| [`hmmscan`](#hmmscan) | Which of these profile HMMs does the protein carry, in which domains, with what E-values? |
| [`impute_flow_cytometry_infinity`](#impute_flow_cytometry_infinity) | What would every Infinity marker of the screen read on each cell, from the backbone alone? |
| [`infer_genetic_code`](#infer_genetic_code) | What does each of the 64 codons mean in this genome, which of them depart from the standard code, and which published translation table is it nearest? |
| [`isotope_envelope`](#isotope_envelope) | What coarse isotope pattern does this peptide or formula show: the heights and masses of M, M+1, M+2 and beyond? |
| [`isotopic_composition`](#isotopic_composition) | Which isotopic composition is this peptide most likely to carry, and how abundant is it? |
| [`jackhmmer`](#jackhmmer) | Which proteins in this database are homologs of the query, including the remote ones an iterated profile finds and a single search misses? |
| [`linkage_disequilibrium`](#linkage_disequilibrium) | How much linkage disequilibrium is there between each pair of biallelic sites, and which sites survive pruning? |
| [`load_trace`](#load_trace) | What bases, qualities and trim bounds does this Sanger trace carry? |
| [`mask_sequence`](#mask_sequence) | Which stretches of this sequence should a similarity search not seed on? |
| [`match_metabolite_spectrum`](#match_metabolite_spectrum) | Which reference compound does this fragment spectrum look like? |
| [`match_part_by_sequence`](#match_part_by_sequence) | Which published iGEM part carries exactly these bases? |
| [`mcdonald_kreitman_test`](#mcdonald_kreitman_test) | Is the ratio of amino-acid-changing to silent change the same within a species as between species, or has selection moved it? |
| [`miqe_checklist`](#miqe_checklist) | Which MIQE 2.0 items does a qPCR paper provide, and where, or why are they omitted? |
| [`network_metabolite_spectra`](#network_metabolite_spectra) | Which of the molecules fragmented in this run are related to each other? |
| [`normalize_across_runs`](#normalize_across_runs) | How much is each target changed against the controls, once several reference genes and the differences between plates are accounted for? |
| [`normalize_cytof_beads`](#normalize_cytof_beads) | How much did the instrument's sensitivity drift over these acquisitions, and what are the counts with that drift taken out? |
| [`normalize_flow_cytometry_batch`](#normalize_flow_cytometry_batch) | Do the same populations sit at the same place on each channel across these samples, and if not, by how much must each be moved? |
| [`normalize_flow_cytometry_cytonorm`](#normalize_flow_cytometry_cytonorm) | How must each batch be moved so that its control sample matches the others, and what does that do to the samples of that batch? |
| [`place_sites_on_structure`](#place_sites_on_structure) | Where in the fold do these residues sit, and which of them are on an interface? |
| [`quantify_pcr_for_publication`](#quantify_pcr_for_publication) | Which of these qPCR and digital PCR results can be published, with what uncertainty, and what must be reported with them? |
| [`quantify_standard_curve`](#quantify_standard_curve) | What concentration does this sample's reading correspond to, and does the calibration curve pass? |
| [`rank_reference_genes`](#rank_reference_genes) | Which candidate reference genes are most stable on this plate, by geNorm, NormFinder, BestKeeper, comparative delta-Ct and their consensus? |
| [`read_eds_run`](#read_eds_run) | What run, plate, dyes and amplification curves does this QuantStudio .eds hold? |
| [`read_mgf`](#read_mgf) | What spectra does this MGF file hold? |
| [`read_mzml`](#read_mzml) | What spectra, precursors and acquisition metadata does this mzML run hold? |
| [`read_structure`](#read_structure) | What is in this structure file: chains, sequences, ligands, solvent, disulfides, modified residues, B-factors, cell, resolution and experiment? |
| [`record_composition`](#record_composition) | What is this record made of: molecular weight under its own topology, GC and AT, how unpredictable its residues are, and the per-symbol census? |
| [`relative_expression`](#relative_expression) | How much does a gene's expression change between groups, by delta-delta-Ct, delta-Ct or the standard-curve model, with a significance test on request? |
| [`repertoire_diversity`](#repertoire_diversity) | How diverse is this repertoire, how completely was it sampled, and which germline genes does it use? |
| [`repertoire_mutations`](#repertoire_mutations) | How much somatic hypermutation does each read carry against its germline, and is it replacing amino acids or silent? |
| [`reverse_complement`](#reverse_complement) | What is the reverse complement of this sequence, with its annotations carried over? |
| [`scan_g_quadruplexes`](#scan_g_quadruplexes) | Where can one strand of this sequence fold into a G-quadruplex, how good is each candidate, and which gene does it sit by? |
| [`scan_intrinsic_terminators`](#scan_intrinsic_terminators) | Which rho-independent terminators does this bacterial sequence carry, and how good is each hairpin and tail? |
| [`scan_sigma70_promoters`](#scan_sigma70_promoters) | Which sigma70 promoters does this bacterial sequence carry, and how strong is each by the La Fleur-Hossain-Salis biophysical model? |
| [`scan_splice_sites`](#scan_splice_sites) | Which splice donors and acceptors does this sequence spell, by maximum-entropy strength and by typicality against measured Arabidopsis sites? |
| [`score_metabolite_pathways`](#score_metabolite_pathways) | Which pathways hold more of the changed ions than chance would put there? |
| [`score_spectrum`](#score_spectrum) | How well does this MS/MS spectrum match this peptide, by X!Tandem HyperScore? |
| [`select_reference_genes`](#select_reference_genes) | Which genes should normalise my validation qPCR, and which should it measure? |
| [`size_fragments`](#size_fragments) | What size in bases is each peak of this fragment run, against its own size standard? |
| [`summarize_rows`](#summarize_rows) | What is this table column's summary: its largest, smallest, median, mean or spread, overall or per group? |
| [`synthesize_flow_cytometry`](#synthesize_flow_cytometry) | What does this file support, read before any question is asked? |
| [`target_decoy_qvalues`](#target_decoy_qvalues) | What q-value does each peptide-spectrum match get by target-decoy competition, and how many pass a threshold? |
| [`test_against_shuffles`](#test_against_shuffles) | Is this motif, fold, reading frame or repeat more, or less, than this sequence's own composition gives by chance? |
| [`test_cytometry_spatial_interactions`](#test_cytometry_spatial_interactions) | Which cell types sit next to each other more, or less, often than a random arrangement of the same cells? |
| [`test_rna_covariation`](#test_rna_covariation) | Which column pairs of this RNA alignment covary beyond what the phylogeny explains, and which base pairs of its structure do they support? |
| [`test_stratified_counts`](#test_stratified_counts) | Do these two factors go together within groups, and not only because the groups differ in both? |
| [`track_microscopy_movie`](#track_microscopy_movie) | Where does each cell go, how fast, does it divide, and how does its signal change? |
| [`translate_sequence`](#translate_sequence) | What protein does this DNA encode, under the genetic code chosen? |

---

### account_measured_bands

**Account measured bands**: _Which predicted fragment does each measured band account for, and what is missing?_

Account a MEASURED lane against a PREDICTED one: which predicted fragment each sized band is, how far off it ran, and which predicted fragments nothing accounted for. The window is this run's own sizing error at each band's size (wire `size_fragments`'s `error_profile` in), never a fixed number of bases: a standard with a gap in it is twenty times less certain at one end than the other, and a band outside the standard's range gets no window and no assignment at all. One fragment to one band, nearest first; a tie is reported, not broken, and every measured band that accounts for nothing is named with the reason.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The measured sizes were read against the standard whose error profile is given, so that profile is this run's own.
- A capillary peak is a denatured strand of an amplicon, so its size in bases is that amplicon's length in bp.

**Does not:**
- The windows are measured; the MATCHING RULE is ours (nearest first, one fragment to one band) and is not claimed to be optimal. No authority publishes one for comparing a capillary run to an in-silico digest.
- It accounts for sizes. It says nothing about whether a band is the right sequence, which only sequencing answers.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `measured` | any[][] | **yes** |  |  | the measured lane: `[bp, form]` bands or bare sizes in bases, as `size_fragments` emits them. |
| `predicted` | any[][] | **yes** |  |  | the predicted lane: `[bp, form]` bands or bare lengths, as a digest, PCR or ligation node emits them. |
| `error_profile` | object[] | **yes** |  |  | `size_fragments`'s `error_profile`: `{ size, scan, error }` per standard fragment. Without it nothing can be accounted for, because there is no honest window. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `assignments` | any |  | each measured band with the predicted fragment it accounts for, the signed difference, the window at that size, and how many other predicted fragments also sat inside it |
| `unassigned` | any |  | measured bands that account for no predicted fragment, each with the reason, never dropped silently |
| `unobserved` | any |  | predicted fragments no measured band accounted for, in bp |
| `counts` | any |  | how many bands were measured, how many fragments predicted, and how many were accounted for |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "account_measured_bands",
  "arguments": {
    "measured": [],
    "predicted": [],
    "error_profile": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_flow_cytometry

**Analyze flow cytometry**: _How many events fall in each gated population of this FCS file, and what are their per-channel intensities?_

An FCS 2.0/3.0/3.1 file from the project, end to end: read and linearize every event, compensate with the file's spillover, apply a Gating-ML 2.0 strategy from the project; every population's count, % of parent and % of all events, per-channel mean, median, SD and CV, a two-channel density for a plot, and a flowDensity deGate threshold on any channel, on the chosen display scale.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The file's $SPILLOVER describes how each dye spills into the other detectors on THIS acquisition.
- A gate's coordinates are in the transform its Gating-ML dimension names.

**Does not:**
- One file per call; batches, FlowJo workspaces (.wsp), spectral unmixing and clustering are not read.
- A strategy written for other channel names refuses by name rather than gating the wrong channel.

**Validated:** against the reference implementation by 5 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file, by name or id; may be left empty when the project holds exactly one. |
| `gating` | string |  | `""` |  | a Gating-ML 2.0 document or a FlowJo 10 workspace (.wsp) in the project, by name or id (from a workspace, the sample that is this file, matched by its $TOT, $BTIM, $ETIM and $DATE); empty for no gating (every statistic is then of all events). |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | `auto`: the file's own $SPILLOVER/$SPILL when it has one, else none; `file`: that, refusing a file without one; `none`: leave the values as acquired; `custom`: the matrix in `spillover`. Values: auto (automatic), file (file's own matrix), custom (custom matrix). |
| `spectral_matrix` | string |  |  |  | A spectral matrix in this project (CSV: a detector header, then one row per fluorochrome), by file name or id: every fluorochrome is unmixed from the raw detectors (by unmixing_method) and added as a channel of its own name, which plots, gates and statistics can then name. |
| `unmixing_method` | `"ols"` · `"wls"` · `"poisson"` · `"autospectral"` · `"noise"` |  | `"ols"` |  | `ols`: ordinary least squares (flowSpecs specUnmix); `wls`: detectors weighted 1 / max(\|mean\|, 125) (AutoSpectral unmix.wls); `poisson`: a per-cell identity-link Poisson fit started from WLS (AutoSpectral unmix.poisson); `autospectral`: each cell unmixed with its own autofluorescence spectrum from af_spectra as one more signature (AutoSpectral unmix.autospectral), adding the channels AF and AF Index; `noise`: noise-weighted least squares with a positivity prior from noise_model, per-cell AF from af_spectra for cells (AutoSpectral unmix.m2pg). Values: ols (ordinary least squares), wls (weighted least squares), autospectral (per-cell autofluorescence), noise (noise model (M2pg)). |
| `af_spectra` | string |  |  |  | For unmixing_method = autospectral or noise: the autofluorescence library in this project (CSV: the spectral matrix's detectors as header, one row per AF spectrum, as extract_autofluorescence_spectra returns it), by file name or id. |
| `af_assignment` | `"fluorophores"` · `"residuals"` |  | `"fluorophores"` |  | For unmixing_method = autospectral: how each cell's AF spectrum is chosen. `fluorophores`: the one leaving the smallest summed \|fluorochrome\| (AutoSpectral use.dist0); `residuals`: the one most aligned with the cell's OLS residual. Values: fluorophores (least fluorochrome), residuals (closest to residual). |
| `spectral_variants` | string |  |  |  | For unmixing_method = autospectral with af_assignment = fluorophores: the fluorophore spectral variants (JSON `{fluorophores, thresholds, variants: [{fluorophore, spectra}], negThresholds?, spread?: {rows, columns, slope}}`, the `library` extract_spectral_variants returns). Each cell's fluorophores above their unmixed threshold then try their n_variants best variants once its AF is removed, a variant kept when it lowers the cell's L1 residual (AutoSpectral optimize.unmix). |
| `noise_model` | string |  |  |  | For unmixing_method = noise: the noise model (JSON, the `noise_model` extract_spectral_variants returns with var_mode = noise: the noise fit, the spillover spread and the AF envelope). The matrix's rows the model was not built on, an AF row among them, are left out and reported; another matrix or AF library is refused. Only when unmixing_method is noise. |
| `noise_particle` | `"auto"` · `"cells"` · `"beads"` |  | `"auto"` |  | For unmixing_method = noise: which read variance the events carry; auto reads a file named for beads (and not cells) as beads. Beads are unmixed without AF. Values: auto (from the file name). Only when unmixing_method is noise. |
| `prior_lambda` | number |  | `1` | ≥ 0 | For unmixing_method = noise: the positivity prior's strength (prior.lambda); 0 is plain noise-weighted least squares. Only when unmixing_method is noise. |
| `noise_use_variants` | boolean |  | `false` |  | For unmixing_method = noise: run M2pg's second pass with the noise model's spectral variant terms (use.variants), with AF only when an AF prior fixes it. Only when unmixing_method is noise. |
| `noise_weights` | `"auto"` · `"noiseModel"` · `"clamped"` |  | `"auto"` |  | For unmixing_method = noise: auto takes the clamped weights when the model found data clamped at zero, the noise model's otherwise. Values: auto (automatic). Only when unmixing_method is noise. |
| `n_variants` | number |  | `1` | ≥ 1 | For spectral_variants: the variants tried per positive fluorophore, those whose difference from the reference best matches the residual (AutoSpectral speed: 1 fast, 3 medium, 10 slow). |
| `spread_kappa` | number |  | `2` | ≥ 0 | For spectral_variants carrying a spread: spread SDs a positive must clear above its flat threshold (AutoSpectral get.spread.thresholds spread.kappa); the run counts each fluorophore’s positives both ways. |
| `spillover` | string |  |  |  | The `custom` compensation, a spillover matrix: an FCS $SPILLOVER value (n, the detectors, then the values row by row) or CSV/TSV with a detector header row. It must name exactly the file’s fluorescence detectors. Gates of the strategy keep the file’s own matrix. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | which published algorithm: FlowKit's solve(Sᵀ, Xᵀ) or flowCore's X · S⁻¹. They agree to ~1e-15 of full scale. Values: flowkit (solve(Sᵀ, Xᵀ) (FlowKit)), flowcore (X · S⁻¹ (flowCore)). Only when compensation is auto or file. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | the display scale of the fluorescence channels (scatter and time stay linear): used for the plot, the threshold and, with `stats_on: scaled`, the statistics. Values: logicle (Logicle (Gating-ML 2.0, Moore & Parks)), fasinh (ArcSinh (Gating-ML 2.0 fasinh)), arcsinh (ArcSinh with a cofactor (asinh(x / c), Cytobank and CyTOF)), hyperlog (Hyperlog (Gating-ML 2.0, Bagwell)), flowcore-logicle (Logicle on a 0–M axis (flowCore)), wsp-biex (Biex (FlowJo 10, channels 0–4096)), flin (Linear (Gating-ML flin)), flowcore-arcsinh (ArcSinh, asinh(a + b·x) + c (flowCore, flowTrans)), boxcox (Box-Cox (flowClust, flowTrans)), linlog (Linlog (flowTrans)), flowcore-biex (Biexponential (flowCore, flowTrans)). |
| `T` | number |  |  | ≥ 1 | top of scale; empty means the file's largest fluorescence $PnR. |
| `W` | number |  | `0.5` | 0–5 | linear width in decades. Only when scale is logicle or hyperlog or flowcore-logicle. |
| `M` | number |  | `4.5` | 0.5–10 | decades of the full scale. Only when scale is logicle or hyperlog or flowcore-logicle or fasinh. |
| `A` | number |  | `0` | -5–5 | additional negative decades. Only when scale is logicle or hyperlog or flowcore-logicle or fasinh. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c): 5 is the CyTOF convention, 150 a common one for fluorescence. Only when scale is arcsinh. |
| `biex_width` | number |  | `-10` | ≤ -1 | FlowJo biex width basis (negative; FlowJo's default -10). Only when scale is wsp-biex. |
| `biex_negative` | number |  | `0` | ≥ 0 | FlowJo biex extra negative decades. Only when scale is wsp-biex. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c (flowCore arcsinhTransform; flowTrans fits a and b). Only when scale is flowcore-arcsinh. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c; 1/b is a cofactor. Only when scale is flowcore-arcsinh. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c (flowTrans fixes it at 0). Only when scale is flowcore-arcsinh. |
| `lambda` | number |  | `1` |  | λ of Box-Cox ((sign(x)·\|x\|^λ − 1)/λ, flowClust box) or of linlog (log above λ, the tangent line below); estimate_flow_cytometry_scale's flowTrans fit gives it. Only when scale is boxcox or linlog. |
| `biexp_a` | number |  | `0.5` |  | the a of flowCore biexponentialTransform: y solves a·e^(b(y − w)) − c·e^(−d(y − w)) = x. Only when scale is flowcore-biex. |
| `biexp_b` | number |  | `1` |  | the b of flowCore biexponentialTransform. Only when scale is flowcore-biex. |
| `biexp_c` | number |  | `0.5` |  | the c of flowCore biexponentialTransform. Only when scale is flowcore-biex. |
| `biexp_d` | number |  | `1` |  | the d of flowCore biexponentialTransform. Only when scale is flowcore-biex. |
| `biexp_w` | number |  | `0` |  | the w of flowCore biexponentialTransform. Only when scale is flowcore-biex. |
| `stats_on` | `"linear"` · `"scaled"` |  | `"linear"` |  | statistics on linear compensated values (MFI) or on the display scale. Values: linear (linear values (MFI)), scaled (display scale). |
| `plot_x` | string |  |  |  | channel (PnN or PnS) on the density plot's x axis; empty for no plot. |
| `plot_y` | string |  |  |  | channel on the plot's y axis. |
| `plot_population` | string |  |  |  | the population plotted; empty for all events. |
| `bins` | number |  | `128` | 8–256 | bins per axis of the density. |
| `threshold_channel` | string |  |  |  | channel to find a density-valley threshold on (flowDensity deGate on the display scale); empty for none. |
| `threshold_population` | string |  |  |  | the population thresholded; empty for all events. |
| `derived` | string |  | `""` |  | derived parameters, `name = expression` separated by `;` (FlowJo's vocabulary: channels by name or [name], + − * / % ^, abs ceil floor neg round max min pow exp ln log sqrt and the trig functions); each becomes a channel of the run. |
| `clusters` | string |  | `""` |  | populations made of FlowSOM nodes, as a JSON array of {name, parent, seed, channels, xdim, ydim, rlen, nClus, scale, outlierMAD, nodes}: the map is rebuilt from those settings and the population holds the parent's events in those nodes (1-based). |
| `metrics` | string |  | `""` |  | population metrics separated by `;`: `name = A / B` for the ratio of two populations' event counts (CD4/CD8), `name = A % B` for A as a percentage of B; A and B are population names, `All events` included. |
| `embedding_method` | `""` · `"tsne"` · `"fitsne"` · `"umap"` · `"optsne"` · `"embedsom"` · `"pacmap"` · `"trimap"` · `"diffmap"` · `"phate"` · `"isomap"` · `"uwot"` |  | `""` |  | embed one population in two dimensions and join the coordinates to the run as two channels (tSNE-1/tSNE-2, optSNE-1/optSNE-2, UMAP-1/UMAP-2, PaCMAP-1/PaCMAP-2, TriMap-1/TriMap-2, DC-1/DC-2 for a diffusion map, PHATE-1/PHATE-2, Isomap-1/Isomap-2, uwot-1/uwot-2 for UMAP as R uwot computes it, or EmbedSOM-1/EmbedSOM-2) that plots, gates and statistics can name; empty for none. Values:  (none), tsne (t-SNE (Barnes–Hut)), fitsne (t-SNE (FFT interpolation, FIt-SNE)), diffmap (Diffusion map), uwot (UMAP (uwot, R)). |
| `embedding_population` | string |  |  |  | the population embedded; empty for all events. Only when embedding_method is not . |
| `embedding_channels` | string |  |  |  | channels the embedding reads, separated by `;` (fluorescence on the display scale, scatter linear); empty for the file's fluorescence channels. Only when embedding_method is not . |
| `embedding_events` | number |  | `2000` | ≥ 0 | at most this many of the population's events, drawn without replacement by the seed (numpy choice); 0 for every event. Only when embedding_method is not . |
| `embedding_seed` | number |  | `42` |  | the numpy seed of the sample, the initialization's jitter and the layout. Only when embedding_method is not . |
| `perplexity` | number |  | `30` | ≥ 1 | t-SNE perplexity: the effective neighbors each event's affinities spread over (⌊3 × perplexity⌋ exact neighbors). Only when embedding_method is tsne or fitsne or optsne. |
| `early_exaggeration_iter` | number |  | `250` | ≥ 0 | t-SNE iterations with the affinities multiplied by 12. Only when embedding_method is tsne or fitsne. |
| `n_iter` | number |  | `500` | ≥ 1 | t-SNE iterations after early exaggeration. Only when embedding_method is tsne or fitsne. |
| `theta` | number |  | `0.5` | 0–1 | Barnes–Hut angle: larger is faster and coarser. Only when embedding_method is tsne or optsne. |
| `n_neighbors` | number |  | `15` | ≥ 2 | UMAP n_neighbors: larger keeps more global structure. Only when embedding_method is umap. |
| `min_dist` | number |  | `0.1` | ≥ 0 | UMAP min_dist: how tightly neighbors may pack (a and b are fitted to it and the spread). Only when embedding_method is umap. |
| `spread` | number |  | `1` | ≥ 0.01 | UMAP spread. Only when embedding_method is umap. |
| `n_epochs` | number |  | `0` | ≥ 0 | UMAP epochs; 0 for umap-learn's rule (500 up to 10,000 events, 200 above). Only when embedding_method is umap. |
| `optsne_max_iter` | number |  | `1000` | ≥ 1 | opt-SNE: the most iterations it may run (it usually stops well before). Only when embedding_method is optsne. |
| `optsne_end` | number |  | `5000` | ≥ 1 | opt-SNE stop: end once the KL divergence changes by less than KL / this per iteration (auto_iter_end). Only when embedding_method is optsne. |
| `som_xdim` | number |  | `10` | ≥ 1 | EmbedSOM: width of the self-organizing map's grid (FlowSOM SOM() xdim). Only when embedding_method is embedsom. |
| `som_ydim` | number |  | `10` | ≥ 1 | EmbedSOM: height of the map's grid (ydim); the grid needs at least xdim × ydim events. Only when embedding_method is embedsom. |
| `som_rlen` | number |  | `10` | ≥ 1 | EmbedSOM: the map's training passes over the events (rlen). Only when embedding_method is embedsom. |
| `embedsom_smooth` | number |  | `0` | ≥ -3 | EmbedSOM smooth: positive smoother, negative rougher (at least -3). Only when embedding_method is embedsom. |
| `embedsom_k` | number |  | `0` | ≥ 0 | EmbedSOM: neighboring codes per event; 0 for EmbedSOM's rule 1 + ⌊√codes⌋. Only when embedding_method is embedsom. |
| `pacmap_neighbors` | number |  | `10` | ≥ 1 | PaCMAP: near neighbors per event, picked from Annoy's nearest 50 more by distance² scaled by both events' mean distance to their 4th–6th neighbors. Only when embedding_method is pacmap. |
| `pacmap_mn_ratio` | number |  | `0.5` | ≥ 0 | PaCMAP: mid-near pairs per near neighbor (each the second-closest of 6 random events). Only when embedding_method is pacmap. |
| `pacmap_fp_ratio` | number |  | `2` | ≥ 0.1 | PaCMAP: further pairs (random non-neighbors pushed apart) per near neighbor. Only when embedding_method is pacmap. |
| `pacmap_lr` | number |  | `1` | ≥ 0.01 | PaCMAP: Adam's learning rate. Only when embedding_method is pacmap. |
| `pacmap_phase1` | number |  | `100` | ≥ 0 | PaCMAP: iterations of phase 1 (mid-near weight falling from 1000 to 3, near 2, further 1). Only when embedding_method is pacmap. |
| `pacmap_phase2` | number |  | `100` | ≥ 0 | PaCMAP: iterations of phase 2 (mid-near 3, near 3, further 1). Only when embedding_method is pacmap. |
| `pacmap_phase3` | number |  | `250` | ≥ 0 | PaCMAP: iterations of phase 3 (mid-near pairs dropped, near 1, further 1). Only when embedding_method is pacmap. |
| `pacmap_init` | `"pca"` · `"random"` |  | `"pca"` |  | PaCMAP start: the first principal components × 0.01, or a random normal × 0.0001. Only when embedding_method is pacmap. |
| `trimap_inliers` | number |  | `12` | ≥ 1 | TriMap: nearest inliers per event, ranked among Annoy's nearest 50 more by distance² scaled by both events' mean distance to their 3rd–5th neighbors. Only when embedding_method is trimap. |
| `trimap_outliers` | number |  | `4` | ≥ 1 | TriMap: random outliers per inlier, drawn outside the inliers ranked so far. Only when embedding_method is trimap. |
| `trimap_random` | number |  | `3` | ≥ 0 | TriMap: random triplets per event, weighted × 0.1. Only when embedding_method is trimap. |
| `trimap_weight_temp` | number |  | `0.5` | ≥ 0 | TriMap: temperature of the tempered log on the triplet weights (1 is the plain log). Only when embedding_method is trimap. |
| `trimap_optimizer` | `"dbd"` · `"momentum"` · `"sd"` |  | `"dbd"` |  | TriMap optimizer: momentum with delta-bar-delta gains, momentum with an adaptive learning rate, or steepest descent with one. Only when embedding_method is trimap. |
| `trimap_lr` | number |  | `0.1` | ≥ 0 | TriMap: learning rate. Only when embedding_method is trimap. |
| `trimap_iters` | number |  | `400` | ≥ 1 | TriMap: iterations (momentum rises from 0.5 to 0.8 after iteration 250). Only when embedding_method is trimap. |
| `trimap_init` | `"pca"` · `"random"` |  | `"pca"` |  | TriMap start: the first principal components × 0.01, or a random normal × 0.0001. Only when embedding_method is trimap. |
| `diffmap_sigma` | `"local"` · `"global"` · `"fixed"` |  | `"local"` |  | Diffusion map kernel width: per event (half the mean distance to its 5th–7th neighbors), one global sigma by destiny's find_sigmas, or a fixed one. Only when embedding_method is diffmap. |
| `diffmap_fixed_sigma` | number |  | `0.5` | ≥ 0.0001 | Diffusion map: the fixed kernel width, in the units of the channels as displayed. Only when diffmap_sigma is fixed. |
| `diffmap_k` | number |  |  | ≥ 1 | Diffusion map: nearest neighbors per event; empty for destiny's find_dm_k (every other event up to 1,000 events, easing to 100 at 10,000). Only when embedding_method is diffmap. |
| `diffmap_density_norm` | boolean |  | `true` |  | Diffusion map: divide each kernel weight by both events' degrees (density normalization). Only when embedding_method is diffmap. |
| `diffmap_rotate` | boolean |  | `false` |  | Diffusion map: rescale the eigenvectors by degree^−½ (destiny's rotate). Only when embedding_method is diffmap. |
| `phate_knn` | number |  | `5` | ≥ 1 | PHATE: nearest neighbors; each event's bandwidth is the distance to its knn-th. Only when embedding_method is phate. |
| `phate_decay` | number |  | `40` | ≥ 1 | PHATE: kernel decay α; weights are exp(−(distance ÷ bandwidth)^α), those below 1e-4 dropped. Only when embedding_method is phate. |
| `phate_t` | number |  |  | ≥ 1 | PHATE: diffusion time; empty for the knee of the operator's von Neumann entropy. Only when embedding_method is phate. |
| `phate_gamma` | number |  | `1` | -1–1 | PHATE potential γ: 1 the log potential, 0 the square root, −1 the diffused probabilities. Only when embedding_method is phate. |
| `phate_mds` | `"metric"` · `"classic"` |  | `"metric"` |  | PHATE layout: metric MDS by SGD turned onto the classic layout, or classic MDS alone. Only when embedding_method is phate. |
| `uwot_neighbors` | number |  | `15` | ≥ 2 | uwot: each event's exact nearest neighbors, itself counted as the first (uwot's n_neighbors); at most 4,095 events. Only when embedding_method is uwot. |
| `uwot_min_dist` | number |  | `0.01` | ≥ 0 | uwot min_dist: how tightly the layout may pack neighbors (uwot's default 0.01). Only when embedding_method is uwot. |
| `uwot_spread` | number |  | `1` | ≥ 0.01 | uwot spread: the scale a and b of the layout curve are fitted to with min_dist. Only when embedding_method is uwot. |
| `uwot_epochs` | number |  | `0` | ≥ 0 | uwot epochs; 0 or empty for uwot's rule (500 up to 10,000 events, 200 above). Only when embedding_method is uwot. |
| `uwot_init` | `"spectral"` · `"random"` |  | `"spectral"` |  | uwot start: the spectral layout of the neighbor graph (scaled PCA when the graph is in pieces, as uwot falls back), or random uniform in ±10. Only when embedding_method is uwot. |
| `isomap_neighbors` | number |  | `5` | ≥ 1 | Isomap: neighbors per event in the graph the geodesic distances run along (scikit-learn's n_neighbors). Only when embedding_method is isomap. |
| `embedsom_adjust` | number |  | `1` | ≥ 0 | EmbedSOM adjust: how much non-local pull between codes far apart on the grid is removed. Only when embedding_method is embedsom. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `populations` | any |  | every population: id, parent, event count, percent of parent and of all events |
| `stats` | any |  | per population and channel: count, mean, median, SD (n − 1), CV, min, max |
| `density` | object or null |  | the two-channel density, events per bin, rows from the top of the plot |
| `density.rows` | string[] |  |  |
| `density.cols` | string[] |  |  |
| `density.values` | ((number or null)[])[] |  |  |
| `density.label` | string |  |  |
| `density.title` | string |  |  |
| `threshold` | any |  | every density-valley cut on the display scale and as scale values, and how many events lie at or above |
| `metrics` | any |  | every asked-for metric: its two populations and their events, the value, and the arithmetic in words |
| `compensation` | any |  | the spillover matrix used, its detectors and the algorithm, or null when the file has none |
| `file` | any |  | version, event count, every channel with its role, range, gain and decades |
| `embedding` | any |  | the embedding, when asked for: method, population, channels, the two axis channels, events embedded of the population, seed, every parameter it ran with, KL divergence (t-SNE) and time |
| `events` | number |  | events in the file |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_flow_cytometry",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_flow_cytometry_ploidy

**Analyze flow cytometry ploidy**: _What are the cell-cycle phases and DNA content in this DNA-stained sample?_

flowPloidy's DNA-content (cell cycle, genome size) fit on one channel of a project FCS file, optionally one population: G1/G2 Gaussians per sample, broadened-rectangle S phase, debris and aggregates by bounded nlsLM; nuclei counts, G1 CVs, G2/G1 linearity, reduced chi-square; with a standard, the ratio and pg; without G2, the endoreduplication index. Or flowPloidy's refusal.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The channel is linear DNA content (area); nuclei of one sample sit in a G1 peak, a G2 peak near twice it, and S phase between.
- With a standard, the standard and the sample were stained and run together in one tube.

**Does not:**
- Up to six samples per histogram; peaks below the debris limit are not used to start the fit.
- The reduced chi-square is flowPloidy's goodness-of-fit guide (0.7–4 acceptable), not a test.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `channel` | string |  | `""` |  | the DNA-content channel (PnN or PnS). |
| `population` | string |  | `""` |  | a population of the strategy to analyze (flowPloidy gate); empty for every event. |
| `histogram_bins` | number |  | `256` | ≥ 16 | histogram bins. |
| `samples_in_tube` | number |  | `2` | 1–6 | how many samples (sets of G1/G2/S peaks) the model may hold. |
| `debris` | `"SC"` · `"MC"` |  | `"SC"` |  | the debris model. Values: SC (single cut), MC (multiple cut). |
| `linearity` | `"variable"` · `"fixed"` |  | `"variable"` |  | the G2/G1 ratio: fitted between 1.5 and 2.5, or held at 2. Values: variable (fitted), fixed (fixed at 2). |
| `g2` | boolean |  | `true` |  | model G2 peaks; off for endopolyploid tissue (then the endoreduplication index is reported). |
| `debris_limit` | number |  | `40` | ≥ 0 | peaks below this bin are not used as starting peaks. |
| `trim_raw` | number |  | `0` | ≥ 0 | drop channel values at or above this (0 keeps every value). |
| `standard` | `""` · `"a"` · `"b"` |  | `""` |  | which sample's G1 is the internal standard (a: lower G1, b: higher); empty for none. |
| `standard_size` | number |  | `0` | ≥ 0 | the standard's DNA content in pg (0 for none). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `fit` | any |  | the fitted parameters by name, stop code, iterations, nuclei counts per component, G1 CVs and the reduced chi-square; null when refused |
| `summary` | any |  | ratio to the standard, DNA content (pg) and endoreduplication index, each null when it does not apply |
| `histogram` | any |  | counts per bin, events outside the population, the fitted bins, and the starting peaks |
| `refused` | string or null |  | flowPloidy's refusal, or null |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_flow_cytometry_ploidy",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_microscopy_image

**Analyze microscopy image**: _How many nuclei, cells and spots are in this image, how big and bright is each, and where does the measured protein sit?_

Measure a fluorescence microscope image: count the nuclei, split touching ones, grow each into its cell, and report every object’s size, shape, brightness, nucleus-to-cytoplasm ratio, spots, texture and radial distribution, and whether two stains overlap (Pearson, Manders, Costes). Nuclei by threshold and watershed as in CellProfiler, or by StarDist when crowded.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Nuclei are brighter than their surroundings in the nucleus channel, and roughly round.
- Gray levels are proportional to the light the camera recorded: an image whose contrast was adjusted before saving no longer is.
- Each cell has one nucleus.

**Does not:**
- Two-dimensional: a z-stack is flattened or read one plane at a time. analyze_microscopy_volume measures one in 3-D.
- One time point at a time. track_microscopy_movie follows the cells of a time-lapse.
- Nuclei need a fluorescent stain: brightfield, histology and unstained cells are not segmented.
- JPEG is refused, because it does not keep brightness. CZI compressed as JPEG or LZW, and ND2 saved before NIS-Elements 4, are refused.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `image` | string |  | `""` |  | the project’s TIFF, OME-TIFF, PNG, CZI, LIF or ND2 image, by name or id; may be empty when there is only one. |
| `series` | number |  | `1` | ≥ 1 | which image of a file that holds several, by its number in describe_microscopy_image. |
| `nucleus_channel` | string |  | `""` |  | the DNA or other nuclear stain, by channel name or number (1 is the first); empty picks the channel whose name says so (DAPI, Hoechst, DRAQ, DNA …), else the first. |
| `measure_channel` | string |  | `""` |  | the stain measured in every nucleus and cell, by name or number; empty takes the first channel that is not the nuclei, `none` measures the nuclei only. |
| `cell_channel` | string |  | `""` |  | the stain that fills the cell, where nuclei are grown into cells; empty uses the measured channel, `none` leaves nuclei only. |
| `spots` | boolean |  | `false` |  | find bright spots in the measured channel and count them in every cell. |
| `radial` | boolean |  | `false` |  | cut every cell into rings and measure how much of the measured stain each holds. |
| `rings` | number |  | `4` | 2–20 | how many rings from the middle to the edge. Only when radial is true. |
| `texture` | boolean |  | `false` |  | Haralick’s 13 co-occurrence features of the nuclear stain in every nucleus and the measured stain in every cell. |
| `texture_distance` | number |  | `3` | 1–50 | how far apart the two pixels of a pair are: about the size of the grain. In px. Only when texture is true. |
| `method` | `"threshold"` · `"stardist"` |  | `"threshold"` |  | a brightness threshold and a watershed; or StarDist, a trained network, better on crowded round nuclei. |
| `star_probability` | number |  | `0.479071463157368` | 0.05–0.95 | an outline needs at least this probability: lower finds dimmer nuclei. Only when method is stardist. |
| `star_overlap` | number |  | `0.3` | 0–1 | outlines sharing more than this share of the smaller count as one nucleus. Only when method is stardist. |
| `star_scale` | number |  | `1` | 0.1–4 | below 1 when large nuclei come out in pieces, above 1 when small ones are missed; outlines come back at full size. In ×. Only when method is stardist. |
| `threshold` | `"otsu"` · `"li"` · `"yen"` · `"isodata"` · `"triangle"` · `"minimum"` · `"mean"` · `"huang"` · `"intermodes"` · `"max_entropy"` · `"min_error"` · `"moments"` · `"percentile"` · `"renyi_entropy"` · `"shanbhag"` · `"local_gaussian"` · `"local_mean"` · `"sauvola"` · `"niblack"` |  | `"otsu"` |  | how the gray level that separates nuclei from background is chosen. Values: li (Li (minimum cross-entropy)), sauvola (Local, Sauvola), niblack (Local, Niblack). Only when method is threshold. |
| `correction` | number |  | `0.8` | 0.1–3 | moves the automatic threshold about the background: below 1 takes in dimmer nuclei, above 1 leaves them out. Only when threshold is not local_gaussian or local_mean or sauvola or niblack. |
| `manual_threshold` | number |  |  | ≥ 0 | a gray level used instead of the automatic one; empty keeps the automatic one. Only when method is threshold. Advanced. |
| `window` | number |  | `101` | ≥ 3 | side of the neighborhood a local threshold looks at (odd). In px. Only when threshold is local_gaussian or local_mean or sauvola or niblack, or when cell_threshold is local_gaussian or local_mean or sauvola or niblack. Advanced. |
| `k` | number |  | `0.2` | -1–1 | how many local standard deviations below the local mean the threshold sits. Only when threshold is sauvola or niblack, or when cell_threshold is sauvola or niblack. Advanced. |
| `split` | boolean |  | `true` |  | cut touching nuclei apart at the necks between them. Only when method is threshold. |
| `seed_distance` | number |  | `8` | ≥ 1 | two nuclei are at least this far apart: about a nucleus radius. In px. Only when split is true. |
| `seed_smoothing` | number |  | `2` | ≥ 0 | raise it when one nucleus is cut in two. In px. Only when split is true. Advanced. |
| `min_area` | number |  | `30` | ≥ 0 | smaller objects are dropped. In px. |
| `max_area` | number |  | `0` | ≥ 0 | larger objects are dropped; 0 sets no limit. In px. Advanced. |
| `exclude_border` | boolean |  | `false` |  | leave out nuclei the image cuts off, whose size is unknown. Advanced. |
| `fill_holes` | boolean |  | `true` |  | count a dark center, such as a nucleolus, as part of the nucleus. Only when method is threshold. Advanced. |
| `background` | `"none"` · `"rolling_ball"` · `"top_hat"` |  | `"none"` |  | what is taken off the nucleus channel first: ImageJ’s rolling ball, or a top-hat (a square opening). Values: none (Leave it in). Only when method is threshold. Advanced. |
| `background_radius` | number |  | `50` | ≥ 1 | larger than the largest nucleus, or the nuclei go with the background. In px. Only when background is not none. Advanced. |
| `smoothing` | number |  | `1` | ≥ 0 | Gaussian blur (sigma) of the nucleus channel before the threshold. In px. Only when method is threshold. Advanced. |
| `despeckle` | number |  | `0` | 0–5 | median filter of this radius first, against single hot pixels; 0 is off. In px. Only when method is threshold. Advanced. |
| `pixel_size` | number |  | `0` | ≥ 0 | micrometers per pixel when the file does not say; 0 leaves sizes in pixels. In µm. |
| `projection` | `"max"` · `"mean"` · `"slice"` |  | `"max"` |  | how a z-stack becomes one image. Values: max (Brightest), slice (One plane). Advanced. |
| `z` | number |  | `1` | ≥ 1 | which plane, counted from 1. Only when projection is slice. Advanced. |
| `time` | number |  | `1` | ≥ 1 | which time point, or which page of a TIFF that does not say what its pages are. Advanced. |
| `pages_are` | `"auto"` · `"channels"` · `"z"` · `"time"` |  | `"auto"` |  | what a TIFF’s pages are when it does not say; automatic takes a plain TIFF’s as separate fields. Values: auto (Read from the file), z (Z-planes), time (Time points). Advanced. |
| `cell_method` | `"grow"` · `"ring"` |  | `"grow"` |  | use the band when nothing stains the cytoplasm evenly. Values: grow (Grown into the stain), ring (A band around the nucleus). |
| `ring_width` | number |  | `5` | ≥ 1 | how far the band reaches; neighbors stop where they meet. In px. Only when cell_method is ring. |
| `ring_gap` | number |  | `1` | ≥ 0 | pixels left out next to the nucleus, where its blur still shows. In px. Only when cell_method is ring. |
| `cell_threshold` | `"otsu"` · `"li"` · `"yen"` · `"isodata"` · `"triangle"` · `"minimum"` · `"mean"` · `"huang"` · `"intermodes"` · `"max_entropy"` · `"min_error"` · `"moments"` · `"percentile"` · `"renyi_entropy"` · `"shanbhag"` · `"local_gaussian"` · `"local_mean"` · `"sauvola"` · `"niblack"` |  | `"otsu"` |  | how the gray level that separates cells from background is chosen. Values as in threshold. Only when cell_method is grow. Advanced. |
| `cell_correction` | number |  | `0.3` | 0.05–3 | below 1 lets cells reach further into dim cytoplasm. Only when cell_threshold is not local_gaussian or local_mean or sauvola or niblack. |
| `cell_manual_threshold` | number |  |  | ≥ 0 | a gray level used instead of the automatic one; empty keeps the automatic one. Only when cell_method is grow. Advanced. |
| `cell_smoothing` | number |  | `1` | ≥ 0 | Gaussian blur (sigma) of the cell channel before the threshold. In px. Only when cell_method is grow. Advanced. |
| `regularization` | number |  | `0.05` | ≥ 0 | where cells touch: 0 puts the border where brightness changes, larger values halfway between nuclei. Only when cell_method is grow. Advanced. |
| `spot_method` | `"log"` · `"dog"` |  | `"log"` |  | the second is faster. Values: log (Laplacian of Gaussian), dog (Difference of Gaussians). Only when spots is true. Advanced. |
| `spot_min_sigma` | number |  | `1` | ≥ 0.5 | Gaussian width (sigma) of the smallest spot; its radius is about 1.4 times this. In px. Only when spots is true. |
| `spot_max_sigma` | number |  | `3` | ≥ 0.5 | Gaussian width (sigma) of the largest spot. In px. Only when spots is true. |
| `spot_threshold` | number |  |  | ≥ 0 | filter response in gray levels, about half a spot’s height. Empty sets it from each image’s noise, so give a number when comparing images. Only when spots is true. |
| `spot_steps` | number |  | `5` | 1–20 | how many widths are tried between the smallest and the largest. Only when spot_method is log. Advanced. |
| `spot_ratio` | number |  | `1.6` | 1.05–4 | ratio between one width and the next. Only when spot_method is dog. Advanced. |
| `spot_overlap` | number |  | `0.5` | 0–1 | two spots sharing more than this share of the smaller one count once. Only when spots is true. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `nuclei` | number |  | nuclei found |
| `ratio` | number or null |  | median over cells of nucleus brightness over cytoplasm brightness in the measured channel, background removed; empty without a measured channel and cells |
| `spotsPerCell` | number or null |  | mean spots per cell; empty unless `spots` is on |
| `summary` | any |  | the image as one row: counts, medians over its objects, density per square millimeter |
| `objects` | any |  | every nucleus with its cell: position (pixels, from the top left), size, shape, brightness, nucleus-to-cytoplasm ratio, spots, overlap, and when asked its texture and its light from middle to edge |
| `table` | string |  | the same as CSV, one row per nucleus, each called nuclear or cytoplasmic by its ratio; test_cytometry_spatial_interactions reads it |
| `colocalization` | any |  | how the nucleus stain and the measured channel overlap over the whole image and inside the objects; empty with one channel |
| `quality` | any |  | per channel used: gray-level range, share of saturated pixels, focus score |
| `figure` | string |  | the measured channel with every nucleus, cell and spot outlined |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_microscopy_image",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_microscopy_volume

**Analyze microscopy volume**: _How many nuclei are in this stack, where is each, and how big and bright is it?_

Measure a fluorescence z-stack in 3-D: every nucleus as a solid object, with its position, volume, diameter, brightness, nearest neighbor, and a second stain in it against a shell around it. For embryos, spheroids and organoids. For a flat image use analyze_microscopy_image.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Nuclei are brighter than their surroundings in the nucleus channel, and roughly round.
- One gray level separates nuclei from background through the whole stack: a stack that dims with depth loses its deepest nuclei.
- The planes are evenly spaced.

**Does not:**
- Crowded nuclei are missed or merged: on the test embryos with about 30 nuclei in contact, F1 against the drawn ones falls to 0.63, from 0.9 and above when there are fewer.
- Cells are not outlined in 3-D: the second stain is read in a shell of fixed width around each nucleus.
- A stack over 40 million voxels has to be shrunk first.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `image` | string |  | `""` |  | the project’s TIFF, OME-TIFF, CZI, LIF or ND2 z-stack, by name or id; may be empty when there is only one image. |
| `series` | number |  | `1` | ≥ 1 | which image of a file that holds several, by its number in describe_microscopy_image. |
| `nucleus_channel` | string |  | `""` |  | the DNA or other nuclear stain, by channel name or number (1 is the first); empty picks the channel whose name says so, else the first. |
| `measure_channel` | string |  | `""` |  | the stain measured in every nucleus and the shell around it, by name or number; empty takes the first channel that is not the nuclei, `none` measures the nuclei only. |
| `pixel_size` | number |  | `0` | ≥ 0 | micrometers per pixel when the file does not say; 0 uses the file’s, or pixels. In µm. |
| `plane_step` | number |  | `0` | ≥ 0 | micrometers from one z-plane to the next when the file does not say; volumes are wrong without it. In µm. |
| `threshold` | `"otsu"` · `"li"` · `"yen"` · `"isodata"` · `"triangle"` · `"minimum"` · `"mean"` · `"huang"` · `"intermodes"` · `"max_entropy"` · `"min_error"` · `"moments"` · `"percentile"` · `"renyi_entropy"` · `"shanbhag"` |  | `"li"` |  | how the gray level that separates nuclei from background is chosen. Values: li (Li (minimum cross-entropy)). |
| `correction` | number |  | `1` | 0.1–3 | moves the automatic threshold about the background: below 1 takes in dimmer nuclei, above 1 leaves them out. |
| `manual_threshold` | number |  |  | ≥ 0 | a gray level used instead of the automatic one; empty keeps the automatic one. Advanced. |
| `split` | boolean |  | `true` |  | cut touching nuclei apart. |
| `split_by` | `"brightness"` · `"shape"` |  | `"brightness"` |  | use shape when nuclei are evenly bright and textured. Only when split is true. |
| `seed_distance` | number |  | `6` | ≥ 1 | two nuclei are at least this far apart: about a nucleus radius. In px. Only when split is true. |
| `seed_smoothing` | number |  | `3` | ≥ 0 | raise it when one nucleus is cut in two, lower it when two stay together. In px. Only when split is true. |
| `min_volume` | number |  | `200` | ≥ 0 | smaller objects are dropped; in pixels cubed, a pixel being as deep as it is wide. In px³. |
| `max_volume` | number |  | `0` | ≥ 0 | larger objects are dropped; 0 sets no limit. In px³. Advanced. |
| `exclude_border` | boolean |  | `false` |  | leave out nuclei cut off by a side of the image or by the first or last plane. Advanced. |
| `smoothing` | number |  | `1` | ≥ 0 | Gaussian blur (sigma) before the threshold. In px. Advanced. |
| `shrink` | number |  | `1` | 1–16 | average this many pixels a side into one first, for very large stacks. In ×. Advanced. |
| `time` | number |  | `1` | ≥ 1 | which time point, counted from 1. Advanced. |
| `pages_are` | `"auto"` · `"channels"` · `"z"` · `"time"` |  | `"auto"` |  | what a TIFF’s pages are when it does not say; automatic takes a plain TIFF’s as separate fields. Values: auto (Read from the file), z (Z-planes), time (Time points). Advanced. |
| `shell_width` | number |  | `5` | ≥ 1 | the shell around each nucleus where the second stain is read as the cytoplasm. In px. |
| `shell_gap` | number |  | `1` | ≥ 0 | pixels left out next to the nucleus, where its blur still shows. In px. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `nuclei` | number |  | nuclei found |
| `summary` | any |  | the stack as one row: count, and medians of volume, diameter, distance to the nearest neighbor, brightness and ratio |
| `objects` | any |  | every nucleus: position (pixels and planes, from 0), volume and diameter in pixels, axes, planes it spans, nearest neighbor, brightness |
| `table` | string |  | the same as CSV, one row per nucleus, in micrometers when the voxel size is known |
| `figure` | string |  | the stack seen from above and from the side, every nucleus outlined |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_microscopy_volume",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_rt_pcr

**Analyze rt PCR**: _Does this primer pair span an exon junction, and would genomic DNA amplify too?_

What a primer pair does on a SPLICED transcript versus genomic DNA: the products on each, whether a primer straddles an exon junction (so the assay cannot amplify gDNA at all), whether genomic DNA would still give a band, and by how many bases the two products differ on a gel. Takes the exon structure from a joined mRNA/CDS annotation on the open record, splices it, and runs the same pydna annealing on both templates.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The transcript is the exons of the named annotation, in the order the location writes them.
- Annealing is pydna's, run identically on both templates.

**Does not:**
- Answers for the ONE transcript named: another isoform of the same gene can behave differently.
- A junction-spanning primer is blind to gDNA by construction, not by efficiency: this does not model partial priming.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `forward` | string | **yes** |  |  | forward primer 5'→ 3'. |
| `reverse` | string | **yes** |  |  | reverse primer 5'→ 3'. |
| `transcript` | string |  |  |  | the joined mRNA or CDS annotation to splice, by NAME. Left empty the record's only joined annotation is used, and several are refused with their names. |
| `limit` | number |  | `13` | 6–40 | min 3' footprint match length (pydna `limit`). In bp. Advanced. |
| `mismatches` | number |  | `0` | 0–5 | substitutions a primer may carry and still prime (QUEEN `{s<=N}`). 0 is pydna's exact search. Advanced. |
| `end_length` | number |  | `3` | 1–10 | 3'-most bases that must pair exactly whatever the mismatch budget. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `junctionSpanning` | boolean |  | a primer's own footprint straddles an exon junction, so this pair cannot prime on genomic DNA at all: the property an RT-PCR assay is designed for. Branch a workflow on this |
| `gdnaWouldAmplify` | boolean |  | the same pair also makes a product on genomic DNA, so a contaminated RNA prep gives a band |
| `products` | any |  | one row per product: its transcript interval, its genomic interval, the genomic PIECES a spliced product maps to (several when it spans a junction), and whether it forms on the transcript only, genomic only, or both |
| `intronBp` | number | bp | intron removed by splicing · the size difference between a genomic and a transcript product on the gel |
| `transcriptLengthBp` | number | bp | length of the spliced transcript |
| `placements` | any |  | per primer: where it binds on the transcript, and which junction offsets its footprint straddles |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_rt_pcr",
  "arguments": {
    "forward": "<string>",
    "reverse": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### analyze_single_cells

**Analyze single cells**: _What groups of cells are in these samples, which genes mark each one, and what kind of cell is it?_

Single-cell RNA-seq from a count matrix: quality filters, normalization, Leiden clusters, a UMAP, marker genes and a suggested cell type per cluster. Takes several samples, with batch correction (Harmony or BBKNN), and compares two conditions with donors as replicates: the genes that change within each cell type, and the types and map regions that become more or less common.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Each barcode is one cell or droplet. An unfiltered matrix is recognized by most of its barcodes being nearly empty, and its cells are called first.
- Cells from different samples or libraries are comparable as they are, unless a batch correction is chosen.

**Does not:**
- A cell type is a suggestion from marker lists: a type missing from the lists cannot be named, and close types (monocytes, dendritic cells) are easily confused.
- A trained model or a reference has no answer for a kind of cell it does not know: the cell takes the nearest name.
- Pseudotime and lineages take it that the cells are stages of one process. They order unrelated cell types just as readily.
- Batch correction changes the neighbors, clusters and map, never the expression values the markers are tested on.
- Ambient RNA is removed only when asked, and best from an unfiltered matrix, whose empty droplets show what it is.
- Doublets of two cells of the same type cannot be told from one cell, and none are looked for unless asked.
- Shares of a sample add up to 100%, so a cell type that rises makes the others fall. They count cells recovered, not cells in the tissue.
- Marker p-values order genes; the same data drew the clusters, so they do not test whether a cluster is real.

**Validated:** against the reference implementation by 21 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the count matrix, by file name or id: .h5, .h5ad, .h5mu, .loom, .csv, .tsv, .txt, or a .mtx with its features.tsv (or genes.tsv) and barcodes.tsv. Empty when there is only one. |
| `other_documents` | string[] |  | `[]` |  | more count matrices, by file name, one per sample. Genes not in every sample are left out. |
| `feature_documents` | string[] |  | `[]` |  | files counting antibodies (and hashtags) in the same cells, by file name. Cells only one file holds are left out. |
| `hashtag_documents` | string[] |  | `[]` |  | files counting only sample hashtags in the same cells, by file name. |
| `guide_documents` | string[] |  | `[]` |  | files counting CRISPR guides in the same cells, by file name. |
| `receptor_documents` | string[] |  | `[]` |  | the T- and B-cell receptor contigs of the same cells, by file name: Cell Ranger’s filtered_contig_annotations.csv (one for T cells, one for B cells), or an AIRR rearrangement table with a cell_id column. Matched by barcode; cells without a receptor stay. |
| `genome` | string |  | `""` |  | for a file of several species, the one to keep: a genome (GRCh38) or gene-name prefix (HUMAN). Keeps droplets with 90% of their transcripts from it. Advanced. |
| `clusters_from` | string |  | `""` |  | a cell label to take as the clusters, such as the author’s cell types. Empty finds clusters here. |
| `map_from` | string |  | `""` |  | coordinates in the .h5ad to draw the cells at, such as X_umap. Empty lays out a new map. |
| `distances_from` | string |  | `""` |  | coordinates in the .h5ad to find neighbors in, such as X_pca, X_pca_harmony or X_scVI. Empty computes new components. |
| `call_cells` | `"auto"` · `"none"` · `"emptydrops"` · `"cellranger"` · `"total"` |  | `"auto"` |  | which barcodes of an unfiltered (raw) matrix hold a cell. Automatic skips a filtered matrix. Values: auto (When the matrix is unfiltered), none (Take every barcode as a cell), emptydrops (Unlike the ambient RNA (emptyDrops)), cellranger (Cell Ranger 3 and later (emptyDrops_CR)), total (High total alone (Cell Ranger 2)). |
| `empty_max_counts` | number |  | `100` | ≥ 1 | barcodes with this many or fewer are taken as empty and show what the ambient RNA is. In counts. Only when call_cells is auto or emptydrops. |
| `cell_min_counts` | number |  |  | ≥ 1 | barcodes with this many or more are cells untested. Empty finds the knee of the ranked counts. In counts. Only when call_cells is auto or emptydrops. |
| `expected_cells` | number |  | `3000` | ≥ 10 | how many cells should have been recovered. Only when call_cells is cellranger or total. |
| `call_fdr` | number |  | `0.001` | 0–1 | the share of called barcodes allowed to be empty. Cell Ranger itself uses 0.01. Only when call_cells is not none or total. |
| `call_rounds` | number |  | `10000` | 1000–100000 | more give smaller p-values and take longer. Only when call_cells is not none or total. Advanced. |
| `remove_ambient` | `"none"` · `"soupx"` · `"decontx"` |  | `"none"` |  | RNA from broken cells gets into every droplet. SoupX needs an unfiltered matrix; DecontX does better with one. Changes the counts for later steps. Values: none (Leave it in), soupx (SoupX (one share for the library)), decontx (DecontX (a share for each cell)). |
| `ambient_percent` | number |  |  | 0–100 | how much of a cell’s counts is ambient. Empty estimates it. In %. Only when remove_ambient is soupx. |
| `ambient_correction` | `"subtraction"` · `"soupOnly"` |  | `"subtraction"` |  | the first changes every gene a little, the second leaves the rest as counted. Values: subtraction (Take the expected counts off each gene), soupOnly (Remove only genes that are all ambient). Only when remove_ambient is soupx. |
| `ambient_min_tfidf` | number |  | `1` | ≥ 0 | how cluster-specific a gene must be to help estimate the ambient share. Lower it for one kind of cell. In tf-idf. Only when remove_ambient is soupx. Advanced. |
| `ambient_gene_quantile` | number |  | `0.9` | 0–1 | only genes this common in the ambient RNA help estimate its share. Only when remove_ambient is soupx. Advanced. |
| `ambient_rounds` | number |  | `500` | ≥ 1 | the estimate stops earlier once no cell’s share moves. Only when remove_ambient is decontx. Advanced. |
| `ambient_tolerance` | number |  | `0.001` | ≥ 0 | the largest change that counts as none. Only when remove_ambient is decontx. Advanced. |
| `ambient_whole_counts` | boolean |  | `true` |  | round what is left at random in proportion, as count methods need. Off keeps the fractions. Only when remove_ambient is not none. Advanced. |
| `min_genes` | number |  | `200` | ≥ 0 | a cell detecting fewer is removed (an empty or broken droplet). |
| `max_genes` | number |  |  | ≥ 1 | a cell detecting this many or more is removed (possibly two cells). Depends on sequencing depth. |
| `min_counts` | number |  | `0` | ≥ 0 | a cell with fewer in total is removed. |
| `max_percent_mito` | number |  | `5` | 0–101 | a cell with this mitochondrial share or more is removed (dying). 5 suits blood; muscle and kidney run higher. 101 removes none. In %. |
| `min_cells` | number |  | `3` | ≥ 0 | a gene detected in fewer cells is removed. |
| `mito_prefix` | string |  | `""` |  | how mitochondrial gene names start. Empty takes MT- or mt-, whichever the file uses. Advanced. |
| `find_doublets` | boolean |  | `false` |  | score every cell for being two in one droplet. Time grows with the square of the cells. |
| `remove_doublets` | boolean |  | `true` |  | leave called doublets out. Only when find_doublets is true. |
| `expected_doublets` | number |  | `5` | 0.1–99 | rises with the cells loaded; the kit’s manual gives it. In %. Only when find_doublets is true. |
| `doublet_threshold` | number |  |  | 0–1 | a cell scoring above this is called a doublet. Empty finds the dip between the two humps of simulated scores. Only when find_doublets is true. |
| `read_hashtags` | boolean |  | `false` |  | for samples pooled with hashtag antibodies: give each cell its sample, as the label hashtag. |
| `hashtags` | string[] |  | `[]` |  | the hashtags in this pool, by name. Empty takes those marked or named like one (HTO, Hashtag, CMO, Batch). Only when read_hashtags is true. |
| `remove_untagged` | boolean |  | `true` |  | two samples’ tags mean two cells in one droplet, which no other check finds when both are the same kind of cell. Left unset, nothing is removed when over 40% of the cells seem to hold two: no pool gives that many, so the call is wrong, not the cells. Only when read_hashtags is true. |
| `two_tags_share` | number |  | `19` | 0.1–98 | droplets expected to hold cells of two samples. Rises with the cells loaded. In %. Only when read_hashtags is true. |
| `no_tag_share` | number |  | `1` | 0.1–98 | barcodes expected to hold no stained cell. In %. Only when read_hashtags is true. Advanced. |
| `noise_tags` | number |  |  | ≥ 1 | how many of each cell’s lowest hashtags show the noise. With only two hashtags, set 1. Only when read_hashtags is true. Advanced. |
| `read_guides` | boolean |  | `false` |  | for CRISPR guides (Perturb-seq): give each cell its guide and compare every targeted gene’s cells with the non-targeting ones. Adds the labels guide and guide target. |
| `guides` | string[] |  | `[]` |  | the guides, by name. Empty takes those the file marks. A name is gene and number (STAT2g1, sgSTAT2_1); NT, NTC, non-targeting, scramble, GFP and LacZ are controls. Only when read_guides is true. |
| `guide_min_count` | number |  | `5` | ≥ 1 | each guide’s cut between stray and carried molecules is found by itself, never below this. Only when read_guides is true. |
| `target_min_cells` | number |  | `10` | ≥ 2 | a targeted gene with fewer is not compared. Only when read_guides is true. |
| `find_responders` | boolean |  | `true` |  | not every cell that carries a guide loses the gene. Each is held against the 20 control cells most like it, over the genes its target changes, and called responding or escaped (mixscape). The cells get their call and its probability. Only when read_guides is true. |
| `responders_within` | string |  | `""` |  | a label such as the replicate or sample: cells are then held only against control cells of their own group. Only when read_guides is true. |
| `responders_only` | boolean |  | `false` |  | leave escaped cells out of each target’s comparison. Fold changes are then those of cells that lost the gene, but the p-values are too small, since the same genes chose the cells. Only when read_guides is true. |
| `clonotype_sequence` | `"nt"` · `"aa"` |  | `"nt"` |  | cells of one clonotype descend from one T or B cell. The same nucleotides say so; the same amino acids can also arise twice and then only bind alike. Values: nt (Same CDR3 nucleotides), aa (Same CDR3 amino acids). |
| `clonotype_chains` | `"all"` · `"any"` · `"VJ"` · `"VDJ"` |  | `"all"` |  | a receptor is a pair of chains. With both, a cell whose other chain was not sequenced matches on the one it has only another cell in the same case. Values: all (Both chains), any (Either chain), VJ (Alpha, gamma or light chain), VDJ (Beta, delta or heavy chain). |
| `clonotype_extra_chains` | `"any"` · `"primary_only"` · `"all"` |  | `"any"` |  | some T cells express two alpha chains. Which of the two has to match for cells to be of one clonotype. Values: any (Any of them matches), primary_only (Only the strongest counts), all (All of them match). |
| `clonotype_same_v` | boolean |  | `false` |  | also ask for the same V gene, which holds the other two binding loops. |
| `clonotype_distance` | `"identity"` · `"hamming"` · `"levenshtein"` |  | `"identity"` |  | beyond clonotypes, group cells whose CDR3s are a few positions or a few edits apart. Such cells did not descend from one cell, but their receptors may bind the same thing (scirpy’s clonotype clusters). Values: identity (The same sequence), hamming (The same length, a few positions apart), levenshtein (A few edits apart). |
| `clonotype_cutoff` | number |  | `2` | ≥ 1 | the largest distance that still joins two receptors. Only when clonotype_distance is not identity. Advanced. |
| `clonotypes_within` | string |  | `""` |  | a label such as the donor: cells of different donors are then never one clonotype, since they cannot descend from the same cell. |
| `joint_clusters` | boolean |  | `false` |  | with antibody counts (CITE-seq): find neighbors in genes and proteins at once. Separates types whose genes look alike (CD4, CD8 T cells). |
| `protein_normalization` | `"cell"` · `"feature"` |  | `"cell"` |  | compare a count with the cell’s other antibodies (evens out capture) or with the same antibody in all cells (evens out binding). Values: cell (Within each cell), feature (Within each protein). |
| `not_proteins` | string[] |  | `[]` |  | antibodies to ignore, such as isotype controls. Hashtags are always left out. |
| `protein_components` | number |  | `18` | ≥ 1 | how many the joint graph reads, at most one fewer than the proteins. Only when joint_clusters is true. Advanced. |
| `normalization` | `"log"` · `"pearson"` |  | `"log"` |  | what the variable genes and the components read. Pearson residuals say how far each count is from what the cell’s depth and the gene’s abundance alone give, which keeps rare cell types in view and depth out of the clusters. They need raw counts. Markers and pictures use the logarithm either way. Values: log (Logarithm of normalized counts), pearson (Pearson residuals). |
| `pearson_theta` | number |  | `100` | ≥ 0.01 | how evenly counts are expected to spread beyond chance. Lower expects more spread and mutes abundant genes. Only when normalization is pearson. |
| `target_sum` | number |  | `10000` | ≥ 0 | every cell is scaled to this total. 0 takes the median cell’s. |
| `exclude_highly_expressed` | boolean |  | `false` |  | leave genes that take a large share of any cell out of the scaling totals. Advanced. |
| `max_fraction` | number |  | `0.05` | 0–1 | the share of a cell’s counts above which a gene is left out. Only when exclude_highly_expressed is true. Advanced. |
| `hvg_method` | `"seurat"` · `"cell_ranger"` · `"seurat_v3"` · `"pearson_residuals"` |  | `"seurat"` |  | how genes that vary more than their expression level explains are found. The dispersion methods read normalized values, Seurat v3 and Pearson residuals read counts. Values: seurat (Seurat (dispersion)), cell_ranger (Cell Ranger (dispersion)), seurat_v3 (Seurat v3 (variance-stabilised)). Only when normalization is log. |
| `hvg_count` | number |  | `2000` | ≥ 3 | how many of the most variable genes are read. |
| `regress_out` | string[] |  | `[]` |  | differences that should not shape the clusters: counts, genes, percent mito, cell cycle, or a column of numbers the file holds. A linear fit takes each out of every variable gene before the components. It also takes out real biology that goes along with them. |
| `scale_genes` | boolean |  | `false` |  | give every variable gene the same variance before the principal components, so a highly expressed gene weighs no more than a rare one. Only when normalization is log. |
| `scale_max` | number |  | `10` | ≥ 1 | the largest scaled value kept, in standard deviations. Only when scale_genes is true. |
| `components` | number |  | `50` | ≥ 2 | how many the neighbor graph reads. |
| `batch_method` | `"none"` · `"harmony"` · `"bbknn"` |  | `"none"` |  | removes differences between samples or libraries. Can remove a real one when batch and condition coincide. Values: harmony (Harmony (moves the components)), bbknn (BBKNN (neighbors from every batch)). |
| `batch_label` | string |  | `""` |  | the batch: sample (one per file), library (the number ending each barcode) or a column of the .h5ad. Only when batch_method is not none. |
| `harmony_theta` | number |  | `2` | ≥ 0 | Harmony’s theta: higher mixes the batches harder. Only when batch_method is harmony. |
| `harmony_rounds` | number |  | `10` | ≥ 1 | it stops earlier once a round changes little. Only when batch_method is harmony. Advanced. |
| `neighbors_per_batch` | number |  | `3` | ≥ 1 | nearest cells joined to each cell in every batch. Only when batch_method is bbknn. |
| `n_neighbors` | number |  | `15` | ≥ 2 | nearest cells each cell is joined to, itself included. More gives broader clusters. Only when batch_method is not bbknn. |
| `resolution` | number |  | `1` | ≥ 0 | higher gives more, smaller clusters. |
| `compare_resolutions` | boolean |  | `false` |  | also cluster at twelve resolutions from 0.1 to 2, five times each, and show how many clusters each gives, how stable they are and how separate. It takes longer on many cells. |
| `leiden_iterations` | number |  | `2` | ≥ 1 | passes, each starting from the last one’s clusters. Advanced. |
| `min_dist` | number |  | `0.5` | ≥ 0 | how tightly the map may pack neighbors. Advanced. |
| `spread` | number |  | `1` | ≥ 0.01 | the scale of the map’s layout. Advanced. |
| `seed` | number |  | `0` | ≥ 0 | the same seed gives the same result. Advanced. |
| `marker_test` | `"wilcoxon"` · `"t-test"` · `"t-test_overestim_var"` |  | `"wilcoxon"` |  | compares each gene in one cluster with all other cells. Values: wilcoxon (Wilcoxon rank-sum), t-test (Welch’s t), t-test_overestim_var (Welch’s t, over-estimated variance). |
| `tie_correct` | boolean |  | `false` |  | correct the rank-sum variance for ties. Off is conservative. Only when marker_test is wilcoxon. Advanced. |
| `marker_max_padj` | number |  | `0.05` | 0–1 | a gene is a marker at or below this adjusted p-value. |
| `marker_min_log2fc` | number |  | `1` |  | and at or above this log2 fold change. 1 is twofold. |
| `markers_per_cluster` | number |  | `25` | ≥ 1 | top-ranked genes listed per cluster. |
| `cell_cycle` | boolean |  | `false` |  | score every cell for S-phase and G2/M genes and give it a phase. |
| `gene_list` | string |  |  |  | gene names. Each cell’s score is their mean expression minus that of similar control genes. |
| `score_controls` | `"per-bin"` · `"per-gene"` |  | `"per-bin"` |  | how the control genes of the scores are drawn. Values: per-bin (Shared by expression bin (scanpy)), per-gene (Drawn for each gene (Seurat)). Advanced. |
| `cell_types` | `"panglaodb"` · `"own"` · `"model"` · `"reference"` · `"none"` |  | `"panglaodb"` |  | what each cluster’s cell type comes from. Marker lists know most tissues, roughly. A trained model or a labeled reference of the same tissue names every cell, and is right more often. Values: panglaodb (Marker lists (PanglaoDB)), own (My own marker lists), model (A trained model (CellTypist)), reference (A labeled reference in this project). |
| `cell_type_model` | string |  | `"Immune_All_Low"` |  | a model CellTypist publishes, by name: Immune_All_Low for blood and immune cells, Human_Lung_Atlas, Mouse_Whole_Brain, Cells_Intestinal_Tract and some 60 more. Choose one of the same tissue and species: every cell takes the nearest type the model knows. Only when cell_types is model. |
| `reference_label` | string |  | `""` |  | which label of the reference’s cells holds their types. Empty takes the one named like it (cell_type, annotation). Only when cell_types is reference. |
| `reference_genes` | `"wilcox"` · `"classic"` |  | `"wilcox"` |  | how the genes that tell two types of the reference apart are chosen. Values: wilcox (Wilcoxon (labeled single cells)), classic (Difference of medians (bulk or deep profiles)). Only when cell_types is reference. |
| `reference_genes_per_pair` | number |  |  | ≥ 1 | empty takes 10 by Wilcoxon, or fewer the more types there are by medians, from 500 for one pair. Only when cell_types is reference. Advanced. |
| `reference_cells_per_type` | number |  | `100` | ≥ 0 | cells of each type to compare with, evenly spaced through the reference. 0 takes all, and takes longer. Only when cell_types is reference. Advanced. |
| `reference_quantile` | number |  | `0.8` | 0–1 | a type’s score is this quantile of a cell’s correlations with its cells: 1 is the single best match. Only when cell_types is reference. Advanced. |
| `reference_tuning` | number |  | `0.05` | 0–1 | types scoring this close to the best are compared again on the genes that tell just them apart. 0 never does. Only when cell_types is reference. Advanced. |
| `marker_organs` | string[] |  | `[]` |  | only cell types PanglaoDB lists under these organs. T, B and NK cells and monocytes are under Immune system; Blood holds only platelets and red cells. Only when cell_types is panglaodb. |
| `own_markers` | string |  |  |  | one cell type per line in GMT form: name, description, then its genes, separated by tabs. Only when cell_types is own. |
| `marker_species` | `"auto"` · `"Hs"` · `"Mm"` |  | `"auto"` |  | the gene names decide unless set: mt- is mouse. Values: auto (From the gene names), Hs (Human), Mm (Mouse). Only when cell_types is panglaodb. |
| `canonical_only` | boolean |  | `true` |  | only markers PanglaoDB calls canonical. Only when cell_types is panglaodb. Advanced. |
| `min_sensitivity` | number |  | `0` | 0–1 | only markers detected in more than this share of that type’s cells in PanglaoDB. Only when cell_types is panglaodb. Advanced. |
| `type_min_genes` | number |  | `5` | ≥ 1 | a cell type with fewer of its markers in this data is skipped. Only when cell_types is panglaodb or own. Advanced. |
| `type_top_markers` | number |  | `100` | ≥ 1 | how many of a cluster’s top genes are looked up. The list holding the most beyond chance names it. Only when cell_types is panglaodb or own. Advanced. |
| `type_test` | `"t-test_overestim_var"` · `"t-test"` |  | `"t-test_overestim_var"` |  | the second reading: a cluster’s scores for a type against all other cells. Values: t-test_overestim_var (Welch’s t, over-estimated variance), t-test (Welch’s t). Only when cell_types is panglaodb or own. Advanced. |
| `type_max_padj` | number |  | `0.05` | 0–1 | a cluster whose best type is above this stays unnamed. Only when cell_types is panglaodb or own. Advanced. |
| `activity` | `"none"` · `"pathways"` · `"factors"` · `"both"` |  | `"none"` |  | how active each pathway (PROGENy, 14 of them) or transcription factor (CollecTRI) is in every cell, read from its target genes. With a comparison, also which of them the changes point to. Values: none (Do not score them), factors (Transcription factors), both (Pathways and transcription factors). |
| `activity_show` | string |  | `""` |  | transcription factors to color the map by, besides the three most active of every cluster. Only when activity is factors or both. |
| `activity_model` | `"ulm"` · `"mlm"` |  | `"ulm"` |  | together, a gene that two regulators share is not counted for both, which suits the pathways. Values: ulm (One model per set), mlm (One model for all sets together). Only when activity is not none. Advanced. |
| `footprint_genes` | number |  | `500` | 10–1000 | the genes that respond most to each pathway. 500 did best on single cells in the published benchmark, 100 on bulk samples. Only when activity is pathways or both. Advanced. |
| `activity_min_targets` | number |  | `5` | ≥ 1 | a regulator with fewer targets among the genes detected is not scored. Only when activity is not none. Advanced. |
| `activities_listed` | number |  | `5` | ≥ 1 | how many regulators of each kind are listed for a cluster or a group compared. Only when activity is not none. Advanced. |
| `signaling` | boolean |  | `false` |  | which cell types could talk to each other: pairs of a ligand and its receptor that two types express more than cells at random do. Reads CellPhoneDB’s list of ligands and receptors over the network. |
| `signal_label` | string |  | `"cell type"` |  | cell type, cluster or a label of the file. A cluster without a type stands for itself. Only when signaling is true. |
| `signal_max_p` | number |  | `0.05` | 0–1 | the largest p-value of a signal that is listed. It is not adjusted. Only when signaling is true. |
| `signal_min_percent` | number |  | `10` | 0–100 | both partners must be expressed in more of their cells than this. Only when signaling is true. Advanced. |
| `signal_min_cells` | number |  | `10` | ≥ 1 | a group with fewer cells is left out. Only when signaling is true. Advanced. |
| `signal_shuffles` | number |  | `1000` | ≥ 100 | more give finer p-values and take longer. Only when signaling is true. Advanced. |
| `signals_listed` | number |  | `5` | ≥ 1 | how many signals an answer lists for each pair of types. The table to save has all of them. Only when signaling is true. Advanced. |
| `copy_number` | boolean |  | `false` |  | read which chromosome arms each cell gained or lost from the expression of neighboring genes, and group the cells by it. Tumor cells carry such changes and normal cells do not. |
| `normal_label` | string |  | `"cell type"` |  | what tells the normal cells apart: the cell type, the cluster, or a label of the cells. Only when copy_number is true. |
| `normal_cells` | string[] |  | `[]` |  | the kinds of cells known to be normal, which every cell is compared with. Immune cells of the same sample suit best. Empty compares with the mean of all cells and tests no arm. Only when copy_number is true. |
| `cnv_window` | number |  | `100` | ≥ 10 | how many neighboring genes are averaged. More evens out noise but hides short changes. Only when copy_number is true. Advanced. |
| `cnv_step` | number |  | `10` | ≥ 1 | how far one window starts after the last. Only when copy_number is true. Advanced. |
| `cnv_clip` | number |  | `3` | ≥ 0.1 | the most one gene may add to its window, as a natural-log fold change. Only when copy_number is true. Advanced. |
| `cnv_noise` | number |  | `1.5` | ≥ 0 | a value within this many standard deviations of the normal cells counts as no change; 0 keeps everything. Only when copy_number is true. Advanced. |
| `cnv_resolution` | number |  | `1` | ≥ 0.1 | how finely cells are grouped by their changes; higher gives more groups. Only when copy_number is true. Advanced. |
| `cnv_sex_chromosomes` | boolean |  | `false` |  | off, because cells of a man and a woman differ there without any change. Turn on when all cells come from one person. Only when copy_number is true. Advanced. |
| `pseudotime_root` | string |  | `""` |  | orders cells from a known earliest point: a cluster by number or name (its outermost cell) or one barcode. Empty computes none. |
| `velocity` | boolean |  | `false` |  | where each cell is heading, from its unspliced and spliced counts. Needs a .loom file of velocyto or an .h5ad with both layers. |
| `trend_genes` | boolean |  | `true` |  | fits a smooth curve to every gene over pseudotime and ranks the genes by how much it explains. Only when pseudotime_root is set. |
| `trend_time` | `"expression"` · `"velocity"` |  | `"expression"` |  | pseudotime measured by how expression differs from the start, or over the steps RNA velocity predicts, which needs RNA velocity to be read. Values: expression (Pseudotime from expression), velocity (Pseudotime from RNA velocity). Only when trend_genes is true. |
| `lineages` | boolean |  | `false` |  | smooth curves through the clusters, one per branch, from where pseudotime starts (Slingshot). |
| `link_model` | `"v1.2"` · `"v1.0"` |  | `"v1.2"` |  | how strongly two clusters count as connected (PAGA). Values: v1.2 (Edges over the number random connection would give), v1.0 (Edges over the clusters’ geometric mean size). Advanced. |
| `diffusion_components` | number |  | `10` | 2–50 | how many pseudotime is measured over. Advanced. |
| `trend_df` | number |  | `5` | 1–20 | how often a gene’s curve may bend; 1 is a straight line. Only when trend_genes is true. Advanced. |
| `trajectory_genes` | number |  | `40` | 5–200 | how many genes along pseudotime and of RNA velocity are listed and drawn. Only when pseudotime_root is set, or when velocity is true. Advanced. |
| `velocity_model` | `"stochastic"` · `"deterministic"` |  | `"stochastic"` |  | how a gene’s steady state is found (scVelo’s stochastic or deterministic). Values: stochastic (Fit the steady state on the counts and on how they vary between neighbors), deterministic (Fit the steady state on the counts alone). Only when velocity is true. Advanced. |
| `velocity_genes` | `"variable"` · `"all"` |  | `"variable"` |  | which genes may give the direction. All of them need far more memory. Values: variable (Highly variable genes), all (All genes kept). Only when velocity is true. Advanced. |
| `velocity_min_shared` | number |  | `20` | ≥ 0 | counted over the cells that hold both its spliced and its unspliced transcripts. Only when velocity is true. Advanced. |
| `velocity_percentile` | number |  | `95` | 50–99.9 | a gene’s steady state is read off the cells above this percentile of its expression. Only when velocity is true. Advanced. |
| `velocity_min_r2` | number |  | `0.01` | ≤ 1 | genes whose steady state explains less of their unspliced counts are not used. Only when velocity is true. Advanced. |
| `velocity_min_ratio` | number |  | `0.01` | ≥ 0 | genes with less unspliced per spliced RNA than this are not used. Only when velocity is true. Advanced. |
| `predictive_markers` | boolean |  | `false` |  | also fits one regression telling the clusters apart, so its top genes each add something new. Slowest on many clusters. |
| `model_penalty` | number |  | `1` | ≥ 0.001 | smaller shrinks the weights harder. Advanced. |
| `only_cells` | string |  |  |  | one per line: barcodes as the cells output writes them, or a label of the file and its value (cell_type: T cell). Variable genes, components, neighbors and clusters are then found on these cells alone, to split one kind of cell more finely. The genes stay those of the whole file. Empty takes every cell. |
| `compare_cells` | string |  |  |  | one per line: a cluster (cluster 3), a label and its value (cell_type: B cell), or barcodes as the cells output writes them. Gives the genes higher in these cells than in the others, by the marker test. On the map, drag around the cells instead. |
| `compare_with` | string |  |  |  | the other side, named the same ways: cluster 5, a label and its value, or barcodes. Empty compares with all other cells. |
| `show_genes` | string |  |  |  | gene names separated by commas, spaces or lines: the mean expression and the share of cells detecting each in every cluster, and its value in every cell. An antibody of the same name is read per cell too. |
| `save_as` | `"none"` · `"h5ad"` · `"h5mu"` · `"mtx"` |  | `"none"` |  | also return the run as a file for other programs: h5ad for scanpy, h5mu for muon with antibodies and guides as tables of their own, or the counts of the cells kept as a 10x folder for Seurat. Values: none (No file), h5ad (AnnData (h5ad)), h5mu (MuData (h5mu)), mtx (10x matrix folder (zip)). Advanced. |
| `sample_table` | string |  |  |  | when each sample is its own file: one line per sample with name, condition and optional donor, by commas or tabs. Adds the labels condition and donor. |
| `condition_label` | string |  | `""` |  | the label naming each cell’s condition. Finds the genes that change between two conditions within each group, and the groups whose share changes. Empty skips it. |
| `condition_tested` | string |  | `""` |  | a fold change is this over the reference. Empty when the label has two values: the alphabetically first is the reference. |
| `condition_reference` | string |  | `""` |  | the condition compared against. |
| `donor_label` | string |  | `""` |  | the label naming each cell’s donor, animal or replicate: the replicates, two or more on each side. Empty takes the samples. |
| `compare_within` | string |  | `"cluster"` |  | the groups compared one by one: cluster, cell type (as suggested) or any label. |
| `compare_test` | `"deseq2"` · `"edger"` · `"voom"` |  | `"deseq2"` |  | the bulk RNA-seq test run on the summed profiles. Values: edger (edgeR quasi-likelihood), voom (limma-voom). |
| `changes_per_group` | number |  | `50` | ≥ 1 | genes with the smallest p-values listed per group. |
| `compare_neighborhoods` | boolean |  | `false` |  | also ask which places on the neighbor graph gain or lose cells (Milo). It finds a shift inside one group that the share of the whole group hides, and colors the map by it. |
| `neighborhood_fdr` | number |  | `0.1` | 0–1 | the rate a neighborhood is called at, corrected for overlap. Only when compare_neighborhoods is true. |
| `share_transform` | `"logit"` · `"asin"` |  | `"logit"` |  | how each sample’s share of a group is evened out before the t test (propeller, whose own default is the logit). A group that passes with one and not the other is a borderline result. Values: asin (Arcsine of the square root). Advanced. |
| `abundance_robust` | boolean |  | `true` |  | let a group that varies far more between donors keep its own variance. Advanced. |
| `neighborhood_centers` | number |  | `10` | 1–100 | the share of the cells neighborhoods are first drawn around. 5% is enough above 30,000 cells. Only when compare_neighborhoods is true. Advanced. |
| `neighborhood_neighbors` | number |  | `30` | ≥ 3 | sets how large a neighborhood is. A usable one holds about five cells for each sample. Only when compare_neighborhoods is true. Advanced. |
| `paired_donors` | `"auto"` · `"yes"` · `"no"` |  | `"auto"` |  | compare each donor with itself, removing differences between donors. Values: auto (When every donor has both). Advanced. |
| `profile_min_cells` | number |  | `10` | ≥ 1 | a donor with fewer cells of a group is left out. Advanced. |
| `profile_min_counts` | number |  | `1000` | ≥ 0 | a donor whose cells of a group sum to fewer is left out. Advanced. |
| `gene_min_count` | number |  | `10` | ≥ 0 | reached in as many profiles as the smaller condition has. Advanced. |
| `gene_min_total` | number |  | `15` | ≥ 0 | and this many counts over all profiles. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `clusters` | any |  | every cluster: its cells, share of all cells, median genes per cell, five top genes, how many marker genes, and its suggested cell type with the reason |
| `resolutions` | any |  | for each resolution compared: its number of clusters, their stability (mean adjusted Rand index between five seeds) and separation (mean silhouette, null for one cluster); null when not asked for |
| `typeCandidates` | any |  | the cell types closest to each cluster, best first: the marker genes shared, the overlap’s adjusted p, and the t and adjusted p of the type’s score; empty when no cell type was asked for |
| `markers` | any |  | the top genes of every cluster: score, log2 fold change, p, adjusted p, share of cells detecting it in the cluster and elsewhere |
| `proteinMarkers` | any |  | the top antibodies of every cluster, tested as the genes are: score, log2 fold change, p, adjusted p, share of cells counting it; empty when no antibody was counted |
| `proteinLevels` | object or null |  | mean centered log ratio of every antibody in every cluster |
| `proteinLevels.rows` | string[] |  |  |
| `proteinLevels.cols` | string[] |  |  |
| `proteinLevels.values` | ((number or null)[])[] |  |  |
| `proteinLevels.label` | string |  |  |
| `proteinLevels.title` | string |  |  |
| `hashtags` | any |  | how many cells carry each sample’s hashtag, two samples’ or none; null when not asked for |
| `receptors` | any |  | T- and B-cell receptors of the cells kept: kinds of receptor, how many chains were found, and in every cluster and over all cells the number of clonotypes, cells in expanded ones, the largest, evenness (1 when all are as large) and D50 (percent of clonotypes holding half the cells); null when no contigs were given |
| `clonotypes` | any |  | every clonotype of two cells or more, the largest first: its number, cells, V gene, J gene and CDR3 of one cell’s two chains, and the clusters its cells are in; empty when no contigs were given |
| `repertoireOverlap` | any |  | for every two samples, how many clonotypes both hold and the Jaccard distance between their repertoires (0 the same, 1 none shared); empty with one sample or no contigs |
| `similarClonotypes` | any |  | groups of two cells or more whose receptors are alike without being identical, the largest first: cells, how many clonotypes the group joins, one cell’s chains and the clusters its cells are in; empty unless receptors are compared by distance |
| `perturbations` | any |  | for a pooled CRISPR screen: cells per guide and the count that calls it, and for every targeted gene its cells, how many of them respond to losing it, the change of that gene itself and how many genes rise and fall against the non-targeting cells; null when guides were not read |
| `targetGenes` | any |  | for a pooled CRISPR screen: the genes with the smallest p-values for every target, against the non-targeting cells; empty when guides were not read |
| `perturbationSets` | string or null |  | the genes that rise and the genes that fall when each target is lost, as gene sets, GMT text; empty when guides were not read |
| `markerSets` | string or null |  | each cluster’s marker genes as one gene set, GMT text: what a gene-set tool reads |
| `testedGenes` | string or null |  | every gene tested, one per line: the background for an over-representation test |
| `chosenCells` | any |  | what sets the cells of compare_cells apart: how many were compared with how many, the clusters they come from, their top genes and every gene passing the marker rule; null when none were named |
| `shownGenes` | object or null |  | mean expression of the genes in show_genes in every cluster |
| `shownGenes.rows` | string[] |  |  |
| `shownGenes.cols` | string[] |  |  |
| `shownGenes.values` | ((number or null)[])[] |  |  |
| `shownGenes.label` | string |  |  |
| `shownGenes.title` | string |  |  |
| `geneValues` | any |  | the genes in show_genes in every cell kept, as columns: barcode, cluster, and ln(1 + normalized counts) of each gene; an antibody is its centered log ratio, named CD4 (protein). Null when none were named |
| `savedFile` | any |  | the run as the file save_as names: its name, MIME type, size in bytes and content in base64; null when no file was asked for |
| `cells` | any |  | every cell of the file, as columns: barcode, cluster and UMAP position (null when a filter removed it), genes detected, counts, mitochondrial percent, and, when asked for, sample, doublet score and call, hashtag, clonotype with its size and chains, response to a CRISPR guide, the weight its genes had in a joint clustering, cell-cycle scores and phase, and gene-list score |
| `umap` | object or null |  | the map: one point per cell, one series per cluster |
| `umap.x` | number[] |  |  |
| `umap.series` | object[] |  |  |
| `umap.series[].name` | string |  |  |
| `umap.series[].y` | (number or null)[] |  |  |
| `umap.xLabel` | string |  |  |
| `umap.yLabel` | string |  |  |
| `umap.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `umap.title` | string |  |  |
| `umap.rules` | object[] |  |  |
| `umap.rules[].y` | number |  |  |
| `umap.rules[].label` | string |  |  |
| `umap.xScale` | `"linear"` · `"log"` |  |  |
| `umap.xRules` | object[] |  |  |
| `umap.xRules[].x` | number |  |  |
| `umap.xRules[].label` | string |  |  |
| `umap.xRules[].name` | string |  |  |
| `umap.points` | object[] |  |  |
| `umap.points[].name` | string |  |  |
| `umap.points[].x` | number[] |  |  |
| `umap.points[].y` | number[] |  |  |
| `umap.points[].excluded` | boolean[] |  |  |
| `umap.points[].flagged` | boolean[] |  |  |
| `umap.points[].low` | (number or null)[] |  |  |
| `umap.points[].high` | (number or null)[] |  |  |
| `umap.points[].places` | string[] |  |  |
| `umap.bands` | object[] |  |  |
| `umap.bands[].name` | string |  |  |
| `umap.bands[].low` | (number or null)[] |  |  |
| `umap.bands[].high` | (number or null)[] |  |  |
| `markerExpression` | object or null |  | mean expression of the top genes in every cluster |
| `markerExpression.rows` | string[] |  |  |
| `markerExpression.cols` | string[] |  |  |
| `markerExpression.values` | ((number or null)[])[] |  |  |
| `markerExpression.label` | string |  |  |
| `markerExpression.title` | string |  |  |
| `droplets` | any |  | for each sample of an unfiltered matrix, how many barcodes were called cells and why, and how much ambient RNA was removed from which genes; null when every barcode was taken as a cell and nothing was removed |
| `doublets` | any |  | doublets called, and for each sample the threshold, the share called and the share detectable; null when not looked for |
| `clusterConnections` | any |  | pairs of clusters the neighbor graph connects, with the connectivity (0 to 1) and whether the pair is on the strongest spanning tree |
| `trajectory` | any |  | the root cell, the clusters ordered by median pseudotime, and the clusters each lineage passes; null when neither was asked for |
| `velocity` | any |  | how RNA velocity was read: genes fitted and used, share of unspliced counts, and how well neighboring cells agree on the direction (0 to 1); null unless it is asked for |
| `velocityClusters` | any |  | for each cluster the one its cells move on to by RNA velocity, the net percent moving in one step, and the median agreement and length of its velocities; empty unless RNA velocity is asked for |
| `velocityGenes` | any |  | the genes RNA velocity is read from, the best fit first: unspliced over spliced at steady state and R²; empty unless RNA velocity is asked for |
| `pseudotimeGenes` | any |  | the genes that change along pseudotime, the closest first: where the curve peaks (0 start, 1 end), change, variance explained, p and adjusted p; empty without a start for pseudotime |
| `predictiveMarkers` | any |  | the genes with the largest weights for each cluster in one model of all genes, and the share of cells the model puts in their cluster; null when not asked for |
| `conditionChanges` | any |  | the genes with the smallest p-values in each group compared between the conditions: log2 fold change, p, adjusted p within the group and over all groups; empty when no comparison was asked for |
| `conditionSummary` | any |  | the comparison: conditions, method, and for each group its donor profiles, genes tested, genes up and down, and groups not compared with the reason; null when none was asked for |
| `activity` | any |  | how pathway and transcription factor activity was scored: model, species, how many regulators were scored and which named ones could not be; null unless activity is asked for |
| `activities` | any |  | the most active pathways and transcription factors of every cluster: targets found, t, difference from the other cells and adjusted p; empty unless activity is asked for |
| `activityGrid` | any |  | the difference in activity of every pathway, and of the listed factors, in every cluster; empty unless activity is asked for |
| `activityChanges` | any |  | the pathways and transcription factors the changes between the conditions point to in each group: score, p and adjusted p; empty unless activity and a comparison are asked for |
| `signaling` | any |  | how signals between cell types were looked for: the groups and their cells, the version of the ligand and receptor list, how many interactions could be tested and how many pass; null unless signaling is asked for |
| `signals` | any |  | the best scored signals from each cell type to each other: ligand, receptor and their genes, mean expression, p (not adjusted) and score from 0 to 100; empty unless signaling is asked for |
| `signalGrid` | any |  | how many signals pass from each cell type to every type, in the order of signaling.types; empty unless signaling is asked for |
| `copyNumber` | any |  | how copy number was read: the normal cells compared with, windows, genes placed on the genome and the noise limit; null unless it is asked for |
| `copyNumberGroups` | any |  | cells grouped by their gains and losses: cells, how many were named normal, score, and the chromosome arms gained and lost; empty unless copy number is asked for |
| `copyNumberArms` | any |  | every chromosome arm a group of cells gained or lost: change against the normal cells, p and adjusted p; empty unless copy number is asked for and normal cells are named |
| `abundance` | any |  | which groups become more or less common between the conditions, the donor as the replicate: mean share in each condition, their ratio, moderated t, p and false discovery rate; empty when no comparison was asked for or it could not be made |
| `neighborhoods` | any |  | every neighborhood of the cell graph tested for a change in abundance: the barcode at its center, the group most of its cells are of and their share, its cells, log2 fold change, p and spatial false discovery rate; empty unless compare_neighborhoods is on |
| `changeSets` | string or null |  | the genes that rise and the genes that fall in each group compared, as gene sets, GMT text; empty when no comparison was asked for |
| `changedGenes` | string or null |  | one gene per line: those that change in the group with the most changes, for an over-representation test with changeBackground |
| `changeBackground` | string or null |  | one gene per line: every gene tested in the group with the most changes |
| `changeRanking` | string or null |  | every gene tested in the group with the most changes and its signed statistic, tab-separated: the ranked list gene set enrichment reads |
| `batch` | any |  | the batch correction: method, cells per batch, and how many batches surround the median cell before and after; null when none was applied |
| `quality` | any |  | cells and genes kept, how many each filter removed, medians of the cells kept |
| `clusterCount` | number or null |  | number of clusters |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "analyze_single_cells",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assign_vdj

**Assign vdj**: _Which germline V, D and J genes did this read rearrange, where are its framework and CDR regions, and is it productive?_

Assign V, D and J germline genes to antibody or T-cell-receptor reads and return the AIRR Rearrangement row for each: the gene calls with identity and alignment, the framework and CDR regions, the junction and CDR3 in bases and amino acids, whether V and J are in frame, whether a stop codon interrupts the rearrangement, and whether the read is productive. The germline reference is an OGRDB germline set you hand over or name. Validated against IgBLAST 1.22.0 over every read of a real 454 IGH repertoire: 42 of 54 AIRR columns identical on all 5,900 reads, the rest on all but a handful, each pinned.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- IgBLAST's own search order and scoring: V first, then J, then D inside the window the V and J alignments leave.
- The germline set's own region coordinates; a J's conserved codon comes from the set's `j_cdr3_end`.

**Does not:**
- A read whose V alignment does not reach the conserved cysteine gets no CDR3 and no productivity call, which is reported rather than guessed.
- Amino-acid translation follows the read's own frame, so a read with an indel outside the junction can translate in a frame the germline does not.
- The D call on a short junction is weak evidence: IgBLAST reports one and so does this, with the alignment to judge it by.

**Validated:** against the reference implementation by 2 golden suites.

**Reads bundled data:** immune-germlines

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | any[] |  |  |  | the reads: a list of strings, or of `{ sequence_id, sequence }`. Leave unset to assign the open record. |
| `germline_sets` | any[] |  |  |  | OGRDB germline sets as JSON, already in hand: what the panel passes from the sets the app bundles. Advanced. |
| `germline_set_ids` | string |  |  |  | OGRDB germline set ids, comma separated, for OGRDB's API to answer (e.g. `9606.IGH_VDJ,9606.IGKappa_VJ`). The set's published version travels with the answer. |
| `v_penalty` | number |  | `-1` | -5–-1 | mismatch penalty of the V search, IgBLAST's `-V_penalty`. Advanced. |
| `min_d_match` | number |  | `5` | 3–20 | shortest D match that counts, IgBLAST's `-min_D_match`. Advanced. |
| `num_alignments_v` | number |  | `3` | 1–50 | how many V alleles to report per read. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rearrangements` | any |  | one AIRR Rearrangement row per read: sequence_id, v_call, d_call, j_call, their alignments and coordinates, fwr1-4 and cdr1-3 in bases and amino acids, junction, productive, vj_in_frame, stop_codon, and the CIGAR of each segment |
| `assigned` | number |  | how many reads got a V call |
| `unassigned` | number |  | how many reads got none |
| `productive` | number |  | how many reads are productive: V and J in frame, no stop codon, no frameshift |
| `reference` | any |  | which germline sets answered, with their published versions: the provenance of every call above |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assign_vdj",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### auto_gate_flow_cytometry

**Auto Gate flow cytometry**: _Where would openCyto place its automated gates on these two channels, and how many events fall on each side?_

openCyto 2.24 automated gates on two channels: a cut per axis (gate_mindensity, gate_mindensity2, gate_quantile, gate_tail from cytoUtils, or gate_flowclust_1d on a flowClust t mixture), quadrants (gate_quad_sequential or the t-mixture gate_quad_tmix), the flowClust ellipse or transitional gate on the pair (gate_flowclust_2d), and the singlet gate on area × height (gate_singlet). On the plotted values: display scale, compensated as chosen.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The populations to separate form distinct peaks in each channel’s density.
- Singlets lie on a straight line of height against area.

**Does not:**
- One file and one pair per call; gates are not written back to a Gating-ML strategy.
- flowClust is fitted without Box-Cox estimation (trans = 0), as openCyto's gates call it, unless fc_trans asks for one λ on the cut; fc_select_k is ignored with fc_prior (the prior fixes K); with fc_prior the Bayesian prior is elicited by openCyto's prior_flowclust from every FCS file in the project, prepared as this one is.

**Validated:** against the reference implementation by 5 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `plot_x` | string |  |  |  | channel (PnN or PnS) on the density plot's x axis; empty for no plot. |
| `plot_y` | string |  |  |  | channel on the plot's y axis. |
| `plot_population` | string |  |  |  | the population plotted; empty for all events. |
| `cut` | `"none"` · `"mindensity"` · `"mindensity2"` · `"quantile"` · `"tail"` · `"otsu"` · `"flowclust"` |  | `"mindensity"` |  | the one-dimensional gate placed on each axis. Values: mindensity (minimum density), mindensity2 (spline features), tail (tail of a peak), otsu (Otsu's threshold), flowclust (t-mixture clusters). |
| `adjust` | number |  | `2` | ≥ 0.1 | KDE bandwidth multiplier (openCyto's adjust). |
| `positive` | boolean |  | `true` |  | mindensity and tail: keep the side above the cut. |
| `tail_side` | `"right"` · `"left"` |  | `"right"` |  | tail: the shoulder of the reference peak to cut. |
| `tail_method` | `"first_deriv"` · `"second_deriv"` |  | `"first_deriv"` |  | tail: first_deriv cuts where \|f'\| falls below the tolerance, second_deriv at a peak of f''. |
| `tail_tol` | number |  |  | ≥ 0 | tail, first derivative: the \|f'\| tolerance; empty for 1% of its maximum. |
| `tail_adjust` | number |  | `1` | ≥ 0.1 | tail: plug-in bandwidth multiplier. |
| `tail_peaks` | number |  | `1` | ≥ 1 | tail: peaks to find. |
| `tail_ref_peak` | number |  | `1` | ≥ 1 | tail: the reference peak, 1-based from the left. |
| `fc_k` | number |  | `2` | ≥ 2 | flowclust cut: t-mixture components fitted to each axis. |
| `fc_rule` | `"boundary"` · `"min_density"` · `"quantile"` · `"posterior_mean"` · `"prior_density"` |  | `"boundary"` |  | flowclust cut: boundary between two components, lowest mixture density between their means, a mixture quantile, the lower mean, or (with fc_prior) where the two prior densities cross. |
| `fc_neg_cluster` | number |  | `1` | ≥ 1 | flowclust cut: the component (by mean, 1-based) the cut sits above. |
| `fc_quantile` | number |  | `0.99` | 0–1 | flowclust quantile rule: the mixture quantile. |
| `fc_lower` | number |  | `0` |  | flowclust quantile rule: lower end of the search interval. |
| `fc_upper` | number |  | `10` |  | flowclust quantile rule: upper end of the search interval. |
| `fc_prior` | boolean |  | `false` |  | fit the flowclust cut and the flowClust ellipse with flowClust's Bayesian prior, elicited by openCyto's prior_flowclust from every FCS file in the project. |
| `fc_nu` | number |  | `4` | ≥ 1 | degrees of freedom of every flowClust t component. |
| `fc_gaussian` | boolean |  | `false` |  | fit the flowclust cut and the flowClust ellipse with Gaussian components (flowClust nu = Inf). |
| `fc_nu_est` | `0` · `1` · `2` · `-1` |  | `0` |  | flowClust nu.est for the cut and the ellipse: 0 keeps fc_nu, 1 one ν solved from its score, 2 one ν per component, -1 one ν maximizing the likelihood (fc_nu is the start). |
| `fc_trans` | `0` · `1` |  | `0` |  | flowclust cut: flowClust trans, 0 no Box-Cox or 1 one λ estimated with the mixture. |
| `fc_select_k` | `"fixed"` · `"BIC"` · `"ICL"` |  | `"fixed"` |  | flowclust cut: fit fc_k components, or fit K = 1 to fc_k and keep the best by BIC or ICL. |
| `fc_random_start` | number |  | `0` | ≥ 0 | flowClust randomStart for the cut and the ellipse: 0 starts from kmeans; n random partitions, the long EM run from the best short EM when n >= 2. |
| `otsu_bins` | number |  | `256` | ≥ 2 | otsu: histogram bins over the axis's range; the cut is the center of one. |
| `probs` | number |  | `0.999` | 0–1 | quantile: the quantile the cut sits at. |
| `quad` | boolean |  | `true` |  | also fit a quadrant gate. |
| `quad_method` | `"sequential"` · `"tmix"` |  | `"sequential"` |  | quadrants: sequential 1-D cuts or the t-mixture gate_quad_tmix. |
| `tmix_k` | number |  | `2` | ≥ 2 | gate_quad_tmix: t-mixture components. |
| `tmix_quantile1` | number |  | `0.8` | 0.01–0.999 | gate_quad_tmix: ellipse quantile of the top-left component. |
| `tmix_quantile3` | number |  | `0.8` | 0.01–0.999 | gate_quad_tmix: ellipse quantile of the bottom-right component. |
| `ellipse` | boolean |  | `false` |  | also fit the flowClust gate on the pair (gate_flowclust_2d). |
| `ellipse_k` | number |  | `2` | ≥ 1 | gate_flowclust_2d: t-mixture components. |
| `ellipse_quantile` | number |  | `0.9` | 0.01–0.999 | gate_flowclust_2d: quantile of the ellipse (or of the transitional χ² length). |
| `transitional` | boolean |  | `false` |  | gate_flowclust_2d: openCyto's transitional polygon instead of the ellipse. |
| `translation` | number |  | `0.25` |  | transitional gate: shift along the eigenvector, as a fraction of its half-length. |
| `singlet` | boolean |  | `true` |  | also fit the singlet gate. |
| `singlet_area` | string |  |  |  | area channel of the singlet gate; empty for FSC-A. |
| `singlet_height` | string |  |  |  | height channel of the singlet gate; empty for FSC-H. |
| `prediction_level` | number |  | `0.99` | 0.5–0.9999 | the prediction band level of the singlet polygon. |
| `wider_gate` | boolean |  | `false` |  | weight the band's ends by the extreme events' Huber weights. |
| `subsample_pct` | number |  |  | 0.01–1 | fit the singlet gate on this fraction of events; empty for every event. |
| `seed` | number |  | `42` |  | R set.seed for the singlet subsample and the kmeans start of a 2-D flowClust fit. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `cuts` | any |  | per axis: the cut, events at or above and at or below it, the rule that chose it, the KDE peaks and valleys |
| `quadrants` | any |  | sequential: the three cuts and which axis was cut first; tmix: the fit, the two ellipses and the corners the quadrants meet at; both: events per quadrant |
| `flowclust_gate` | any |  | gate_flowclust_2d: the fit (weights, means, BIC, outliers), the gated component, its ellipse or transitional polygon, and events inside |
| `singlet` | any |  | the singlet polygon in (area, height), its coefficients, residual scale, seed and events inside |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "auto_gate_flow_cytometry",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### batch_flow_cytometry

**Batch flow cytometry**: _How does each population change across samples, and between groups of samples?_

One strategy, compensation and scale over many project FCS files: each population's count and % per sample (samples it cannot gate listed with the reason); with a sample sheet column, populations compared between groups (Welch t, Kruskal-Wallis, Welch one-way ANOVA) or by two columns (two-way ANOVA, R aov).

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Each sample is one observation; repeated samples of one subject are not independent, which the tests assume.

**Does not:**
- Paired and mixed-effects designs are not modeled.

**Validated:** against the reference implementation by 4 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `samples` | string |  | `""` |  | the FCS files to run, by name or id, comma-separated; empty for every FCS file in the project. |
| `sample_sheet` | string |  | `""` |  | a CSV in the project whose first column, headed sample, names each FCS file; empty for no groups. |
| `group_by` | string |  | `""` |  | the sample sheet's column whose values are the groups to compare. |
| `measure` | `"percentOfParent"` · `"percentOfTotal"` |  | `"percentOfParent"` |  | which percentage is compared. Values: percentOfParent (% of parent), percentOfTotal (% of total). |
| `and_by` | string |  | `""` |  | a second sample-sheet column: each population's percentage by both columns at once, R summary(aov()) with sequential sums of squares (group_by first); empty for none. |
| `interaction` | boolean |  | `false` |  | with and_by, also fit the two columns' interaction (y ~ A * B). |
| `concordance` | string |  | `""` |  | a one-dimensional range gate of the strategy to compare, sample by sample, with openCyto's automated cut (gate_mindensity) on the same parent and channel, scored by Lin's concordance correlation; empty for none. |
| `cluster_channels` | string |  | `""` |  | channels to cut each sample into its own k-means clusters on (asinh), match each sample's clusters to the next's (flowMatch mixed edge cover) and place every pair of samples by earth mover's distance (emdist, at most 4 channels); comma-separated, empty for no cluster matching. |
| `cluster_k` | number |  | `5` |  | clusters per sample (R kmeans centers). |
| `cluster_cofactor` | number |  | `5` |  | each clustered channel is asinh(x / cofactor). |
| `cluster_seed` | number |  | `1` |  | R set.seed before each sample's kmeans. |
| `cluster_max_iter` | number |  | `10` |  | R kmeans iter.max. |
| `cluster_distance` | `"Mahalanobis"` · `"KL"` · `"Euclidean"` |  | `"Mahalanobis"` |  | the distance between two clusters the cover minimizes (flowMatch dist.type). |
| `cluster_penalty` | number |  | `999999` |  | the cost of leaving a cluster unmatched (flowMatch unmatch.penalty). |
| `frequency_channels` | string |  | `""` |  | channels to cluster every sample's events together on (diffcyt's pipeline: asinh, FlowSOM), then compare the samples by their cluster frequencies: Pearson cor(), cosine (lsa) and earth mover's distance (emdist, at most 4 channels); comma-separated, empty for none. |
| `frequency_cofactor` | number |  | `5` |  | each clustered channel is asinh(x / cofactor). |
| `frequency_xdim` | number |  | `10` |  | FlowSOM map columns. |
| `frequency_ydim` | number |  | `10` |  | FlowSOM map rows. |
| `frequency_meta_clustering` | boolean |  | `false` |  | group the map's nodes into metaclusters (ConsensusClusterPlus). |
| `frequency_meta_k` | number |  | `40` |  | metaclusters, with frequency_meta_clustering. |
| `frequency_seed` | number |  | `123` |  | R set.seed before the map is trained. |
| `frequency_ground` | `"euclidean"` · `"manhattan"` |  | `"euclidean"` |  | the earth mover's ground distance between cluster medians (emdist dist). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | any |  | populations × samples: counts, % of parent, % of total, the samples refused, and `medians` as [population][channel][sample] over `channels`: the reading a dose-response is built from, which a percentage cannot answer (IOP-26b) |
| `comparisons` | any |  | per population: the groups, their means and the tests |
| `two_way` | any |  | per population: the two-way ANOVA table (df, sum of squares, mean square, F, p per term and the residuals), or why none |
| `concordance` | any |  | per sample the manual and automated % of parent and the cut, and Lin's concordance correlation with its 95% interval, scale and location shifts and bias-correction factor |
| `cluster_match` | any |  | per sample its clusters (size, asinh center), each first-sample cluster's track through the samples, the covers between consecutive samples with their cost, and the samples × samples earth mover's distance (or why none) |
| `cluster_frequencies` | any |  | the shared clusters (count and % per sample, asinh medians) and the samples × samples Pearson correlation, cosine similarity and earth mover's distance (or why none) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "batch_flow_cytometry",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### blast_project_sequences

**BLAST project sequences**: _Which of this project's own records carry this span, with what E-values?_

Search a sequence against THIS PROJECT'S OWN records with blastn or blastp, on this machine: the local database is built from every project record of the program's alphabet, and every E-value is computed from that database's own size. Use it to ask which of my constructs, reads or proteins carry this span. Nothing leaves the machine; for public databases use blast_search.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- BLAST+ blastn/blastp scoring, with E-values from this project's database size.

**Does not:**
- Searches only this project's records.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `program` | `"blastn"` · `"blastp"` |  | `"blastn"` |  | blastn searches the nucleotide records, blastp the protein records. Values: blastn (blastn · nucleotide query), blastp (blastp · protein query). |
| `sequence` | string |  |  |  | the query. Wire a record or a sequence output, or paste raw/FASTA. Left empty, the region below is taken from the open record. |
| `region` | `"whole"` · `"selection"` · `"feature"` |  | `"whole"` |  | which part of the open record to search, when no sequence is wired in. Values: whole (the whole record), selection (the current selection), feature (a named feature). |
| `feature` | string |  |  |  | the feature's name, matched case-insensitively on the open record. Only when region is feature. |
| `maxExpect` | number |  | `10` | ≥ 0 | E-value cutoff (BLAST+'s -evalue); hits above it are not reported. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | every hit, with its HSPs, accession, organism and the links the service sent |
| `hitCount` | number |  | how many subjects matched |
| `topHit` | any |  | the best hit by E-value: what a "what is this?" step reads |
| `topExpect` | number or null |  | the best hit's E-value; wire into a $when to branch on significance |
| `topIdentity` | number | % | percent identity of the best hit's best HSP |
| `topCoverage` | number |  | what fraction of the query the best hit covers, 0–1 |
| `sequences` | string |  | the hit subjects as FASTA, ready to wire straight into an alignment or a tree |
| `tabular` | string |  | the hits as BLAST's own outfmt 6 table, for download or a downstream parser |
| `provenance` | any |  | the binary, the command line EBI ran, the databases as built, and the search space the E-values are relative to |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "blast_project_sequences",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### blast_search

**BLAST search**: _Which public sequences resemble this one, with what E-values?_

Search a sequence against NCBI BLAST+ at EMBL-EBI (blastn, blastp, blastx, tblastn or tblastx) over ENA, UniProtKB, PDB and the vector-screening sets. This is the similarity search a methods section cites: it turns an unnamed span into named homologues with E-values, and hands the hits, the tabular report and the job id downstream. The sequence LEAVES THE MACHINE.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Does not:**
- Needs the network; the sequence leaves the machine.
- E-values are relative to the database searched.

**No scientific claim:** Relays the remote service's own result unchanged; it computes no number of its own, so the service is the authority for what comes back.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `program` | `"blastn"` · `"blastp"` · `"blastx"` · `"tblastn"` · `"tblastx"` |  | `"blastn"` |  | which BLAST program. The QUERY alphabet is derived from it and never asked for: blastx takes DNA and searches protein, tblastn the reverse. Values: blastn (blastn · dna query), blastp (blastp · protein query), blastx (blastx · dna query), tblastn (tblastn · protein query), tblastx (tblastx · dna query). |
| `sequence` | string |  |  |  | the query. Wire a record or a sequence output, or paste raw/FASTA. Left empty, the region below is taken from the open record. |
| `region` | `"whole"` · `"selection"` · `"feature"` |  | `"whole"` |  | which part of the open record to search, when no sequence is wired in. Values: whole (the whole record), selection (the current selection), feature (a named feature). |
| `feature` | string |  |  |  | the feature's name, matched case-insensitively on the open record. Only when region is feature. |
| `databases` | string[] |  |  |  | database ids to search, as the service names them (em_rel, uniprotkb, pdb, emvec…). Several are searched together. Left empty, the service's OWN default for this program's context is used and reported back. |
| `parameters` | string |  |  |  | every other advertised parameter, one `id=value` per line, using the service's own ids (exp, matrix, filter, gapopen, gapext, wordsize, alignments, scores, taxids…). Left empty each keeps the service's default for this context. An id the service does not advertise is refused by name rather than dropped. |
| `email` | string |  |  |  | EBI requires a contact address on every submission (their abuse contact, not a login). Left empty, the one saved in any EMBL-EBI panel is used. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | every hit, with its HSPs, accession, organism and the links the service sent |
| `hitCount` | number |  | how many subjects matched |
| `topHit` | any |  | the best hit by E-value: what a "what is this?" step reads |
| `topExpect` | number or null |  | the best hit's E-value; wire into a $when to branch on significance |
| `topIdentity` | number | % | percent identity of the best hit's best HSP |
| `topCoverage` | number |  | what fraction of the query the best hit covers, 0–1 |
| `sequences` | string |  | the hit subjects as FASTA, ready to wire straight into an alignment or a tree |
| `tabular` | string |  | the hits as BLAST's own outfmt 6 table, for download or a downstream parser |
| `jobId` | string |  | the dispatcher job id: what a methods section cites and what re-fetches this exact result |
| `provenance` | any |  | the binary, the command line EBI ran, the databases as built, and the search space the E-values are relative to |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "blast_search",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### build_blast_hit_network

**Build BLAST hit network**: _At this identity cut-off, how many groups do these hits fall into?_

Build a similarity network of a BLAST search's own hits: every pair of subjects that reach a percent-identity cut-off is joined, the connected components are the groups, and the nodes are laid out either by a force simulation or on the first two principal coordinates of the distance matrix. This is the EFI-EST and CLANS reading of a hit table: it answers how many groups there are and which subjects are joined to nothing, which a tree's branch lengths bury.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- The HSPs are the alignment, projected onto the query as for the tree.
- Identity is 1 − distance under the chosen model; pairs the model cannot define are never joined.

**Does not:**
- Nucleotide programs only, as for the tree.
- The layout is a picture of the components; the counts are what to quote.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `hits` | object[] |  |  |  | the subjects to group · wire a BLAST node's `hits` output here. Each hit's own HSPs are the alignment the distances are measured over. |
| `program` | `"blastn"` · `"megablast"` · `"dc-megablast"` · `"blastp"` · `"blastx"` · `"tblastn"` · `"tblastx"` |  | `"blastn"` |  | the program that produced those hits, as the search reported it (`provenance.program`). Only the nucleotide programs can be grouped: every distance model in the phylogenetics engine is a nucleotide model, so blastp and the translated programs are refused with that reason rather than measured on protein. |
| `query_length` | number |  | `0` | ≥ 0 | the query's length in bases, as the search reported it (`provenance.queryLength`): the axis the hits are anchored to. |
| `min_column_share` | number |  | `0.5` | 0–1 | drop a subject that aligns to less than this share of the anchored axis. A hit covering a tenth of the query is a real hit and a misleading tip: its distance to everything else is mostly gaps. |
| `include_query` | boolean |  | `true` |  | put the query in the network as a node of its own. |
| `threshold` | number |  | `0.7` | 0–1 | join two subjects when they are at least this identical, 0 to 1. The cut-off IS the result: raise it and the groups split. |
| `method` | `"fr"` · `"pcoa"` |  | `"fr"` |  | the layout. `fr` is the Fruchterman-Reingold force simulation; `pcoa` places the nodes on the first two principal coordinates of the distance matrix, which is reproducible and carries a variance share. Values: fr (Force-directed (Fruchterman-Reingold)), pcoa (Principal coordinates). |
| `model` | `"raw"` · `"N"` · `"TS"` · `"TV"` · `"JC69"` · `"K80"` · `"F81"` · `"K81"` · `"F84"` · `"T92"` · `"TN93"` · `"logdet"` · `"indel"` · `"indelblock"` |  | `"raw"` |  | the nucleotide model the pairwise identities are measured under. |
| `iterations` | number |  | `50` | 1–1000 | force-layout iteration cap; the run reports whether it settled before it. Only when method is fr. |
| `spacing` | number |  | `1` | 0.1–10 | multiplier on the force layout's optimal distance. Above 1 the nodes spread, which is what makes a clique of near-identical subjects readable instead of one point. Only when method is fr. |
| `seed` | number |  | `1` | ≥ 0 | the layout's starting spiral, so a re-run is reproducible and a different seed is a real re-run. Only when method is fr. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `reading` | string |  | one paragraph, written from this run: how many groups at this cut-off, the largest, the unjoined, and how far to trust the layout |
| `components` | number |  | how many groups the subjects fall into at this cut-off: the reading |
| `singletons` | number |  | subjects joined to nothing at this cut-off, which is a finding of its own |
| `edges` | number |  | how many pairs reached the cut-off |
| `groups` | any |  | each group, by subject name |
| `report` | any |  | the whole network: nodes with their positions, edges with their identities, the dropped rows, the undefined pairs and the layout provenance |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_blast_hit_network",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### build_cgmlst_scheme

**Build cgMLST scheme**: _Which loci do these genomes define, and which of them does nearly every genome carry?_

Build a gene-by-gene (cgMLST) scheme from your OWN genomes, when no public scheme exists for the organism: chewBBACA's CreateSchema picks one representative coding sequence per locus, AlleleCall then adds every allele the genomes hold, and ExtractCgMLST keeps the loci nearly all of them carry. Returns the scheme as a FASTA in the `<locus>_<alleleId>` form call_cgmlst_alleles takes, both whole and cut to the core. Give the genomes as assembly contigs or as coding sequences, naming each record's strain in its header. Validated against chewBBACA 3.5.4 with BLAST+ 2.17.0.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- A locus is a cluster of proteins separated at the BLAST score ratio given; it is named after the coding sequence it was first seen as.
- chewBBACA's own fixed clustering constants (40 length groups, 0.2 to join a cluster, 0.9 to be the same sequence) are upstream's and are not options.

**Does not:**
- Locus names and allele numbers are this run's. They match no published scheme, and another build of the same genomes agrees with neither.
- A core genome is only as good as the genomes given: over a handful, nearly every locus looks core.
- A locus nothing in these genomes carries cannot be in the scheme, so a scheme built from one lineage does not describe the species.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `genomes` | string | **yes** |  |  | the genomes as a FASTA, naming each record's strain in its header: `>contig1 [strain=isolate-01]`. Records naming no strain fall to `strain`. |
| `strain` | string |  | `"strain"` |  | the name of the strain for records whose header names none. |
| `input_kind` | `"cds"` · `"genome"` |  | `"genome"` |  | whether the sequences are predicted coding sequences or assembly contigs, in which genes are predicted first. Values: cds (Coding sequences), genome (Assembly contigs). |
| `gene_model` | `"train"` · `"meta"` |  | `"train"` |  | how genes are found: trained on each strain (at least 20 kb each), or by the metagenomic models. Values: train (Trained on the strain), meta (Metagenomic models). Only when input_kind is genome. |
| `thresholds` | string |  | `"0.95,0.99,1"` |  | the shares of the genomes a locus must be present in to count as core, separated by commas. The strictest is the scheme returned as core_scheme. |
| `bsr` | number |  | `0.6` | 0–1 | at or above which two proteins are one locus. Advanced. |
| `min_length` | number |  | `201` | ≥ 0 | shortest coding sequence that can SEED a locus, in bases. It does not limit the alleles added to that locus later. In bp. Advanced. |
| `size_threshold` | number |  | `0.2` | 0–1 | how far from the locus's usual length a gene may be, as a fraction, before its call is withheld as ASM or ALM. Advanced. |
| `genetic_code` | number |  | `11` | ≥ 1 | NCBI genetic code number. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `scheme` | string or null |  | the whole scheme as a FASTA, every record `<locus>_<alleleId>`: wire into call_cgmlst_alleles' `scheme` |
| `core_scheme` | string or null |  | the same, cut to the loci present in at least the strictest share asked for |
| `core` | any |  | per threshold: the share, how many loci reach it, and their names |
| `loci` | any |  | per locus: its name, how many alleles the genomes hold, and how many genomes carry it |
| `curve` | any |  | genomes added from the most complete to the least, and the core size at each threshold so far: how far the core has settled |
| `profiles_table` | string or null |  | the genomes' own profiles against the new scheme, tab-separated, which compare_strain_profiles reads |
| `summary` | any |  | genomes, loci, alleles, core size and the coding sequences read |
| `reading` | string |  | one line: the loci built, the alleles they carry, and how many are core |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_cgmlst_scheme",
  "arguments": {
    "genomes": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### calibrate_flow_cytometry_beads

**Calibrate flow cytometry beads**: _Which bead population is each event, and how does each channel map to MEF?_

flowBeads gateBeads on a calibration-bead FCS tube in the project and its lot's MEF table: every bead population (flowCore's default logicle, quantile-seeded R k-means per channel, the median label per event), each population's count, mean, SD and CV per channel, and for every certified channel the least-squares line trans(MEF) = alpha + beta * trans(MFI) with its residual standard error.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The tube holds K bead populations, K the rows of the MEF table, the blank first.

**Does not:**
- flowBeads' scatter gate (norm2Filter) is a separate step and is not applied, as gateBeads does not.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tube` | string | **yes** |  |  | the bead FCS file in the project, by name or id. |
| `mef` | string | **yes** |  |  | the lot's MEF table in the project (';'-separated, the blank row first), by name or id. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `mef` | any |  | per certified channel: alpha, beta and the residual standard error |
| `stats` | any |  | per channel, per bead population: count, mean, SD, CV |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "calibrate_flow_cytometry_beads",
  "arguments": {
    "tube": "<string>",
    "mef": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### call_cgmlst_alleles

**Call cgMLST alleles**: _Which allele does each strain carry at each locus of this scheme, and why has a locus none?_

Call the core-genome MLST allelic profile of one or more bacterial strains against a gene-by-gene scheme, with every class chewBBACA assigns: EXC (known allele), INF (new allele), NIPH and NIPHEM (paralogs), PLOT3, PLOT5 and LOTSC (cut by a contig end), ASM and ALM (unusual length), PAMA (one gene at several loci), LNF and PLNF (not found). `mode` picks how far it looks: exact DNA, exact protein, clustered proteins, or the full search. Give the scheme as a FASTA whose record ids are `<locus>_<alleleId>`, and the strains as coding sequences or as assembly contigs. Validated against chewBBACA 3.5.4 with BLAST+ 2.17.0 on twelve E. coli strains.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The scheme's record ids follow chewBBACA's `<locus>_<alleleId>` convention, so the locus and allele id are read from the header.
- The scheme's loci are whole coding sequences. The partial gene fragments of a classical seven-locus MLST scheme are not.

**Does not:**
- New alleles are numbered within the run. Only the scheme's curators can give a number other laboratories share.
- A locus absent from the scheme is not reported; the profile covers the scheme's loci only.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `scheme` | string | **yes** |  |  | the cgMLST scheme as a FASTA, every record id `<locus>_<alleleId>` (chewBBACA's per-locus files concatenated). |
| `cds` | string | **yes** |  |  | the strain's coding sequences or contigs as a FASTA. For several strains, name each record's strain in its header: `>contig1 [strain=isolate-01]`. |
| `strain` | string |  | `"strain"` |  | the name of the strain for records whose header names none. |
| `input_kind` | `"cds"` · `"genome"` |  | `"cds"` |  | whether the sequences are predicted coding sequences or assembly contigs, in which genes are predicted first. Values: cds (Coding sequences), genome (Assembly contigs). |
| `gene_model` | `"train"` · `"meta"` |  | `"train"` |  | how genes are found: trained on each strain (at least 20 kb each), or by the metagenomic models. Values: train (Trained on the strain), meta (Metagenomic models). Only when input_kind is genome. |
| `mode` | `"exact"` · `"protein"` · `"clustered"` · `"full"` |  | `"full"` |  | how far to look, each stage taking only what the one before left: exact DNA, exact protein, proteins clustered to a representative, everything. Values: exact (Exact DNA), protein (Exact protein), clustered (Clustered proteins). |
| `bsr` | number |  | `0.6` | 0–1 | least ratio of the alignment score to the representative's self-score. Only when mode is clustered or full. Advanced. |
| `size_threshold` | number |  | `0.2` | 0–1 | how far from the locus's usual length a gene may be, as a fraction, before it is ASM or ALM. Only when mode is clustered or full. Advanced. |
| `min_length` | number |  | `201` | ≥ 0 | shortest coding sequence considered beyond exact DNA, in bases. Only when mode is not exact. Advanced. |
| `genetic_code` | number |  | `11` | ≥ 1 | NCBI genetic code number. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `profile` | any |  | one row per strain and locus: strain, locus, value (allele id, INF-<id> for a new one, else the class), class, meaning, matched alleles, and `at`: where the called gene lies on its contig, for contig input |
| `gene_locations` | any |  | per called locus, where its gene lies: strain, locus, contig, begin, end and strand, 1-based inclusive. Empty when the input was coding sequences rather than contigs, because then no position was derived |
| `profiles_table` | string or null |  | the profiles as a tab-separated table, strains by loci, which compare_strain_profiles reads |
| `profile_record` | object or null |  | one strain's profile as a record; wire several calls into compare_strain_profiles' `records`. Empty when the run typed several strains: their profiles are in profiles_table |
| `novel_alleles` | string or null |  | the new alleles as a FASTA, ready to append to the scheme |
| `strains` | any |  | per strain: the number of loci in each class and the coding sequences given, classified and invalid |
| `counts` | any |  | how many calls fell in each class, over all strains |
| `summary` | any |  | strains, loci, coding sequences, calls given an allele, new alleles and the call rate |
| `reading` | string |  | one line: how many loci were given an allele, known and new |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "call_cgmlst_alleles",
  "arguments": {
    "scheme": "<string>",
    "cds": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### characterize_gate_response

**Characterize Gate response**: _What are this gate's ymin, ymax, K and n, measured rather than assumed?_

Fit a MEASURED titration to a gate's four response parameters (ymin, ymax, K and n): the same equation and the same units a Cello UCF carries, so a gate characterised at your bench can be read beside the published ones. Give it the input level of each point and what the gate put out; give it the autofluorescence and measurement-standard medians too and it converts raw fluorescence to RPU first, by the published ratio. This is the LEARN leg: every other circuit tool reads fitted parameters, and this is the one that produces them.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The response is the UCF's own equation, `ymin + (ymax - ymin) / (1.0 + (x / K)^n)`.
- A reading in RPU is relative to BBa_J23101 measured in the same run on the same instrument (Kelly et al. 2009, J Biol Eng 3:4 (doi:10.1186/1754-1611-3-4)).
- Residuals are minimised in log10 of the output, which no authority publishes: it is this engine's choice, so that the OFF state constrains the fit at all.

**Does not:**
- It fits the points it is given: a titration that never crosses the half-maximum places K by extrapolation, and the result says so.
- It does not judge whether the gate is usable in a circuit: that is the dynamic range `design_genetic_circuit` predicts from these parameters.
- RPU cancels instrument and condition, not host: parameters measured in your strain describe your strain.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `inputs` | number[] | **yes** |  |  | the input level at each titration point, in RPU, in the same order as `outputs`. |
| `outputs` | number[] | **yes** |  |  | what the gate produced at each point: already in RPU, or the raw median fluorescence when `autofluorescence` and `standard` are given. |
| `autofluorescence` | number |  |  | ≥ 0 | median fluorescence of the autofluorescence control: cells carrying no reporter. Given with `standard`, every output is converted to RPU before the fit. |
| `standard` | number |  |  | ≥ 0 | median fluorescence of the cells carrying the measurement standard (p15A plasmid, constitutive YFP from BBa_J23101), measured in the same run. |
| `output_unit` | `"rpu"` · `"instrument"` |  | `"instrument"` |  | what `outputs` are in: `rpu` when they are already relative promoter units (a published curve, or a conversion done upstream), `instrument` for raw medians, which are converted only if `autofluorescence` and `standard` are given, and otherwise fitted as given with the parameters left in the instrument's units. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ymin` | number |  | minimal transcription: the gate's output when its input is saturating, in RPU: the leak that decides whether a circuit composes |
| `ymax` | number |  | maximal transcription, in RPU |
| `K` | number |  | the half-maximum: the input level at which the output is halfway between ymin and ymax, in RPU |
| `n` | number |  | cooperativity: how sharply the gate switches |
| `log_rmse` | number | log10 output | root mean squared residual in log10 of the output: the objective's own units, so 0.05 is about 12% off per point |
| `points` | number |  | how many usable points the fit stands on |
| `caveats` | any |  | what this fit does NOT establish, generated from the run: an extrapolated half-maximum, a span under one decade, points dropped as unusable |
| `equation` | string |  | the equation these parameters belong to, so a reader never has to assume which Hill form |
| `unit` | string |  | what the levels are relative to, or that they were taken as given |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "characterize_gate_response",
  "arguments": {
    "inputs": [],
    "outputs": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_assay_decay

**Check assay decay**: _How often do a published assay's oligos mismatch the genomes circulating now, and where in each oligo do the mismatches sit?_

Check a published PCR or sequencing assay against the sequences that are circulating now: for each oligo, where its best binding site is in each genome, how many positions mismatch, and whether a mismatch sits in the 3′ end a polymerase has to extend through. It answers the question an assay's age raises (the design was made against the genomes available on the day, and the target has drifted under it since) as a RATE per oligo with an exact binomial interval, plus the mismatch count at each position of the oligo, which is the shape a manufacturer's own in-silico inclusivity table takes. IUPAC codes in an oligo are read as the breadth its designers meant, so a position a code covers is never a mismatch; a site overlapping ambiguous bases in a submitted assembly is missing data and leaves that genome out of that oligo's denominator rather than counting as a match or a mismatch. A probe gets no 3′-end rate, because it is not extended. Graded against EMBOSS fuzznuc on every oligo of twelve published SARS-CoV-2 assays over 400 genomes.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each oligo's best binding site in a genome is where it binds.
- IUPAC codes in an oligo mean the breadth its designers intended.

**Does not:**
- A mismatch count is not an amplification failure: its effect depends on chemistry, position and temperature.
- Genomes with ambiguous bases under a site leave that oligo's denominator rather than counting.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `assay` | string |  | `"assay"` |  | what the assay is called, for the result to name. |
| `primers` | string[] |  |  |  | the assay's primers, 5′→3′, IUPAC allowed. Written `name=SEQUENCE` to carry the published name. |
| `probes` | string[] |  |  |  | the assay's probes, 5′→3′. Scored the same way but with no 3′-end rule: a probe is not extended. |
| `sequences` | string[] | **yes** |  |  | the genomes to check against: wire upstream records here, or list library document names. |
| `include_subject` | boolean |  | `true` |  | also check the node's subject (the open or wired record). |
| `three_prime_window` | number |  | `5` | 1–10 | how many bases from a primer's 3′ end count as its 3′ end. 5 is the window Primer-BLAST's own specificity rule uses. In bp. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `oligos` | any |  | per oligo: genomes scored, genomes with a mismatch, the rate and its exact 95% interval, the 3′-end count, and the mismatch count at each position |
| `worst` | any |  | the oligo with the highest mismatch rate, which is the one that decides the assay |
| `worstRate` | number |  | that oligo's mismatch rate, for a threshold downstream |
| `threePrime` | number |  | how many (primer, genome) pairs carry a mismatch in the 3′-end window |
| `sites` | any |  | every (oligo, genome) site: strand, start, the mismatching positions and whether the genome could be scored |
| `result` | any |  | the full result |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_assay_decay",
  "arguments": {
    "sequences": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_flow_cytometry_quality

**Check flow cytometry quality**: _Which stretches of this acquisition were unstable, and which events should be removed?_

Acquisition quality over time by flowAI (flow rate, signal, dynamic range), PeacoQC (peak trajectories, isolation tree, MAD) or flowCut (deviant and low-density segments): events kept, removal per cause per time bin, and the tool’s own table, in raw $TIMESTEP ticks.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Events are stored in acquisition order with a time channel.

**Does not:**
- One file per call; flowAI’s outlier_binsFS and interactive modes are not implemented.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `tool` | `"flowai"` · `"peacoqc"` · `"flowcut"` |  | `"flowai"` |  | the method. |
| `flowai_remove_from` | `"all"` · `"FR_FS"` · `"FR_FM"` · `"FS_FM"` · `"FR"` · `"FS"` · `"FM"` |  | `"all"` |  | flowAI: which checks remove events. Only when tool is flowai. |
| `flowai_decomp` | `"cffilter"` · `"loess"` |  | `"cffilter"` |  | flowAI decompFR: the flow rate's trend by the Christiano-Fitzgerald filter or loess. Only when tool is flowai. |
| `flowai_mode_dev` | number |  | `0` | ≥ 0 | flowAI ModeDevFR: also flag rate bins whose trend lies this many SDs from its mode; 0 for none. Only when tool is flowai. |
| `flowai_outlier_bins` | boolean |  | `false` |  | flowAI outlier_binsFS: remove the signal check's outlier bins too. Only when tool is flowai. |
| `peaco_mad` | number |  | `6` | ≥ 1 | PeacoQC MAD. Only when tool is peacoqc. |
| `peaco_it_limit` | number |  | `0.6` | 0.1–1 | PeacoQC isolation tree limit. Only when tool is peacoqc. |
| `peaco_consecutive` | number |  | `5` | ≥ 1 | PeacoQC consecutive bins. Only when tool is peacoqc. |
| `flowcut_segment` | number |  | `500` | ≥ 50 | flowCut segment (events). Only when tool is flowcut. |
| `flowcut_max_perc_cut` | number |  | `0.3` | 0–1 | flowCut MaxPercCut. Only when tool is flowcut. |
| `flowcut_max_valley_hgt` | number |  | `0.1` | 0–1 | flowCut MaxValleyHgt. Only when tool is flowcut. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `kept` | number |  | events kept |
| `table` | any |  | the method's own result table |
| `causes` | any |  | per cause: events flagged, whether it removes, and flagged events per time bin |
| `channels` | any |  | the per-channel table (changepoints, MAD contribution, margins) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_flow_cytometry_quality",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_library_coverage

**Check library coverage**: _Was the library we designed the library we screened?_

Checks a designed mutagenesis library against the variants a selection actually saw: which intended substitutions are present, which are missing, and which were seen that the design never asked for. Takes either a saturation design (the sites and the degenerate codon `design_saturation_primers` orders) or a DIMPLE-style per-position residue list, together with the table the experiment produced. The residues a degenerate codon can make are derived from the codon and the genetic code, graded against Biopython over every codon of three tables. An absent variant is reported as a hole in the LIBRARY, never as a verdict of the selection.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- A variant absent from the table was never scored; whether it was never made or never survived is what this separates, and only the design can say which.

**Does not:**
- Only single changes are placed, so a library of combinations is not graded here.
- A design is read at one level: a protein design cannot be checked against base-level labels, and says so rather than reporting an empty library.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `design_form` | `"sites"` · `"spec"` |  | `"sites"` |  | how the library was declared: saturation sites with one degenerate codon, or a residue list per position. Values: sites (Saturation sites with a degenerate codon), spec (A residue list per position). |
| `design` | string | **yes** |  |  | the sites, as `V2X, K107X`; or, for a residue list, one `position: residues` per line as DIMPLE writes it (`12: C,W`, `3-8: All`). |
| `degenerate_codon` | string |  | `"NNK"` |  | the codon installed at every site; NNK is the usual 32-codon choice, NNS its two-fold twin, NDT the 12-codon set with no stop. Only when design_form is sites. |
| `scores` | string | **yes** |  |  | the experiment's own table: a header row, then one row per variant. Only the labels are read. |
| `level` | `"protein"` · `"nucleotide"` |  | `"protein"` |  | the level the design is written in; the labels must be in the same one. Values: protein (Amino acids), nucleotide (Bases). |
| `genetic_code` | number |  | `1` | 1–33 | the NCBI translation table the degenerate codon is read under. Only when design_form is sites. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `coverage` | object or null |  | the library's own holes: one column per designed position, one row per residue, filled where that variant was seen and empty where it was not |
| `coverage.rows` | string[] |  |  |
| `coverage.cols` | string[] |  |  |
| `coverage.values` | ((number or null)[])[] |  |  |
| `coverage.label` | string |  |  |
| `coverage.title` | string |  |  |
| `positions` | any |  | one row per designed position: what was intended, what was seen, what is missing, what was unexpected |
| `missing` | any |  | every intended variant that was never seen, as a flat list a reorder can be built from |
| `offTarget` | any |  | positions the data carries that the design never named, with what was seen at each; empty when the data stays inside the design |
| `covered` | number or null |  | the share of the intended library that was seen, 0 to 1 |
| `totals` | any |  | designed positions, intended variants, seen, missing, unexpected, and positions nothing was seen at |
| `codon` | any |  | the degenerate codon's own expansion: its concrete codons, the residues they make, and how many codons give each; null for a residue list |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_library_coverage",
  "arguments": {
    "design": "<string>",
    "scores": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_primer_specificity

**Check primer specificity**: _Do these primer pairs make products off their template, and which pair ranks best by it?_

Check primer pairs for products off their template, the way NCBI Primer-BLAST does, and rank them by it: each distinct primer is searched against a sequence database at EMBL-EBI with short-query BLAST, hits are paired into products by Primer-BLAST's own mismatch rule, and the template is searched too so the record identical to it is recognized as the intended target. Pairs with no product elsewhere rank first, in the order given, then pairs not checked, then pairs with a named unintended product. Primer sequences and the template LEAVE THE MACHINE; the database is a collection, not an assembled genome, and cannot be filtered by organism.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Assumes:**
- Primer-BLAST's mismatch rule for pairing hits into products.
- The EMBL-EBI database searched is a collection, not an assembled genome.

**Does not:**
- Needs the network; cannot be filtered by organism.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `forward` | string |  |  |  | one pair's forward primer, 5'→3' (wire design_primers' `forward`). |
| `reverse` | string |  |  |  | that pair's reverse primer, 5'→3' (wire design_primers' `reverse`). |
| `pairs` | string |  |  |  | several pairs to rank, one per line as `forward reverse` (whitespace or a comma between), in their design order. Taken instead of forward/reverse when given. |
| `template` | string |  |  |  | the sequence the pairs were designed on. Searched too: the database record identical to it is where the intended product lives. Left empty, the open record is used; with neither, every product counts as unintended and the result says so. |
| `database` | string |  |  |  | the nucleotide database id, as the service names it (em_all, em_rel_hum…). Left empty, the service's OWN nucleotide default is used and reported back. |
| `top_n` | number |  | `5` | 1–14 | how many of the pairs, from the top, to search. The rest rank as unchecked. At most 14, so the batch stays inside EMBL-EBI's 30 searches. |
| `email` | string |  |  |  | EBI requires a contact address on every submission (their abuse contact, not a login). Left empty, the one saved in any EMBL-EBI panel is used. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ranked` | any |  | every pair in ranked order: its design rank, standing (specific, unchecked, non-specific), intended products and unintended products with subject, span, length and mismatches |
| `forward` | string |  | the top-ranked pair's forward primer (wire into pcr_amplify) |
| `reverse` | string |  | the top-ranked pair's reverse primer |
| `specificCount` | number |  | pairs with no product off the template; wire into a $when to branch on "any specific pair" |
| `identical` | any |  | database records identical to the template, whose products are the intended ones |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_primer_specificity",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_rows

**Check rows**: _Does every row of this table satisfy the rule, and which rows broke it?_

A QC gate over a TABLE: assert something about every row at once (every band inside a size window, no guide above an off-target score, at least three assays under a penalty). Fails the pipeline (so everything downstream skips) and names the rows that broke the rule.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The rule given is the real acceptance criterion for every row.

**Does not:**
- Asserts the same thing of every row; a cross-row comparison needs summarize_rows first.

**No scientific claim:** Applies a rule to each row and stops the run; the science is in whatever produced the table.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `items` | string[] | **yes** |  |  | the rows to check. Wire a json/list output (bands, guides, assays, amplicons). |
| `field` | string |  |  |  | which field of each row to test (e.g. `size`, `score`). Leave empty when the rows are plain numbers. |
| `require` | `"all"` · `"any"` · `"none"` · `"at_least"` · `"at_most"` · `"exactly"` |  | `"all"` |  | what must hold across the table. Values: all (every row), any (at least one row), none (no row), at_least (at least N rows), at_most (at most N rows), exactly (exactly N rows). |
| `count` | number |  |  | ≥ 0 | N, for the counted requirements. Only when require is at_least or at_most or exactly. |
| `operator` | `"=="` · `"!="` · `">"` · `">="` · `"<"` · `"<="` · `"between"` · `"in"` · `"not_in"` · `"contains"` · `"is_true"` · `"not_empty"` |  | `">="` |  | how each row is compared. Values: == (equals), != (does not equal), > (greater than), >= (at least), < (less than), <= (at most), between (between (inclusive)), in (is one of), not_in (is none of), contains (contains text), not_empty (is not empty). |
| `value` | number |  |  |  | the value to compare against. Only when operator is == or != or > or >= or < or <=. |
| `min` | number |  |  |  | lower bound, inclusive. Only when operator is between. |
| `max` | number |  |  |  | upper bound, inclusive. Only when operator is between. |
| `set` | string[] |  |  |  | the values the field must be one of (or none of). Only when operator is in or not_in. |
| `text` | string |  |  |  | the text the field must contain. Only when operator is contains. |
| `label` | string |  |  |  | what this gate is checking, in your words. It becomes the message when it fails. |
| `report_only` | boolean |  | `false` |  | report the verdict instead of stopping the run: wire `passed` (or `failed`) into another step's condition to choose a branch. |
| `record` | string |  |  |  | optional: the record this gate is guarding. It comes back out of `record` when the check passes, so the gate sits in the middle of a chain. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `passed` | boolean |  | whether the requirement held. As a gate this is true whenever it is read downstream; with `report_only` on it is the real verdict, for driving a branch |
| `failed` | boolean |  | the opposite verdict, so the ELSE arm of a branch needs no extra step. Only meaningful with `report_only` on |
| `record` | object or null |  | the guarded record, unchanged. Wire it into the next node's $subject to make that step conditional |
| `matched` | number |  | how many rows met the per-row condition |
| `offenders` | any |  | the rows that did NOT meet it: what to look at when the gate fails |
| `message` | string |  | what was checked, in words |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_rows",
  "arguments": {
    "items": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### classify_flow_cytometry_events

**Classify flow cytometry events**: _Which population would a model trained on the gated ones assign each event to, or where does the density put a 2-D gate?_

Supervised and density gating on a project FCS file: a random forest (R randomForest 4.7) or a C-classification SVM (e1071 / libsvm) trained on the events of two or more of the strategy's populations (each event in exactly one of them, at most N per class drawn by R's sample()) and applied to every event of the parent, with out-of-bag or training confusion and Gini importance; or flowDensity 1.46's 2-D density gate on a channel pair (deGate threshold per channel, kept side, convex hull). Values on the display scale, compensated as chosen.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The training populations are correct and representative of the events to be labeled; every event is forced into one class.

**Does not:**
- flowDensity's ellipse gate, control-file and margin options are not ported; nu-SVMs are not ported.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `classifier` | `"forest"` · `"svm"` · `"flowdensity"` |  | `"forest"` |  | random forest, support-vector machine, or flowDensity. |
| `classes` | string |  | `""` |  | comma-separated populations whose events are the classes (2 or more). |
| `channels` | string |  | `""` |  | comma-separated feature channels; empty for every channel but time. |
| `parent` | string |  | `""` |  | the population classified or density-gated; empty for all events. |
| `per_class` | number |  | `1000` | ≥ 0 | training events drawn per class (0 all). |
| `classify_seed` | number |  | `1` |  | the R seed. |
| `ntree` | number |  | `500` | ≥ 1 | trees. |
| `mtry` | number |  | `0` | ≥ 0 | channels tried per split; 0 for the square root of their count. |
| `nodesize` | number |  | `1` | ≥ 1 | minimum terminal node size. |
| `kernel` | `"radial"` · `"linear"` · `"polynomial"` · `"sigmoid"` |  | `"radial"` |  | the support-vector kernel. |
| `cost` | number |  | `1` |  | the support-vector cost. |
| `gamma` | number |  | `0` | ≥ 0 | the kernel gamma; 0 for 1 / the channel count. |
| `x` | string |  | `""` |  | flowDensity: the X channel. |
| `y` | string |  | `""` |  | flowDensity: the Y channel. |
| `side_x` | `"above"` · `"below"` · `"none"` |  | `"above"` |  | flowDensity: the side kept on X. |
| `side_y` | `"above"` · `"below"` · `"none"` |  | `"above"` |  | flowDensity: the side kept on Y. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `classes` | any |  | per class: events in it alone, trained on, predicted in the parent |
| `confusion` | any |  | observed × predicted over the training events, and the error |
| `gate` | any |  | flowDensity's thresholds, count, proportion and hull |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "classify_flow_cytometry_events",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### cluster_flow_cytometry_events

**Cluster flow cytometry events**: _Which clusters do the events of this population form, and how large is each?_

Clusters every event of an FCS file's population by k-means (R stats::kmeans: Hartigan-Wong, Lloyd, Forgy, MacQueen), DBSCAN, HDBSCAN or spectral clustering (scikit-learn, nearest-neighbor affinity, cluster_qr), PhenoGraph (Rphenograph's k-nearest-neighbor Jaccard graph, then R igraph cluster_louvain or cluster_leiden), flowPeaks or SamSPECTRAL (Bioconductor, on the plotted pair), a Gaussian mixture (R mclust Mclust: spherical EII/VII, diagonal EEI/VEI/EVI/VVI or ellipsoidal EEE/VEE/EVE/VVE/EEV/VEV/EVV/VVV covariance, or all of them compared, G and model chosen by BIC), or X-shift (VorteX: angular-distance kNN density gradient, roots merged by a density path and a Mahalanobis threshold), or PARC (a locally and globally pruned kNN Jaccard graph cut by Leiden, too-big clusters re-split, small ones dissolved; PARC 0.40 with leidenalg), or cytofkit's ClusterX (density peaks with automatic peak detection) or DensVM (density peaks of the plotted map, then an SVM on the channels), both on the plotted pair. On the display scale; returns each cluster's events and channel medians, the per-event labels, and the method's own readouts.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Clusters are separable on the chosen channels after the display transform.

**Does not:**
- One file per call. flowPeaks and SamSPECTRAL cluster the plotted pair only (two channels).
- The Gaussian mixture offers all 14 of mclust's covariance models (no noise component, no prior).
- X-shift runs one K per call (VorteX sweeps a K range; call once per K to compare).

**Validated:** against the reference implementation by 13 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `plot_x` | string |  |  |  | channel (PnN or PnS) on the density plot's x axis; empty for no plot. |
| `plot_y` | string |  |  |  | channel on the plot's y axis. |
| `plot_population` | string |  |  |  | the population plotted; empty for all events. |
| `channels` | string |  |  |  | channels to cluster on, comma-separated; empty for every fluorescence channel (flowPeaks and SamSPECTRAL take plot_x and plot_y). |
| `downsample` | `"none"` · `"spade"` · `"random"` |  | `"none"` |  | downsample before clustering: none, spade (density-dependent) or random; the rest take their nearest clustered event’s label. |
| `downsample_percent` | number |  | `10` | 0.01–100 | percent of events kept (SPADE: of those left after exclusion). |
| `downsample_exclude_percent` | number |  | `1` | 0–99 | SPADE exclude_pctile, percent: the sparsest events dropped as noise. |
| `spade_kernel_mult` | number |  | `5` | ≥ 0 | SPADE kernel_mult: density radius in median nearest-neighbor distances. |
| `spade_apprx_mult` | number |  | `1.5` | ≥ 0 | SPADE apprx_mult: events this close share a density count. |
| `spade_med_samples` | number |  | `2000` | ≥ 1 | SPADE med_samples: events sampled for the median nearest-neighbor distance. |
| `cluster_method` | `"kmeans"` · `"dbscan"` · `"hdbscan"` · `"phenograph"` · `"flowpeaks"` · `"samspectral"` · `"spectral"` · `"mclust"` · `"xshift"` · `"parc"` · `"clusterx"` · `"densvm"` |  | `"phenograph"` |  | the clustering method. |
| `seed` | number |  | `42` |  | R set.seed (k-means, PhenoGraph, SamSPECTRAL, mclust subset, ClusterX sample and blocks; PARC has its own). |
| `kmeans_centers` | number |  | `8` | ≥ 1 | k-means centers. |
| `kmeans_algorithm` | `"Hartigan-Wong"` · `"Lloyd"` · `"Forgy"` · `"MacQueen"` |  | `"Hartigan-Wong"` |  | k-means algorithm. |
| `kmeans_nstart` | number |  | `1` | ≥ 1 | k-means random starts (nstart). |
| `kmeans_max_iter` | number |  | `10` | ≥ 1 | k-means iter.max. |
| `dbscan_eps` | number |  | `0.05` | ≥ 0 | DBSCAN radius on the display scale. |
| `dbscan_min_samples` | number |  | `5` | ≥ 1 | DBSCAN core neighbors. |
| `hdbscan_min_cluster_size` | number |  | `50` | ≥ 2 | HDBSCAN min_cluster_size. |
| `hdbscan_min_samples` | number |  |  | ≥ 1 | HDBSCAN min_samples; empty means min_cluster_size. |
| `hdbscan_method` | `"eom"` · `"leaf"` |  | `"eom"` |  | HDBSCAN cluster_selection_method. |
| `hdbscan_allow_single` | boolean |  | `false` |  | HDBSCAN allow_single_cluster. |
| `pheno_k` | number |  | `30` | ≥ 2 | PhenoGraph nearest neighbors. |
| `pheno_community` | `"louvain"` · `"leiden"` |  | `"louvain"` |  | PhenoGraph community search. |
| `pheno_resolution` | number |  | `1` | ≥ 0 | PhenoGraph resolution. |
| `pheno_iterations` | number |  | `2` |  | Leiden n_iterations; negative iterates until stable. |
| `flow_peaks_tol` | number |  | `0.1` | 0–1 | flowPeaks tol. |
| `flow_peaks_h0` | number |  | `1` | ≥ 0 | flowPeaks h0. |
| `flow_peaks_h` | number |  | `1.5` | ≥ 0 | flowPeaks h. |
| `sam_sigma` | number |  | `200` | ≥ 1 | SamSPECTRAL normal.sigma. |
| `sam_separation` | number |  | `0.7` | 0–1 | SamSPECTRAL separation.factor. |
| `sam_m` | number |  | `500` | ≥ 10 | SamSPECTRAL representatives (m). |
| `spectral_clusters` | number |  | `8` | ≥ 2 | spectral clustering n_clusters. |
| `spectral_neighbors` | number |  | `10` | ≥ 2 | spectral clustering n_neighbors (the event itself counted). |
| `mclust_min_g` | number |  | `1` | ≥ 1 | mclust fewest components (G from). |
| `mclust_max_g` | number |  | `9` | ≥ 1 | mclust most components (G to). |
| `mclust_model` | `"all"` · `"EII"` · `"VII"` · `"EEI"` · `"VEI"` · `"EVI"` · `"VVI"` · `"EEE"` · `"VEE"` · `"EVE"` · `"VVE"` · `"EEV"` · `"VEV"` · `"EVV"` · `"VVV"` |  | `"VVI"` |  | mclust covariance model (modelNames): EII, VII spherical; EEI, VEI, EVI, VVI diagonal; EEE, VEE, EVE, VVE, EEV, VEV, EVV, VVV ellipsoidal; 'all' compares them by BIC. |
| `mclust_start` | `"VVV"` · `"EII"` |  | `"VVV"` |  | mclust initial hierarchy: 'VVV' is mclust's default (hcModelName VVV, hcUse SVD), 'EII' the spherical Ward start on the raw channels (hcModelName EII, hcUse VARS). |
| `xshift_k` | number |  | `30` | ≥ 3 | X-shift K (density neighbors). |
| `xshift_nsize` | number |  | `0` | ≥ 0 | X-shift neighbors searched for a denser parent; 0 is automatic. |
| `parc_knn` | number |  | `30` | ≥ 2 | PARC knn. |
| `parc_dist_std_local` | number |  | `3` | ≥ 0 | PARC dist_std_local: keep neighbors under mean + this × std of the row. |
| `parc_jac_std_global` | number |  |  | ≥ 0 | PARC jac_std_global: cut Jaccard under mean − this × std; empty is 'median'. |
| `parc_keep_all_local_dist` | boolean |  | `false` |  | PARC keep_all_local_dist; off is 'auto' (prunes up to 300,000 events). |
| `parc_too_big_factor` | number |  | `0.4` | 0–1 | PARC too_big_factor: a cluster above this share is re-clustered alone. |
| `parc_small_pop` | number |  | `10` | ≥ 1 | PARC small_pop: clusters under this size are dissolved into their neighbors. |
| `parc_jac_weighted` | boolean |  | `true` |  | PARC jac_weighted_edges. |
| `parc_iterations` | number |  | `5` |  | PARC n_iter_leiden; negative iterates until a call gains nothing. |
| `parc_resolution` | number |  | `1` | ≥ 0 | PARC resolution_parameter: 1 is modularity, else Reichardt–Bornholdt. |
| `parc_seed` | number |  | `42` |  | PARC random_seed (Leiden). |
| `clusterx_dc` | number |  |  | ≥ 0 | ClusterX distance cutoff dc on the plotted pair; empty estimates it (1–2% neighbors). |
| `clusterx_gaussian` | boolean |  | `true` |  | ClusterX gaussian: kernel density; off counts the events within dc. |
| `clusterx_alpha` | number |  | `0.001` | 0–1 | ClusterX alpha: significance of the peak outlier tests. |
| `clusterx_halos` | boolean |  | `false` |  | ClusterX detectHalos. |
| `densvm_bandwidth` | number |  |  | ≥ 0 | DensVM bandwidth used when no plateau is found; empty refuses such a run. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `clusters` | any |  | per cluster: events, share of the clustered events, median per channel |
| `labels` | any |  | per event of the file, the 1-based cluster; 0 for unassigned or outside the population |
| `readouts` | any |  | the method's own readouts (tot.withinss, modularity, stability, …) |
| `unassigned` | number |  | events the method left unassigned (noise) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "cluster_flow_cytometry_events",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### cluster_flow_cytometry_flowsom

**Cluster flow cytometry FlowSOM**: _Which cell populations does FlowSOM find in this file, and how large is each?_

FlowSOM on an FCS file's population: a self-organizing map of the chosen channels (fluorescence on the display scale), its nodes joined by their minimum spanning tree, grouped into metaclusters by ConsensusClusterPlus, with per-node marker medians, shares of events and FlowSOM's TestOutliers report. The seed is an input and is returned.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Clusters are separable on the chosen channels after the display transform.

**Does not:**
- One file per call; the map is rebuilt each call (no FlowSOM model reuse across files).

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `seed` | number |  | `42` |  | R set.seed for the map and the metaclustering. |
| `xdim` | number |  | `10` | 2–30 | grid width. |
| `ydim` | number |  | `10` | 2–30 | grid height. |
| `rlen` | number |  | `10` | 1–100 | training passes over the data. |
| `n_clus` | number |  | `10` | ≥ 2 | metaclusters. |
| `channels` | string |  |  |  | channels to build the map on, comma-separated; empty for every fluorescence channel. |
| `standardize` | boolean |  | `false` |  | FlowSOM scale = TRUE: center and divide each channel by its SD first. |
| `outlier_mad` | number |  | `4` | ≥ 0.5 | TestOutliers madAllowed. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `metaclusters` | any |  | per metacluster: share of events |
| `nodes` | any |  | per node: metacluster, share of events, median per map channel |
| `mst` | any |  | the minimum spanning tree: node pairs and normalized weights |
| `outliers` | any |  | per node: events, outliers, distance threshold, maximum distance |
| `seed` | number |  | the seed the run consumed |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "cluster_flow_cytometry_flowsom",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### cluster_flow_cytometry_spade

**Cluster flow cytometry SPADE**: _Which cell populations does SPADE find in this file, and how are they related?_

SPADE on an FCS file's population: density-dependent downsampling (rare cells kept, dense regions thinned), Ward clustering (Rclusterpp) of the kept events cut into k nodes, the nodes' minimum spanning tree (L1 between centers), every event assigned to the node of its nearest clustered event, and per node the event count, share, medians on SPADE's asinh scale and on the linear values, and CVs. On compensated values under asinh(x / cofactor); the seed is an input.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Populations are separable on the chosen channels under asinh(x / cofactor).

**Does not:**
- One file per call; populations over 50,000 events are refused (the density counts every pair).
- The tree is not laid out: node positions are a drawing choice and are not returned.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `plot_x` | string |  |  |  | channel (PnN or PnS) on the density plot's x axis; empty for no plot. |
| `plot_y` | string |  |  |  | channel on the plot's y axis. |
| `plot_population` | string |  |  |  | the population plotted; empty for all events. |
| `channels` | string |  |  |  | channels to build the tree on, comma-separated; empty for every fluorescence channel. |
| `spade_cofactor` | number |  | `5` | ≥ 0.01 | SPADE transform asinh(x / cofactor). |
| `seed` | number |  | `42` |  | R set.seed for the downsample and sample; C srand for the density shuffle. |
| `spade_nodes` | number |  | `200` | ≥ 2 | nodes asked (groups of one event are dropped). |
| `target_percent` | number |  | `10` | 0.01–100 | percent of events left after exclusion that the downsample keeps. |
| `exclude_percent` | number |  | `1` | 0–99 | exclude_pctile, percent: the sparsest events dropped as noise. |
| `kernel_mult` | number |  | `5` | ≥ 0.1 | density radius in median nearest-neighbor distances. |
| `apprx_mult` | number |  | `1.5` | ≥ 0 | events this close share a density count. |
| `med_samples` | number |  | `2000` | ≥ 1 | events sampled for the median nearest-neighbor distance. |
| `desired_samples` | number |  | `50000` | ≥ 2 | a larger downsample is sampled down to this many before clustering. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `nodes` | any |  | per node: events, share, median and CV per channel (asinh scale), linear median |
| `mst` | any |  | the minimum spanning tree: node pairs and L1 distances between centers |
| `labels` | any |  | every population event's node, in event order |
| `kept` | number |  | events the downsample kept |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "cluster_flow_cytometry_spade",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### collect_ebi_job

**Collect EBI job**: _What did this EMBL-EBI job find, or is it still running?_

Read the result of a job that is already at EMBL-EBI, by its job id: a BLAST search, an InterProScan scan, or any alignment, HMMER, PSI-BLAST, Phobius, RADAR or Pratt run. EMBL-EBI keeps a result for some days, so a search submitted earlier, in another session or on its website is read rather than run again. Submits nothing, sends no sequence and needs no email. Turn `wait` off to ask only whether the job has finished.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Does not:**
- Needs the network.
- EMBL-EBI deletes a result after some days, and an expired id reads the same as a mistyped one.

**No scientific claim:** Relays the remote service's own result unchanged; it computes no number of its own, so the service is the authority for what comes back.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `job_id` | string | **yes** |  |  | the EMBL-EBI job id. The tool that submitted it reports it as `jobId`, and the service is read from it. |
| `wait` | boolean |  | `true` |  | keep asking until the job finishes. Off asks once, and an unfinished job comes back with its status and no result. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `status` | string or null |  | what EMBL-EBI says about the job: FINISHED, RUNNING or QUEUED |
| `service` | string or null |  | the service that ran it, as EMBL-EBI names it |
| `query` | string |  | the sequence a BLAST search or an InterProScan scan was run with, as EMBL-EBI kept it |
| `matches` | any |  | the InterProScan matches with their residue spans |
| `jobId` | string or null |  | the job id that was read, which is what a methods section cites |
| `hits` | any |  | every hit, with its HSPs, accession, organism and the links the service sent |
| `hitCount` | number or null |  | how many subjects matched |
| `topHit` | any |  | the best hit by E-value: what a "what is this?" step reads |
| `topExpect` | number or null |  | the best hit's E-value; wire into a $when to branch on significance |
| `topIdentity` | number or null | % | percent identity of the best hit's best HSP |
| `topCoverage` | number or null |  | what fraction of the query the best hit covers, 0–1 |
| `sequences` | string or null |  | the hit subjects as FASTA, ready to wire straight into an alignment or a tree |
| `tabular` | string or null |  | the hits as BLAST's own outfmt 6 table, for download or a downstream parser |
| `provenance` | any |  | the binary, the command line EBI ran, the databases as built, and the search space the E-values are relative to |
| `alignment` | any |  | the aligned sequences (multiple-alignment services) |
| `rows` | any |  | the aligned rows as plain strings, ready to wire into build_tree or a scorer |
| `newick` | string |  | the service's own guide tree, ready for the Phylogenetics tool |
| `identity` | any |  | the percent-identity matrix the service computed |
| `pairwise` | any |  | the pairwise report (needle/water/matcher/stretcher) |
| `local` | any |  | LALIGN’s non-overlapping local alignments, each with its own score, E-value and spans |
| `profileHits` | any |  | the HMMER hits (phmmer, hmmscan) with their domains and inclusion thresholds |
| `topology` | any |  | the Phobius signal-peptide and transmembrane features, with their spans |
| `repeats` | any |  | RADAR’s internal repeat families, each copy with its residue span and its two scores |
| `patterns` | any |  | Pratt’s discovered patterns in PROSITE notation, each with where it matched in every sequence |
| `raw` | string |  | the native text the service returned, for download |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "collect_ebi_job",
  "arguments": {
    "job_id": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### combine_scan_replicates

**Combine scan replicates**: _What is this variant's score across the replicates, and which variants differ from the wild type?_

Combines a deep mutational scan's replicates into one score per variant for the condition, by the restricted maximum likelihood estimator of Rubin et al. 2017: the weights carry the within-replicate and between-replicate variance together, so a variant the replicates disagree about keeps a standard error that says so. Reports the combined score, its standard error, the between-replicate variance and how far from settled the estimate is, a two-sided z against the wild type for every variant, and, where a barcode or synonymous map is given, which components disagree with the element they belong to. Validated against Enrich2 2.0.2's own experiment-level output for the published BRCA1 scan, score, standard error and epsilon alike.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each table is one replicate of the SAME condition, carrying a score and a standard error per variant.
- The replicates differ by a random effect with one variance across variants, which is what the estimator fits.

**Does not:**
- A variant measured in some replicates but not all is dropped rather than combined, and is named in the output.
- The p-values are uncorrected: correcting for multiple testing is the reader's decision and depends on how many hypotheses they are asking about.
- Two replicates estimate the between-replicate variance from a single difference.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `replicates` | string | **yes** |  |  | the replicates' score tables, one after another, separated by a line of three dashes (`---`). Each has a header row, a variant column, a score column and a standard error column. |
| `condition` | string |  | `"condition"` |  | what these replicates are replicates OF, printed with the result. |
| `normalization` | `"wt"` · `"complete"` · `"full"` |  | `"wt"` |  | how the replicates were scored: with the wild type as the reference its combined score is pinned at exactly zero, as the method requires. Values: wt (Against the wild type's own counts), complete (Against the filtered library's total), full (Against the unfiltered total). |
| `wild_type_label` | string |  | `"_wt"` |  | the row that is the wild type. Advanced. |
| `components` | string |  |  |  | optional: the scores of the components (a variant's barcodes, or a codon's synonymous variants) to test against the element they belong to. Advanced. |
| `component_map` | string |  |  |  | two columns: the component, and what it belongs to. Enrich2's own barcode map is this file. Advanced. |
| `minimum_components` | number |  | `4` | ≥ 2 | an element with fewer components than this is not tested at all, because a disagreement among two or three says nothing. Advanced. |
| `map_level` | `"auto"` · `"protein"` · `"nucleotide"` |  | `"auto"` |  | which axis the map is drawn over. A protein map needs labels that name a protein change; a scan counted at the codon level carries several of them per residue, and merging their scores into one cell would be an average nobody asked for, so this says what to do instead of guessing. Values: auto (Whichever the labels carry), protein (Amino acids), nucleotide (Bases). |
| `gap_size` | number |  | `5` | ≥ 0 | an unmeasured position with measured neighbours this close still gets a column on the map, so a short gap reads as a gap rather than as absence. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `scores` | any |  | every shared variant: the combined score, its standard error, the between-replicate variance, epsilon, and the score each replicate gave it |
| `wildTypeComparison` | any |  | every variant against the wild type: z and its uncorrected two-sided p-value; empty when the tables carry no wild type |
| `dropped` | any |  | variants no condition measured in every replicate, which is why they are not in the table above |
| `outliers` | any |  | components that disagree with what they belong to, each with its parent, z and p-value; empty unless a component map was given |
| `map` | object or null |  | the combined scores as a sequence-function map |
| `map.rows` | string[] |  |  |
| `map.cols` | string[] |  |  |
| `map.values` | ((number or null)[])[] |  |  |
| `map.label` | string |  |  |
| `map.title` | string |  |  |
| `level` | string or null |  | whether the map numbers AMINO ACIDS or BASES, after `auto` was resolved against the labels themselves; what a canvas drawing these positions must map through |
| `positions` | any |  | one row per position of the combined map |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "combine_scan_replicates",
  "arguments": {
    "replicates": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_antibodies

**Compare antibodies**: _How do these antibodies' heavy (or light) variable domains differ position by position, and how do their lengths, pI, charge, hydropathy, extinction and CDR charge compare?_

Several antibodies side by side: each record numbered by ANARCI, its heavy or its light variable domains aligned column by column by their numbering (a column is one scheme position, so nothing is re-aligned and an insertion is its own column), the CDR of every column under the chosen definition, how many columns agree, and the same properties read off each V domain: length, mass, isoelectric point, net charge, GRAVY, ε280 and the net charge of its CDRs. The alignment is abnumber's `Chain.align`, graded against it over every chain of ANARCI's PDB benchmark; the properties against Biopython ProtParam.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Columns are scheme positions: two chains share a column exactly when their numbering gives them the same position.
- Properties are of the numbered V domain, not the whole record, so constant regions do not enter the comparison.
- CDR charge sums the side-chain charges of the CDR residues at the pH (Bjellqvist pKs, as ProtParam), with no termini.

**Does not:**
- Heavy and light chains cannot share an alignment; kappa and lambda can, as both number on the light scale.
- A record with no domain of the chosen class is refused by name, as is a domain the scheme leaves un-numbered.
- Sequence-derived: no structure, so no surface patches or paratope.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `antibodies` | string[] |  |  |  | the antibody chains to compare: wire several upstream records here, or list library documents or protein sequences. |
| `include_subject` | boolean |  | `true` |  | also compare the open record. |
| `chain` | `"heavy"` · `"light"` |  | `"light"` |  | which variable domains to align: heavy, or light (kappa and lambda together). Values: light (Light (kappa and lambda)). |
| `definition` | `"imgt"` · `"kabat"` · `"chothia"` · `"north"` |  | `"kabat"` |  | the CDR definition, numbered in its own scheme (North in Chothia's). |
| `pH` | number |  | `7.4` |  | the pH the net charge and the CDR charge are reported at. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rows` | any |  | one gapped row per aligned chain, `{ name, aligned }`, the shape the alignment tools read |
| `positions` | any |  | the scheme position of each column (`82A`) |
| `regions` | any |  | the region of each column under the definition: FR1, CDR1 … FR4 |
| `chains` | any |  | per chain: name, record, chain type, and its V domain's length, molecularWeight (Da), isoelectricPoint, chargeAtPH, gravy, extinction (reduced and cystines) and cdrCharge |
| `mutations` | number |  | columns holding more than one residue (a gap counts as one) |
| `identical` | number |  | columns where every chain holds the same residue |
| `refused` | any |  | records that gave no chain of the class, each with its reason |
| `alignment` | string |  | the alignment as abnumber prints it: rows, identity lines, and the CDRs marked ^ (Vernier °, under Kabat) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_antibodies",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_genomes

**Compare genomes**: _Which stretches and genes do these genomes share, which are inverted or missing, and which genomes are most alike?_

Compare several genomes, plasmids, phages or gene clusters end to end (synteny): the stretches every pair shares with their identity, which of them are inverted or moved, the gene families the genomes have in common, the genes and regions only one has, and an order that puts alike genomes next to each other. Links are minimap2 alignments and genes are compared as proteins. For one pair base by base use `dot_plot` or `align_sequences`; for a tree use `build_tree`.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each record is one replicon or cluster; the contigs of a draft are compared as separate genomes.
- Genes are read from the records' CDS features under one genetic code.

**Does not:**
- A link is an alignment, not proof of common descent.
- Two genes are linked by whole-protein identity, so a shared domain in otherwise different proteins is missed.
- Genomes with thousands of genes are compared as DNA only.
- A stretch across the origin of a circular record is joined back into one link, which then ends before it starts; a record marked linear is compared as written, so such a stretch stays two links.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `genomes` | string[] |  |  |  | the records to compare: wire several upstream records here, or list library document names or ids. Leave unset to use the open record and every DNA record of the project. |
| `divergence` | `"asm5"` · `"asm10"` · `"asm20"` · `"map-ont"` |  | `"asm20"` |  | how unlike the genomes are, which sets how the aligner seeds and scores: nearly identical is strains around 0.1% apart (minimap2 asm5); close is around 1% apart (minimap2 asm10); related is several percent apart (minimap2 asm20); distant is around 10% apart (minimap2's default mode, map-ont). Values: asm5 (Nearly identical), asm10 (Close), asm20 (Related), map-ont (Distant). |
| `min_length` | number |  | `200` | 0–100000 | shared stretches shorter than this in either genome are left out. In bp. |
| `min_identity` | number |  | `0` | 0–100 | shared stretches less identical than this are left out. In %. |
| `compare_genes` | boolean |  | `true` |  | compare the coding genes as proteins and group them into families. |
| `gene_identity` | number |  | `30` | 5–100 | protein identity from which two genes are the same family. In %. Only when compare_genes is true. |
| `genetic_code` | `1` · `2` · `3` · `4` · `5` · `6` · `9` · `10` · `11` · `12` · `13` · `14` · `15` · `16` · `21` · `22` · `23` · `24` · `25` · `26` · `27` · `28` · `29` · `30` · `31` · `32` · `33` |  | `11` |  | NCBI genetic code the genes are read with: 11 for bacteria, phages and plastids, 1 for nuclear genes. Values: 1 (1 · Standard), 2 (2 · Vertebrate Mitochondrial), 3 (3 · Yeast Mitochondrial), 4 (4 · Mold Mitochondrial, Protozoan Mitochondrial, Coelenterate Mitochondrial, Mycoplasma, Spiroplasma), 5 (5 · Invertebrate Mitochondrial), 6 (6 · Ciliate Nuclear, Dasycladacean Nuclear, Hexamita Nuclear), 9 (9 · Echinoderm Mitochondrial, Flatworm Mitochondrial), 10 (10 · Euplotid Nuclear), 11 (11 · Bacterial, Archaeal and Plant Plastid), 12 (12 · Alternative Yeast Nuclear), 13 (13 · Ascidian Mitochondrial), 14 (14 · Alternative Flatworm Mitochondrial), 15 (15 · Blepharisma Macronuclear), 16 (16 · Chlorophycean Mitochondrial), 21 (21 · Trematode Mitochondrial), 22 (22 · Scenedesmus obliquus Mitochondrial), 23 (23 · Thraustochytrium Mitochondrial), 24 (24 · Rhabdopleuridae Mitochondrial), 25 (25 · Candidate Division SR1 and Gracilibacteria), 26 (26 · Pachysolen tannophilus Nuclear), 27 (27 · Karyorelict Nuclear), 28 (28 · Condylostoma Nuclear), 29 (29 · Mesodinium Nuclear), 30 (30 · Peritrich Nuclear), 31 (31 · Blastocrithidia Nuclear), 32 (32 · Balanophoraceae Plastid), 33 (33 · Cephalodiscidae Mitochondrial). Only when compare_genes is true. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `links` | any |  | one row per shared stretch: the two genomes by index, start and end in each (0-based, end exclusive), whether it is inverted, matches, columns, identity, and its blocks between long insertions |
| `pairs` | any |  | one row per pair of genomes: identity, percent of each covered, links, inversions and shared genes |
| `families` | any |  | one row per gene family: its name, its members as [genome, gene] and how many genomes have it |
| `genomes` | any |  | one row per genome: length, topology, GC, genes, the genes only it has and the stretches only it has |
| `coreFamilies` | number |  | gene families found in every genome |
| `inversions` | number |  | shared stretches that run the other way round |
| `order` | any |  | genome indexes ordered so that genomes sharing the most sit together |
| `linksTsv` | string |  | the links as a table, 1-based inclusive |
| `genesTsv` | string |  | every gene with its family |
| `pairsTsv` | string |  | the pairs as a table |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, cautions and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_genomes",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_interfaces

**Compare interfaces**: _Does this model complex put its chains together the way the native complex does, interface by interface, and how good is it by the CAPRI criteria?_

Score how closely a model complex reproduces the interfaces of a native (reference) complex, by DockQ v2: for every native chain pair in contact, the fraction of native residue contacts the model keeps (fnat), the fraction of its contacts that are not native (fnonnat), F1, the interface backbone RMSD (iRMSD), the ligand backbone RMSD after superposing the receptor (LRMSD), clashes, and DockQ in [0, 1] with its CAPRI-equivalent class (incorrect, acceptable, medium, high); identical chains are mapped by trying every assignment and keeping the best total. With small_molecule on, HETATM groups (ligands, cofactors) become chains of their own and each protein–ligand pair is scored by its symmetry-corrected ligand RMSD. Answers whether two complexes are bound the same way.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Model and native residues are paired by a global sequence alignment per chain pair; only identical aligned residues are compared, so the two must be the same proteins (or differ only where mismatches are allowed).
- Heavy atoms from ATOM records; hydrogens are dropped, HETATM records (ligands, waters, modified residues written as HETATM) are left out unless small_molecule is on; the highest-occupancy alternate location is used.
- With small_molecule on, a ligand pairs only with a ligand of the same residue name, and its pose is compared after superposing the backbone of the receptor residues within 10 Å of the native ligand; symmetric atoms may swap (every bond-graph isomorphism is tried).
- Interfaces are defined on the native: a native chain pair with no residue contact under 5 Å (4 Å for peptides) is not scored.
- Chains count as the same protein only when their aligned sequences have no more mismatches than allowed; among those, every mapping is tried and the highest summed DockQ kept.

**Does not:**
- Small-molecule mode reads ligand chains from PDBx/mmCIF (label_asym_id); in a PDB file a HETATM group shares its protein's chain id and takes that chain over, as in DockQ itself.
- A ligand interface's DockQ lies between 1/3 and 2/3 by construction (no contacts or interface RMSD exist for it), so it carries no CAPRI class: read its LRMSD.
- The receptor of each interface is the longer native chain; for two chains of equal length it is the second.
- DockQ reports quality of an interface, not of the chains' internal folds: compare chains with align_structures for that.
- Superposition is computed in double precision on the file's single-precision coordinates, so RMSDs agree with DockQ itself to about 1e-4 Å.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `model_structure` | string | **yes** |  |  | the model complex, as PDB or PDBx/mmCIF text. |
| `native_structure` | string | **yes** |  |  | the native (reference) complex, as PDB or PDBx/mmCIF text; its interfaces are the ones scored. |
| `model_label` | string |  |  |  | a name for the model in the result (a file name or accession). Advanced. |
| `native_label` | string |  |  |  | a name for the native in the result (a file name or accession). Advanced. |
| `mapping` | string |  |  |  | restrict the chain mapping as DockQ's --mapping MODELCHAINS:NATIVECHAINS: AB:BA fixes it, :ABC scores only native chains A, B and C, AB*:BA* fixes the first two and searches the rest. Advanced. |
| `capri_peptide` | boolean |  | `false` |  | CAPRI peptide criteria: contacts at 4 Å and the interface at 8 Å between CB atoms (for peptide-protein complexes). |
| `no_align` | boolean |  | `false` |  | pair model and native residues by residue number instead of by sequence alignment. Advanced. |
| `allowed_mismatches` | number |  | `0` | ≥ 0 | aligned positions two chains may differ at and still count as the same protein (mutants, constructs). Advanced. |
| `small_molecule` | boolean |  | `false` |  | score small-molecule ligands too: each HETATM group becomes a chain and each protein–ligand pair is scored by ligand RMSD (PDBx/mmCIF input). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `globalDockq` | number or null |  | DockQ averaged over the native interfaces under the best chain mapping |
| `totalDockq` | number or null |  | DockQ summed over the native interfaces: the score the mapping search maximises |
| `mapping` | any |  | native chain → model chain pairs of the best mapping |
| `interfaces` | any |  | per native interface: native and model chains, DockQ, class, fnat (kept/native contacts), fnonnat (non-native/model contacts), F1, iRMSD, LRMSD, clashes, receptor/ligand roles and each side's interface residues |
| `ligands` | any |  | per protein–ligand interface (small-molecule mode): native and model chains, ligand residue name, symmetry-corrected LRMSD, DockQ, the best atom matching, atoms compared, isomorphisms tried and the receptor residues superposed |
| `combinations` | number or null |  | how many chain mappings were scored |
| `nearIdentical` | any |  | chain pairs that differ at under ten aligned positions (candidates for allowed mismatches) |
| `explanation` | any |  | the derivation chain: conclusion, interpretation per interface, caveats earned by this run and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_interfaces",
  "arguments": {
    "model_structure": "<string>",
    "native_structure": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_metabolite_groups

**Compare metabolite groups**: _Which ions differ between these groups of samples, and do the samples separate at all?_

Compare groups of samples in a metabolite feature table: presence filter, normalization for dilution, imputation, log transform, a test on every ion with false-discovery control, principal components, and PLS-DA with cross-validated Q², a permutation p-value and each ion's importance.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- Samples are independent, one per biological replicate.
- Most ions do not change between samples, which is what quotient normalization rests on.

**Does not:**
- No covariates, pairing, batch or run-order correction.
- PLS-DA is run for two groups only.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | tab-separated: one ion per line, one column per sample; the table find_metabolite_features returns, or any other. |
| `groups` | string[] | **yes** |  |  | each sample's group, in the order of the table's sample columns; an empty one leaves that sample (a blank, a pooled control) out. |
| `min_snr` | number |  | `2` | ≥ 0 | set aside ions whose peak stands less than this many times above the signal beside it; an ion with no `snr` value is kept. |
| `min_shape` | number |  | `0.5` | 0–1 | set aside ions whose peak fits a Gaussian worse than this R²; an ion with no `gaussian` value is kept. |
| `min_presence` | number |  | `80` | 0–100 | keep an ion measured in this share of the samples of at least one group. In %. |
| `normalise` | `"pqn"` · `"median"` · `"sum"` · `"none"` |  | `"pqn"` |  | how samples are made comparable when some were more concentrated than others. Values: pqn (Probabilistic quotient), sum (Total signal). |
| `impute_divisor` | number |  | `2` | ≥ 1 | a missing value becomes the ion's smallest measured value divided by this. |
| `log2` | boolean |  | `true` |  | test and project logarithms, so a doubling counts the same at any intensity. |
| `test` | `"auto"` · `"welch"` · `"student"` · `"wilcoxon"` · `"anova"` · `"kruskal"` |  | `"auto"` |  | the test run on every ion. Values: auto (Welch for two groups, ANOVA for more), welch (Welch t-test), student (Student t-test), wilcoxon (Wilcoxon rank-sum), kruskal (Kruskal-Wallis). |
| `q_threshold` | number |  | `0.05` | 0–1 | ions with a q-value at or below this count as different. |
| `scaling` | `"pareto"` · `"auto"` · `"center"` |  | `"pareto"` |  | weight of each ion in the principal components. Values: auto (Equal weight), center (None). |
| `components` | number |  | `2` | 1–5 | components in the PLS-DA model. |
| `permutations` | number |  | `100` | 0–2000 | label shufflings behind the PLS-DA p-value; 0 skips it. |
| `seed` | number |  | `1` |  | fixes the shufflings, so the p-value is the same on every run. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ions` | any |  | every tested ion: mean per group, log2 fold change, statistic, p, q and PLS-DA importance |
| `significant` | number |  | ions at or below the false-discovery rate |
| `q2` | number or null |  | PLS-DA's cross-validated Q²; null without a two-group model |
| `scores_plot` | object or null |  | samples on the first two principal components, one series per group |
| `scores_plot.x` | number[] |  |  |
| `scores_plot.series` | object[] |  |  |
| `scores_plot.series[].name` | string |  |  |
| `scores_plot.series[].y` | (number or null)[] |  |  |
| `scores_plot.xLabel` | string |  |  |
| `scores_plot.yLabel` | string |  |  |
| `scores_plot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `scores_plot.title` | string |  |  |
| `scores_plot.rules` | object[] |  |  |
| `scores_plot.rules[].y` | number |  |  |
| `scores_plot.rules[].label` | string |  |  |
| `scores_plot.xScale` | `"linear"` · `"log"` |  |  |
| `scores_plot.xRules` | object[] |  |  |
| `scores_plot.xRules[].x` | number |  |  |
| `scores_plot.xRules[].label` | string |  |  |
| `scores_plot.xRules[].name` | string |  |  |
| `scores_plot.points` | object[] |  |  |
| `scores_plot.points[].name` | string |  |  |
| `scores_plot.points[].x` | number[] |  |  |
| `scores_plot.points[].y` | number[] |  |  |
| `scores_plot.points[].excluded` | boolean[] |  |  |
| `scores_plot.points[].flagged` | boolean[] |  |  |
| `scores_plot.points[].low` | (number or null)[] |  |  |
| `scores_plot.points[].high` | (number or null)[] |  |  |
| `scores_plot.points[].places` | string[] |  |  |
| `scores_plot.bands` | object[] |  |  |
| `scores_plot.bands[].name` | string |  |  |
| `scores_plot.bands[].low` | (number or null)[] |  |  |
| `scores_plot.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_metabolite_groups",
  "arguments": {
    "table": "<string>",
    "groups": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_microscopy_images

**Compare microscopy images**: _How do nucleus count, protein location and spots change from image to image?_

Measure several fluorescence images with the same settings and put them side by side, one row per image: nucleus count and density, size, brightness, nucleus-to-cytoplasm ratio, spots per cell and stain overlap. For a dose series, a time course, or treated against control fields.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Nuclei are brighter than their surroundings in the nucleus channel, and roughly round.
- Gray levels are proportional to the light the camera recorded: an image whose contrast was adjusted before saving no longer is.
- Each cell has one nucleus.
- Every image was taken with the same exposure, or its brightness readings do not compare.

**Does not:**
- Two-dimensional: a z-stack is flattened or read one plane at a time. analyze_microscopy_volume measures one in 3-D.
- One time point at a time. track_microscopy_movie follows the cells of a time-lapse.
- Nuclei need a fluorescent stain: brightfield, histology and unstained cells are not segmented.
- JPEG is refused, because it does not keep brightness. CZI compressed as JPEG or LZW, and ND2 saved before NIS-Elements 4, are refused.
- No test between images: cells of one field are not independent repeats.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `images` | string[] |  | `[]` |  | the project’s images, by name or id, in the order to show them; a file that holds several gives all of them, `name#3` its third; empty takes every image in the project. |
| `doses` | string |  | `""` |  | what each image was given, one number per image in the order of the images, such as `0, 1.95, 7.81`; fills `dose_table`, which fit_dose_response fits. |
| `dose_unit` | string |  | `""` |  | the unit of the doses, such as nM. |
| `dose_reading` | `"ratio"` · `"spotsPerCell"` · `"nuclei"` · `"nucleusArea"` |  | `"ratio"` |  | which reading of each image goes against its dose. Values: ratio (Nucleus over cytoplasm), nucleusArea (Nucleus area (px)). |
| `settings` | object |  |  |  | settings of analyze_microscopy_image by the names they have there, such as {"threshold": "li", "min_area": 80}; what is left out keeps its default. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `images` | any |  | one row per image: counts and medians over its objects |
| `table` | string |  | every object of every image as CSV, the image named in the first column |
| `dose_table` | string |  | the chosen reading of every image against its dose, one row per image; empty unless `doses` is given |
| `chart` | object or null |  | nucleus-to-cytoplasm ratio and spots per cell, image by image in the order given |
| `chart.x` | number[] |  |  |
| `chart.series` | object[] |  |  |
| `chart.series[].name` | string |  |  |
| `chart.series[].y` | (number or null)[] |  |  |
| `chart.xLabel` | string |  |  |
| `chart.yLabel` | string |  |  |
| `chart.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `chart.title` | string |  |  |
| `chart.rules` | object[] |  |  |
| `chart.rules[].y` | number |  |  |
| `chart.rules[].label` | string |  |  |
| `chart.xScale` | `"linear"` · `"log"` |  |  |
| `chart.xRules` | object[] |  |  |
| `chart.xRules[].x` | number |  |  |
| `chart.xRules[].label` | string |  |  |
| `chart.xRules[].name` | string |  |  |
| `chart.points` | object[] |  |  |
| `chart.points[].name` | string |  |  |
| `chart.points[].x` | number[] |  |  |
| `chart.points[].y` | number[] |  |  |
| `chart.points[].excluded` | boolean[] |  |  |
| `chart.points[].flagged` | boolean[] |  |  |
| `chart.points[].low` | (number or null)[] |  |  |
| `chart.points[].high` | (number or null)[] |  |  |
| `chart.points[].places` | string[] |  |  |
| `chart.bands` | object[] |  |  |
| `chart.bands[].name` | string |  |  |
| `chart.bands[].low` | (number or null)[] |  |  |
| `chart.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_microscopy_images",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_strain_profiles

**Compare strain profiles**: _How many loci separate these strains, and which strain is each one closest to?_

Compare bacterial strains by their allelic profiles: the number of loci at which each pair differs, the minimum spanning tree between them (MSTreeV2, or the classic MSTree), and the clusters they form at each of a list of thresholds (the cluster address, single linkage). Reads a tab-separated table of strains by loci, as chewBBACA, PubMLST and EnteroBase write them, or call_cgmlst_alleles' own profiles_table. chewBBACA's non-allele classes are read as missing data and its new alleles by number. Validated against GrapeTree 3.0.0 and chewieSnake 5.0.1.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Every profile was called against the same scheme, so equal numbers mean the same allele.

**Does not:**
- A minimum spanning tree shows the closest links, not a dated ancestry, and equally short trees can exist.
- Clusters are given at every threshold asked for, and none is called an outbreak: how few differences mean one depends on the species and the scheme.
- Cluster numbers follow the order of the strains in this run and cannot be compared with another run's.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `profiles` | string |  |  |  | allelic profiles, tab-separated: a header naming the loci, then one row per strain. 0, N and - are missing. |
| `method` | `"MSTreeV2"` · `"MSTree"` |  | `"MSTreeV2"` |  | MSTreeV2 uses directional distances that tolerate missing loci; MSTree is the classic minimum spanning tree. |
| `tie_break` | `"eBurst"` · `"harmonic"` |  | `"eBurst"` |  | which strain is taken as the founder when distances tie: the one with most near neighbours (eBurst), or the most central (harmonic). Only when method is MSTree. |
| `missing` | `"pair_delete"` · `"complete_delete"` · `"as_allele"` · `"absolute_distance"` |  | `"pair_delete"` |  | what a missing locus does to a distance. Values: pair_delete (Skip per pair, scaled), complete_delete (Drop the locus), as_allele (Count as an allele), absolute_distance (Skip per pair, unscaled). |
| `thresholds` | string |  | `"1,5,10,20,50,100,200,1000"` |  | the numbers of differing loci at which strains are grouped by single linkage, separated by commas; together a strain's clusters are its cluster address. |
| `records` | object[] |  |  |  | profiles as records, one per strain: wire several `profile_record` outputs of call_cgmlst_alleles. They join the table when both are given. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `distances` | any |  | strains, the matrix of allelic distances, and the loci each pair shares |
| `edges` | any |  | the tree's branches: from, to, and the loci that differ |
| `distance_matrix` | object or null |  | the allelic distances as a labelled matrix, ready to draw |
| `distance_matrix.rows` | string[] |  |  |
| `distance_matrix.cols` | string[] |  |  |
| `distance_matrix.values` | ((number or null)[])[] |  |  |
| `distance_matrix.label` | string |  |  |
| `distance_matrix.title` | string |  |  |
| `addresses` | any |  | one row per strain: its cluster at each threshold (the cluster address) |
| `cluster_counts` | any |  | how many clusters each threshold gives |
| `newick` | string or null |  | the tree in Newick, branch lengths in loci |
| `groups` | any |  | strains with identical profiles, one list per node of the tree |
| `summary` | any |  | strains, distinct profiles, loci compared, the closest pair and the longest branch |
| `reading` | string |  | one line: strains, distinct profiles and the closest pair |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_strain_profiles",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compare_targets

**Compare targets**: _Of these genes, which is further along as a drug target, and on whose evidence?_

Several human genes side by side as drug targets, under one rubric: each target placed on the three readiness ladders (structure and pocket, chemical matter, clinical precedence), every band a criterion its own authority publishes, plus the evidence each section returned for each gene and where two authorities answered the same question differently. Groups the targets by the band each reached and never orders them, because no authority publishes a weight for trading one ladder against another. Says which band is a floor rather than a finding, because the authority that decides the bands above it did not answer.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Assumes:**
- Each gene is a human gene HGNC names: its approved symbol, or a previous symbol or alias HGNC resolves to exactly one gene.
- A band means what the authority that published its criterion says it means; the comparison places targets on those bands and does not re-cut them.

**Does not:**
- No overall ranking, and there cannot be one: ordering targets by a single number would be the composite score the dossier refuses, under another name.
- Needs the network: one dossier per gene, so the comparison is as current as the authorities are. A gene asked twice within the hour is served from the same cache and asks nobody again.
- A ladder on which every target sits in the same band is reported as separating nothing, rather than as agreement.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `symbols` | string[] | **yes** |  |  | the genes to compare, as HGNC symbols (PCSK9), previous symbols or aliases. Two at least, six at most: each one is a full dossier of about twenty requests. |
| `figures` | boolean |  | `false` |  | draw the section grid, records per gene per section in one ramp. Off by default because every door that can draw sends the picture as well as its numbers, and the grid's numbers are already in `sections`. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | string |  | the reading, written from this comparison: which ladders separate these targets and how, which bands are floors, and where authorities disagree. Generated from the run, so a set of targets that differ in nothing says so |
| `ladders` | any |  | per ladder, the targets grouped by the band each reached, highest first; each band nobody reached is left out; each target whose band is a floor named with the authority that was silent; and whether the ladder separates these targets at all |
| `sections` | any |  | per section, how many records each target returned, the sections the targets differ on most first. This is the evidence under the bands, and the grid figure is drawn from these same numbers |
| `targets` | any |  | each target as it was placed: HGNC id, how many of the ten sections carry evidence, the band it reached on each ladder with the record that put it there, its gnomAD loss-of-function constraint where gnomAD answered, every place its own authorities disagree, and the date it was retrieved |
| `sectionGrid` | object or null |  | records per gene per section, one unit across every cell. Drawn only when `figures` is on, and only for two or more targets |
| `sectionGrid.rows` | string[] |  |  |
| `sectionGrid.cols` | string[] |  |  |
| `sectionGrid.values` | ((number or null)[])[] |  |  |
| `sectionGrid.label` | string |  |  |
| `sectionGrid.title` | string |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_targets",
  "arguments": {
    "symbols": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### compile_target_dossier

**Compile target dossier**: _Is this gene worth pursuing as a drug target, and on whose evidence?_

A sourced brief on one human gene as a drug target: disease association (Open Targets, GWAS Catalog), loss-of-function tolerance (gnomAD LOEUF and pLI, ClinGen validity and dosage), expression (GTEx, Human Protein Atlas), structure (RCSB PDB entries and investigated ligands, AlphaFold pLDDT), binders and potency (ChEMBL pChEMBL, BindingDB, and PubChem's vendors for the most potent binder), drugs and FDA labels, interactions and pathways (STRING, Reactome), mouse models (Alliance of Genome Resources), papers deduplicated with retraction status, and every terminated, withdrawn or suspended trial of the target's drugs with ClinicalTrials.gov's stated reason. Each number is the authority's own, with its version; nothing is combined into a score. Says which sections are empty, what was asked and in which identifier, and which source did not answer.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Assumes:**
- The gene is a human gene HGNC names: its approved symbol, or a previous symbol or alias HGNC resolves to exactly one gene.
- Each authority's published metric means what that authority says it means; the dossier reports it and does not re-cut it.

**Does not:**
- Needs the network: every section is a query to a public authority, so the brief is as current as they are and can differ between runs.
- No composite score: the headline counts the sections that carry evidence.
- Stopped trials are found through the drugs Open Targets lists for the target (its first 20); a reason is the registry's free text, never classified.
- PDB entries are matched by exact UniProt accession, and a ligand is counted only where RCSB annotates it as the molecule under investigation; purchasability is PubChem's Chemical Vendors list for the most potent ChEMBL binder, not ZINC; PheWeb and CELLxGENE cell types are not asked.
- Not a diagnosis: nothing here is about a patient.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `symbol` | string | **yes** |  |  | the gene, as its HGNC symbol (PCSK9), a previous symbol (C1orf112) or an alias. |
| `detail` | `"brief"` · `"full"` · `"artifact"` |  | `"brief"` |  | brief: each request is named by authority, query, identifier system and counts, which is enough to re-ask it; full: also the exact URLs each request read and the two figures, drawn by every door that can draw; artifact: the brief as written text with, per section, the authority that answered, its release, the retrieval date and its license, and any source whose terms withhold redistribution named with its readouts left out, which is what a document handed to someone else must carry. Brief keeps an assistant's answer under the size a client spills to a file. Values: brief (Brief · every request without its URL), full (Full · every request with its URL), artifact (Artifact · the written brief, with its terms per section). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `conclusion` | string |  | how many of the ten sections carry evidence |
| `nextEvidence` | any |  | what would change the assessment: each empty or one-record section, what was asked for it, each source that did not answer, and each that throttled the run, which leaves a section incomplete rather than empty |
| `brief` | string |  | the written brief with its attribution per section, when `detail` is artifact: what a document handed to someone else must carry. Empty in the other modes, which answer with the run rather than the document |
| `subject` | any |  | the gene as HGNC resolved it: symbol, HGNC id, Ensembl gene id, UniProt accession, and the term asked if it was not the approved symbol |
| `sections` | any |  | every section in the order it is asked: each request with its id system and count, each readout with its authority and version, each source not asked with why, and each request that was throttled, which leaves a section incomplete rather than empty. The per-section weight a reader wants (records, how many authorities answered of how many asked) is read off these rows and is not sent a second time |
| `retrievedAt` | string |  | the date every authority was asked |
| `readiness` | any |  | the three ladders (structure, chemical matter, clinical precedence): for each, every band with the published criterion that defines it and who published it, which band this target reached, and the record that put it there. A ladder nothing answered says which authority was asked and in which identifier, rather than reporting a band |
| `crossChecks` | any |  | where two authorities answered the same question differently in this run, or one scored the target and the other did not: each with both sides named. Computed from the run, so a target whose authorities agree gets an empty list rather than a reassuring sentence |
| `clinicalLadder` | object or null |  | how many of the drugs Open Targets lists against this target stopped at each clinical phase. Drawn in `full` only. Empty for a target it lists no drug for, never a chart of zeros |
| `clinicalLadder.x` | number[] |  |  |
| `clinicalLadder.series` | object[] |  |  |
| `clinicalLadder.series[].name` | string |  |  |
| `clinicalLadder.series[].y` | (number or null)[] |  |  |
| `clinicalLadder.xLabel` | string |  |  |
| `clinicalLadder.yLabel` | string |  |  |
| `clinicalLadder.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `clinicalLadder.title` | string |  |  |
| `clinicalLadder.rules` | object[] |  |  |
| `clinicalLadder.rules[].y` | number |  |  |
| `clinicalLadder.rules[].label` | string |  |  |
| `clinicalLadder.xScale` | `"linear"` · `"log"` |  |  |
| `clinicalLadder.xRules` | object[] |  |  |
| `clinicalLadder.xRules[].x` | number |  |  |
| `clinicalLadder.xRules[].label` | string |  |  |
| `clinicalLadder.xRules[].name` | string |  |  |
| `clinicalLadder.points` | object[] |  |  |
| `clinicalLadder.points[].name` | string |  |  |
| `clinicalLadder.points[].x` | number[] |  |  |
| `clinicalLadder.points[].y` | number[] |  |  |
| `clinicalLadder.points[].excluded` | boolean[] |  |  |
| `clinicalLadder.points[].flagged` | boolean[] |  |  |
| `clinicalLadder.points[].low` | (number or null)[] |  |  |
| `clinicalLadder.points[].high` | (number or null)[] |  |  |
| `clinicalLadder.points[].places` | string[] |  |  |
| `clinicalLadder.bands` | object[] |  |  |
| `clinicalLadder.bands[].name` | string |  |  |
| `clinicalLadder.bands[].low` | (number or null)[] |  |  |
| `clinicalLadder.bands[].high` | (number or null)[] |  |  |
| `stoppedProgrammes` | object or null |  | every terminated, withdrawn or suspended registration on this target's drugs, by the phase the study was in and the registry's own status. Drawn in `full` only. The reason a study stopped is free text with no controlled vocabulary, so only whether the registry states one is counted |
| `stoppedProgrammes.x` | number[] |  |  |
| `stoppedProgrammes.series` | object[] |  |  |
| `stoppedProgrammes.series[].name` | string |  |  |
| `stoppedProgrammes.series[].y` | (number or null)[] |  |  |
| `stoppedProgrammes.xLabel` | string |  |  |
| `stoppedProgrammes.yLabel` | string |  |  |
| `stoppedProgrammes.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `stoppedProgrammes.title` | string |  |  |
| `stoppedProgrammes.rules` | object[] |  |  |
| `stoppedProgrammes.rules[].y` | number |  |  |
| `stoppedProgrammes.rules[].label` | string |  |  |
| `stoppedProgrammes.xScale` | `"linear"` · `"log"` |  |  |
| `stoppedProgrammes.xRules` | object[] |  |  |
| `stoppedProgrammes.xRules[].x` | number |  |  |
| `stoppedProgrammes.xRules[].label` | string |  |  |
| `stoppedProgrammes.xRules[].name` | string |  |  |
| `stoppedProgrammes.points` | object[] |  |  |
| `stoppedProgrammes.points[].name` | string |  |  |
| `stoppedProgrammes.points[].x` | number[] |  |  |
| `stoppedProgrammes.points[].y` | number[] |  |  |
| `stoppedProgrammes.points[].excluded` | boolean[] |  |  |
| `stoppedProgrammes.points[].flagged` | boolean[] |  |  |
| `stoppedProgrammes.points[].low` | (number or null)[] |  |  |
| `stoppedProgrammes.points[].high` | (number or null)[] |  |  |
| `stoppedProgrammes.points[].places` | string[] |  |  |
| `stoppedProgrammes.bands` | object[] |  |  |
| `stoppedProgrammes.bands[].name` | string |  |  |
| `stoppedProgrammes.bands[].low` | (number or null)[] |  |  |
| `stoppedProgrammes.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compile_target_dossier",
  "arguments": {
    "symbol": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### correct_flow_cytometry_batches_cycombine

**Correct flow cytometry batches cyCombine**: _Where must each cell move so that the batches agree within every group of similar cells, without a control sample?_

cyCombine batch correction without controls: every value on asinh(x / cofactor) (counts rounded up first), each batch scaled on its own, a kohonen self-organizing map grouping the scaled cells, then parametric ComBat inside each map node on the unscaled values with batch as the only factor (optionally onto one reference batch), each result capped to the node's range and taken back by sinh. A sample sheet names each file's batch. Per node the cells per batch and what ComBat did there; per channel and batch the median before and after.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Every batch holds the same cell populations in similar proportions; a population found in one batch only is pulled toward the others.
- Within one map node a batch effect is a shift and a scaling of each channel, as ComBat models it.

**Does not:**
- The corrected files are written to the project from the panel only; this door returns the node summary and the medians.
- No covariates or anchors, no non-parametric ComBat and no other clustering than the kohonen map.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `samples` | string |  | `""` |  | the FCS files, by name or id, comma-separated; empty for every FCS file in the project (each must be named in the sample sheet). |
| `sample_sheet` | string | **yes** |  |  | a CSV in the project whose first column, headed sample, names each FCS file, with a batch column. |
| `batch_column` | string |  | `"batch"` |  | the sample sheet's column naming each file's batch. |
| `channels` | string |  | `""` |  | the channels to correct, comma-separated PnN; empty for every channel but scatter, time and event length. |
| `asinh_cofactor` | number |  | `5` | ≥ 0.01 | the asinh cofactor (5 for mass cytometry). |
| `derand` | boolean |  | `true` |  | round counts up (ceiling) before the transform. |
| `som_width` | number |  | `8` | 2–30 | SOM map width (xdim). |
| `som_height` | number |  | `8` | 2–30 | SOM map height (ydim). |
| `epochs` | number |  | `10` | 1–100 | kohonen rlen: passes over the data. |
| `kohonen_seed` | number |  | `473` | ≥ 0 | R's set.seed before the map. |
| `ref_batch` | string |  | `""` |  | ComBat ref.batch: a batch left as it is, the others moved onto it; empty for none. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `nodes` | any |  | per map node, the cells per batch and whether ComBat corrected it (location and scale, location only, or left as it is) |
| `medians` | any |  | per channel and batch, the median before and after (asinh scale) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "correct_flow_cytometry_batches_cycombine",
  "arguments": {
    "sample_sheet": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### correct_metabolite_drift

**Correct metabolite drift**: _How much of the variation in this table is the instrument, and what is left without it?_

Remove instrument drift and batch differences from a metabolite feature table, using the pooled control samples measured between the others: a smooth curve through the controls over the run order in each batch, then one level for all batches. Ions the controls cannot repeat are left out. Its `table` and `groups` are what compare_metabolite_groups reads.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The controls are one pooled sample, measured again and again across every batch.
- Drift is smooth over the run order within a batch.

**Does not:**
- Every batch needs at least four controls, and an ion must be detected in four of them.
- Samples before the first control or after the last are corrected by the nearest one, and named.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | tab-separated: one ion per line, one column per sample. |
| `groups` | string[] | **yes** |  |  | each sample's group in the order of the table's sample columns, the pooled controls sharing one name. |
| `control_group` | string |  | `"QC"` |  | the group that names the pooled controls. |
| `batches` | string[] |  |  |  | each sample's batch, in the same order; empty means all in one. |
| `order` | number[] |  |  |  | each sample's place in the run order; empty means the order of the columns. |
| `max_rsd` | number |  | `25` | ≥ 0 | leave out ions whose relative standard deviation over the controls is above this after correction. In %. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | string |  | the corrected feature table, without the ions that do not repeat |
| `groups` | any |  | each sample's group, passed on for compare_metabolite_groups, the controls' left empty so that they are not compared |
| `peaks` | any |  | every corrected ion: relative standard deviation over the controls before and after, and whether it was kept |
| `count` | number |  | ions kept |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "correct_metabolite_drift",
  "arguments": {
    "table": "<string>",
    "groups": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### define_clones

**Define clones**: _Which of these rearrangements descend from the same original V(D)J recombination, and at what distance was that decided?_

Group rearrangements into clones: same V gene, same J gene, same junction length, then clustered by junction distance under single, average or complete linkage. The threshold can be read off the repertoire itself: the distance from each rearrangement to its nearest neighbor is bimodal, and the valley between the two modes is where clonal relatives stop. Validated against Change-O 1.3.5 (partition identical under single and average linkage), SciPy's own hierarchical clustering (all three linkages) and SHazaM 1.4.0 (the distances).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- A clone shares a V gene, a J gene and a junction LENGTH: an indel in the junction makes a different clone, which is the published convention and not an approximation.
- Distance is Hamming over the junction, normalized by its length.

**Does not:**
- Single linkage chains: a chain of near neighbours each a hair apart ends in one clone however far its ends are. `complete` refuses that and splits diversified lineages instead.
- A junction carrying N or a gap is left unassigned rather than chained through its unknown positions.
- The threshold is a property of the repertoire in hand. A repertoire with one mode has no valley, and this says so rather than returning a number from the middle of one mode.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rearrangements` | object[] | **yes** |  |  | the AIRR rows to group: `assign_vdj`'s own output, or an AIRR Rearrangement TSV. |
| `threshold` | number |  |  | 0–1 | the normalized junction distance at or under which two rearrangements are clonally related. Leave unset to read it off the distance-to-nearest distribution. |
| `link` | `"single"` · `"average"` · `"complete"` |  | `"single"` |  | how a rearrangement is compared with a GROUP: any member, the mean, or every member. |
| `model` | `"ham"` · `"aa"` |  | `"ham"` |  | nucleotide Hamming distance over the junction, or amino-acid distance over its translation. |
| `mode` | `"gene"` · `"allele"` |  | `"gene"` |  | `gene` groups IGHV4-59*01 with *02; `allele` keeps them apart. |
| `ambiguous` | `"set"` · `"first"` |  | `"set"` |  | whether a read with several gene calls links through all of them or only the first. Advanced. |
| `max_missing` | number |  | `0` | 0–10 | how many non-ACGT bases a junction may carry before the read is left out. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `clones` | any |  | each clone: its id and the sequence ids in it, largest first |
| `cloneCount` | number |  | how many clones were formed |
| `cloneId` | any |  | sequence id to clone id, for joining back onto the rearrangement table |
| `unassigned` | any |  | every rearrangement left out, with the reason: no junction, no V call, no J call, or ambiguous bases |
| `threshold` | number |  | the distance clones were cut at, whether given or read off the data |
| `distanceToNearest` | object or null |  | the distance-to-nearest distribution the threshold was read off, as a histogram |
| `distanceToNearest.x` | number[] |  |  |
| `distanceToNearest.series` | object[] |  |  |
| `distanceToNearest.series[].name` | string |  |  |
| `distanceToNearest.series[].y` | (number or null)[] |  |  |
| `distanceToNearest.xLabel` | string |  |  |
| `distanceToNearest.yLabel` | string |  |  |
| `distanceToNearest.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `distanceToNearest.title` | string |  |  |
| `distanceToNearest.rules` | object[] |  |  |
| `distanceToNearest.rules[].y` | number |  |  |
| `distanceToNearest.rules[].label` | string |  |  |
| `distanceToNearest.xScale` | `"linear"` · `"log"` |  |  |
| `distanceToNearest.xRules` | object[] |  |  |
| `distanceToNearest.xRules[].x` | number |  |  |
| `distanceToNearest.xRules[].label` | string |  |  |
| `distanceToNearest.xRules[].name` | string |  |  |
| `distanceToNearest.points` | object[] |  |  |
| `distanceToNearest.points[].name` | string |  |  |
| `distanceToNearest.points[].x` | number[] |  |  |
| `distanceToNearest.points[].y` | number[] |  |  |
| `distanceToNearest.points[].excluded` | boolean[] |  |  |
| `distanceToNearest.points[].flagged` | boolean[] |  |  |
| `distanceToNearest.points[].low` | (number or null)[] |  |  |
| `distanceToNearest.points[].high` | (number or null)[] |  |  |
| `distanceToNearest.points[].places` | string[] |  |  |
| `distanceToNearest.bands` | object[] |  |  |
| `distanceToNearest.bands[].name` | string |  |  |
| `distanceToNearest.bands[].low` | (number or null)[] |  |  |
| `distanceToNearest.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "define_clones",
  "arguments": {
    "rearrangements": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### describe_microscopy_image

**Describe microscopy image**: _What is in this image file, and is it fit to measure?_

What a microscope image file holds: every image in it, size, channel names, z-planes, time points and pixel size, and per channel the range, median, share of saturated pixels and a focus score. Run it before analyze_microscopy_image to learn the channel names.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The description the microscope wrote matches the pages in the file.

**Does not:**
- The focus score compares images of one stain; it has no absolute scale.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `image` | string |  | `""` |  | the project’s TIFF, OME-TIFF, PNG, CZI, LIF or ND2 image, by name or id; may be empty when there is only one. |
| `series` | number |  | `1` | ≥ 1 | which image of a file that holds several, by its number in describe_microscopy_image. |
| `pages_are` | `"auto"` · `"channels"` · `"z"` · `"time"` |  | `"auto"` |  | what a TIFF’s pages are when it does not say; automatic takes a plain TIFF’s as separate fields. Values: auto (Read from the file), z (Z-planes), time (Time points). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `images` | any |  | every image of the file: its number (`series`), name and what it holds |
| `channels` | any |  | the channel names, in order |
| `quality` | any |  | per channel: lowest, highest, mean and median gray level, share of saturated pixels (0–1), focus score |
| `pixelSize` | any |  | micrometers per pixel across and down; empty when the file does not say |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "describe_microscopy_image",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### describe_single_cell_file

**Describe single cell file**: _What is in this single-cell file, and what can an analysis of it start from?_

What a single-cell count matrix holds: cells and genes, counts or normalized values, every cell label with its groups (cell types, donors, conditions, clusters), stored maps and components, antibodies and guides. Use it first: clusters_from, map_from, batch_label and condition_label of analyze_single_cells take its names.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Every row is one cell or droplet, and a column of text or categories divides them into groups.

**Does not:**
- The suggested clusters and map are picked by the names analysis tools usually give them, not by looking at the values.
- A label with more than 300 different values is left out: it names cells or measurements, not groups.

**Not read from this result:** It lists what the file holds and computes no result; the reading is on analyze_single_cells, which starts from it.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the count matrix, by file name or id: .h5, .h5ad, .h5mu, .loom, .csv, .tsv, .txt, or a .mtx with its features.tsv (or genes.tsv) and barcodes.tsv. Empty when there is only one. |
| `feature_documents` | string[] |  | `[]` |  | files counting antibodies (and hashtags) in the same cells, by file name. Cells only one file holds are left out. |
| `hashtag_documents` | string[] |  | `[]` |  | files counting only sample hashtags in the same cells, by file name. |
| `guide_documents` | string[] |  | `[]` |  | files counting CRISPR guides in the same cells, by file name. |
| `receptor_documents` | string[] |  | `[]` |  | the T- and B-cell receptor contigs of the same cells, by file name: Cell Ranger’s filtered_contig_annotations.csv (one for T cells, one for B cells), or an AIRR rearrangement table with a cell_id column. Matched by barcode; cells without a receptor stay. |
| `reference_documents` | string[] |  | `[]` |  | one file of other cells whose types are known, such as a published .h5ad with a cell type label, to name these cells by; used when cell_types is reference. |
| `genome` | string |  | `""` |  | for a file of several species, the one to keep: a genome (GRCh38) or gene-name prefix (HUMAN). Keeps droplets with 90% of their transcripts from it. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `labels` | any |  | every way the file divides its cells, with the size of its largest groups |
| `measures` | any |  | every number the file holds per cell: smallest, median, largest, missing |
| `spaces` | any |  | stored maps, components and latent spaces, with their number of columns |
| `proteins` | any |  | what was counted beside the genes, by name: antibodies, sample hashtags (by their names or type) and CRISPR guides |
| `genomes` | any |  | the species a mixed file holds cells of, by the names `genome` takes; empty for one species |
| `suggested` | any |  | the label and map an analysis would carry on from, null when there is none |
| `cellCount` | number or null |  | number of cells |
| `geneCount` | number or null |  | number of genes |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "describe_single_cell_file",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### enzyme_cut_counts

**Enzyme cut counts**: _How many times does each enzyme cut this molecule?_

Per-enzyme cut counts on the open plasmid (the EcoRI² superscript-badge numbers).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Recognition sites are REBASE's, as the bundled table holds them.

**Does not:**
- Counts sites; it does not say whether a cut is blocked or stars.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzyme names to scope the scan to: resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows). Left unset, the run uses your active enzyme collection. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `counts` | any |  | enzyme → cut-count map; an enzyme with no sites is present with 0, never omitted |
| `total` | number |  | total cuts across every enzyme asked about |
| `cutters` | number |  | how many of the enzymes cut at least once |
| `single` | number |  | how many cut EXACTLY once: the enzymes that linearise this molecule |
| `zero_cutters` | number |  | how many were scanned for and have no site here |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "enzyme_cut_counts",
  "arguments": {
    "enzymes": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_cytof_spillover

**Estimate cytof spillover**: _How much does each metal channel of this mass cytometry panel spill into the others?_

CATALYST bead-based spillover for mass cytometry from a single-stained bead FCS file in the project: the beads debarcoded to their stained mass (one population per mass, each separation cutoff estimated from its yield curve), then each stained channel's spill into the channels it can physically reach (one mass up or down, its oxide at +16, its element's other isotopes from NIST) as the median per-bead ratio of background-corrected receiver to spiller (or the classic ratio of trimmed means); spills below 1e-5 set to 0. Optionally fitted to an open file's metal channels.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Each bead population carries one metal, so every other signal on it is spill (plus background).
- The bead panel covers the masses of the file to compensate; a channel with no beads keeps its identity row.

**Does not:**
- Compensating a file is done from the panel (flowCore inverse or NNLS); this door returns the matrix.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `beads` | string | **yes** |  |  | the single-stained bead FCS file in the project, by name or id. |
| `masses` | string | **yes** |  |  | the stained masses, one bead population each, as ranges: 139, 141-156, 158-176. |
| `spill_estimator` | `"default"` · `"classic"` |  | `"default"` |  | computeSpillmat's estimator: per-bead ratios (default) or trimmed means (classic). Values: default (per bead). |
| `interactions` | `"default"` · `"all"` |  | `"default"` |  | the channel pairs estimated: the physically possible ones, or every pair. Values: default (physical), all (every pair). |
| `document` | string |  | `""` |  | an FCS file to fit the matrix to (its metal channels); empty for none. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `spillover` | any |  | the matrix: stained channels (rows) into every metal channel (columns), row-major |
| `populations` | any |  | per stained mass, its channel and the beads assigned to it |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_cytof_spillover",
  "arguments": {
    "beads": "<string>",
    "masses": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_detection_limits

**Estimate detection limits**: _How few copies does this qPCR assay detect reliably, and how few can it still count?_

The limit of detection and limit of quantification of a qPCR assay, from many replicates of standards of known copy number. Detection is a binomial fit of detected against not detected over log copies (probit, logit, complementary log-log or the single-hit Poisson model, the best of them by AIC unless one is named, or the USGS calculator's own least-squares curve), read at 95% by default with its confidence interval and with the limit for 2, 3, 4, 5 or 8 pooled replicates. Quantification is the copies above which the spread of Cq stays under a CV, 35% by default. Several assays in one table are answered one by one.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The copy number given for each standard is right; the limits are only as good as the dilution series.
- Replicates of one standard are independent reactions, prepared as the samples will be.

**Does not:**
- Says what the assay does on these standards, not in a sample that carries inhibitors or loses template in extraction.
- A limit cannot be estimated when every standard was detected every time; the run then says to test lower ones.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `standards` | string | **yes** |  |  | one row per reaction, with a header: a copy-number column (`Copies`, `SQ` or `Starting quantity`), a `Cq` column, and optionally `Target`. A Cq that is empty or `NA` is a reaction that did not amplify; a copy number that is 0 or empty is a blank. |
| `lod_model` | `"auto"` · `"probit"` · `"logit"` · `"cloglog"` · `"singleHit"` · `"usgs"` |  | `"auto"` |  | the detection curve. `auto` takes the likelihood model with the lowest AIC. `usgs` is the USGS calculator's least-squares curve, for comparison with published environmental-DNA limits; it carries no interval and can shift when a fully detected standard is left out. Values: auto (Best fit (lowest AIC)), cloglog (Complementary log-log), singleHit (Single hit (Poisson)), usgs (USGS calculator (least squares)). |
| `detection` | number |  | `0.95` | 0.51–0.999 | the probability of detection the limit is read at. |
| `cv_threshold` | number |  | `0.35` | 0.01–2 | the coefficient of variation a quantity may have and still count as quantified, as a fraction. |
| `loq_model` | `"best"` · `"decay"` · `"linear"` · `"p2"` · `"p3"` · `"p4"` · `"p5"` · `"p6"` |  | `"best"` |  | the curve fitted to CV against log copies. `best` takes the lowest residual error. Values: best (Best fit (lowest residual error)), decay (Exponential decay), linear (Straight line), p2 (Polynomial, order 2), p3 (Polynomial, order 3), p4 (Polynomial, order 4), p5 (Polynomial, order 5), p6 (Polynomial, order 6). Advanced. |
| `cv_efficiency` | `"doubling"` · `"measured"` |  | `"doubling"` |  | the amplification factor that turns a Cq spread into a CV: doubling, as published, or the one this plate's standard curve measured. Values: doubling (Perfect doubling (as published)), measured (This standard curve's efficiency). Advanced. |
| `conf_level` | number |  | `0.95` | 0.5–0.9999 | confidence level for the interval of the limit of detection. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `limits` | any |  | one entry per assay: the limit of detection with its interval and model, the limit of quantification with its model, the standard curve, every standard's detection rate and CV, and the notes this plate earned |
| `lod` | number |  | the first assay's limit of detection, in copies per reaction; 0 when none could be estimated |
| `loq` | number |  | the first assay's limit of quantification, in copies per reaction; 0 when none could be estimated |
| `csv` | string |  | one line per assay with both limits, for a report |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_detection_limits",
  "arguments": {
    "standards": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_dn_ds

**Estimate dN dS**: _How fast have these coding sequences changed at amino-acid-altering sites relative to silent ones, pair by pair?_

Estimate the non-synonymous (dN) and synonymous (dS) substitution rates and their ratio ω = dN/dS between aligned protein-coding sequences, for one pair or every pair of a codon alignment. Six estimators: Nei–Gojobori 1986, Li–Wu–Luo 1985 and its modification, Li 1993/Pamilo–Bianchi 1993, Yang–Nielsen 2000, and Goldman–Yang 1994 maximum likelihood. Each pair reports its sites, differences, κ, distance, standard errors or log-likelihood where the method has them, and says why a value is undefined.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The sequences are in frame, aligned codon to codon, and homologous along their length.
- A codon with a gap, an ambiguous base or a terminal stop is left out of that pair only (pairwise deletion).
- All six estimators assume one ω for the whole gene and both lineages.

**Does not:**
- Pairwise ω is a description, not a test of selection: no site, branch or branch-site model, and no likelihood-ratio test.
- An internal stop codon is refused rather than skipped.
- GY94 fits a likelihood per pair (about 0.1 s a pair on a 130-codon gene), so a large matrix by GY94 takes minutes.

**Validated:** against the reference implementation by 4 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | any[] |  |  |  | the aligned coding sequences, gaps kept as '-': a library file of aligned records named as a whole, wired alignment rows ({ name, sequence } or { name, aligned }), or gapped sequence strings. |
| `alignment_fasta` | string |  |  |  | an aligned coding-sequence FASTA, when there is no upstream alignment to wire; every record the same length, a multiple of 3. |
| `method` | `"NG86"` · `"LWL85"` · `"LWL85m"` · `"LPB93"` · `"YN00"` · `"GY94"` |  | `"YN00"` |  | the estimator. Values: NG86 (Nei–Gojobori 1986), LWL85 (Li–Wu–Luo 1985), LWL85m (Li–Wu–Luo 1985, modified), LPB93 (Li 1993 / Pamilo–Bianchi 1993), YN00 (Yang–Nielsen 2000), GY94 (Goldman–Yang 1994 (ML)). |
| `genetic_code_id` | number |  | `1` | 1–33 | NCBI `transl_table` id the codons are read with. |
| `k` | number |  | `1` | 0.1–20 | NG86 only: how much more often a transition occurs than a transversion when counting sites; 1 is Nei and Gojobori's original equal weighting. Only when method is NG86. |
| `weighting` | boolean |  | `false` |  | YN00 only: weight the paths between codons differing at two or three positions by the codon model's transition probabilities, and iterate (yn00 `weighting = 1`); off weights them equally. Only when method is YN00. |
| `codon_frequencies` | `"F3x4"` · `"F1x4"` · `"F61"` · `"equal"` |  | `"F3x4"` |  | GY94 only: the codon equilibrium frequencies the model assumes, as codeml's CodonFreq: from base frequencies at each codon position (F3x4), pooled base frequencies (F1x4), each sense codon's own frequency (F61), or all equal. Values: F3x4 (F3x4 (per codon position)), F1x4 (F1x4 (pooled bases)), F61 (F61 (per codon)). Only when method is GY94. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `pairs` | any |  | every pair i < j in row order: names, dN, dS, ω, S, N, the differences, κ, t, standard errors and lnL where the method has them, codons compared and set aside, and why any value is undefined |
| `omega` | number or null |  | ω of the first pair (the only one for two sequences); null when undefined |
| `dN` | number or null |  | dN of the first pair |
| `dS` | number or null |  | dS of the first pair |
| `omegaMap` | object or null |  | ω between every pair as a heatmap; blank where undefined |
| `omegaMap.rows` | string[] |  |  |
| `omegaMap.cols` | string[] |  |  |
| `omegaMap.values` | ((number or null)[])[] |  |  |
| `omegaMap.label` | string |  |  |
| `omegaMap.title` | string |  |  |
| `dnMap` | object or null |  | dN between every pair as a heatmap |
| `dnMap.rows` | string[] |  |  |
| `dnMap.cols` | string[] |  |  |
| `dnMap.values` | ((number or null)[])[] |  |  |
| `dnMap.label` | string |  |  |
| `dnMap.title` | string |  |  |
| `dsMap` | object or null |  | dS between every pair as a heatmap |
| `dsMap.rows` | string[] |  |  |
| `dsMap.cols` | string[] |  |  |
| `dsMap.values` | ((number or null)[])[] |  |  |
| `dsMap.label` | string |  |  |
| `dsMap.title` | string |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_dn_ds",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_flow_cytometry_scale

**Estimate flow cytometry scale**: _Which transform parameters does this data itself support?_

Choose the transform from the data. flowVS: the asinh(x / c) cofactor of one channel that makes its density peaks' variances most alike across project FCS files (Bartlett's statistic, Brent search over e^-1..e^10). flowTrans: the arcsinh, Box-Cox, linlog or biexponential parameters that make two or more channels of one file most jointly normal (profile likelihood, L-BFGS-B).

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- flowVS: the files hold the same populations, so their peaks should share a variance.
- flowTrans: the chosen channels are jointly normal after the right transform.

**Does not:**
- flowVS chooses one cofactor per channel; flowTrans one parameter set for all its channels.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `estimator` | `"flowvs"` · `"flowtrans"` |  | `"flowvs"` |  | flowvs or flowtrans. |
| `channel` | string |  | `""` |  | flowvs: the channel. |
| `channels` | string |  | `""` |  | flowtrans: two or more channels, comma-separated. |
| `model` | `"arcsinh"` · `"boxcox"` · `"linlog"` · `"biexp"` |  | `"arcsinh"` |  | flowtrans: the transform. |
| `population` | string |  | `""` |  | a population, gated in every file; empty for all. |
| `sample_files` | string |  | `""` |  | flowvs: project FCS files, comma-separated; empty for all. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `cofactor` | number or null |  | flowVS's chosen cofactor, or null |
| `flowvs` | any |  | the search (window optima, local cofactors) and each file’s peaks at the cofactor; null for flowTrans |
| `flowtrans` | any |  | the fitted parameters, objective, convergence and the transform they define; null for flowVS |
| `scale_params` | any |  | the fit as analyze_flow_cytometry's `scale` and its parameters (flowVS: arcsinh and the cofactor), to display the data on it |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_flow_cytometry_scale",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_pool_pin_pis

**Estimate pool pin pis**: _Is each gene's within-sample diversity skewed toward amino-acid changes (πN/πS > 1) or away from them (purifying selection)?_

πN and πS within one pooled sample (a virus population in a host, a pooled-sequencing run): from the allele depths of a VCF called against the open record, the nucleotide diversity at non-synonymous and synonymous sites of every CDS, per codon and per gene, their ratio, and the mean differences from the reference. SNPGenie's method.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The VCF was called against the open record, one pooled sample per column, with AD (the reads of the reference and each allele) in the sample's FORMAT field.
- A codon's variants and their frequencies come from per-position base frequencies, as if the three positions were unlinked.
- CDS features of the open record on the + strand define the genes, segments joined in order.

**Does not:**
- Single-ALT SNVs only: indels are skipped (as SNPGenie skips them); multi-allelic records and multi-nucleotide variants are counted and left out.
- CDS features on the − strand are not analysed.
- Gene diversity (SNPGenie's gdiv columns) and sliding windows are not computed.
- Validated on the standard genetic code; other codes use the same rules on their own table.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `vcf` | string | **yes** |  |  | the pool's variants as VCF text, called against the open record, with AD per allele in the sample column. |
| `sample` | string |  |  |  | which sample column to read; empty: the first. |
| `genetic_code_id` | number |  | `1` | 1–33 | NCBI `transl_table` id the codons are read with. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `genes` | any |  | every CDS: πN, πS, πN/πS, N and S differences and sites, mean differences from the reference per site, variant sites |
| `codons` | any |  | every codon with diversity or a difference from the reference: gene, genome position of its first base, reference codon, N and S differences and sites |
| `piNpiS` | object or null |  | πN and πS of each gene, x = the gene's place in the genes table (1 = first) |
| `piNpiS.x` | number[] |  |  |
| `piNpiS.series` | object[] |  |  |
| `piNpiS.series[].name` | string |  |  |
| `piNpiS.series[].y` | (number or null)[] |  |  |
| `piNpiS.xLabel` | string |  |  |
| `piNpiS.yLabel` | string |  |  |
| `piNpiS.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `piNpiS.title` | string |  |  |
| `piNpiS.rules` | object[] |  |  |
| `piNpiS.rules[].y` | number |  |  |
| `piNpiS.rules[].label` | string |  |  |
| `piNpiS.xScale` | `"linear"` · `"log"` |  |  |
| `piNpiS.xRules` | object[] |  |  |
| `piNpiS.xRules[].x` | number |  |  |
| `piNpiS.xRules[].label` | string |  |  |
| `piNpiS.xRules[].name` | string |  |  |
| `piNpiS.points` | object[] |  |  |
| `piNpiS.points[].name` | string |  |  |
| `piNpiS.points[].x` | number[] |  |  |
| `piNpiS.points[].y` | number[] |  |  |
| `piNpiS.points[].excluded` | boolean[] |  |  |
| `piNpiS.points[].flagged` | boolean[] |  |  |
| `piNpiS.points[].low` | (number or null)[] |  |  |
| `piNpiS.points[].high` | (number or null)[] |  |  |
| `piNpiS.points[].places` | string[] |  |  |
| `piNpiS.bands` | object[] |  |  |
| `piNpiS.bands[].name` | string |  |  |
| `piNpiS.bands[].low` | (number or null)[] |  |  |
| `piNpiS.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_pool_pin_pis",
  "arguments": {
    "vcf": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_spectra_from_controls

**Estimate spectra from controls**: _What spectral signatures do these single-stain controls imply?_

flowSpecs specMatCalc on spectral single-stain control tubes in the project: per tube, MAD gates on scatter and the brightest detector, the median of every detector; each group's dimmest tube subtracted, autofluorescence added, each signature scaled to its maximum. Returns the spectral matrix analyze_flow_cytometry's spectral_matrix unmixes by.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Each stained tube carries one fluorochrome; tubes acquired alike (beads, cells) share a name prefix, and the dimmest of each group is its negative.
- The autofluorescence tube is unstained cells, used as it is.

**Does not:**
- Fluorochrome names come from the tube names (the prefix and .fcs removed), as flowSpecs names them.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tubes` | string | **yes** |  |  | the control FCS files in the project, by name or id, comma-separated, the unstained and autofluorescence tubes included. |
| `groups` | string | **yes** |  |  | the tube-name prefixes that group tubes acquired alike, comma-separated (Beads_, Dead_). |
| `autofluorescence` | string | **yes** |  |  | which of the tubes is the unstained one whose spectrum is the autofluorescence, by name or id. |
| `excluded` | string |  | `"Time\|SC\|Sort\|ate\|omp\|LightLoss\|Row\|Column"` |  | regular expression for the channels that are not detectors. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `matrix` | object or null |  | the spectral matrix, rows the fluorochromes, columns the detectors |
| `matrix.rows` | string[] |  |  |
| `matrix.cols` | string[] |  |  |
| `matrix.values` | ((number or null)[])[] |  |  |
| `matrix.label` | string |  |  |
| `matrix.title` | string |  |  |
| `tubes` | any |  | what each tube's gates kept, its brightest detector and its role |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_spectra_from_controls",
  "arguments": {
    "tubes": "<string>",
    "groups": "<string>",
    "autofluorescence": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### estimate_spillover_from_controls

**Estimate spillover from controls**: _What spillover matrix do these compensation controls imply?_

The spillover matrix from single-stained control tubes in the project, by one of two methods. flowStats spillover(): per tube the median (or mean, or density mode) of every detector, the unstained baseline subtracted, each stained tube matched to its channel (by name distance or tube order), each row divided by its own detector. AutoSpill: each tube gated on scatter, its dye the detector where it is brightest, every other detector fitted against it by robust regression, then the matrix refined on the compensated tubes (linear, then FlowJo biexponential) until no slope is left; the unstained tube is optional and feeds only the spreading matrix. Returns the matrix, the tube → channel matching, the warnings, the spillover spreading matrix (SSM) of the tubes compensated by it, and for AutoSpill its convergence log and gates.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Each stained tube carries one fluorochrome and is brightest in its own detector.

**Does not:**
- norm2Filter scatter gating (useNormFilt) is not implemented.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tubes` | string | **yes** |  |  | the control FCS files in the project, by name or id, comma-separated, the unstained one included. |
| `unstained` | string |  |  |  | which of the tubes is unstained, by name or id (required by flowStats; optional for AutoSpill, where it feeds only the spreading matrix). |
| `spillover_estimator` | `"flowstats"` · `"autospill"` |  | `"flowstats"` |  | how the matrix is estimated. Values: flowstats (flowStats spillover()). |
| `biexp_max_range` | number |  | `262144` |  | AutoSpill: the FlowJo biexponential maxValue the refinement ends on. |
| `biexp_pos` | number |  | `4.418539922` |  | AutoSpill: biexponential positive decades. |
| `biexp_neg` | number |  | `0` |  | AutoSpill: biexponential negative decades. |
| `biexp_width` | number |  | `-100` |  | AutoSpill: biexponential width basis (negative). |
| `biexp_length` | number |  | `256` |  | AutoSpill: biexponential channel range. |
| `density_threshold` | number |  | `0.33` |  | AutoSpill: the scatter gate keeps events above this fraction of its density range. |
| `region_auto` | boolean |  | `true` |  | AutoSpill: gate region of 3 MAD around the main scatter peak (false: 5–80 % of the range). |
| `trim_factor` | number |  | `0.01` |  | AutoSpill: the fraction of each detector trimmed at either end before each fit. |
| `rlm_iterations` | number |  | `100` |  | AutoSpill: robust regression iterations at most before ordinary least squares answers. |
| `refine_iterations` | number |  | `100` |  | AutoSpill: refinement iterations at most. |
| `statistic` | `"median"` · `"mean"` · `"mode"` |  | `"median"` |  | the per-tube statistic. Values: mode (density mode). |
| `stain_match` | `"intensity"` · `"ordered"` |  | `"intensity"` |  | how tubes are matched to channels. Values: intensity (by name), ordered (in tube order). |
| `fsc` | string |  | `"FSC-A"` |  | forward scatter channel, left out of the matrix. |
| `ssc` | string |  | `"SSC-A"` |  | side scatter channel, left out of the matrix. |
| `pattern` | string |  | `""` |  | regular expression the detectors must match; empty for all. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `matrix` | object or null |  | the spillover matrix, rows the stained channels, columns the detectors |
| `matrix.rows` | string[] |  |  |
| `matrix.cols` | string[] |  |  |
| `matrix.values` | ((number or null)[])[] |  |  |
| `matrix.label` | string |  |  |
| `matrix.title` | string |  |  |
| `matching` | any |  | tube → channel |
| `warnings` | any |  | the method's warnings (flowStats' own; for AutoSpill the fits ordinary least squares answered) |
| `convergence` | any |  | AutoSpill only: the refinement log, one entry per iteration (scale, λ, slope error sd, largest, change) |
| `gates` | any |  | AutoSpill only: per stained tube its events, how many the scatter gate kept, and the detector chosen as its dye with the runner-up |
| `spread` | object or null |  | the spillover spreading matrix (Nguyen 2013, as CytoExploreR computes it) of the tubes compensated by this matrix: rows the stained channels, columns the detectors, NA on each stain’s own channel |
| `spread.rows` | string[] |  |  |
| `spread.cols` | string[] |  |  |
| `spread.values` | ((number or null)[])[] |  |  |
| `spread.label` | string |  |  |
| `spread.title` | string |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "estimate_spillover_from_controls",
  "arguments": {
    "tubes": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### extract_autofluorescence_spectra

**Extract autofluorescence spectra**: _Which autofluorescence profiles does this unstained sample hold?_

AutoSpectral get.af.spectra on an unstained spectral tube in the project: a self-organizing map of its events (raw detectors and their OLS unmixing by the spectral matrix), node spectra scaled to a peak of 1 with their mean, fluorochrome-like and near-duplicate spectra removed, then a refinement round on the cells the library still leaves far from zero. Returns the AF library analyze_flow_cytometry's unmixing_method = autospectral gives each cell from.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The tube is unstained and acquired like the stained samples the library will unmix.
- The spectral matrix has one row per fluorochrome; a row that is itself autofluorescence is named in af_drop_row (a row named AF is always left out).

**Does not:**
- AutoSpectral's per-node AF model (return.model, for unmix.af.gls) is not built.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `unstained` | string | **yes** |  |  | the unstained FCS file in the project, by name or id. |
| `spectral_matrix` | string | **yes** |  |  | the spectral matrix in the project (CSV: a detector header, one row per fluorochrome), by file name or id. |
| `af_drop_row` | string |  |  |  | a row of the matrix to leave out of the fluorochromes, such as its own autofluorescence signature. |
| `af_som_dim` | number |  | `10` | ≥ 2 | map nodes per side. |
| `af_dist` | `1` · `2` · `3` · `4` |  | `2` |  | the map distance: 1 Manhattan, 2 Euclidean, 3 Chebyshev, 4 cosine. |
| `af_use_unmixed` | boolean |  | `true` |  | map the OLS unmixing beside the raw detectors. |
| `af_seed` | number |  | `277385472` |  | set.seed before the map's starting nodes (AutoSpectral's bird.seed). |
| `af_basis_components` | number |  | `0` | ≥ 0 | af.basis.components: map each event's scores on this many leading SVD directions of the panel residual too (0 for none; needs af_use_unmixed). |
| `af_raw_pca_components` | number |  | `0` | ≥ 0 | raw.pca.components: map each event's scores on this many leading principal directions of the raw detectors too (0 for none). |
| `af_remove_contaminants` | boolean |  | `true` |  | remove fluorochrome-like events and spectra. |
| `af_contaminant_threshold` | number |  | `0.99` | 0–1 | cosine to a fluorochrome at which an event is left out. |
| `af_deduplicate` | boolean |  | `true` |  | drop near-duplicate spectra. |
| `af_duplication_threshold` | number |  | `0.995` | 0–1 | cosine at which a spectrum duplicates one kept. |
| `af_assign` | `"l2"` · `"l1"` |  | `"l2"` |  | refinement's per-cell error: covariance-weighted fluorochrome error (squared or absolute) times residual error. Values: l2 (squared (L2)), l1 (absolute (L1)). |
| `af_refine` | boolean |  | `true` |  | refine on the cells the library leaves far from zero. |
| `af_problem_quantile` | number |  | `0.99` | 0.5–1 | cells above this quantile of the fluorochrome error are refined (stepping down by 0.05 until 500 qualify). |
| `af_k_neighbors` | number |  | `15` | ≥ 1 | neighbors pooled with each problem cell. |
| `af_refine_min_shift_n` | number |  | `8` | ≥ 1 | cells a new spectrum must take. |
| `af_refine_improvement_threshold` | number |  | `0.005` | ≥ 0 | median cosine gain a new spectrum must bring. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `af_spectra` | object or null |  | the AF library, rows AF1… in angle order from the mean, columns the detectors |
| `af_spectra.rows` | string[] |  |  |
| `af_spectra.cols` | string[] |  |  |
| `af_spectra.values` | ((number or null)[])[] |  |  |
| `af_spectra.label` | string |  |  |
| `af_spectra.title` | string |  |  |
| `refinement` | any |  | the problem cells and every refinement group with its outcome |
| `stages` | any |  | spectra after the map, the fluorochrome check and deduplication, the spectra removed, and the events left out |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "extract_autofluorescence_spectra",
  "arguments": {
    "unstained": "<string>",
    "spectral_matrix": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### filter_items

**Filter items**: _Which rows of this table meet the condition, and how many were dropped?_

Keep only the rows of a table-shaped output that meet a condition: the bands above a size, the guides over a score, the assays under a penalty. Emits the kept rows plus how many were dropped, so a downstream gate can act on the count.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Filters rows as given; it does not re-rank or recompute them.

**No scientific claim:** Selects rows by a condition; it computes no new quantity.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `items` | string[] | **yes** |  |  | the rows to filter · wire a json/list output (bands, guides, assays, amplicons). |
| `field` | string |  |  |  | which field of each row to test (e.g. `size`, `score`, `length`). Leave empty to test the row itself when it is a plain number. |
| `operator` | `"=="` · `"!="` · `">"` · `">="` · `"<"` · `"<="` · `"between"` · `"in"` · `"not_in"` · `"contains"` · `"is_true"` · `"not_empty"` |  | `">="` |  | how to compare. Values: == (equals), != (does not equal), > (greater than), >= (at least), < (less than), <= (at most), between (between (inclusive)), in (is one of), not_in (is none of), contains (contains text), not_empty (is not empty). |
| `value` | number |  |  |  | the value to compare against. Only when operator is == or != or > or >= or < or <=. |
| `text` | string |  |  |  | the text a field must contain. Only when operator is contains. |
| `min` | number |  |  |  | lower bound, inclusive. Only when operator is between. |
| `max` | number |  |  |  | upper bound, inclusive. Only when operator is between. |
| `set` | string[] |  |  |  | the values the field must be one of (or none of). Only when operator is in or not_in. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `items` | any |  | the rows that met the condition |
| `count` | number |  | how many rows were kept: wire this into check_value to gate on it |
| `dropped` | number |  | how many rows were removed |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "filter_items",
  "arguments": {
    "items": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_common_substructure

**Find common substructure**: _What is the largest substructure all of these molecules share?_

The maximum common substructure of a set of small molecules (RDKit FindMCS): the largest core every structure shares, as SMARTS, with its atom and bond count. This is the core decompose_r_groups takes (find it here rather than guessing one) and the answer to 'is this actually a series'. Structures RDKit cannot read are reported, never dropped silently.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- RDKit's FindMCS defaults unless the two ring options are set.

**Does not:**
- One core for the whole set: a library of two unrelated series has a small MCS, which is the finding, not a failure.
- A timeout returns the best core found so far, flagged as a lower bound rather than the maximum.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `molecules` | string[] | **yes** |  |  | the structures: one SMILES or molfile per entry. |
| `complete_rings_only` | boolean |  | `false` |  | a ring is in the core whole or not at all: the core a chemist would draw. Off, RDKit may return a partial ring, which is a valid substructure and a strange thing to call a scaffold. |
| `ring_matches_ring_only` | boolean |  | `false` |  | a ring atom only matches another ring atom, so a chain carbon never maps onto a ring one. |
| `timeout` | number |  | `60` | ≥ 1 | seconds before RDKit stops searching. The MCS problem is NP-hard, so a large diverse set can run long; a run that stops early reports its core as a lower bound. In s. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | string |  | the common core in words, generated from this run |
| `smarts` | string |  | the common core as SMARTS: wire it into decompose_r_groups as `core` |
| `numAtoms` | number |  | atoms in the core |
| `numBonds` | number |  | bonds in the core |
| `canceled` | boolean |  | the search hit the timeout, so this core is a LOWER BOUND and a longer run may find a larger one |
| `unread` | any |  | input indices RDKit could not read |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_common_substructure",
  "arguments": {
    "molecules": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_genes

**Find genes**: _Where are the protein-coding, tRNA, tmRNA and other non-coding RNA genes on this unannotated prokaryotic sequence?_

Find the genes on a raw prokaryotic contig or genome: protein-coding genes by Prodigal (start codon, RBS motif, partial ends, confidence and score), trained on the sequence itself or, for a short contig, scored with the best of Prodigal's 50 pre-trained metagenomic models, or of prodigal-gv's 62, which add giant-virus and phage models under the standard code and under table 15 (TAG read as Gln) so that the winning model names the record's genetic code; and tRNA and tmRNA genes by ARAGORN (amino acid, anticodon, intron, tmRNA tag peptide), with a metazoan mitochondrial tRNA model for animal mtDNA, or the tRNAs by tRNAscan-SE's bacterial, archaeal, mitochondrial or other-organellar covariance models (bit score, HMM and secondary-structure scores, isotype-specific model, possible pseudogenes and truncations, archaeal non-canonical introns). Optionally, rRNA and other non-coding RNA genes by every Rfam family (Rfam's genome-annotation protocol through Infernal cmscan), on up to 100,000 bases. Returns every call with its coordinates, Prodigal's GFF and protein FASTA, and ARAGORN's and tRNAscan-SE's reports.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The sequence is bacterial or archaeal (or a phage or plasmid of one): Prodigal models prokaryotic genes, without introns.
- In single-genome mode, every record comes from the same genome, so one model trained on all of them fits each.
- The translation table is the organism's; a wrong table moves stops and starts. A code read off the record is honoured only through a published table that agrees with it, because an inferred code cannot read stops or starts.

**Does not:**
- No eukaryotic gene structure: spliced genes are called as fragments or missed.
- rRNA and other non-coding RNA genes only by the optional Rfam search, which takes at most 100,000 bases (about 15 seconds per kb) and reads every record as linear.
- tRNAscan-SE runs its bacterial (-B), archaeal (-A), mammalian or vertebrate mitochondrial (-M) and other-organellar (-O) searches and reads every record as linear; its eukaryotic and general (-G) searches are not run. Its bacterial, archaeal and other-organellar searches name anticodons under the standard code, its mitochondrial ones under the vertebrate mitochondrial code.
- ARAGORN's mitochondrial tRNA model is metazoan (-mt, -mtmam) and tRNAscan-SE's isotype-specific ones are vertebrate; for plant or fungal mitochondria and plastids only tRNAscan-SE's other-organellar search (-O) applies, which scores no isotype and searches no pseudogenes.
- Metagenomic mode picks one model per record; a chimeric contig gets the model of its larger part.
- Metagenomic mode can only name a genetic code some pre-trained model uses: tables 11 and 4 among Prodigal's 50, and 11, 4 and 15 among prodigal-gv's 62. A record under any other code is called under the nearest of those, and a phage that switches code along its genome gets one code.

**Validated:** against the reference implementation by 8 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence_fasta` | string |  |  |  | FASTA of the contigs or genome to search, one or more records from the same organism. Without it the open record is searched. |
| `mode` | `"auto"` · `"single"` · `"meta"` |  | `"auto"` |  | how Prodigal models the genes: train on these records (single-genome, needs 20,000 bp and does best from 100,000), score with its 50 pre-trained models (metagenomic, any length), or pick by length. Values: auto (Auto, by length), single (Single genome (train)), meta (Metagenomic (pre-trained)). |
| `meta_models` | `"prodigal"` · `"prodigal-gv"` |  | `"prodigal"` |  | which pre-trained models compete in metagenomic mode: Prodigal's 50 (bacteria and archaea, tables 11 and 4), or prodigal-gv's 62, which add giant viruses and gut phages, three of them reading TAG as Gln (table 15). The winning model's table is the record's genetic code, reported with how far the best model under the next table fell behind. Values: prodigal (Prodigal (50)), prodigal-gv (prodigal-gv (62, viruses and table 15)). Only when mode is not single. |
| `translation_table` | `1` · `2` · `3` · `4` · `5` · `6` · `9` · `10` · `11` · `12` · `13` · `14` · `15` · `16` · `21` · `22` · `23` · `24` · `25` |  | `11` |  | NCBI translation table for single-genome mode (Prodigal -g); metagenomic models carry their own. Values: 1 (1 · Standard), 2 (2 · Vertebrate Mitochondrial), 3 (3 · Yeast Mitochondrial), 4 (4 · Mold Mitochondrial, Protozoan Mitochondrial, Coelenterate Mitochondrial, Mycoplasma, Spiroplasma), 5 (5 · Invertebrate Mitochondrial), 6 (6 · Ciliate Nuclear, Dasycladacean Nuclear, Hexamita Nuclear), 9 (9 · Echinoderm Mitochondrial, Flatworm Mitochondrial), 10 (10 · Euplotid Nuclear), 11 (11 · Bacterial, Archaeal and Plant Plastid), 12 (12 · Alternative Yeast Nuclear), 13 (13 · Ascidian Mitochondrial), 14 (14 · Alternative Flatworm Mitochondrial), 15 (15 · Blepharisma Macronuclear), 16 (16 · Chlorophycean Mitochondrial), 21 (21 · Trematode Mitochondrial), 22 (22 · Scenedesmus obliquus Mitochondrial), 23 (23 · Thraustochytrium Mitochondrial), 24 (24 · Rhabdopleuridae Mitochondrial), 25 (25 · Candidate Division SR1 and Gracilibacteria). Only when mode is not meta. |
| `use_record_code` | boolean |  | `true` |  | when the record carries a genetic code read off its own sequence (Genetic code, Use this code) or one is given as record_code, call genes under the Prodigal table that agrees with every codon it called, in place of the translation table; single-genome mode only. Only when mode is not meta. |
| `record_code` | object |  |  |  | a genetic code read off the record: infer_genetic_code's recordCode output. Without it the open record's own inferred code is used, if it has one. Only when mode is not meta. Advanced. |
| `closed_ends` | boolean |  | `false` |  | no gene may run off a record end (Prodigal -c): for complete, closed sequences. |
| `mask_n` | boolean |  | `false` |  | no gene may cross a run of 50 or more N (Prodigal -m): for scaffolds with gaps. |
| `force_non_sd` | boolean |  | `false` |  | train start sites on the free upstream motif even if the genome uses Shine–Dalgarno (Prodigal -n). Only when mode is not meta. Advanced. |
| `rna_genes` | `"both"` · `"trna"` · `"tmrna"` · `"none"` |  | `"both"` |  | which RNA genes ARAGORN searches for. Values: both (tRNA and tmRNA), trna (tRNA only), tmrna (tmRNA only). |
| `topology` | `"auto"` · `"circular"` · `"linear"` |  | `"auto"` |  | whether ARAGORN may call a gene across the origin: the open record's own topology, or as given (a FASTA has none, and is read as circular, ARAGORN's default). Values: auto (The record's own). Only when rna_genes is not none. |
| `trna_introns` | boolean |  | `false` |  | allow anticodon-loop introns up to 3,000 bases (ARAGORN -i), as in archaeal tRNAs; about ten times slower. Only when rna_genes is both or trna. |
| `pseudogenes` | boolean |  | `false` |  | report calls down to 95% of the default thresholds (ARAGORN -ps): possible pseudogenes, marked as such. Only when rna_genes is not none. Advanced. |
| `trna_model` | `"cytosolic"` · `"metazoan-mt"` · `"mammal-mt"` |  | `"cytosolic"` |  | ARAGORN's tRNA model: cytosolic (bacteria, archaea, plastids), or metazoan mitochondrial (-mt), which also finds tRNAs missing the D- or T-arm, with its mammalian variant (-mtmam). A mitochondrial model names anticodons under the translation table when NCBI calls it mitochondrial, otherwise under ARAGORN's own default for that model. Values: metazoan-mt (Metazoan mitochondrial), mammal-mt (Mammalian mitochondrial). Only when rna_genes is both or trna. |
| `trna_caller` | `"aragorn"` · `"trnascan"` |  | `"aragorn"` |  | who calls the tRNAs: ARAGORN's heuristic (fast; score is percent of its threshold), or tRNAscan-SE 2.0.13's covariance models (slower; score is bits, with isotype-specific models, pseudogene and truncation flags). ARAGORN still calls the tmRNAs. Values: trnascan (tRNAscan-SE). Only when rna_genes is both or trna. |
| `trnascan_domain` | `"bacteria"` · `"archaea"` · `"mammal-mt"` · `"vertebrate-mt"` · `"organelle"` |  | `"bacteria"` |  | tRNAscan-SE's bacterial (-B) or archaeal (-A) models (the archaeal search also finds non-canonical introns), its mammalian (-M mammal) or vertebrate (-M vert) mitochondrial isotype-specific models, which read anticodons under the vertebrate mitochondrial code and flag tRNAs whose anticodon and model disagree, or its other-organellar search (-O), one general model over the whole record for mitochondria and plastids of any lineage, anticodons under the standard code. ARAGORN's tRNA model must stay cytosolic. Values: bacteria (Bacterial), archaea (Archaeal), mammal-mt (Mammalian mitochondrial), vertebrate-mt (Vertebrate mitochondrial), organelle (Other organellar). Only when trna_caller is trnascan. |
| `rfam_ncrna` | boolean |  | `false` |  | also search every Rfam family (rRNAs, RNase P, SRP RNA, riboswitches, small RNAs) by Rfam's genome-annotation protocol: Infernal cmscan with each family's gathering threshold, keeping the best of overlapping hits. Slow (about 15 seconds per kb), so it takes at most 100,000 bases; reads every record as linear. |
| `relaxed_tmrna` | boolean |  | `false` |  | relaxed tmRNA resume-sequence search (ARAGORN -r). Only when rna_genes is both or tmrna. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `cds` | any |  | one row per protein-coding gene: record, 1-based start and end, strand, partial ends, start codon, RBS motif and spacer, GC, confidence, scores, protein |
| `rna` | any |  | one row per tRNA or tmRNA gene: record, 1-based start and end, strand, name, caller, score, anticodon and its position, intron, tag peptide, and for a tRNAscan-SE call its isotype model, HMM and structure scores, introns and notes |
| `ncrna` | any |  | one row per Rfam non-coding RNA gene, when the Rfam search ran: record, 1-based start and end, strand, family, accession, description, clan, bit score, gathering threshold, bias, E-value, overlap mark, truncated end |
| `cdsCount` | number |  | protein-coding genes called |
| `trnaCount` | number |  | tRNA genes called |
| `tmrnaCount` | number |  | tmRNA genes called |
| `gff` | string or null |  | Prodigal's GFF3 of the protein-coding genes |
| `proteins` | string or null |  | protein FASTA of every gene (Prodigal -a) |
| `cdsFasta` | string or null |  | nucleotide FASTA of every gene (Prodigal -d) |
| `aragorn` | string or null |  | ARAGORN's batch report with each call's secondary structure |
| `trnascan` | string or null |  | tRNAscan-SE's tabular output (--detail -H): bounds, isotype, anticodon, introns, bit, HMM and secondary-structure scores, isotype model, notes; empty when ARAGORN called the tRNAs |
| `trnascanStructures` | string or null |  | tRNAscan-SE's secondary structures (-f), one block per tRNA |
| `records` | any |  | per record: length, gene counts, the metagenomic model that won, and the best model's path score under each translation table that competed (best first: the first table is the record's genetic code) |
| `geneticCode` | number or null |  | the translation table the genes were called under: the trained table, or in metagenomic mode the first record's winning model's table (a record's genetic code, with prodigal-gv's models) |
| `codeHandOff` | any |  | the record's inferred genetic code and the Prodigal table the genes were called under, with why; null when no inferred code was used |
| `explanation` | any |  | the derivation chain: conclusion, interpretation and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_genes",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_insertion_sequences

**Find insertion sequences**: _Which insertion sequences does this record carry, of which families, where exactly do they start and end, and which are whole enough to move?_

Find the insertion sequences (IS elements, the smallest transposons) of the open bacterial, archaeal or plasmid DNA record: where each begins and ends, its family (IS1, IS3, IS4, IS5, IS21, IS200/IS605, …), its transposase gene, its terminal inverted repeats, and whether it is complete or a remnant. Genes are predicted from the sequence, so no annotation is needed; when the record does annotate mobile elements, the calls are compared with them. A plasmid takes seconds, a whole genome about a minute. To find repeats or transposon ends with no transposase, use find_repeats.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The DNA is bacterial, archaeal, phage or plasmid: genes are predicted with a prokaryotic model.
- An element is found by a transposase gene it carries, or as a copy of one that was.

**Does not:**
- The family is called, not the element's own ISfinder name.
- A remnant with no transposase left and no copy on the record is not found.
- Transposons that carry other genes, integrons and miniature elements are not called as such.
- A circular record is read as linear, so an element across its origin is missed or cut short.
- Complete means the length, copies and inverted repeats a working element has; it does not show that the element moves.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `complete_only` | boolean |  | `false` |  | leave out the elements that are cut short or have no convincing ends. |
| `max_evalue` | number |  | `1e-10` | 0–10 | weakest transposase match that can start an element. |
| `copy_identity` | number |  | `90` | 80–100 | how alike another stretch must be to count as a copy of an element. In %. |
| `search_near` | number |  | `150` | 10–5000 | how far outside a transposase gene the inverted repeats are first looked for. In bp. Advanced. |
| `search_far` | number |  | `500` | 10–5000 | how far outside the gene the second search reaches; the better repeat of the two is kept. In bp. Advanced. |
| `search_inside` | number |  | `150` | 0–5000 | how far into the gene either search may reach. In bp. Advanced. |
| `single_copy_evalue` | number |  | `1e-50` | 0–10 | an element with one copy whose transposase match is weaker than this is called partial. Advanced. |
| `tir_single` | number |  | `13` | 1–100 | identical bases the inverted repeats of a single-copy element need for it to be complete. Advanced. |
| `tir_gapped` | number |  | `20` | 1–100 | the same when the two repeats align with a gap. Advanced. |
| `tir_copies` | number |  | `10` | 1–100 | the same for an element with more than one copy. Advanced. |
| `merge_distance` | number |  | `100` | 0–5000 | two IS200/IS605 genes this close are one element with two genes. In bp. Advanced. |
| `overlap` | number |  | `0.5` | 0.05–1 | two calls sharing this fraction of the shorter one are one element. Advanced. |
| `exhaustive` | boolean |  | `false` |  | score every gene against every profile with no prefilter. Many times slower; needed only for matches weaker than 1e-10. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `elements` | any |  | one row per insertion sequence, by position: begin and end (1-based inclusive), family, profile cluster, copies merged, terminal inverted repeats, transposase gene, strand, E-value, complete or not and why not, and the mobile_element the record already annotates there |
| `count` | number |  | insertion sequences found |
| `completeCount` | number |  | those called complete |
| `families` | any |  | one row per family: elements, complete elements, bases and percent of the record |
| `annotation` | any |  | the calls against the record's own mobile_element features: how many were found again, which were not, and how many calls have none. Empty when the record annotates none |
| `tsv` | string |  | the table in ISEScan's own .tsv columns |
| `gff` | string |  | the elements and their inverted repeats as GFF3 |
| `record` | object or null |  | the open record with each element written on as a mobile_element and its inverted repeats as repeat_region features. Empty when none was found |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, cautions and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_insertion_sequences",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_metabolite_features

**Find metabolite features**: _Which ions are in these LC-MS runs, at what mass and retention time, and how much of each is in every sample?_

Process untargeted LC-MS runs (centroided mzML) into one feature table: mass traces, chromatographic peaks, isotopes and charge in every run, retention-time alignment, linking across runs, gap filling from the raw signal, peak-quality measures, and the isotopes, adducts and in-source fragments that belong to one compound. Its `table` is what annotate_metabolite_masses and compare_metabolite_groups read.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The spectra are centroided and the runs share one chromatographic method and one ionization mode.
- The noise threshold is set for the instrument: its default suits an Orbitrap's intensity scale, and a time-of-flight instrument needs a much lower one.

**Does not:**
- Quantities are relative between samples, never concentrations.
- Ion mobility and profile data are not read, and no batch or run-order drift is corrected.

**Validated:** against the reference implementation by 5 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `runs` | object[] | **yes** |  |  | one object per sample: `name`, `mzml` (the centroided mzML file's text) and optionally `group`, the condition compare_metabolite_groups will test. |
| `polarity` | `"positive"` · `"negative"` |  | `"positive"` |  | ionization mode the runs were recorded in; it decides which adducts are looked for. |
| `mass_error_ppm` | number |  | `5` | 0.5–100 | how far a centroid may sit from its ion's running mass. In ppm. |
| `noise_threshold` | number |  | `10000` | ≥ 0 | centroids at or below this intensity are ignored. |
| `peak_width` | number |  | `10` | 0.5–120 | expected width of a chromatographic peak at half its height; sets the smoothing. In s. |
| `min_peak_width` | number |  | `3` | ≥ 0 | peaks narrower than this at half height are dropped. In s. |
| `max_peak_width` | number |  | `60` | ≥ 1 | peaks wider than this at half height are dropped. In s. |
| `max_charge` | number |  | `3` | 1–10 | highest charge state tried when isotopes are assembled. |
| `isotope_model` | `"2%"` · `"5%"` · `"none"` |  | `"5%"` |  | refuse isotope patterns no metabolite formula could give, judged by a classifier trained at this intensity error. Values: 2% (Strict (2% error)), 5% (Standard (5% error)), none (Off). |
| `align` | boolean |  | `true` |  | correct each run's drift against the run with most features. |
| `link_seconds` | number |  | `15` | ≥ 1 | retention-time distance within which two runs' features can be one ion. In s. |
| `link_ppm` | number |  | `10` | ≥ 0.5 | mass distance within which two runs' features can be one ion. In ppm. |
| `quantity` | `"window"` · `"picked"` |  | `"window"` |  | read every sample through one shared window, which fills gaps, or report only the peaks picked in each sample. Values: window (Same window in every sample), picked (Picked peaks only). |
| `window_seconds` | number |  | `15` | ≥ 1 | half the width of the window each sample is read through. In s. Only when quantity is window. |
| `min_runs` | number |  | `1` | ≥ 1 | drop ions picked in fewer runs than this. |
| `adduct_seconds` | number |  | `2` | ≥ 0 | retention-time distance within which ions can be adducts of one compound. In s. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | string |  | the feature table as tab-separated text: one ion per line, its measures, then one column per sample |
| `features` | any |  | every ion: m/z, retention time (s), charge, quality, quantities per run, the compound it belongs to and as which isotope and adduct |
| `compounds` | any |  | ions grouped into compounds, with the neutral mass they agree on |
| `groups` | any |  | each run's group in the table's column order, for compare_metabolite_groups; empty when no run names one |
| `runs` | any |  | each run: features picked, and how its retention times were corrected |
| `count` | number |  | ions in the table |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_metabolite_features",
  "arguments": {
    "runs": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_orfs

**Find ORFs**: _Which open reading frames does this molecule carry, on both strands?_

Find open reading frames on BOTH strands of the subject (origin-spanning when circular).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The start and stop codons are the chosen code's; a circular molecule's frames wrap the origin.

**Does not:**
- An ORF is a reading frame, not a gene: no promoter, RBS or expression evidence is involved.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `min_size` | number |  | `300` | 30–10000 | minimum ORF size. In bp. |
| `alternative_starts` | boolean |  | `false` |  | also accept GTG/CTG as start codons (not just ATG). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `orfs` | any |  | the ORFs (start, end, frame, strand) |
| `count` | number |  | number of ORFs found |
| `longest` | number | bp | length of the longest ORF in bp |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_orfs",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_primer_snps

**Find primer SNPs**: _Which known dbSNP variants sit under these primers, and how far is each from the 3' end?_

Find known SNPs under primers, the check NCBI Primer-BLAST makes with "Primer binding site may not contain known SNP". The template is placed on the UCSC assembly it was cut from, and the placement is proved by comparing the assembly's own sequence with the template; dbSNP 155 is then read over that span from the UCSC Genome Browser, and every primer is reported with the SNPs under it and each one's distance from the 3' end. `excluded` is the SNP spans in the form design_primer_pairs takes, to design around them. The template's sequence does not leave the machine; the assembly, chromosome and span are sent to UCSC.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Assumes:**
- The template is placed on the UCSC assembly named, and the placement is proved by comparing sequence.
- dbSNP 155 as the UCSC Genome Browser serves it.

**Does not:**
- Needs the network; only templates placed on a UCSC assembly can be checked.

**Not yet validated:** The placement and the 3'-distance arithmetic are tested, but no golden grades the SNP list against Primer-BLAST's own.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `assembly` | string | **yes** |  |  | the UCSC assembly id the template was cut from (hg38, mm39, danRer11…). |
| `position` | string | **yes** |  |  | where the template sits in that assembly, as chromosome:position, 1-based: the lowest assembly coordinate the template covers. The check finds which strand the template reads on itself. |
| `snp_set` | `"dbSnp155Common"` · `"dbSnp155"` · `"dbSnp155ClinVar"` |  | `"dbSnp155Common"` |  | `dbSnp155Common`: About 15 million variants with a minor allele frequency of at least 1% in 1000 Genomes Phase 3. The default. `dbSnp155`: Every mapped variant: 1.06 billion locations on hg38, so few primers avoid them all. `dbSnp155ClinVar`: About 820,000 variants ClinVar mentions, benign and pathogenic alike. |
| `pairs` | object[] |  |  |  | the pairs to check, as design_primer_pairs' `pairs` output (each with forward and reverse start/end on the template). |
| `forward` | string |  |  |  | a forward primer to locate on the template by exact match, when no `pairs` are given. |
| `reverse` | string |  |  |  | a reverse primer to locate by exact match of its reverse complement. |
| `template` | string |  |  |  | the sequence the primers sit on. Left empty, the open record is used. |
| `window_start` | number |  |  | ≥ 1 | 1-based first base of the template span to check. Unset = the whole template. Advanced. |
| `window_end` | number |  |  | ≥ 1 | 1-based last base of the span to check. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `primers` | any |  | every primer checked: its name, span on the template, strand, and the SNPs under it with rsID, alleles, minor allele frequency and distance from the 3′ end (1 = the 3′ base) |
| `snps` | any |  | every SNP in the span, placed on the template (0-based, end-exclusive), with alleles as they read on the template's strand and whether the template spells dbSNP's reference allele there |
| `excluded` | any |  | the SNP spans, for design_primer_pairs' `excluded` |
| `flagged` | number |  | how many primers sit on at least one known SNP |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_primer_snps",
  "arguments": {
    "assembly": "<string>",
    "position": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_repeats

**Find repeats**: _Where does this sequence repeat itself: which stems can fold back, which stretches are palindromic across a loop, which are tandem arrays of a period, which stretches occur again elsewhere in the same orientation, where a transposon's two inverted ends and the duplication beside them lie, and whether the sequenced molecules carry each annotated mobile element or have lost it, and does each end of the sequence reach a telomere?_

Find the repeated structure of the open DNA record: inverted repeats (stems that can fold back, with mismatches and gaps scored by dynamic programming), gapped palindromes (an exact or near-exact stem, a loop, and its reverse complement) tandem arrays twice over (Tandem Repeats Finder, whose copies may differ by insertions and deletions, with period, copy number, consensus, percent matches and indels, and score; and EMBOSS etandem, substitutions only) and direct repeats (every maximal pair of identical copies at least a given length, near or far apart, such as the copies of an insertion sequence, optionally extended by X-drop or greedy edit-distance alignment into near-exact pairs whose copies differ by substitutions and indels, and optionally limited to copies within a distance of each other). The EMBOSS finders run with EMBOSS's own parameters and match its programs hit for hit; Tandem Repeats Finder runs at Benson's recommended parameters (2 7 7 80 10 50 500) and matches TRF 4.09.1 field for field; the direct repeats match GenomeTools gt repfind (-f, and -extendxdrop or -extendgreedy for near-exact pairs) line for line; and, when asked, transposon ends: pairs of terminal inverted repeats with the target-site duplication beside them, matching GenomeTools gt tirvish line for line; and, given the run's reads, whether each annotated mobile element is present or excised in the sequenced molecules: reads across its two ends against reads across the empty site its removal would leave, counted as exact k-mers on both strands and matching Jellyfish 2.3.1 count for count; and, given the telomeric repeat unit, whether each end of a linear sequence is capped by a telomere on the strand a chromosome end carries it, matching tidk 0.5.1 ends line for line.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- The record is DNA read on the given strand; an inverted repeat or palindrome is reported once, on this strand.
- Scores are EMBOSS's: +match per complementary pair and the mismatch and gap costs given, not a free energy; a high score is a candidate hairpin, not a predicted fold.

**Does not:**
- Tandem Repeats Finder's detection criteria exist for match probability 80 % and 75 % only, and periods up to 2,000 bp; the etandem finder allows substitutions only.
- An inverted repeat whose arms lie further apart than the span is not looked for.
- A near-exact direct repeat is found only around an exact seed at least the minimum copy length long, and reaches no further than the extension does; under X-drop, identity is gt's estimate from the alignment score.
- A transposon end is found only from an exact inverted seed of the seed length whose two copies lie within the distance window; its TSD is the nearest exact match beside the ends, and a short one (2–3 bp) is found by chance nearly always.
- Excision evidence counts k-mers, not alignments: a read reaches a junction only through an exact k-mer, so a junction whose reads carry an error within every spanning k-mer is under-counted, and a removed span must be given exactly, to the base.
- A telomere is looked for only as the unit given, at the two ends of the whole record whatever the region; the unit is not discovered, and a telomere of another unit reads as absent.
- No repeat library is searched: transposon families (Dfam, RepeatMasker) are not identified, only the repeated structure itself.
- Low-complexity masking (DUST) is the Contamination screen's, through mask_sequence.

**Validated:** against the reference implementation by 10 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `inverted` | boolean |  | `true` |  | find stems that can fold back on themselves (EMBOSS einverted). |
| `inverted_threshold` | number |  | `50` | ≥ 0 | report a stem scoring at least this (einverted -threshold). Only when inverted is true. |
| `inverted_match` | number |  | `3` | ≥ 0 | score of a complementary pair (einverted -match). Only when inverted is true. Advanced. |
| `inverted_mismatch` | number |  | `-4` | ≤ 0 | score of a non-complementary pair, zero or negative (einverted -mismatch). Only when inverted is true. Advanced. |
| `inverted_gap` | number |  | `12` | ≥ 0 | cost of a gap in either arm (einverted -gap). Only when inverted is true. Advanced. |
| `inverted_span` | number |  | `2000` | ≥ 2 | furthest a stem's right arm may end from its left arm's start (einverted -maxrepeat). In bp. Only when inverted is true. |
| `palindromes` | boolean |  | `true` |  | find stems and their reverse complement across a loop (EMBOSS palindrome). |
| `palindrome_min_length` | number |  | `10` | ≥ 1 | shortest stem reported (palindrome -minpallen). In bp. Only when palindromes is true. |
| `palindrome_max_length` | number |  | `100` | ≥ 1 | longest stem reported (palindrome -maxpallen); longer stems are still found and still hide the shorter ones inside them. In bp. Only when palindromes is true. Advanced. |
| `palindrome_max_loop` | number |  | `100` | ≥ 0 | longest loop between the two arms (palindrome -gaplimit). In bp. Only when palindromes is true. |
| `palindrome_mismatches` | number |  | `0` | ≥ 0 | mismatched pairs allowed in a stem (palindrome -nummismatches). Only when palindromes is true. |
| `palindrome_nested` | boolean |  | `true` |  | keep a stem that overlaps a longer one on both arms (palindrome -overlap); off keeps only the longest. Only when palindromes is true. Advanced. |
| `tandem` | boolean |  | `true` |  | find tandem arrays with substituted copies (EMBOSS etandem). |
| `tandem_min_period` | number |  | `10` | ≥ 2 | shortest repeat unit looked for (etandem -minrepeat). In bp. Only when tandem is true. |
| `tandem_max_period` | number |  |  | ≥ 2 | longest repeat unit looked for (etandem -maxrepeat); unset = the shortest period only. In bp. Only when tandem is true. |
| `tandem_threshold` | number |  | `20` |  | report an array scoring at least this: +1 per base agreeing with the consensus, −1 otherwise (etandem -threshold). Only when tandem is true. |
| `tandem_n_mismatch` | boolean |  | `false` |  | count an N (or any non-ACGT base) against the array instead of letting it join the consensus columns (etandem -mismatch). Only when tandem is true. Advanced. |
| `tandem_uniform` | boolean |  | `false` |  | report arrays whose consensus is one repeated letter, such as poly(A) (etandem -uniform). Only when tandem is true. Advanced. |
| `trf` | boolean |  | `true` |  | find tandem arrays whose copies may differ by substitutions, insertions and deletions (Benson's TRF). |
| `trf_min_score` | number |  | `50` | ≥ 1 | report an array whose alignment scores at least this (TRF Minscore). Only when trf is true. |
| `trf_max_period` | number |  | `500` | 1–2000 | longest period reported, at most 2,000 (TRF MaxPeriod). In bp. Only when trf is true. |
| `trf_match` | number |  | `2` | ≥ 1 | alignment score of a match (TRF Match). Only when trf is true. Advanced. |
| `trf_mismatch` | number |  | `7` | ≥ 0 | cost of a mismatch, positive (TRF Mismatch). Only when trf is true. Advanced. |
| `trf_indel` | number |  | `7` | ≥ 0 | cost of an inserted or deleted base, positive (TRF Delta). Only when trf is true. Advanced. |
| `trf_match_probability` | `"80"` · `"75"` |  | `"80"` |  | expected identity between adjacent copies that sets the detection criteria (TRF PM); TRF ships criteria for 80 % and 75 % only. Only when trf is true. Advanced. |
| `trf_indel_probability` | number |  | `10` | 1–100 | expected rate of indels between copies, which widens the period range a candidate is compared against (TRF PI). In %. Only when trf is true. Advanced. |
| `trf_keep_redundant` | boolean |  | `false` |  | keep an array that is a multiple of a better-scoring array it overlaps by 90 % or more (TRF -r). Only when trf is true. Advanced. |
| `trf_max_array` | number |  | `2000000` | ≥ 1 | longest tandem array the alignment may extend over (TRF -l, in bases here). In bp. Only when trf is true. Advanced. |
| `direct` | boolean |  | `true` |  | find every maximal pair of identical copies in the same orientation (GenomeTools gt repfind -f). |
| `direct_min_length` | number |  | `20` | ≥ 1 | shortest exact copy reported, and the shortest seed a near-exact pair grows from (gt repfind -l). In bp. Only when direct is true. |
| `direct_max_apart` | number |  | `0` | ≥ 0 | keep only pairs whose copies lie at most this many bases apart, such as target-site duplications; 0 keeps every distance. In bp. Only when direct is true. |
| `direct_near_exact` | boolean |  | `false` |  | extend every exact pair to both sides by X-drop alignment, so copies that differ by substitutions, insertions and deletions are reported whole (gt repfind -extendxdrop). Only when direct is true. |
| `direct_min_identity` | number |  | `80` | 70–99 | keep a near-exact pair at least this identical; also picks the X-drop cutoff and the polishing strictness, or the greedy trimming (gt repfind -minidentity). In %. Only when direct_near_exact is true. |
| `direct_extension` | `"xdrop"` · `"greedy"` |  | `"xdrop"` |  | how each exact pair grows: X-drop alignment, scored (gt repfind -extendxdrop), or greedy edit-distance alignment with front trimming (gt repfind -extendgreedy). Only when direct_near_exact is true. Advanced. |
| `direct_sensitivity` | number |  | `97` | 90–100 | how far the extension may run through poorer stretches: picks X, or the greedy trimming pair, from GenomeTools' table for the identity (the argument of gt repfind -extendxdrop or -extendgreedy). In %. Only when direct_near_exact is true. Advanced. |
| `direct_xdrop` | number |  | `0` | 0–10 | stop extending once the score falls this far below the best seen; 0 takes GenomeTools' table value, 3–7 (gt repfind -xdropbelow). Above the table's range one extension can run through a whole repeat-rich genome: gt itself did not finish a 2.4 Mb genome at 8. Only when direct_extension is xdrop. Advanced. |
| `direct_polish` | boolean |  | `true` |  | re-align each extended pair and cut it back to its last end whose recent columns still match well; off reports the raw X-drop extent (gt repfind -noxpolish). Only when direct_extension is xdrop. Advanced. |
| `direct_history` | number |  | `60` | 0–64 | how many recent alignment columns each greedy front entry remembers when judging whether to trim it (gt repfind -history). In columns. Only when direct_extension is greedy. Advanced. |
| `direct_match_history` | number |  | `0` | 0–100 | trim a front entry whose remembered columns hold fewer matches than this; 0 takes GenomeTools' table value (gt repfind -percmathistory). In %. Only when direct_extension is greedy. Advanced. |
| `direct_max_length_lag` | number |  | `0` | ≥ 0 | trim a front entry whose aligned length falls this far behind the longest; 0 takes GenomeTools' table value. Set without matches in history, gt trims on length alone and an extension can run for minutes (gt repfind -maxalilendiff). In bp. Only when direct_extension is greedy. Advanced. |
| `tir` | boolean |  | `false` |  | find pairs of terminal inverted repeats with a target-site duplication outside them, the signature of a DNA transposon or insertion sequence (GenomeTools gt tirvish). |
| `tir_min_length` | number |  | `100` | ≥ 1 | shortest terminal inverted repeat kept (gt tirvish -mintirlen); bacterial insertion sequences carry 10–40 bp TIRs, eukaryotic DNA transposons longer ones. In bp. Only when tir is true. |
| `tir_max_length` | number |  | `1000` | ≥ 1 | longest terminal inverted repeat, and how far an extension may run (gt tirvish -maxtirlen). In bp. Only when tir is true. |
| `tir_min_distance` | number |  | `500` | ≥ 1 | smallest distance between the seeds of the two ends (gt tirvish -mintirdist). In bp. Only when tir is true. |
| `tir_max_distance` | number |  | `10000` | ≥ 1 | largest distance between the seeds of the two ends, about the longest element looked for (gt tirvish -maxtirdist). In bp. Only when tir is true. |
| `tir_similarity` | number |  | `85` | 0–100 | keep an element whose two TIRs are at least this similar: 100 × (1 − edit distance ÷ the longer TIR) (gt tirvish -similar). In %. Only when tir is true. |
| `tir_overlaps` | `"best"` · `"longest"` · `"no"` · `"all"` |  | `"best"` |  | what to keep when candidate elements overlap (gt tirvish -overlaps). Values: best (Most similar), no (None of them). Only when tir is true. |
| `tir_seed` | number |  | `20` | ≥ 5 | shortest exact inverted match an element grows from (gt tirvish -seed). In bp. Only when tir is true. Advanced. |
| `tir_min_tsd` | number |  | `2` | ≥ 2 | shortest target-site duplication accepted (gt tirvish -mintsd). In bp. Only when tir is true. Advanced. |
| `tir_max_tsd` | number |  | `11` | ≥ 3 | a target-site duplication this long or longer is ignored (gt tirvish -maxtsd). In bp. Only when tir is true. Advanced. |
| `tir_vicinity` | number |  | `60` | 1–500 | bases searched for the duplication on each side of each outer end (gt tirvish -vic). In bp. Only when tir is true. Advanced. |
| `tir_xdrop` | number |  | `5` | ≥ 0 | stop extending a TIR once its score falls this far below the best seen (gt tirvish -xdrop). Only when tir is true. Advanced. |
| `tir_match` | number |  | `2` | ≥ 1 | extension score of a matching pair (gt tirvish -mat). Only when tir is true. Advanced. |
| `tir_mismatch` | number |  | `-2` | ≤ -1 | extension score of a mismatch, negative (gt tirvish -mis). Only when tir is true. Advanced. |
| `tir_insertion` | number |  | `-3` | ≤ -1 | extension score of an inserted base, negative (gt tirvish -ins). Only when tir is true. Advanced. |
| `tir_deletion` | number |  | `-3` | ≤ -1 | extension score of a deleted base, negative (gt tirvish -del). Only when tir is true. Advanced. |
| `excision` | boolean |  | `false` |  | count the reads that span each mobile_element feature's ends (the element present) and the junction its removal would leave (the element excised), from k-mers in the reads. |
| `excision_reads` | string |  |  |  | every read of the run, both mates, as FASTQ or FASTA. Only when excision is true. |
| `excision_k` | number |  | `25` | 15–26 | length of the k-mers that must span a junction to count it, 15–26; the junction is read through k − 1 bases on each side. In bp. Only when excision is true. Advanced. |
| `excision_with_tsd` | boolean |  | `true` |  | remove one copy of the direct repeat flanking the element along with it, as a precise excision between target-site duplications does; off removes the annotated span only. Only when excision is true. |
| `excision_max_tsd` | number |  | `20` | 1–50 | longest flanking direct repeat looked for. In bp. Only when excision_with_tsd is true. Advanced. |
| `telomere` | boolean |  | `false` |  | check whether each end of a linear sequence is capped by a run of the telomeric repeat, on the right strand (tidk ends). |
| `telomere_unit` | string |  |  |  | the organism's telomeric repeat, in any rotation and on either strand, A, C, G and T only (tidk --string). Only when telomere is true. |
| `telomere_min_length` | number |  | `200` | ≥ 1 | shortest block called a telomere (tidk --min-length). In bp. Only when telomere is true. |
| `telomere_max_offset` | number |  | `1000` | ≥ 0 | a block further than this from its end does not cap it (tidk --max-offset). In bp. Only when telomere is true. |
| `telomere_window` | number |  | `10000` | ≥ 1 | bases searched at each end (tidk --window). In bp. Only when telomere is true. Advanced. |
| `telomere_error_tolerant` | boolean |  | `true` |  | extend a run through substitutions and indels; off counts exact copies only (tidk --exact). Only when telomere is true. Advanced. |
| `region_start` | number |  |  | ≥ 0 | 0-based inclusive start of the region to scan for repeats. Unset = the whole sequence; pass the selection's start to scope to it. Advanced. |
| `region_end` | number |  |  | ≥ 0 | 0-based inclusive end. Unset = the whole sequence. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `inverted` | any |  | one row per inverted repeat: score, matches, pairs, percent, gaps, both arms (1-based inclusive; the right arm descending) and the alignment |
| `palindromes` | any |  | one row per gapped palindrome: both arms (1-based inclusive; the right arm descending), the stem and the match line |
| `tandem` | any |  | one row per tandem array, highest score first: score, start, end (1-based inclusive), period, copies, percent identity and consensus |
| `trf` | any |  | one row per Tandem Repeats Finder array, in TRF's order: start, end (1-based inclusive), period, copies, consensus size, percent matches and indels, score, percent A/C/G/T, entropy, consensus and the array's bases |
| `direct` | any |  | one row per direct repeat pair, by position: each copy's length, start and end (1-based inclusive), and for a near-exact pair the alignment score, edit distance and percent identity (an exact pair: score null, 0 edits, 100 %) |
| `tir` | any |  | one row per transposon-end candidate, by position: both terminal inverted repeats (1-based inclusive), the target-site duplication's length and bases, and the TIR similarity |
| `excision` | any |  | one row per mobile_element feature: the element (1-based inclusive), the flanking direct repeat and the last base removed with it, the read support (median count over the diagnostic k-mers) across the empty site and across each end, the excised fraction, and every junction k-mer with its counts in the record and in the reads |
| `telomere` | any |  | two rows, the start then the end of the record: status (present, absent, wrong_strand or not_terminal), the block's span (1-based inclusive), its distance from the end, the strand it reads, and whether it runs to the edge of the search window |
| `repeatCount` | number |  | hits across every finder that ran (a direct pair and a TIR element count once) |
| `reports` | any |  | each finder's report as its program writes it (einverted .inv, palindrome, etandem -origfile, TRF -ngs .dat, gt repfind lines, one per seed, gt tirvish GFF3, tidk .ends.tsv), over the scanned stretch |
| `explanation` | any |  | the derivation chain: conclusion, interpretation and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_repeats",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_dose_response

**Fit dose response**: _What dose gives half the effect, and how sure is that number?_

IC50 or EC50 from a dose-response experiment, with the whole curve: six sigmoid families (four- and five-parameter logistic, Weibull 1 and 2, log-normal, Brain-Cousens hormesis), any effective dose relative to the control or absolute on the response scale, and its profile, log or delta interval. Several curves at once share the slope and the limits where the experiment says they are the same, and are then compared for parallelism and relative potency. Reports the fitted parameters with intervals, the drawn curve with its confidence band, lack of fit against the replicates, a test against a flat line, and the ranking of every family by small-sample AIC. Validated against R's drc 4.0-0 on 78 curves from 22 of its datasets.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The readings are a response measured at known doses, with independent errors of constant spread unless a weighting is chosen.
- The curve chosen is the shape the biology has: a four-parameter logistic is symmetric on the log-dose scale, and the asymmetric families are not.
- A dose of zero is the untreated control, and a relative effect is measured from it.

**Does not:**
- An effective dose outside the doses tested is extrapolated, and is reported as such rather than withheld.
- Binomial and count responses are not fitted here: this is least squares on a continuous reading.
- A ratio of potencies means one thing only when the curves are parallel, which the comparison tests rather than assumes.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the readings as a table with a header row: either a column of doses and a column of responses (with an optional column naming the curve), or doses in the first column and one column per curve, or a plate grid read against a plate map. A unit in a header, such as "dose (nM)", is carried through. |
| `layout` | `"long"` · `"wide"` · `"plate"` |  |  |  | how to read the table; left unset it is read from the header. Values: long (One row per reading), wide (Doses first, one column each), plate (Plate grid with a map). |
| `plate_map` | string |  |  |  | what each well holds, one row per well: a "well" column, a dose or concentration column, and optionally a name column and a dilution. A well named "blank" is a blank. Only when layout is plate. |
| `subtract_blank` | boolean |  | `false` |  | subtract the mean of the blank wells from every reading. Only when layout is plate. |
| `x_column` | string |  |  |  | the column holding the doses, when its header does not say so. Advanced. |
| `y_column` | string |  |  |  | the column holding the responses, when its header does not say so; naming it reads the table as one row per reading. Advanced. |
| `series_column` | string |  |  |  | the column naming the curve of each reading. Advanced. |
| `exclude` | string |  |  |  | readings to leave out of the fit, still reported: a table row (the header is row 1) or a well, with the series in front where only one is meant, separated by commas, such as `7, drug A:12`. |
| `x_unit` | string |  |  |  | the unit of the doses, printed with every value read off that axis; left unset it is read from the header. Advanced. |
| `replicates` | boolean |  | `false` |  | treat every column (or series) of the table as repeats of one experiment, fitted as one curve. |
| `family` | `"logistic"` · `"logistic5"` · `"weibull1"` · `"weibull2"` · `"lognormal"` · `"hormesis"` |  | `"logistic"` |  | the curve's shape. Values: logistic (Logistic (Hill)), logistic5 (Logistic, five-parameter), lognormal (Log-normal (probit)), hormesis (Hormesis (Brain-Cousens)). |
| `bottom` | number |  |  |  | hold the lower limit at this response instead of fitting it, when a control pins it. |
| `top` | number |  |  |  | hold the upper limit at this response instead of fitting it. |
| `slope` | number |  |  |  | hold the slope instead of fitting it; positive rises with dose, and for the logistic it is the Hill slope. |
| `share` | string |  |  |  | with several curves, the parameters they have in common, fitted jointly: any of slope, bottom, top. |
| `effects` | string |  |  |  | further effective doses: percentages of the effect such as `10, 90`, or responses on the reading's own scale such as `y=1.5`. |
| `compare_to` | string |  |  |  | with several curves, the reference the others are compared against for parallelism and relative potency. |
| `substrate` | number |  |  | ≥ 0 | the substrate (or labelled ligand) concentration the inhibition was measured at, to turn the IC50 of a competitive inhibitor into a Ki (Cheng and Prusoff). Advanced. |
| `km` | number |  |  | ≥ 0 | the Km of that substrate, or the Kd of the labelled ligand, in the same unit. Advanced. |
| `weighting` | `"none"` · `"1/y"` · `"1/y2"` |  | `"none"` |  | how the scatter grows with the signal; the weights come from the fitted value, iterated. Values: none (None: every reading weighs the same), 1/y (1/Y: scatter grows with the signal), 1/y2 (1/Y²: scatter grows with the signal squared). |
| `show_readings` | `"all"` · `"mean_se"` · `"mean_sd"` |  | `"all"` |  | draw every reading, or one mark per concentration with a bar for its spread; the fit is unchanged either way. Values: all (Every reading), mean_se (Mean with standard error), mean_sd (Mean with standard deviation). |
| `interval` | `"profile"` · `"log"` · `"delta"` |  | `"profile"` |  | how the interval around a fitted quantity is found. A profile interval refits the model many times per parameter, so a plate of wells takes seconds rather than a moment. Values: profile (Profile likelihood (asymmetric, slowest)), log (Delta method on the log scale), delta (Delta method (symmetric)). |
| `level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval reported. |
| `rank_families` | boolean |  | `false` |  | also fit every family to the first curve and rank them by small-sample AIC. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ic50` | number or null |  | the half-maximal dose (IC50 or EC50) of the first curve, in the doses' own scale |
| `potencies` | any[] |  | the half-maximal dose of every curve with its standard error, interval and unit |
| `curves` | any |  | every curve: direction, half-maximal and further doses, Ki when asked for, parameters, lack of fit and goodness of fit. A limit the doses do not pin is null |
| `points` | any |  | every reading with its fitted value, residual, whether it was left out, and the place `exclude` knows it by |
| `curvePlot` | object or null |  | the fitted curves on a log dose axis, with the readings and each half-maximal dose |
| `curvePlot.x` | number[] |  |  |
| `curvePlot.series` | object[] |  |  |
| `curvePlot.series[].name` | string |  |  |
| `curvePlot.series[].y` | (number or null)[] |  |  |
| `curvePlot.xLabel` | string |  |  |
| `curvePlot.yLabel` | string |  |  |
| `curvePlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `curvePlot.title` | string |  |  |
| `curvePlot.rules` | object[] |  |  |
| `curvePlot.rules[].y` | number |  |  |
| `curvePlot.rules[].label` | string |  |  |
| `curvePlot.xScale` | `"linear"` · `"log"` |  |  |
| `curvePlot.xRules` | object[] |  |  |
| `curvePlot.xRules[].x` | number |  |  |
| `curvePlot.xRules[].label` | string |  |  |
| `curvePlot.xRules[].name` | string |  |  |
| `curvePlot.points` | object[] |  |  |
| `curvePlot.points[].name` | string |  |  |
| `curvePlot.points[].x` | number[] |  |  |
| `curvePlot.points[].y` | number[] |  |  |
| `curvePlot.points[].excluded` | boolean[] |  |  |
| `curvePlot.points[].flagged` | boolean[] |  |  |
| `curvePlot.points[].low` | (number or null)[] |  |  |
| `curvePlot.points[].high` | (number or null)[] |  |  |
| `curvePlot.points[].places` | string[] |  |  |
| `curvePlot.bands` | object[] |  |  |
| `curvePlot.bands[].name` | string |  |  |
| `curvePlot.bands[].low` | (number or null)[] |  |  |
| `curvePlot.bands[].high` | (number or null)[] |  |  |
| `diagnostics` | any |  | per curve: the readings more than three residual standard deviations off the fitted curve, each with the place `exclude` takes and its standardized residual, and how many distinct doses sit below and above the half-maximal dose |
| `reportable` | any |  | per curve: the value to report (a bound where the doses do not contain the half-maximal dose) and every reporting criterion with the measurement it rests on, against the EU-OPENSCREEN screening guidelines |
| `plateQuality` | any |  | the plate's Z' from the wells its map names as maximum- and minimum-signal controls, with the 0.5 threshold; empty unless the readings came from such a plate |
| `comparisons` | any |  | parallelism, relative potency and identity against the reference; empty unless a reference is named |
| `ranking` | any |  | every family by small-sample AIC with its Akaike weight; empty unless ranking is asked for |
| `refusals` | any |  | curves that could not be fitted, each with the reason; empty when every one was |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_dose_response",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_enzyme_kinetics

**Fit enzyme kinetics**: _What are Vmax, Km and the inhibition constant, and which mechanism do these rates support?_

Michaelis-Menten and the mechanisms around it, from initial rates: one substrate (Michaelis-Menten, Hill, substrate inhibition) or substrate with inhibitor (competitive, noncompetitive, uncompetitive, mixed), each fitted to the rates themselves rather than to a straight-line transform. Reports Vmax, Km and the inhibition constants with their intervals, kcat and kcat/Km when the enzyme concentration is given, the Lineweaver-Burk, Hanes-Woolf and Eadie-Hofstee lines as diagnostics, and a ranking of the mechanisms by small-sample AIC with the F test against the model that contains them. Tight-binding inhibition takes Morrison's quadratic, which does not assume free inhibitor equals total. Validated against R's nls on Puromycin, nlstools' vmkm and vmkmki, and drc's MM.3.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each rate is an initial velocity, measured while substrate depletion is negligible.
- Enzyme concentration is far below Km in every model but the tight-binding one.
- The errors are independent with constant spread unless a weighting is chosen.

**Does not:**
- Vmax is extrapolated when the substrate never saturates the enzyme; the standard errors say so rather than the fit refusing.
- The ranking compares mechanisms on these rates alone: distinguishing them needs inhibitor at more than one concentration.
- Progress curves (product against time) are not fitted here, only initial rates.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the readings as a table with a header row: either a column of substrate concentrations and a column of rates (with an optional column naming the inhibitor concentration), or substrate concentrations in the first column and one column per inhibitor concentration, or a plate grid read against a plate map. A unit in a header, such as "dose (nM)", is carried through. |
| `layout` | `"long"` · `"wide"` · `"plate"` |  |  |  | how to read the table; left unset it is read from the header. Values: long (One row per reading), wide (Substrate concentrations first, one column each), plate (Plate grid with a map). |
| `plate_map` | string |  |  |  | what each well holds, one row per well: a "well" column, a dose or concentration column, and optionally a name column and a dilution. A well named "blank" is a blank. Only when layout is plate. |
| `subtract_blank` | boolean |  | `false` |  | subtract the mean of the blank wells from every reading. Only when layout is plate. |
| `x_column` | string |  |  |  | the column holding the substrate concentrations, when its header does not say so. Advanced. |
| `y_column` | string |  |  |  | the column holding the rates, when its header does not say so; naming it reads the table as one row per reading. Advanced. |
| `series_column` | string |  |  |  | the column naming the inhibitor concentration of each reading. Advanced. |
| `exclude` | string |  |  |  | readings to leave out of the fit, still reported: a table row (the header is row 1) or a well, with the series in front where only one is meant, separated by commas, such as `7, drug A:12`. |
| `x_unit` | string |  |  |  | the unit of the substrate concentrations, printed with every value read off that axis; left unset it is read from the header. Advanced. |
| `rate_unit` | string |  |  |  | the unit of the rates, printed with Vmax; left unset it is read from the header. Advanced. |
| `replicates` | boolean |  | `false` |  | treat every column (or series) of the table as repeats of one experiment, fitted as one curve. |
| `tight_binding` | boolean |  | `false` |  | fit Morrison's equation to rate against inhibitor at one substrate concentration, for an inhibitor whose Ki is near the enzyme's own concentration; the first column is then the inhibitor. |
| `model` | `"michaelis-menten"` · `"hill"` · `"substrate-inhibition"` · `"competitive"` · `"noncompetitive"` · `"uncompetitive"` · `"mixed"` |  |  |  | the mechanism to fit; left unset it is Michaelis-Menten, or mixed inhibition when there is inhibitor. Values: hill (Hill (cooperative)). Only when tight_binding is false or . |
| `enzyme` | number |  |  | ≥ 0 | total active sites in the concentration unit: reports kcat and kcat/Km, or is held in the tight-binding fit instead of being fitted. |
| `substrate` | number |  |  | ≥ 0 | tight binding: the substrate concentration the inhibition was measured at, to turn the apparent Ki into a competitive one. Only when tight_binding is true. |
| `km` | number |  |  | ≥ 0 | tight binding: the Km of that substrate, for the same conversion. Only when tight_binding is true. |
| `rank_models` | boolean |  | `false` |  | also fit every mechanism these readings allow and rank them. Only when tight_binding is false or . |
| `weighting` | `"none"` · `"1/y"` · `"1/y2"` |  | `"none"` |  | how the scatter grows with the signal; the weights come from the fitted value, iterated. Values: none (None: every reading weighs the same), 1/y (1/Y: scatter grows with the signal), 1/y2 (1/Y²: scatter grows with the signal squared). |
| `show_readings` | `"all"` · `"mean_se"` · `"mean_sd"` |  | `"all"` |  | draw every reading, or one mark per concentration with a bar for its spread; the fit is unchanged either way. Values: all (Every reading), mean_se (Mean with standard error), mean_sd (Mean with standard deviation). |
| `interval` | `"profile"` · `"log"` · `"delta"` |  | `"profile"` |  | how the interval around a fitted quantity is found. A profile interval refits the model many times per parameter, so a plate of wells takes seconds rather than a moment. Values: profile (Profile likelihood (asymmetric, slowest)), log (Delta method on the log scale), delta (Delta method (symmetric)). |
| `level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval reported. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `parameters` | any |  | the fitted constants with standard errors and intervals |
| `derived` | any |  | kcat, kcat/Km, the substrate at the peak rate, α, a competitive Ki or the IC50, where the model and the inputs give them; otherwise empty |
| `constants` | any[] |  | every constant as a measurement with its unit |
| `vmax` | number or null |  | the maximum rate; empty for a tight-binding fit |
| `km` | number or null |  | the substrate at half the maximum rate; empty for a tight-binding fit |
| `curvePlot` | object or null |  | the fitted rate curves with the readings: against substrate, one curve per inhibitor concentration, or against inhibitor for tight binding |
| `curvePlot.x` | number[] |  |  |
| `curvePlot.series` | object[] |  |  |
| `curvePlot.series[].name` | string |  |  |
| `curvePlot.series[].y` | (number or null)[] |  |  |
| `curvePlot.xLabel` | string |  |  |
| `curvePlot.yLabel` | string |  |  |
| `curvePlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `curvePlot.title` | string |  |  |
| `curvePlot.rules` | object[] |  |  |
| `curvePlot.rules[].y` | number |  |  |
| `curvePlot.rules[].label` | string |  |  |
| `curvePlot.xScale` | `"linear"` · `"log"` |  |  |
| `curvePlot.xRules` | object[] |  |  |
| `curvePlot.xRules[].x` | number |  |  |
| `curvePlot.xRules[].label` | string |  |  |
| `curvePlot.xRules[].name` | string |  |  |
| `curvePlot.points` | object[] |  |  |
| `curvePlot.points[].name` | string |  |  |
| `curvePlot.points[].x` | number[] |  |  |
| `curvePlot.points[].y` | number[] |  |  |
| `curvePlot.points[].excluded` | boolean[] |  |  |
| `curvePlot.points[].flagged` | boolean[] |  |  |
| `curvePlot.points[].low` | (number or null)[] |  |  |
| `curvePlot.points[].high` | (number or null)[] |  |  |
| `curvePlot.points[].places` | string[] |  |  |
| `curvePlot.bands` | object[] |  |  |
| `curvePlot.bands[].name` | string |  |  |
| `curvePlot.bands[].low` | (number or null)[] |  |  |
| `curvePlot.bands[].high` | (number or null)[] |  |  |
| `linearPlots` | any |  | the Lineweaver-Burk, Hanes-Woolf and Eadie-Hofstee lines of the uninhibited readings, for comparison; empty when there are too few or the fit is tight binding |
| `ranking` | any |  | every mechanism by small-sample AIC, with the F test against the general model; empty unless ranking is asked for |
| `points` | any |  | every reading with its fitted rate, residual, whether it was left out, and the place `exclude` knows it by |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_enzyme_kinetics",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_flow_cytometry_cell_cycle

**Fit flow cytometry cell cycle**: _What share of these DNA-stained cells is in G1, S and G2/M?_

The classical univariate cell-cycle models on a linear DNA-content channel of a project FCS file, optionally one population: Dean–Jett–Fox (Gaussian G1 and G2/M, a broadened second-order polynomial S phase, optional exponential debris and G1+G2 / G2+G2 aggregates, weighted Levenberg–Marquardt) or Watson pragmatic (Gaussians on the outer flank of each peak, S phase as the remainder). % G1, S and G2/M (with delta-method standard errors for Dean–Jett–Fox), peak means and CVs, the G2/G1 ratio, reduced chi-square, the fitted curves and the fit warnings.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The channel is linear DNA content (area) of singlets; G1 is the tallest peak (or half of it, after a G2/M arrest) and G2/M sits near twice it.
- Percentages exclude debris and aggregates, as FlowJo and ModFit report them.

**Does not:**
- One cycling population per histogram; ModFit-style Multicycle (several overlapping cycles) is not available.
- Watson pragmatic gives no standard errors; its S phase is a remainder, not a model.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `channel` | string |  | `""` |  | the DNA-content channel (PnN or PnS). |
| `population` | string |  | `""` |  | a population of the strategy to analyze; empty for every event. |
| `model` | `"djf"` · `"watson"` |  | `"djf"` |  | the cell-cycle model. Values: djf (Dean–Jett–Fox), watson (Watson pragmatic). |
| `bins` | number |  | `256` | ≥ 32 | histogram bins over 0 to 1.1 × the 99.9th percentile. |
| `ratio` | number |  | `0` | ≥ 0 | a fixed G2/G1 ratio; 0 fits it. |
| `equal_cv` | boolean |  | `true` |  | hold the G2 CV at the G1 CV. |
| `cv` | number |  | `0` | 0–0.25 | Dean–Jett–Fox: a fixed G1 CV as a fraction; 0 fits it. |
| `debris` | boolean |  | `false` |  | Dean–Jett–Fox: add exponential debris. |
| `aggregates` | boolean |  | `false` |  | Dean–Jett–Fox: add G1+G2 and G2+G2 aggregates. |
| `flank_correction` | boolean |  | `true` |  | Watson: model the S-phase edge inside each flank window; false is Watson's original outer-half fit. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `phases` | any |  | % G1, S and G2/M, their standard errors (Dean–Jett–Fox), each peak (mean, CV, SD, area), the S phase, the G2/G1 ratio |
| `fit` | any |  | chi-square, reduced chi-square, degrees of freedom, RMSD, fitted bins, parameters, convergence and the warnings |
| `curves` | any |  | the histogram and every fitted component per bin, with the bin centers |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_flow_cytometry_cell_cycle",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_flow_cytometry_compass

**Fit flow cytometry COMPASS**: _Which cytokine combinations respond to stimulation in each subject, and how polyfunctional is the response?_

COMPASS polyfunctionality on Boolean cytokine-subset counts, from a project CSV (FlowJo export, stimulated and unstimulated rows paired by subject) or from the gating strategy's parent and child gates in every project FCS file a sample sheet names (COMPASSContainerFromGatingSet): each subject's posterior probability of response per subset, and functionality and polyfunctionality scores. Seeded MCMC; cost grows with iterations × subjects × subsets².

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Counts are cells per Boolean subset; the stimulated and unstimulated rows of a subject come from the same sample.
- From gates: an event is positive for a marker when it lies in that child gate of the parent, so the gates decide positivity.

**Does not:**
- A short chain need not have converged; COMPASS’s authors run 400,000 iterations × 8 replications.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `source` | `"table"` · `"gating"` |  | `"table"` |  | where the subset counts come from: 'table' (a count CSV) or 'gating' (the strategy's gates in every FCS file the sample sheet names). |
| `count_table` | string |  | `""` |  | the project count CSV. Only when source is table. |
| `sample_sheet` | string |  | `""` |  | the sample sheet naming each FCS file (first column) with its condition and subject columns. Only when source is gating. |
| `gating` | string |  | `""` |  | the project gating strategy (Gating-ML or FlowJo workspace) applied to every file. Only when source is gating. |
| `parent` | string |  | `""` |  | the parent population whose child gates are the markers (COMPASSContainerFromGatingSet's node). Only when source is gating. |
| `markers` | string |  | `""` |  | comma-separated child gates of the parent to take as markers; empty for every child. Only when source is gating. |
| `count_filter` | number |  | `5000` | ≥ 0 | countFilterThreshold: a file whose parent holds no more events is left out (0 keeps every file). Only when source is gating. |
| `condition` | string |  | `""` |  | the condition column. |
| `stimulated` | string |  | `""` |  | its stimulated value. |
| `unstimulated` | string |  | `""` |  | its unstimulated value. |
| `subject` | string |  | `""` |  | the subject column. |
| `group` | string |  | `""` |  | a column to group scores by; empty for none. |
| `iterations` | number |  | `1000` | ≥ 10 | iterations per pass. |
| `replications` | number |  | `3` | ≥ 1 | sampling passes. |
| `mcmc_seed` | number |  | `100` |  | the R seed. |
| `min_stimulated` | number |  | `0` | ≥ 0 | drop subsets with fewer stimulated cells in all (0 keeps all). Only when source is table. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `scores` | any |  | per subject: group, functionality and polyfunctionality score |
| `mean_gamma` | any |  | subsets and, per subject, the posterior probability of response in each |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_flow_cytometry_compass",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_flow_cytometry_proliferation

**Fit flow cytometry proliferation**: _How many divisions have these dye-labeled cells gone through, and what share sits in each generation?_

flowFit's division-dye model (CFSE, CellTrace, PKH26): a Gaussian fitted to a project file of unstimulated (parent) cells, then the stimulated file fitted by nls.lm as one Gaussian per generation a dye halving apart (position, width or spacing optionally held); each generation's %, flowFit's proliferation index and Roederer's indices. Or flowFit's refusal.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The dye halves at each division and the channel is acquired on a log (decades) scale, so generations are evenly spaced on it.
- The parent file holds the same cells labeled alike and left unstimulated; its peak is generation 1.

**Does not:**
- At most 20 generations; one width is shared by every generation.
- Shares integrate the fitted model, so overlapping generations are split by the model, not by gates.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `parent_file` | string |  | `""` |  | the unstimulated (parent) FCS file. |
| `channel` | string |  | `""` |  | the dye channel (PnN or PnS). |
| `population` | string |  | `""` |  | a population, gated in both files; empty for all. |
| `breaks` | number |  | `1024` | ≥ 16 | histogram breaks. |
| `smooth_window` | number |  | `2` | ≥ 1 | the smoothing window. |
| `fix_position` | boolean |  | `false` |  | hold the parent position. |
| `fix_size` | boolean |  | `false` |  | hold the parent width. |
| `fix_distance` | boolean |  | `false` |  | hold the spacing at one dye halving. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `generations` | any |  | per generation: center, rounded cell count and % of cells; null when refused |
| `fit` | any |  | the parent fit, the fitted and held parameters, spacing, iterations, deviance and the proliferation index; null when refused |
| `indices` | any |  | Roederer's division-tracking indices over flowFit's counts; null when refused |
| `refused` | string or null |  | flowFit's refusal, or null |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_flow_cytometry_proliferation",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_flow_cytometry_trajectory

**Fit flow cytometry trajectory**: _Which developmental paths run through these clusters, and how far along each path is every event?_

Lineages and pseudotime on a project FCS file by Slingshot (slingshot 2.20.0), by Wishbone (trajectory_method wishbone: positions 0 to 1 from a start event over a neighbor graph, averaged over waypoints, with a trunk, two branches and a branch association score; wishbone_branch false is Wanderlust), or by destiny's diffusion pseudotime (destiny 3.28.0, trajectory_method dpt: a diffusion map of one population, the distance from a root summed over its components weighted by λ/(1 − λ), three tips, and recursive branches cut where the Kendall agreement of the other tips' orderings changes most). Slingshot: the clusters are either a clustering run here with the cluster_* knobs (as cluster_flow_cytometry_events runs it) or two or more of the strategy's populations (an event in two is left out); at most max_events events drawn by R's sample(); a minimum spanning tree over the cluster centers (Slingshot's covariance-scaled, Euclidean or Mahalanobis distance, optional outgroup), lineages from the root, and simultaneous principal curves shrunk toward their average. Per lineage: its clusters, events, median and longest pseudotime; per event: pseudotime and weight on every lineage. Values on the display scale, compensated as chosen.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The clusters are the right states and the continuum runs through them; the tree over their centers is the path the cells take; the root is the true start.

**Does not:**
- Slingshot's own clustering-free mode, its `predict` on new cells and a dimensionality reduction before it are not run here; the channels are taken as given.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `plot_x` | string |  |  |  | channel (PnN or PnS) on the density plot's x axis; empty for no plot. |
| `plot_y` | string |  |  |  | channel on the plot's y axis. |
| `plot_population` | string |  |  |  | the population plotted; empty for all events. |
| `trajectory_method` | `"slingshot"` · `"dpt"` · `"wishbone"` |  | `"slingshot"` |  | Slingshot's principal curves over clusters, destiny's diffusion pseudotime (DPT) over events, or Wishbone's trunk and two branches over events. |
| `dpt_population` | string |  | `"All events"` |  | the population whose events DPT or Wishbone orders. Only when trajectory_method is not slingshot. |
| `dpt_root` | `"random"` · `"lowest"` · `"highest"` |  | `"random"` |  | the root: destiny's random_root (the event farthest from one drawn after set.seed), or the event lowest or highest in dpt_root_channel. Only when trajectory_method is dpt. |
| `dpt_root_channel` | string |  | `""` |  | the channel the root is lowest or highest in; empty for the first channel. Only when dpt_root is not random. |
| `dpt_w_width` | number |  | `0.1` | ≥ 0 | w_width: the Gaussian window over the Kendall curve that places each branch cut, a fraction of the events below 1, a count from 1. Only when trajectory_method is dpt. |
| `dpt_n_eigs` | number |  | `20` | ≥ 1 | diffusion components the pseudotime sums over. Only when trajectory_method is dpt. |
| `dpt_k` | number |  | `0` | ≥ 0 | neighbors per event; 0 for destiny's find_dm_k rule. Only when trajectory_method is dpt. |
| `dpt_sigma` | `"local"` · `"global"` · `"fixed"` |  | `"local"` |  | the kernel width: per event (half the mean distance to the 5th–7th neighbors), one where the kernel's dimensionality peaks (find_sigmas), or dpt_fixed_sigma. Only when trajectory_method is dpt. |
| `dpt_fixed_sigma` | number |  | `0.5` | ≥ 0 | the kernel width, in the channels as displayed. Only when dpt_sigma is fixed. |
| `dpt_density_norm` | boolean |  | `true` |  | divide each kernel weight by both events' degrees. Only when trajectory_method is dpt. |
| `wishbone_start` | `"lowest"` · `"highest"` |  | `"lowest"` |  | the start event: the drawn event lowest or highest in wishbone_start_channel. Only when trajectory_method is wishbone. |
| `wishbone_start_channel` | string |  | `""` |  | the channel that picks the start event; empty for the first channel. Only when trajectory_method is wishbone. |
| `wishbone_branch` | boolean |  | `true` |  | look for a trunk and two branches; false orders one trajectory (Wanderlust). Only when trajectory_method is wishbone. |
| `wishbone_space` | `"diffusion"` · `"channels"` |  | `"diffusion"` |  | measure distance in diffusion components of the channels, or in the channels themselves. Only when trajectory_method is wishbone. |
| `wishbone_components` | number |  | `3` | ≥ 1 | diffusion components used, the constant one skipped. Only when trajectory_method is wishbone. |
| `wishbone_map_k` | number |  | `10` | ≥ 2 | neighbors of the diffusion map, counting the event itself. Only when trajectory_method is wishbone. |
| `wishbone_epsilon` | number |  | `1` | ≥ 0 | kernel width of the diffusion map. Only when trajectory_method is wishbone. |
| `wishbone_k` | number |  | `15` | ≥ 1 | neighbors kept per event in the graph shortest paths run over. Only when trajectory_method is wishbone. |
| `wishbone_l` | number |  | `0` | ≥ 0 | neighbors found first, of which wishbone_k are kept at random; 0 keeps them all. Only when trajectory_method is wishbone. |
| `wishbone_waypoints` | number |  | `250` | ≥ 3 | events that each order all the others. Only when trajectory_method is wishbone. |
| `wishbone_flock` | number |  | `2` | ≥ 0 | rounds of moving each waypoint to the event nearest the median of its 20 neighbors. Only when trajectory_method is wishbone. |
| `wishbone_voting` | `"exponential"` · `"linear"` |  | `"exponential"` |  | how a waypoint’s vote falls with distance. Only when trajectory_method is wishbone. |
| `wishbone_branch_percentile` | number |  | `10` | 0–100 | percentile of the forks that places the branch point (the paper’s median is 50). Only when trajectory_method is wishbone. |
| `wishbone_as_released` | boolean |  | `false` |  | reproduce the released package, which stops after one realignment and lets the first event of the file influence the result. Only when trajectory_method is wishbone. |
| `cluster_source` | `"clustering"` · `"populations"` |  | `"clustering"` |  | the clusters: a clustering run here with the cluster_* knobs, or populations. |
| `populations` | string |  | `""` |  | source populations: the comma-separated populations taken as clusters (2 or more). |
| `channels` | string |  |  |  | source clustering: channels to cluster on, comma-separated; empty for every fluorescence channel. |
| `downsample` | `"none"` · `"spade"` · `"random"` |  | `"none"` |  | downsample before clustering: none, spade (density-dependent) or random; the rest take their nearest clustered event’s label. |
| `downsample_percent` | number |  | `10` | 0.01–100 | percent of events kept (SPADE: of those left after exclusion). |
| `downsample_exclude_percent` | number |  | `1` | 0–99 | SPADE exclude_pctile, percent: the sparsest events dropped as noise. |
| `spade_kernel_mult` | number |  | `5` | ≥ 0 | SPADE kernel_mult: density radius in median nearest-neighbor distances. |
| `spade_apprx_mult` | number |  | `1.5` | ≥ 0 | SPADE apprx_mult: events this close share a density count. |
| `spade_med_samples` | number |  | `2000` | ≥ 1 | SPADE med_samples: events sampled for the median nearest-neighbor distance. |
| `cluster_method` | `"kmeans"` · `"dbscan"` · `"hdbscan"` · `"phenograph"` · `"flowpeaks"` · `"samspectral"` · `"spectral"` · `"mclust"` · `"xshift"` · `"parc"` · `"clusterx"` · `"densvm"` |  | `"phenograph"` |  | the clustering method. |
| `seed` | number |  | `42` |  | R set.seed (k-means, PhenoGraph, SamSPECTRAL, mclust subset, ClusterX sample and blocks; PARC has its own). |
| `kmeans_centers` | number |  | `8` | ≥ 1 | k-means centers. |
| `kmeans_algorithm` | `"Hartigan-Wong"` · `"Lloyd"` · `"Forgy"` · `"MacQueen"` |  | `"Hartigan-Wong"` |  | k-means algorithm. |
| `kmeans_nstart` | number |  | `1` | ≥ 1 | k-means random starts (nstart). |
| `kmeans_max_iter` | number |  | `10` | ≥ 1 | k-means iter.max. |
| `dbscan_eps` | number |  | `0.05` | ≥ 0 | DBSCAN radius on the display scale. |
| `dbscan_min_samples` | number |  | `5` | ≥ 1 | DBSCAN core neighbors. |
| `hdbscan_min_cluster_size` | number |  | `50` | ≥ 2 | HDBSCAN min_cluster_size. |
| `hdbscan_min_samples` | number |  |  | ≥ 1 | HDBSCAN min_samples; empty means min_cluster_size. |
| `hdbscan_method` | `"eom"` · `"leaf"` |  | `"eom"` |  | HDBSCAN cluster_selection_method. |
| `hdbscan_allow_single` | boolean |  | `false` |  | HDBSCAN allow_single_cluster. |
| `pheno_k` | number |  | `30` | ≥ 2 | PhenoGraph nearest neighbors. |
| `pheno_community` | `"louvain"` · `"leiden"` |  | `"louvain"` |  | PhenoGraph community search. |
| `pheno_resolution` | number |  | `1` | ≥ 0 | PhenoGraph resolution. |
| `pheno_iterations` | number |  | `2` |  | Leiden n_iterations; negative iterates until stable. |
| `flow_peaks_tol` | number |  | `0.1` | 0–1 | flowPeaks tol. |
| `flow_peaks_h0` | number |  | `1` | ≥ 0 | flowPeaks h0. |
| `flow_peaks_h` | number |  | `1.5` | ≥ 0 | flowPeaks h. |
| `sam_sigma` | number |  | `200` | ≥ 1 | SamSPECTRAL normal.sigma. |
| `sam_separation` | number |  | `0.7` | 0–1 | SamSPECTRAL separation.factor. |
| `sam_m` | number |  | `500` | ≥ 10 | SamSPECTRAL representatives (m). |
| `spectral_clusters` | number |  | `8` | ≥ 2 | spectral clustering n_clusters. |
| `spectral_neighbors` | number |  | `10` | ≥ 2 | spectral clustering n_neighbors (the event itself counted). |
| `mclust_min_g` | number |  | `1` | ≥ 1 | mclust fewest components (G from). |
| `mclust_max_g` | number |  | `9` | ≥ 1 | mclust most components (G to). |
| `mclust_model` | `"all"` · `"EII"` · `"VII"` · `"EEI"` · `"VEI"` · `"EVI"` · `"VVI"` · `"EEE"` · `"VEE"` · `"EVE"` · `"VVE"` · `"EEV"` · `"VEV"` · `"EVV"` · `"VVV"` |  | `"VVI"` |  | mclust covariance model (modelNames): EII, VII spherical; EEI, VEI, EVI, VVI diagonal; EEE, VEE, EVE, VVE, EEV, VEV, EVV, VVV ellipsoidal; 'all' compares them by BIC. |
| `mclust_start` | `"VVV"` · `"EII"` |  | `"VVV"` |  | mclust initial hierarchy: 'VVV' is mclust's default (hcModelName VVV, hcUse SVD), 'EII' the spherical Ward start on the raw channels (hcModelName EII, hcUse VARS). |
| `xshift_k` | number |  | `30` | ≥ 3 | X-shift K (density neighbors). |
| `xshift_nsize` | number |  | `0` | ≥ 0 | X-shift neighbors searched for a denser parent; 0 is automatic. |
| `parc_knn` | number |  | `30` | ≥ 2 | PARC knn. |
| `parc_dist_std_local` | number |  | `3` | ≥ 0 | PARC dist_std_local: keep neighbors under mean + this × std of the row. |
| `parc_jac_std_global` | number |  |  | ≥ 0 | PARC jac_std_global: cut Jaccard under mean − this × std; empty is 'median'. |
| `parc_keep_all_local_dist` | boolean |  | `false` |  | PARC keep_all_local_dist; off is 'auto' (prunes up to 300,000 events). |
| `parc_too_big_factor` | number |  | `0.4` | 0–1 | PARC too_big_factor: a cluster above this share is re-clustered alone. |
| `parc_small_pop` | number |  | `10` | ≥ 1 | PARC small_pop: clusters under this size are dissolved into their neighbors. |
| `parc_jac_weighted` | boolean |  | `true` |  | PARC jac_weighted_edges. |
| `parc_iterations` | number |  | `5` |  | PARC n_iter_leiden; negative iterates until a call gains nothing. |
| `parc_resolution` | number |  | `1` | ≥ 0 | PARC resolution_parameter: 1 is modularity, else Reichardt–Bornholdt. |
| `parc_seed` | number |  | `42` |  | PARC random_seed (Leiden). |
| `clusterx_dc` | number |  |  | ≥ 0 | ClusterX distance cutoff dc on the plotted pair; empty estimates it (1–2% neighbors). |
| `clusterx_gaussian` | boolean |  | `true` |  | ClusterX gaussian: kernel density; off counts the events within dc. |
| `clusterx_alpha` | number |  | `0.001` | 0–1 | ClusterX alpha: significance of the peak outlier tests. |
| `clusterx_halos` | boolean |  | `false` |  | ClusterX detectHalos. |
| `densvm_bandwidth` | number |  |  | ≥ 0 | DensVM bandwidth used when no plateau is found; empty refuses such a run. |
| `trajectory_channels` | string |  | `""` |  | channels Slingshot runs in, comma-separated; empty for the clustered channels (every channel but time for populations). |
| `max_events` | number |  | `3000` | ≥ 0 | events drawn at most by R's sample() (0 keeps all). |
| `trajectory_seed` | number |  | `1` |  | R set.seed before the draw. |
| `start_clus` | string |  | `""` |  | the root cluster ('Cluster 3', or a population's name); empty lets Slingshot choose. |
| `end_clus` | string |  | `""` |  | comma-separated clusters forced to be lineage ends. |
| `dist_method` | `"slingshot"` · `"simple"` · `"scaled.full"` · `"scaled.diag"` |  | `"slingshot"` |  | the distance between cluster centers. |
| `omega` | `"off"` · `"auto"` · `"fixed"` |  | `"off"` |  | an outgroup cluster: off, at omega_scale × the median edge, or at omega_value. |
| `omega_value` | number |  | `1` | ≥ 0 | the fixed outgroup distance. |
| `omega_scale` | number |  | `1.5` | ≥ 0 | the automatic outgroup multiple of the median edge. |
| `shrink` | number |  | `1` | ≥ 0 | shrinkage toward the average curve, 0 to 1. |
| `extend` | `"y"` · `"n"` · `"pc1"` |  | `"y"` |  | how the initial curves extend past the end clusters. |
| `reweight` | boolean |  | `true` |  | reweight shared events. |
| `reassign` | boolean |  | `true` |  | reassign events between lineages. |
| `thresh` | number |  | `0.001` | ≥ 0 | the convergence threshold. |
| `maxit` | number |  | `15` | ≥ 1 | iterations at most. |
| `stretch` | number |  | `2` | ≥ 0 | how far curve ends are extrapolated. |
| `approx_points` | number |  | `-1` | ≥ -1 | curve points; -1 for Slingshot's default (150 over 150 events), 0 for every event. |
| `shrink_method` | `"cosine"` · `"tricube"` · `"gaussian"` · `"rectangular"` · `"triangular"` · `"epanechnikov"` · `"biweight"` · `"optcosine"` |  | `"cosine"` |  | the shrinkage kernel. |
| `allow_breaks` | boolean |  | `true` |  | let lineages that diverge early skip shrinkage there. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `lineages` | any |  | per lineage: its clusters in order, events on it, median and longest pseudotime |
| `mst` | any |  | the cluster tree: from, to, distance and gain per edge |
| `pseudotime` | any |  | per event used (0-based file index): its pseudotime and weight on every lineage (null off it) |
| `wishbone` | any |  | trajectory_method wishbone: the start (a row of the events used), the trunk and branches with their events, positions, median branch score and channel means, every event’s branch association score, the branch point and the waypoints |
| `dpt` | any |  | trajectory_method dpt: the root and tips (rows of the events used), the tip spread g, branch levels, every branch with its level, events, median and longest pseudotime, and the diffusion map it read |
| `curves` | any |  | each lineage curve, its points in curve order, one value per channel |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_flow_cytometry_trajectory",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_growth_curves

**Fit growth curves**: _How fast is this culture growing, after what lag, and where does it level off?_

Growth rate, lag, doubling time and carrying capacity from an optical-density trace, by five models (logistic, Gompertz with and without an explicit lag, Richards, Baranyi) fitted to the readings themselves. Also reports the two model-free readings a microbiologist checks against: the steepest straight-line window in log density, which is growthrates' easylinear, and the maximum slope of a smoothing spline, plus the area under both the fitted curve and the readings. Background is subtracted from a blank well, from the lowest reading, or not at all, and a trace that falls back at the end is named rather than fitted. Validated against growthcurver 0.3.1 and growthrates 0.8.5 on all 132 wells of their own plates.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The readings are density against time from one well, in order.
- Density is proportional to the population over the range read; at high density an optical reading saturates and the capacity is the plate's, not the organism's.
- The errors are independent with constant spread unless a weighting is chosen.

**Does not:**
- Diauxic growth, death phase and aggregation are not described by any of these models; the fit names the fall rather than modelling it.
- A lag is reported only by the models that have one (Gompertz with lag, Baranyi) or by the straight-line window.
- One well at a time: a plate is fitted well by well, and the readings carry no plate-level normalisation beyond the background chosen.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the readings as a table with a header row: either a column of times and a column of densities (with an optional column naming the well), or times in the first column and one column per well. A unit in a header, such as "dose (nM)", is carried through. |
| `layout` | `"long"` · `"wide"` |  |  |  | how to read the table; left unset it is read from the header. Values: long (One row per reading), wide (Times first, one column each). |
| `x_column` | string |  |  |  | the column holding the times, when its header does not say so. Advanced. |
| `y_column` | string |  |  |  | the column holding the densities, when its header does not say so; naming it reads the table as one row per reading. Advanced. |
| `series_column` | string |  |  |  | the column naming the well of each reading. Advanced. |
| `exclude` | string |  |  |  | readings to leave out of the fit, still reported: a table row (the header is row 1) or a well, with the series in front where only one is meant, separated by commas, such as `7, drug A:12`. |
| `x_unit` | string |  |  |  | the unit of the times, printed with every value read off that axis; left unset it is read from the header. Advanced. |
| `model` | `"logistic"` · `"gompertz"` · `"gompertz-lag"` · `"richards"` · `"baranyi"` |  | `"logistic"` |  | the growth model. Values: gompertz-lag (Gompertz with lag). |
| `background` | `"none"` · `"min"` · `"blank"` |  | `"min"` |  | what to subtract from the readings before fitting. Values: none (Nothing), min (Each well's lowest reading), blank (A blank well). |
| `blank_column` | string |  |  |  | the well holding the blank, read at the same times. Only when background is blank. |
| `trim` | number |  |  |  | drop readings from this time on, for a culture that dies back at the end. |
| `window_size` | number |  | `5` | ≥ 3 | readings in the straight-line window of log density. Advanced. |
| `rank_models` | boolean |  | `false` |  | also fit every model to the first well and rank them by small-sample AIC. |
| `replicates` | boolean |  | `false` |  | treat every column (or series) of the table as repeats of one experiment, fitted as one curve. |
| `weighting` | `"none"` · `"1/y"` · `"1/y2"` |  | `"none"` |  | how the scatter grows with the signal; the weights come from the fitted value, iterated. Values: none (None: every reading weighs the same), 1/y (1/Y: scatter grows with the signal), 1/y2 (1/Y²: scatter grows with the signal squared). |
| `interval` | `"profile"` · `"log"` · `"delta"` |  | `"profile"` |  | how the interval around a fitted quantity is found. A profile interval refits the model many times per parameter, so a plate of wells takes seconds rather than a moment. Values: profile (Profile likelihood (asymmetric, slowest)), log (Delta method on the log scale), delta (Delta method (symmetric)). |
| `level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval reported. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `wells` | any |  | every well: parameters, doubling time, lag, areas, the straight-line window, the spline maximum, goodness of fit and warnings |
| `growthRates` | any[] |  | the maximum growth rate of every well with its interval and unit |
| `mumax` | number or null |  | the maximum growth rate of the first well, per unit of the time axis |
| `doublingTime` | number or null |  | the first well's doubling time at that rate, on the time axis |
| `growthPlot` | object or null |  | the fitted curves and the readings against time, background removed |
| `growthPlot.x` | number[] |  |  |
| `growthPlot.series` | object[] |  |  |
| `growthPlot.series[].name` | string |  |  |
| `growthPlot.series[].y` | (number or null)[] |  |  |
| `growthPlot.xLabel` | string |  |  |
| `growthPlot.yLabel` | string |  |  |
| `growthPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `growthPlot.title` | string |  |  |
| `growthPlot.rules` | object[] |  |  |
| `growthPlot.rules[].y` | number |  |  |
| `growthPlot.rules[].label` | string |  |  |
| `growthPlot.xScale` | `"linear"` · `"log"` |  |  |
| `growthPlot.xRules` | object[] |  |  |
| `growthPlot.xRules[].x` | number |  |  |
| `growthPlot.xRules[].label` | string |  |  |
| `growthPlot.xRules[].name` | string |  |  |
| `growthPlot.points` | object[] |  |  |
| `growthPlot.points[].name` | string |  |  |
| `growthPlot.points[].x` | number[] |  |  |
| `growthPlot.points[].y` | number[] |  |  |
| `growthPlot.points[].excluded` | boolean[] |  |  |
| `growthPlot.points[].flagged` | boolean[] |  |  |
| `growthPlot.points[].low` | (number or null)[] |  |  |
| `growthPlot.points[].high` | (number or null)[] |  |  |
| `growthPlot.points[].places` | string[] |  |  |
| `growthPlot.bands` | object[] |  |  |
| `growthPlot.bands[].name` | string |  |  |
| `growthPlot.bands[].low` | (number or null)[] |  |  |
| `growthPlot.bands[].high` | (number or null)[] |  |  |
| `points` | any |  | every reading with its fitted density, residual, whether it was left out, and the place `exclude` knows it by |
| `ranking` | any |  | every model by small-sample AIC with its Akaike weight; empty unless ranking is asked for |
| `refusals` | any |  | wells that could not be fitted, each with the reason; empty when every one was |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_growth_curves",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fit_thermal_shift

**Fit thermal shift**: _At what temperature does this protein melt, and how far does the ligand move it?_

The melting temperature of a protein from a dye-binding thermal shift (differential scanning fluorimetry) trace, and the shift a ligand gives it. Two fits over the signal's own rise: a two-state Boltzmann, and a two-state unfolding model with sloping baselines that reports the van 't Hoff enthalpy; alongside them the derivative maximum of a smoothing spline, which assumes no model. The window runs from the lowest reading before the peak to the peak, because past it the dye is shed as the protein aggregates, and it can be set by hand. Every well of a plate at once, with the first taken as the reference the shifts are measured from. Validated against R on all 48 wells of TSAR 1.12.0's carbonic anhydrase plates.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The readings are fluorescence against temperature from one well, taken on a rising ramp.
- Unfolding is two-state over the window fitted, which is what makes a single Tm meaningful.
- Every well compared was read on the same ramp, so the shifts are differences of like with like.

**Does not:**
- A trace with more than one transition gets one Tm per fit; the fitted and derivative temperatures parting by more than a degree is the sign, and it is named.
- The van 't Hoff enthalpy assumes the two-state model it is derived under, and is not a calorimetric measurement.
- A well whose signal never rises is refused rather than given a temperature.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the readings as a table with a header row: either a column of temperatures and a column of fluorescence readings (with an optional column naming the well), or temperatures in the first column and one column per well. A unit in a header, such as "dose (nM)", is carried through. |
| `layout` | `"long"` · `"wide"` |  |  |  | how to read the table; left unset it is read from the header. Values: long (One row per reading), wide (Temperatures first, one column each). |
| `x_column` | string |  |  |  | the column holding the temperatures, when its header does not say so. Advanced. |
| `y_column` | string |  |  |  | the column holding the fluorescence readings, when its header does not say so; naming it reads the table as one row per reading. Advanced. |
| `series_column` | string |  |  |  | the column naming the well of each reading. Advanced. |
| `x_unit` | string |  |  |  | the unit of the temperatures, printed with every value read off that axis; left unset it is read from the header. Advanced. |
| `model` | `"boltzmann"` · `"two-state"` |  | `"boltzmann"` |  | the melting model. Values: boltzmann (Boltzmann: A two-state sigmoid between flat baselines: the fit a thermal-shift screen reports.), two-state (Two-state with sloping baselines: Two states with a baseline each, giving a van 't Hoff enthalpy as well as a Tm.). |
| `from` | number |  |  |  | start of the fitted window; left unset it is the lowest reading before the peak. In °C. |
| `to` | number |  |  |  | end of the fitted window; left unset it is the peak. In °C. |
| `reference` | string |  |  |  | the well the shifts are measured from; left unset it is the first. |
| `interval` | `"profile"` · `"log"` · `"delta"` |  | `"profile"` |  | how the interval around a fitted quantity is found. A profile interval refits the model many times per parameter, so a plate of wells takes seconds rather than a moment. Values: profile (Profile likelihood (asymmetric, slowest)), log (Delta method on the log scale), delta (Delta method (symmetric)). |
| `level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval reported. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `tm` | number or null | °C | the reference well's melting temperature |
| `meltingTemperatures` | any[] |  | every well's melting temperature with its interval |
| `wells` | any |  | every well: Tm with interval, shift against the reference (null for the reference), steepest point, window, parameters and goodness of fit |
| `meltPlot` | object or null |  | the readings with each fitted curve over its window |
| `meltPlot.x` | number[] |  |  |
| `meltPlot.series` | object[] |  |  |
| `meltPlot.series[].name` | string |  |  |
| `meltPlot.series[].y` | (number or null)[] |  |  |
| `meltPlot.xLabel` | string |  |  |
| `meltPlot.yLabel` | string |  |  |
| `meltPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `meltPlot.title` | string |  |  |
| `meltPlot.rules` | object[] |  |  |
| `meltPlot.rules[].y` | number |  |  |
| `meltPlot.rules[].label` | string |  |  |
| `meltPlot.xScale` | `"linear"` · `"log"` |  |  |
| `meltPlot.xRules` | object[] |  |  |
| `meltPlot.xRules[].x` | number |  |  |
| `meltPlot.xRules[].label` | string |  |  |
| `meltPlot.xRules[].name` | string |  |  |
| `meltPlot.points` | object[] |  |  |
| `meltPlot.points[].name` | string |  |  |
| `meltPlot.points[].x` | number[] |  |  |
| `meltPlot.points[].y` | number[] |  |  |
| `meltPlot.points[].excluded` | boolean[] |  |  |
| `meltPlot.points[].flagged` | boolean[] |  |  |
| `meltPlot.points[].low` | (number or null)[] |  |  |
| `meltPlot.points[].high` | (number or null)[] |  |  |
| `meltPlot.points[].places` | string[] |  |  |
| `meltPlot.bands` | object[] |  |  |
| `meltPlot.bands[].name` | string |  |  |
| `meltPlot.bands[].low` | (number or null)[] |  |  |
| `meltPlot.bands[].high` | (number or null)[] |  |  |
| `derivativePlot` | object or null |  | the slope of the smoothed signal, whose peak is the steepest point |
| `derivativePlot.x` | number[] |  |  |
| `derivativePlot.series` | object[] |  |  |
| `derivativePlot.series[].name` | string |  |  |
| `derivativePlot.series[].y` | (number or null)[] |  |  |
| `derivativePlot.xLabel` | string |  |  |
| `derivativePlot.yLabel` | string |  |  |
| `derivativePlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `derivativePlot.title` | string |  |  |
| `derivativePlot.rules` | object[] |  |  |
| `derivativePlot.rules[].y` | number |  |  |
| `derivativePlot.rules[].label` | string |  |  |
| `derivativePlot.xScale` | `"linear"` · `"log"` |  |  |
| `derivativePlot.xRules` | object[] |  |  |
| `derivativePlot.xRules[].x` | number |  |  |
| `derivativePlot.xRules[].label` | string |  |  |
| `derivativePlot.xRules[].name` | string |  |  |
| `derivativePlot.points` | object[] |  |  |
| `derivativePlot.points[].name` | string |  |  |
| `derivativePlot.points[].x` | number[] |  |  |
| `derivativePlot.points[].y` | number[] |  |  |
| `derivativePlot.points[].excluded` | boolean[] |  |  |
| `derivativePlot.points[].flagged` | boolean[] |  |  |
| `derivativePlot.points[].low` | (number or null)[] |  |  |
| `derivativePlot.points[].high` | (number or null)[] |  |  |
| `derivativePlot.points[].places` | string[] |  |  |
| `derivativePlot.bands` | object[] |  |  |
| `derivativePlot.bands[].name` | string |  |  |
| `derivativePlot.bands[].low` | (number or null)[] |  |  |
| `derivativePlot.bands[].high` | (number or null)[] |  |  |
| `refusals` | any |  | wells that could not be fitted, each with the reason; empty when every one was |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fit_thermal_shift",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### flow_cytometry_kinetics

**Flow cytometry kinetics**: _How does this channel change over the acquisition, and what are its peak, slope and area in each time range?_

One channel over acquisition time (FlowJo Kinetics): median, mean, geometric mean, a percentile or % above a threshold in equal time bins, optionally gated above the threshold and smoothed; per time range the peak and its time, mean, slope, AUC and dt.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Events are stored with a time channel (else the event number stands for time, as in FlowJo).

**Does not:**
- FlowJo's Auto-Range (ranges fitted to peaks) is not built: its rule is unpublished.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `channel` | string |  |  |  | the channel followed (PnN, PnS or a derived name); empty for the first fluorescence channel. |
| `population` | string |  |  |  | the population; empty for all events. |
| `statistic` | `"median"` · `"mean"` · `"geomean"` · `"percentile"` · `"percentAbove"` |  | `"median"` |  | the statistic per time bin. Values: geomean (geometric mean), percentAbove (% above T). |
| `percentile` | number |  | `50` | 0–100 | for statistic = percentile. Only when statistic is percentile. |
| `kinetic_bins` | number |  | `100` | 2–1000 | equal time bins over the population’s time span. |
| `threshold` | `"none"` · `"absolute"` · `"percentileOfRange"` |  | `"none"` |  | the threshold T. Values: absolute (a value), percentileOfRange (a percentile of a time range). |
| `threshold_value` | number |  | `0` |  | T as a channel scale value. Only when threshold is absolute. |
| `threshold_percentile` | number |  | `95` | 0–100 | the percentile of the range that sets T. Only when threshold is percentileOfRange. |
| `threshold_range` | number |  | `1` | ≥ 1 | which range (1-based) the percentile is taken from. Only when threshold is percentileOfRange. |
| `above_threshold_only` | boolean |  | `false` |  | the statistic of events above T only. |
| `smoothing` | `"none"` · `"movingAverage"` · `"gaussian"` |  | `"none"` |  | curve smoothing. |
| `half_width` | number |  | `2` | ≥ 1 | smoothing window, ± bins (Gaussian σ = half of it). |
| `ranges` | string |  | `""` |  | time ranges `start-end` separated by `;`, in the time unit (seconds). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `bins` | any |  | per time bin: start, end, center, events, events used, value |
| `curve` | any |  | the displayed (smoothed) value per bin |
| `ranges` | any |  | per range: start, end, dt, peak, peak t, mean Y, slope, AUC |
| `threshold` | number |  | the threshold T used (0 when none) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "flow_cytometry_kinetics",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fold_rna

**Fold RNA**: _What is the minimum-free-energy secondary structure of this sequence, and its free energy?_

Minimum-free-energy secondary structure (dot-bracket + ΔG) of an RNA/DNA sequence (Turner-2004).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Turner 2004 parameters at 37 °C with dangles=2, as ViennaRNA's default model.

**Does not:**
- One structure, the minimum; suboptimal and alternative structures are not reported.
- No pseudoknots.

**Not read from this result:** The answer is the minimum-free-energy structure and its energy, which the outputs carry; no panel shows this tool yet (a recorded surface gap), so there is no panel reading to carry.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `seq` | string | **yes** |  |  | the RNA/DNA sequence (T read as U). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `dotBracket` | string or null |  | MFE structure (dot-bracket) |
| `dg` | number or null | kcal/mol | ΔG [kcal/mol] |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fold_rna",
  "arguments": {
    "seq": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### fragment_ions

**Fragment ions**: _Which theoretical fragment ions does this peptide give, at each charge?_

Theoretical MS/MS fragment ion ladder of a peptide: a, b, c from the N-terminus and x, y, z from the C-terminus, with neutral-loss and radical variants, at each charge up to a maximum (validated against pyteomics, cross-checked against OpenMS). Takes ProForma modification tags (a signed mass, a Unimod name, or UNIMOD:accession) on residues and termini.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Standard backbone cleavage series with the neutral losses and radical variants requested.

**Does not:**
- A complete theoretical ladder: a real spectrum shows a subset, with intensities this does not predict.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string | **yes** |  |  | peptide: one-letter residues, optionally ProForma tags, e.g. [TMT6plex]-PEPTM[Oxidation]IDE or [+229.162932]-PEPTM[+15.994915]IDE. |
| `ionTypes` | (`"M"` · `"M-H2O"` · `"M-NH3"` · `"a"` · `"a+1"` · `"a-H2O"` · `"a-NH3"` · `"b"` · `"b-H2O"` · `"b-NH3"` · `"c"` · `"c-1"` · `"c-dot"` · `"c+1"` · `"c+2"` · `"c-H2O"` · `"c-NH3"` · `"x"` · `"x+1"` · `"x-H2O"` · `"x-NH3"` · `"y"` · `"y-H2O"` · `"y-NH3"` · `"z-1"` · `"z"` · `"z-dot"` · `"z+1"` · `"z+2"` · `"z+3"` · `"z-H2O"` · `"z-NH3"`)[] |  | `["b", "y"]` |  | ion series to generate. |
| `maxCharge` | number |  | `1` |  | highest fragment charge (every charge from 1 up to it). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ions` | any |  | one row per fragment: ionType, index (residues), charge, name, m/z |
| `count` | number or null |  | fragments generated |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "fragment_ions",
  "arguments": {
    "sequence": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### gc_content

**GC content**: _What is this sequence's GC fraction, overall or along a sliding window?_

GC fraction of the subject: whole-sequence, or a sliding window profile (DnaChisel).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Ambiguity codes are counted as DnaChisel counts them.

**Does not:**
- A window profile depends on the window size, which the answer states.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `window` | number |  |  | 10–5000 | sliding-window size; unset = one value for the whole sequence. In bp. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `gc` | number |  | GC fraction over the whole sequence (0–1) |
| `profile` | any |  | per-window GC fractions (only when `window` is set) |
| `plot` | object or null |  | the windowed GC profile as a plot, by window centre (only when `window` is set) |
| `plot.x` | number[] |  |  |
| `plot.series` | object[] |  |  |
| `plot.series[].name` | string |  |  |
| `plot.series[].y` | (number or null)[] |  |  |
| `plot.xLabel` | string |  |  |
| `plot.yLabel` | string |  |  |
| `plot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `plot.title` | string |  |  |
| `plot.rules` | object[] |  |  |
| `plot.rules[].y` | number |  |  |
| `plot.rules[].label` | string |  |  |
| `plot.xScale` | `"linear"` · `"log"` |  |  |
| `plot.xRules` | object[] |  |  |
| `plot.xRules[].x` | number |  |  |
| `plot.xRules[].label` | string |  |  |
| `plot.xRules[].name` | string |  |  |
| `plot.points` | object[] |  |  |
| `plot.points[].name` | string |  |  |
| `plot.points[].x` | number[] |  |  |
| `plot.points[].y` | number[] |  |  |
| `plot.points[].excluded` | boolean[] |  |  |
| `plot.points[].flagged` | boolean[] |  |  |
| `plot.points[].low` | (number or null)[] |  |  |
| `plot.points[].high` | (number or null)[] |  |  |
| `plot.points[].places` | string[] |  |  |
| `plot.bands` | object[] |  |  |
| `plot.bands[].name` | string |  |  |
| `plot.bands[].low` | (number or null)[] |  |  |
| `plot.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "gc_content",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### genotype_pca

**Genotype PCA**: _What population structure do these genotypes show in their principal components, and how many components stand above noise?_

Principal components of a call set's genotypes, the population-structure picture: biallelic sites above a minor-allele count, LD-pruned by sliding windows, scaled per site (Patterson, standard or centring) and decomposed; every sample's coordinates with its population, the variance each component explains (scikit-allel pca), and for every component the Tracy–Widom statistic and p-value that it stands above noise, with how many leading components do at the chosen significance level (EIGENSOFT twstats, Patterson, Price & Reich 2006). Validated on 1000 Genomes phase 3 APOL1, all 2,504 samples.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Biallelic sites above the minor-allele count, LD-pruned, scaled as chosen.
- Each eigenvalue is tested against the largest eigenvalue of a structureless Wishart matrix with the same remaining spectrum, centred and scaled as Johnstone 2001; the effective number of markers is estimated from the spectrum, as EIGENSOFT does by default, or fixed at samples − 1.

**Does not:**
- Components are axes of variance, not populations; their sign and order are not meaningful beyond the variance explained.
- Relatedness and uneven sampling can dominate the leading components.
- The Tracy–Widom test assumes a random set of unlinked markers (EIGENSOFT README): admixture LD and ancestry-informative markers violate it, so on such data its p-values overstate significance.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `vcf` | string | **yes** |  |  | the call set as VCF text (a .vcf, or a .vcf.gz already decompressed); every record's GT is read, ploidy 2. |
| `populations` | string |  |  |  | a sample table: a header row with a `sample` column and one or more grouping columns (tab-separated, as 1000 Genomes' .panel). Samples it does not list belong to no group. |
| `groupBy` | string |  | `""` |  | which column of the sample table groups the samples; empty is its first grouping column. |
| `minMac` | number |  | `3` | ≥ 1 | keep biallelic sites whose REF and first ALT are each seen at least this many times. |
| `prune` | boolean |  | `true` |  | drop sites in LD before the decomposition (locate_unlinked), as scikit-allel's PCA assumes. |
| `pruneSize` | number |  | `100` | ≥ 2 | pruning window, in sites. Only when prune is true. |
| `pruneStep` | number |  | `20` | ≥ 1 | sites the pruning window advances. Only when prune is true. |
| `pruneThreshold` | number |  | `0.1` | 0–1 | prune the later site of a pair whose Rogers–Huff r² exceeds this. Only when prune is true. |
| `nComponents` | number |  | `10` | ≥ 1 | components to report. |
| `scaler` | `"patterson"` · `"standard"` · `"center"` |  | `"patterson"` |  | per-site scaling before the decomposition: Patterson divides the centred dosage by √(p(1−p)); standard by its standard deviation; center only centres. Values: patterson (Patterson (√(p(1−p)))), standard (Standard deviation), center (Centre only). |
| `precision` | `"float64"` · `"float16"` |  | `"float64"` |  | float64, or float16: scikit-allel's own path when handed integer genotypes, which rounds the scaled matrix to half precision. Values: float64 (Double precision), float16 (Half precision (as scikit-allel on integer genotypes)). |
| `twEffectiveN` | `"estimate"` · `"samples"` |  | `"estimate"` |  | the n each Tracy–Widom statistic is centred and scaled with (twstats -n). Estimated from each component's remaining spectrum by default (Patterson, Price & Reich 2006), as both twstats and smartpca do unless told otherwise, so the test is the one smartpca runs by default; EIGENSOFT's README advises samples − 1 when the samples outnumber the markers. Values: estimate (Estimate from the spectrum), samples (Samples − 1). |
| `twAlpha` | number |  | `0.05` | 0–1 | a component stands above noise when its Tracy–Widom p-value is below this; counting stops at the first leading component that does not. |
| `twMinEigenvalues` | number |  | `10` | ≥ 1 | a component with fewer than this many eigenvalues from it to the last gets no Tracy–Widom statistic (twstats -m, smartpca's default 10). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `coords` | any |  | one row per sample: sample, its group, and its coordinate on each component |
| `explainedVarianceRatio` | any |  | the share of variance each reported component explains |
| `explainedVariance` | any |  | the variance each reported component explains, in the data's own units (the eigenvalues) |
| `sites` | any |  | how many sites qualified, how many pruning kept, and their positions |
| `tracyWidom` | any |  | the Tracy–Widom test of every eigenvalue (twstats): one row per component (eigenvalue on smartpca's scale, difference, statistic, p-value, effective n; null where twstats prints NA), the n used, whether the samples outnumber the sites, the significance level, how many leading components are significant, the rank, and how many would be under the other choice of n |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "genotype_pca",
  "arguments": {
    "vcf": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### helm_oligo

**HELM oligo**: _What is this modified oligo, strand by strand, and how do its strands pair?_

Read a DNA/RNA oligo, modified or not, in HELM 2: from a HELM string, from a sequence of nucleotide symbols (A, dT, mU, fC …, 5'-..-3' or 3'-..-5'), or from an siRNA sense and antisense pair under a design (Tuschl 19+2, Dicer 27R/27L). Returns the HELM 2 notation, each strand's natural-analog sequence, nucleotide symbols with modifications in brackets, its complement, reverse complement, antiparallel and inverse strands, every nucleotide's sugar, base and phosphate, the base pairs between strands, FASTA, the 260 nm extinction coefficient, and each strand as an IDT order sequence in IDT's own notation.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Monomers are the HELM2NotationToolkit's offline library; a nucleotide is one of its templates.
- The extinction coefficient is the toolkit's nearest-neighbour sum over the natural analogs, so a modification counts as its natural base.

**Does not:**
- A monomer outside the library (an inline SMILES or an id the library lacks, such as N) is not read: the toolkit would check it as SMILES with CDK and mint an ad hoc monomer.
- Pairing is the toolkit's: the longest complementary run, or monomer-for-monomer for antiparallel strands; no thermodynamics.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `helm` | string |  |  |  | a HELM 2 (or HELM 1) string, e.g. RNA1{R(A)P.R(U)P.R(G)}$$$$V2.0. Give this, or a sequence, or a sense/antisense pair. |
| `sequence` | string |  |  |  | nucleotide symbols from the templates (A, C, G, T, U, dA … dU, mA … mU, fA … fU), optionally 5'-..-3' or 3'-..-5'. |
| `sense` | string |  |  |  | siRNA sense strand, in nucleotide symbols. |
| `antisense` | string |  |  |  | siRNA antisense strand, in nucleotide symbols. |
| `design` | `"NONE"` · `"TUSCHL_19_PLUS_2"` · `"DICER_27_L"` · `"DICER_27_R"` |  | `"NONE"` |  | siRNA design: the strand lengths it requires and which bases it pairs. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `helm2` | string |  | the oligo in HELM 2 notation |
| `natural_analog` | string |  | the first strand's natural-analog sequence 5'→3' |
| `nucleotides` | string |  | the first strand's nucleotide symbols, modifications in brackets |
| `strands` | any |  | every DNA/RNA strand: sequences, derived strands, nucleotides and what was refused |
| `pairs` | any |  | every pair of strands: whether the second is exactly the first's reverse complement (antiparallel), the base pairs over the longest complementary run (pairs), and the pairs the notation itself declares (declared), as HELM 2 connections |
| `idt_order` | any |  | every strand as an IDT order sequence 5'→3' (IDT's base shorthand and catalogue Mod Codes), or the nucleotides IDT's notation cannot name and why |
| `fasta` | string |  | FASTA of the natural analogs, one record per strand |
| `extinction` | number or null | mM-1cm-1 | extinction coefficient at 260 nm, summed over every strand |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "helm_oligo",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### hmm_build

**HMM build**: _What profile HMM does hmmbuild make of this alignment, and with what E-value statistics?_

Build a profile HMM from aligned sequences on this machine, as HMMER 3.4's hmmbuild builds one: columns whose weighted residue fraction clears `symfrac` become match states, rows are Henikoff position-based weighted so near-duplicates do not outvote a divergent member, the counts are entropy-weighted down to a target information per position, and the model is calibrated for E-values by hmmbuild's own simulation. Returns the HMMER3/f text, ready for hmm_search or hmmscan or to keep as a `.hmm`. Wire align_sequences' `alignedSequences` into `alignment`, or name a Stockholm, Clustal or aligned-FASTA file in `alignment_file`.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The rows are a real alignment: equal length, homologous column for column.
- hmmbuild’s default build path: symfrac column assignment, PB weighting, entropy-weighted effective count, mixture Dirichlet priors.

**Does not:**
- Above 50,000 rows hmmbuild switches to subsampled weights; that path is refused, not approximated.
- Calibration simulates random sequences: a different seed gives slightly different statistics, as in hmmbuild.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `alignment` | object[] |  |  |  | the aligned rows as `{ name, aligned }`, gaps included: wire align_sequences’ `alignedSequences` here. Rows of different lengths are refused as unaligned. |
| `alignment_file` | string |  |  |  | or an alignment file, by name, from the project or the `_files` sent with the call: Stockholm, Clustal, PHYLIP, MSF or aligned FASTA, read by the same reader the alignment tab opens it with. |
| `name` | string |  | `"profile"` |  | the model’s name, written on its NAME line. |
| `alphabet` | `"auto"` · `"amino"` · `"DNA"` · `"RNA"` |  | `"auto"` |  | `auto` reads the rows the way Easel does. Set it when a short alignment is read wrongly. Values: auto (Auto (Easel’s rule)), amino (Protein). Advanced. |
| `symfrac` | number |  | `0.5` | 0–1 | hmmbuild --symfrac: a column becomes a match state when this weighted fraction of rows carry a residue there rather than a gap. |
| `fragthresh` | number |  | `0.5` | 0–1 | hmmbuild --fragthresh: a row spanning less than this fraction of the alignment is a fragment, and its leading and trailing gaps are read as missing data rather than deletions. |
| `weighting` | `"pb"` · `"none"` |  | `"pb"` |  | `pb` is Henikoff position-based weighting (hmmbuild’s default), so twenty near-identical rows do not outvote one divergent member; `none` counts every row once. Values: pb (Position-based (Henikoff)), none (Equal). |
| `effn` | `"entropy"` · `"none"` · `"set"` |  | `"entropy"` |  | `entropy` scales the counts until the model carries `ere` bits per position, which makes it a family model rather than a memory of this alignment; `none` uses the rows as counted; `set` uses `eset`. Values: entropy (Entropy-weighted), none (Actual count), set (Fixed (eset)). |
| `ere` | number |  | `0` | ≥ 0 | hmmbuild --ere: the target mean relative entropy in bits per position. 0 takes hmmbuild’s alphabet default (0.59 protein, 0.62 nucleic). Only when effn is entropy. |
| `esigma` | number |  | `0` | ≥ 0 | hmmbuild --esigma: the entropy target’s small-model correction. 0 takes hmmbuild’s default. Only when effn is entropy. Advanced. |
| `eset` | number |  |  | ≥ 0 | hmmbuild --eset: the effective sequence count to use. Only when effn is set. |
| `calibrate` | boolean |  | `true` |  | fit E-value statistics by simulation, as hmmbuild does. Off, the model has bit scores and no E-values, and hmmscan refuses it. |
| `seed` | number |  | `42` | ≥ 1 | hmmbuild --seed: the simulation is reproducible, and the same seed gives the same statistics. Only when calibrate is true. |
| `EmN` | number |  | `200` | ≥ 2 | hmmbuild --EmN: random sequences the MSV fit is made over. Only when calibrate is true. Advanced. |
| `EmL` | number |  | `200` | ≥ 10 | hmmbuild --EmL: their length, in residues. Only when calibrate is true. Advanced. |
| `EvN` | number |  | `200` | ≥ 2 | hmmbuild --EvN: random sequences the Viterbi fit is made over. Only when calibrate is true. Advanced. |
| `EvL` | number |  | `200` | ≥ 10 | hmmbuild --EvL: their length, in residues. Only when calibrate is true. Advanced. |
| `EfN` | number |  | `200` | ≥ 2 | hmmbuild --EfN: random sequences the Forward fit is made over. Only when calibrate is true. Advanced. |
| `EfL` | number |  | `100` | ≥ 10 | hmmbuild --EfL: their length, in residues. Only when calibrate is true. Advanced. |
| `Eft` | number |  | `0.04` | 0–1 | hmmbuild --Eft: the tail mass the Forward exponential is fitted to. Only when calibrate is true. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hmm` | string |  | the model as HMMER3/f text: wire it into hmm_search’s `profile_text`, or keep it as a `.hmm` |
| `profile` | any |  | the model built: name, match states, alphabet, effective sequence count, whether it carries E-value statistics |
| `matchColumns` | any |  | the alignment columns that became match states, 1-based |
| `weights` | any |  | each row’s relative weight, in input order |
| `fragments` | any |  | rows the fragment rule treated as partial sequences |
| `meanRelativeEntropy` | number | bits | mean relative entropy per match state, in bits (hmmbuild’s re/pos) |
| `stats` | any |  | the fitted MSV, Viterbi and Forward mu and lambda; absent when calibration was off |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "hmm_build",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### hmm_search

**HMM search**: _How well does each sequence score against this profile HMM, where does the model match, and does it clear the family’s own gathering cutoff?_

Score sequences against ONE profile HMM on this machine, as hmmsearch scores a family against a set: per sequence a Forward and a Viterbi bit score, an E-value when the model is calibrated, every domain with its model and sequence span and its three-line alignment, and the family's own gathering-cutoff verdict when the model publishes one (Pfam does). The model is a HMMER3 `.hmm` in the project or sent in `_files`, a Pfam accession fetched from InterPro, or the text `hmm_build` emits. Nothing but a Pfam fetch leaves the machine. Use hmmscan instead to ask which of MANY models a protein carries.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Plan7 Viterbi and Forward under HMMER 3.4’s reference (generic) DP, in local or glocal mode.
- The E-value is the model’s own Forward statistics scaled by Z, the size of the database.

**Does not:**
- Scores every sequence with the reference DP and reports every one, however poor: it runs none of hmmsearch’s acceleration filters, so a sequence the real program would drop at the MSV filter is still scored here.
- A model without STATS lines has bit scores and no E-value.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** PF00069_Pkinase.hmm

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `profile` | string |  |  |  | the `.hmm` file to score against, by name, from the project or the `_files` sent with the call. Left empty with no `profile_text` or `pfam`, the one `.hmm` present is used, and several are refused by name. |
| `profile_text` | string |  |  |  | the model itself as HMMER3 text; wire `hmm_build`’s `hmm` here to screen with a model you just built. Advanced. |
| `pfam` | string |  |  |  | a Pfam accession (PF and five digits): the family’s current HMM is fetched from InterPro for this run. Its gathering cutoff comes with it. |
| `sequences` | string[] |  |  |  | the sequences to screen: wire upstream records or sequences, or list library documents. A multi-record file named whole contributes every record. Gaps are removed before scoring. |
| `include_subject` | boolean |  | `true` |  | also screen the open or wired record (a protein record by its residues). |
| `mode` | `"local"` · `"glocal"` |  | `"local"` |  | `local` finds the model anywhere in a sequence, as hmmsearch does: right for a domain inside a longer protein. `glocal` makes the whole model align, which a full-length member of the family can and a fragment cannot. Values: local (Local (hmmsearch)), glocal (Glocal (whole model)). |
| `multihit` | boolean |  | `true` |  | allow several separate domains in one sequence (the J state). Off allows one: right when a family occurs once per protein. |
| `Z` | number |  | `0` | ≥ 0 | the database size each E-value is scaled by. 0 takes the number of sequences screened, which is what hmmsearch does with the database it searched; set it to compare against a larger search. |
| `alphabet` | `"auto"` · `"protein"` · `"nucleotide"` |  | `"auto"` |  | what the sequences are. `auto` reads them the way HMMER does (Easel’s composition rule). Set it when a short or unusual set is read wrongly: every DNA base is also an amino-acid letter, so a nucleotide set against a protein model scores without complaint and means nothing. Values: auto (Auto (Easel’s rule)). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | one row per sequence, best Forward score first: name, length, forwardBits, viterbiBits, forwardEvalue (absent for an uncalibrated model), membership against the gathering cutoff, and each domain’s seqFrom/seqTo (1-based) and hmmFrom/hmmTo with its alignment |
| `members` | number |  | sequences at or above the family’s gathering cutoff (0 when the model publishes none) |
| `profile` | any |  | the model screened against: name, accession, match states, alphabet, cutoffs, whether it carries E-value statistics |
| `count` | number |  | sequences screened |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "hmm_search",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### hmmscan

**Hmmscan**: _Which of these profile HMMs does the protein carry, in which domains, with what E-values?_

Which of MANY profile HMMs does this protein carry? Runs HMMER 3.4's hmmscan pipeline on this machine: the MSV, bias, Viterbi and Forward filters per model, domain definition by posterior decoding (several domains of one model are split, as hmmscan splits them), null2-corrected domain scores, and hmmscan's reporting thresholds. Every reported model with its bit score and E-value, every domain with its envelope, its alignment span on the query and the model, its independent and conditional E-values, and the family's gathering-cutoff verdict. The database is every `.hmm` named (each file may hold many models; empty takes every `.hmm` in the project or `_files`), plus any Pfam families fetched by accession. Models must carry E-value statistics, as Pfam's do and hmm_build's calibrated ones do.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- HMMER 3.4 hmmscan defaults unless changed: -E 10, --domE 10, --F1 0.02, --F2 1e-3, --F3 1e-5, bias filter and null2 on.
- E-values are scaled by the number of models scanned, so a larger database makes every E-value larger.

**Does not:**
- Answers only against the models given: an absent family is not an absent domain. A full Pfam-A scan needs the full Pfam-A file.
- Reporting is by E-value; gathering cutoffs are reported beside each hit, not applied as --cut_ga would.

**Validated:** against the reference implementation by 2 golden suites.

**Reads bundled data:** PF00069_Pkinase.hmm

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `protein` | string |  |  |  | the query protein, one-letter codes. Empty takes the open record when it is a protein. |
| `profiles` | string[] |  |  |  | `.hmm` files to scan against, by name, from the project or the `_files` sent with the call; each may hold many models. Empty takes every `.hmm` there. |
| `pfam` | string |  |  |  | Pfam accessions to fetch from InterPro and add to the database, comma-separated (PF00069,PF00017). |
| `E` | number |  | `10` | ≥ 0 | hmmscan -E: report models with an E-value at or below this. |
| `domE` | number |  | `10` | ≥ 0 | hmmscan --domE: report domains with a conditional E-value at or below this. |
| `F1` | number |  | `0.02` | 0–1 | hmmscan --F1: the MSV filter’s P-value threshold. Advanced. |
| `F2` | number |  | `0.001` | 0–1 | hmmscan --F2: the Viterbi filter’s P-value threshold. Advanced. |
| `F3` | number |  | `1e-05` | 0–1 | hmmscan --F3: the Forward filter’s P-value threshold. Advanced. |
| `alphabet` | `"auto"` · `"protein"` · `"nucleotide"` |  | `"auto"` |  | what the query is. `auto` reads them the way HMMER does (Easel’s composition rule). Set it when a short or unusual set is read wrongly: every DNA base is also an amino-acid letter, so a nucleotide set against a protein model scores without complaint and means nothing. Values: auto (Auto (Easel’s rule)). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | every model that passed the pipeline, best first: model, accession, bits, evalue, reported, aboveGathering, and its domains (envFrom/envTo, aliFrom/aliTo on the query, hmmFrom/hmmTo, bits, iEvalue, cEvalue, reported, aboveGathering) |
| `domains` | any |  | the reported domains alone, in query order, each with its model name: the domain architecture |
| `reported` | number |  | models reported |
| `Z` | number |  | models scanned, which every E-value is scaled by |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "hmmscan",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### impute_flow_cytometry_infinity

**Impute flow cytometry infinity**: _What would every Infinity marker of the screen read on each cell, from the backbone alone?_

Infinity Flow backbone imputation for a massively parallel cytometry screen (LEGENDScreen-style): the project's FCS wells share a backbone panel and each carries one exploratory antibody; per well a regression of the exploratory channel on the logicle-transformed, per-well-scaled backbone is fitted on a random half, and every well's model imputes its marker on held-out events of every well, with isotype background correction.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Every well shares the same backbone panel; the backbone explains the exploratory marker the same way in every well.

**Does not:**
- Linear (any polynomial degree), SVM and XGBoost models; infinityFlow’s keras neural-network fitter is not ported.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `samples` | string |  | `""` |  | comma-separated FCS wells; empty for every project FCS file. |
| `sample_sheet` | string |  | `""` |  | the project sample sheet naming each well’s target and isotype. |
| `target_column` | string |  | `"target"` |  | sheet column with each well’s Infinity target. |
| `isotype_column` | string |  | `""` |  | sheet column with each well’s isotype; empty for no background correction. |
| `exploratory` | string |  | `""` |  | the exploratory channel ($PnN). |
| `backbone` | string |  | `""` |  | comma-separated backbone channels ($PnN); empty for all but time and the exploratory. |
| `degree` | number |  | `1` | ≥ 1 | polynomial degree of the linear model. |
| `svm` | boolean |  | `false` |  | also fit the eps-regression SVM. |
| `svm_cost` | number |  | `1` |  | SVM cost. |
| `xgboost` | boolean |  | `false` |  | also fit XGBoost, infinityFlow’s default model. |
| `xgb_rounds` | number |  | `500` | ≥ 1 | XGBoost boosting rounds. |
| `xgb_eta` | number |  | `0.05` |  | XGBoost learning rate. |
| `xgb_max_depth` | number |  | `6` | 1–15 | XGBoost maximum tree depth. |
| `input_events` | number |  | `0` | ≥ 0 | events kept per well (0 all). |
| `prediction_events` | number |  | `1000` | ≥ 1 | held-out events imputed per well. |
| `sample_seed` | number |  | `123` |  | the R seed. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `wells` | any |  | per well: target, isotype, events, training events, imputed events |
| `imputed` | any |  | per model: the imputed events’ well and, per target, imputed and background-corrected values |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "impute_flow_cytometry_infinity",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### infer_genetic_code

**Infer genetic code**: _What does each of the 64 codons mean in this genome, which of them depart from the standard code, and which published translation table is it nearest?_

Which genetic code does this genome actually use? Reads the code off the sequence itself, the way Codetta reads it: the record is translated in all six frames with stops masked, scanned against a database of profile HMMs on this machine, and every confidently aligned consensus column votes for what the codon underneath it means. Each of the 64 codons gets a posterior over the 20 amino acids and a non-specific model, and is called only when one clears the threshold: otherwise it stays `?`, which is the honest answer for a codon no conserved column ever sat over. Returns the 64-character code, every codon reassigned relative to the standard code, the nearest published NCBI translation table with what is left over, and where each reassigned codon sits on the record. The database is every `.hmm` named (empty takes every `.hmm` in the project or `_files`) plus any Pfam family fetched by accession; what the code can be read off at all is limited by which codons those models cover.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Codetta's model: a consensus column of a profile HMM is evidence about the codon aligned under it, and the columns are independent given the code.
- A codon is called when the best model’s posterior clears `probability_threshold` (0.9999), and left `?` otherwise.
- No single consensus column may supply more than `max_fraction` (0.01) of one codon’s observations, so one conserved site in one abundant protein cannot decide a codon.

**Does not:**
- Answers only about codons the given profiles cover: a codon with no confidently aligned column is `?`, which is not evidence that it means what the standard code says.
- Reads an AMINO ACID per codon, so it cannot tell a sense codon that is also a stop from one that is not: NCBI tables 1 and 11 share a code string and differ only in which codons start a gene.
- The whole record is scanned in six frames with no gene calling, so a reassignment is a property of the record, not of one gene.

**Validated:** against the reference implementation by 2 golden suites.

**Reads bundled data:** PF00069_Pkinase.hmm

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA to read the code off, plain or as FASTA (several records are scanned together). Empty takes the open record. |
| `profiles` | string[] |  |  |  | `.hmm` files to scan against, by name, from the project or the `_files` sent with the call; each may hold many models. Empty takes every `.hmm` there. |
| `pfam` | string |  |  |  | Pfam accessions to fetch from InterPro and add to the database, comma-separated (PF00069,PF00017). |
| `evalue_threshold` | number |  | `1e-10` | ≥ 0 | a profile hit above this i-Evalue contributes no columns. Codetta’s own default is 1e-10. |
| `probability_threshold` | number |  | `0.9999` | 0–1 | the posterior a codon must clear to be called rather than left `?`. Lower it and more codons are called, on less evidence. |
| `max_fraction` | number |  | `0.01` | 0–1 | the largest share of one codon’s observations that may come from a single consensus column. Advanced. |
| `max_piece` | number |  | `100000` | ≥ 1000 | longest nucleotide piece a record is cut into before translation; the pieces are scanned independently. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `code` | string |  | the inferred code: 64 characters in NCBI `ncbieaa` codon order, `?` where nothing cleared the threshold |
| `reassignments` | any |  | the codons called somewhere other than the standard code: codon, standard, inferred |
| `nearestTable` | number |  | the NCBI `transl_table` id the inference is nearest, or 0 when no codon was called |
| `nearestCaption` | string |  | that table with what is left over, as one sentence: “NCBI table 2 (Vertebrate Mitochondrial), plus AGA → R” |
| `codons` | any |  | all 64, in codon order: codon, standard, inferred, bestModel, probability, consensusColumns, alignedColumns, reassigned |
| `sites` | any |  | per reassigned codon, every place it was observed: record index, 0-based start, strand, and the profile whose column stood over it |
| `recordCode` | any |  | this record's code in the shape every consumer of a genetic code takes (translation, optimization, mutagenesis, primer design, variant consequence): the 64-character string, the published code uncalled codons are read from, and how much was read off the record |
| `called` | number |  | how many of the 64 codons were called at all |
| `observations` | number |  | consensus columns aligned over a codon anywhere in the record |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "infer_genetic_code",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### isotope_envelope

**Isotope envelope**: _What coarse isotope pattern does this peptide or formula show: the heights and masses of M, M+1, M+2 and beyond?_

Coarse isotope pattern of a peptide or of an elemental formula (C29H31N7O, as a compound's formula reads): the relative heights and masses of its M, M+1, M+2 … peaks as an instrument that does not resolve isotopic fine structure sees them, computed by per-element convolution from natural abundances (validated against OpenMS).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Natural isotope abundances, convolved per element, as an instrument that does not resolve fine structure sees it.

**Does not:**
- Coarse: isotopic fine structure is deliberately not resolved.
- No instrument response, resolution or detector saturation.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | peptide, plain one-letter residues; give this or `formula`. |
| `formula` | string |  |  |  | elemental formula of a neutral compound (C29H31N7O; isotopes as C[13]); give this or `sequence`. |
| `maxIsotope` | number |  | `6` |  | peaks to keep (M counts as one); 0 keeps every peak. |
| `charge` | number |  | `0` |  | protons added; masses then include them (divide by the charge for m/z). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `peaks` | any |  | one row per peak: isotope index, mass, relative abundance (sums to 1) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "isotope_envelope",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### isotopic_composition

**Isotopic composition**: _Which isotopic composition is this peptide most likely to carry, and how abundant is it?_

The most probable isotopic composition of a peptide (e.g. how many 13C atoms it most likely carries) and that composition's relative abundance, from natural isotope abundances (validated against pyteomics).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Natural terrestrial isotope abundances.

**Does not:**
- The single most probable composition, not the whole distribution.
- Labelled samples are not natural-abundance, so the answer does not apply to them.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string | **yes** |  |  | peptide, plain one-letter residues. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `composition` | any |  | element -> isotope mass number -> atom count |
| `abundance` | number or null |  | relative abundance of that composition (0-1) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "isotopic_composition",
  "arguments": {
    "sequence": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### jackhmmer

**Jackhmmer**: _Which proteins in this database are homologs of the query, including the remote ones an iterated profile finds and a single search misses?_

Iterated profile search of a protein database, as HMMER 3.4's jackhmmer runs it, on this machine: round 1 searches with a model of the query alone, and every later round rebuilds the model from the query plus every hit it included, so remote homologs a single search misses are pulled in round by round until a round adds nothing (converged) or the round limit is reached. Returns each round's counts, the last round's hits with their domains placed on the query and on the target, which hits are new or dropped, the last alignment (Stockholm), the last model (HMMER3 text) and jackhmmer's --tblout/--domtblout rows. The database is a protein FASTA in the project or `_files`, or the target proteins given in `sequences`, or both together.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- HMMER 3.4 jackhmmer defaults unless changed: -N 5, --incE 0.001, --incdomE 0.001, -E 10, --domE 10, --F1 0.02, --F2 1e-3, --F3 1e-5, BLOSUM62 with --popen 0.02 --pextend 0.4.
- E-values are scaled by the number of sequences in the database searched.

**Does not:**
- Finds homologs only among the sequences given: a protein that is not in the database cannot be found, and E-values change with its size.
- An included false positive trains the next round: iteration can drift onto an unrelated family, so late additions deserve a look.
- Time grows with the database, the query length and the family size: a few seconds for a small protein against a bacterial proteome, a minute or more for a long query from a large family. Fewer rounds is the way to shorten it.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** ecoli-queries.fasta, erwinia_carotovora.fasta

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `protein` | string |  |  |  | the query protein, one-letter codes. Empty takes the open record when it is a protein. |
| `queryName` | string |  |  |  | what to call the query in the alignment, the model and the tables. Empty uses the open record’s name, or `query` for a protein given as letters. |
| `database` | string |  |  |  | the protein FASTA to search, by file name, from the project or the `_files` sent with the call. Empty takes the one FASTA there (several are refused by name), unless `sequences` are given. |
| `sequences` | string[] |  |  |  | target proteins to search: residues, or records and sequences wired from upstream. On their own they are the whole database; with `database` named they are added to that file. Advanced. |
| `maxIterations` | number |  | `5` | ≥ 1 | jackhmmer -N: the most rounds to run. The search stops sooner when a round adds no target. |
| `incE` | number |  | `0.001` | ≥ 0 | jackhmmer --incE: include a target in the next round’s alignment when its E-value is at or below this. Stricter than hmmsearch’s 0.01, because an included false positive trains the next model. |
| `incdomE` | number |  | `0.001` | ≥ 0 | jackhmmer --incdomE: include a domain of an included target when its conditional E-value is at or below this. |
| `E` | number |  | `10` | ≥ 0 | jackhmmer -E: report targets with an E-value at or below this. |
| `domE` | number |  | `10` | ≥ 0 | jackhmmer --domE: report domains with a conditional E-value at or below this. |
| `F1` | number |  | `0.02` | 0–1 | jackhmmer --F1: the MSV filter’s P-value threshold. Advanced. |
| `F2` | number |  | `0.001` | 0–1 | jackhmmer --F2: the Viterbi filter’s P-value threshold. Advanced. |
| `F3` | number |  | `1e-05` | 0–1 | jackhmmer --F3: the Forward filter’s P-value threshold. Advanced. |
| `popen` | number |  | `0.02` | 0–0.5 | jackhmmer --popen: gap-open probability of the round-1 model built from the query alone. Advanced. |
| `pextend` | number |  | `0.4` | 0–1 | jackhmmer --pextend: gap-extend probability of the round-1 model. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | the last round’s reported targets, best first: name, description, length, evalue, bits, bias, the best domain’s E-value and bits, included, isNew, dropped, and every domain with queryFrom/queryTo (1-based, on the query), targetFrom/targetTo, envFrom/envTo, bits, iEvalue, cEvalue, accuracy, reported and included |
| `rounds` | any |  | one row per round: model length, rows of the alignment the model was built from, reported, included, new and dropped targets, rows handed forward, and the effective sequence number of a rebuilt model |
| `alignment` | string |  | the last round’s query plus included domains as Stockholm, byte for byte what jackhmmer --chkali writes; wire it to hmm_build or an alignment viewer |
| `model` | string |  | the model the last round searched with, as HMMER3 text (jackhmmer --chkhmm); wire it to hmm_search’s profile_text |
| `included` | number |  | targets included in the last round |
| `converged` | boolean |  | true when a round added no target and did not grow the alignment |
| `tblout` | string |  | jackhmmer --tblout rows for the last round, without HMMER’s # header lines |
| `domtblout` | string |  | jackhmmer --domtblout rows for the last round, without HMMER’s # header lines |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "jackhmmer",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### linkage_disequilibrium

**Linkage disequilibrium**: _How much linkage disequilibrium is there between each pair of biallelic sites, and which sites survive pruning?_

Linkage disequilibrium between every pair of biallelic sites of a call set: the dosage correlation r of Rogers and Huff (scikit-allel), or haplotype r² and D′ from the maximum-likelihood two-locus haplotype frequencies (PLINK 1.9 --r2 dprime-signed), plus LD pruning by sliding windows (scikit-allel locate_unlinked). Validated on every pair of 1000 Genomes phase 3 APOL1 sites.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Rogers and Huff's dosage correlation needs no phase; haplotype r-squared and D-prime assume the maximum-likelihood two-locus frequencies.
- Samples are from one population: structure inflates LD.

**Does not:**
- LD is a property of this sample, not of the species.
- Pruning depends on the window and threshold, which the answer states.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `vcf` | string | **yes** |  |  | the call set as VCF text (a .vcf, or a .vcf.gz already decompressed); every record's GT is read, ploidy 2. |
| `populations` | string |  |  |  | a sample table: a header row with a `sample` column and one or more grouping columns (tab-separated, as 1000 Genomes' .panel). Samples it does not list belong to no group. |
| `groupBy` | string |  | `""` |  | which column of the sample table groups the samples; empty is its first grouping column. |
| `group` | string |  | `""` |  | compute over this group's samples only; empty is every sample. |
| `estimator` | `"rogersHuff"` · `"haplotype"` |  | `"rogersHuff"` |  | rogersHuff: r between alt-allele dosages, no phasing (scikit-allel). haplotype: r² and D′ from the maximum-likelihood haplotype frequencies (PLINK 1.9). Values: rogersHuff (Rogers–Huff r (genotype dosages)), haplotype (Haplotype r² and D′ (maximum likelihood)). |
| `minMac` | number |  | `1` | ≥ 1 | keep sites where REF and the first ALT are each seen at least this many times (scikit-allel is_biallelic_01 min_mac). |
| `start` | number |  | `0` | ≥ 0 | first position (1-based) of the window; 0 is the first site. |
| `end` | number |  | `0` | ≥ 0 | last position (1-based) of the window; 0 is the last site. |
| `maxSites` | number |  | `1000` | ≥ 2 | refuse more sites than this: the pair count grows with its square. |
| `pruneSize` | number |  | `100` | ≥ 2 | LD pruning window, in sites (locate_unlinked size). |
| `pruneStep` | number |  | `20` | ≥ 1 | sites the pruning window advances (locate_unlinked step). |
| `pruneThreshold` | number |  | `0.1` | 0–1 | prune the later site of a pair whose Rogers–Huff r² exceeds this (locate_unlinked threshold). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `sites` | any |  | the sites compared, in order: index into the call set, chrom, pos, ref, alt, and whether pruning kept it |
| `pairs` | any |  | condensed upper triangle, pair (i, j > i) in row order: r (rogersHuff) or [r², D′] (haplotype), null where a site is monomorphic among the samples called at both |
| `summary` | any |  | sites, pairs, mean r², pairs at r² ≥ 0.8, pruning kept, and the strongest pairs |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "linkage_disequilibrium",
  "arguments": {
    "vcf": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### load_trace

**Load trace**: _What bases, qualities and trim bounds does this Sanger trace carry?_

Read a Sanger trace (.ab1 / .scf / .ztr) from this project and hand its BASE CALLS onward as a record, with the per-base quality and the trim bounds beside them. This is what makes a sequencing read a pipeline input: verify it against a reference, align it, gate on its quality. The trace SIGNAL stays here: a record crosses a wire as bases, and a peak cannot be written as one.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The calls the instrument wrote into the file.

**Does not:**
- Reads the file's own calls; re-calling is call_bases_from_trace.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | which trace file to read: its name (`read_F.ab1`) or its project file id. A file id is project-specific, so a template ships this unset. |
| `reverse_complement` | boolean |  | `false` |  | read it on the other strand. A reverse primer's trace is the reverse complement of the strand you are verifying, and a name ending _R is the convention for it. |
| `trim` | boolean |  | `true` |  | emit the quality-trimmed read rather than the whole call list. The bounds are the sliding-window mean-phred bounds the chromatogram panel trims by, so panel and pipeline cut at the same base. |
| `min_quality` | number |  | `20` | 0–60 | the mean phred a window must reach to be kept when trimming. Only when trim is true. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the read as a linear record, ready for any downstream step |
| `sequence` | string |  | its bases, trimmed when trimming is on |
| `length` | number |  | how many bases that is |
| `readQuality` | number |  | the read's own quality: the phred of its MEAN ERROR PROBABILITY, which is what seqkit's --avg-qual reports. Wire THIS into a gate to stop a bad read early |
| `expectedAccuracy` | number | % | the same number as a percentage of bases expected to be correct |
| `meanQuality` | number |  | the ARITHMETIC mean of the per-base phred, which is what FastQC plots. Always the higher of the two, because a phred score is a log of an error rate: keep it for comparison with other tools, gate on readQuality |
| `qualities` | any |  | per-base phred, parallel to the bases |
| `qualityPlot` | object or null |  | per-base phred as a plot along the read, with Q20 (1 error in 100) marked |
| `qualityPlot.x` | number[] |  |  |
| `qualityPlot.series` | object[] |  |  |
| `qualityPlot.series[].name` | string |  |  |
| `qualityPlot.series[].y` | (number or null)[] |  |  |
| `qualityPlot.xLabel` | string |  |  |
| `qualityPlot.yLabel` | string |  |  |
| `qualityPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `qualityPlot.title` | string |  |  |
| `qualityPlot.rules` | object[] |  |  |
| `qualityPlot.rules[].y` | number |  |  |
| `qualityPlot.rules[].label` | string |  |  |
| `qualityPlot.xScale` | `"linear"` · `"log"` |  |  |
| `qualityPlot.xRules` | object[] |  |  |
| `qualityPlot.xRules[].x` | number |  |  |
| `qualityPlot.xRules[].label` | string |  |  |
| `qualityPlot.xRules[].name` | string |  |  |
| `qualityPlot.points` | object[] |  |  |
| `qualityPlot.points[].name` | string |  |  |
| `qualityPlot.points[].x` | number[] |  |  |
| `qualityPlot.points[].y` | number[] |  |  |
| `qualityPlot.points[].excluded` | boolean[] |  |  |
| `qualityPlot.points[].flagged` | boolean[] |  |  |
| `qualityPlot.points[].low` | (number or null)[] |  |  |
| `qualityPlot.points[].high` | (number or null)[] |  |  |
| `qualityPlot.points[].places` | string[] |  |  |
| `qualityPlot.bands` | object[] |  |  |
| `qualityPlot.bands[].name` | string |  |  |
| `qualityPlot.bands[].low` | (number or null)[] |  |  |
| `qualityPlot.bands[].high` | (number or null)[] |  |  |
| `ambiguous` | number |  | how many calls are not A, C, G or T: the mixed positions |
| `trace` | any |  | what the FILE says about itself: format, instrument comments, call count, trim bounds. Not the signal, which cannot ride a wire |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "load_trace",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### mask_sequence

**Mask sequence**: _Which stretches of this sequence should a similarity search not seed on?_

Mask the low-complexity parts of a sequence a similarity search should not seed on, using BLAST's own three maskers: DUST for compositionally biased DNA (poly-A, simple repeats), SEG for the protein equivalent, and WindowMasker for repeats that are ordinary in composition but occur far more often than chance allows in the sequences given. Emits the soft- and hard-masked sequences and the masked intervals, so a pipeline can mask before it searches rather than explaining an empty hit table afterwards.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- DUST, SEG and WindowMasker as BLAST+ implements them, at the levels given.

**Does not:**
- Masks low-complexity and over-represented sequence; it does not identify what the sequence is.

**Not read from this result:** A transform: the sequence with the named spans masked, with nothing inferred; the Contamination panel's reading is on the screen that found them.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `masker` | `"dust"` · `"seg"` · `"windowmasker"` |  | `"dust"` |  | which masker. dust and windowmasker take DNA; seg takes protein. Values: dust (DUST · biased DNA composition), seg (SEG · biased protein composition), windowmasker (WindowMasker · over-represented DNA). |
| `sequence` | string |  |  |  | the sequence to mask. Wire a record or a sequence output, or paste it. Left empty, the open record is used. |
| `context` | string[] |  |  |  | WindowMasker only: the other sequences whose statistics define 'over-represented'. Its thresholds come from this SET, so wiring one plasmid asks whether a stretch is unusual for that plasmid, not for the organism. Only when masker is windowmasker. |
| `level` | number |  | `20` | 1–100 | DUST's T. Higher masks less. Only when masker is dust. |
| `window` | number |  | `0` | 0–256 | the scored window's width. 0 takes each masker's own default. |
| `locut` | number |  | `2.2` | 0–4.322 | SEG's K1, the trigger complexity in bits. Only when masker is seg. |
| `hicut` | number |  | `2.5` | 0–4.322 | SEG's K2, the extension complexity in bits. Only when masker is seg. |
| `hilenmin` | number |  | `0` | 0–256 | the shortest high-complexity stretch SEG will keep between two masked ones; anything shorter merges into its neighbors. seg's own default is 0, which merges nothing. Only when masker is seg. Advanced. |
| `maxtrim` | number |  | `100` | 0–1000 | how much shorter than the triggered window SEG's optimiser may trim a segment while looking for its lowest-entropy core. Only when masker is seg. Advanced. |
| `overlaps` | boolean |  | `false` |  | report every independently triggered segment instead of merging the ones that overlap. Masks the same residues; it changes the interval list, not the sequence. Only when masker is seg. Advanced. |
| `unit_size` | number |  | `0` | 0–16 | WindowMasker's n-mer length. 0 derives it from the length of everything given, the way the tool does. Only when masker is windowmasker. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `masked` | string |  | the sequence soft-masked (lower case), which is what BLAST reads as masked |
| `hardMasked` | string |  | the sequence with the masked stretches replaced by N (or X for a protein) |
| `intervals` | any |  | the masked stretches, 0-based inclusive |
| `maskedFraction` | number |  | what share of the sequence was masked, 0 to 1. Wire into a $when to refuse a query that is mostly gone |
| `provenance` | any |  | the masker, the parameters it really used, and for WindowMasker the derived thresholds and the set they came from |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "mask_sequence",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### match_metabolite_spectrum

**Match metabolite spectrum**: _Which reference compound does this fragment spectrum look like?_

Compare one MS/MS spectrum of a small molecule with a reference library by spectral entropy, cosine or modified cosine similarity, and rank the closest references with their shared peaks, record accession, authors and licence. The bundled library is openly licensed MassBank spectra of blood metabolites; give your own as MSP text.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The spectrum is centroided and comes from one precursor.
- The fragment tolerance suits the analyzer: about 0.02 Da for high-resolution MS/MS, 0.5 Da for an ion trap.

**Does not:**
- A high score is agreement between spectra; isomers can share one.
- The bundled library covers 61 metabolites; no match there says nothing about any other compound.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** blood-metabolites.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `mz` | number[] | **yes** |  |  | the spectrum's fragment m/z values. |
| `intensity` | number[] | **yes** |  |  | one intensity per m/z. |
| `precursor_mz` | number | **yes** |  |  | the m/z that was fragmented. |
| `score` | `"entropy"` · `"cosine"` · `"modified_cosine"` |  | `"entropy"` |  | entropy ranks best for identification; modified cosine also finds relatives of another mass. Values: entropy (Spectral entropy). |
| `tolerance` | number |  | `0.02` | 0.0001–1 | how far two fragments may differ and still be one. In Da. |
| `precursor_tolerance` | number |  | `0.02` | ≥ 0.0001 | how far a reference's precursor may be from this one. In Da. Only when score is not modified_cosine. |
| `min_score` | number |  | `0.5` | 0–1 | leave out references scoring below this. |
| `min_matches` | number |  | `2` | ≥ 1 | leave out references sharing fewer fragments than this. |
| `limit` | number |  | `20` | ≥ 1 | most references to return. |
| `library` | string |  |  |  | reference spectra as MSP text, searched instead of the bundled ones. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `hits` | any |  | references best first: score, shared fragments, precursor difference and the reference record |
| `searched` | number |  | references compared |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "match_metabolite_spectrum",
  "arguments": {
    "mz": [],
    "intensity": [],
    "precursor_mz": "<number>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### match_part_by_sequence

**Match part by sequence**: _Which published iGEM part carries exactly these bases?_

Identify a stretch of DNA by asking the iGEM Registry which published part carries exactly those bases, and hand back that part's own description, Sequence-Ontology role, literature citation and license. The match is decided by comparing bases, never by a name, so a pipeline can label a fragment it has assembled, or check that a feature really is the part it is called.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Does not:**
- Needs the network; exact matches only.

**No scientific claim:** Relays the remote service's own result unchanged; it computes no number of its own, so the service is the authority for what comes back.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string | **yes** |  |  | the bases to identify · a feature’s span, an assembled fragment, a pasted oligo. |
| `name` | string |  |  |  | a name to narrow the candidates by (a feature name, or a part id like BBa_R0040). It only narrows: the bases decide the match. Leave it empty to compare every candidate of this exact length, which is slower and can be far more requests. |
| `cap` | number |  | `40` | 1–200 | most candidate sequences to fetch and compare before stopping and saying so. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `matched` | boolean |  | whether any compared part carries these exact bases |
| `part` | string |  | the best match’s registry id, exact before reverse-complement |
| `title` | string |  | the registry’s own short title for that part |
| `description` | string |  | the registry’s own prose: the half a coordinate cannot tell you |
| `strand` | string |  | `exact` when the bases agree as given, `reverse-complement` when they agree flipped |
| `role` | string |  | its Sequence-Ontology role, as the registry files it |
| `licence` | string |  | the SPDX identifier the registry states for that part |
| `page` | string |  | the registry page, so the claim can be checked without us |
| `matches` | any |  | every part that carries these bases: several may, and the registry keeps them apart |
| `coverage` | any |  | what was and was not compared: the population at this length, the candidates the narrowing produced, how many were read back, and whether the cap stopped it. A null answer is only as strong as this. |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "match_part_by_sequence",
  "arguments": {
    "sequence": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### mcdonald_kreitman_test

**McDonald Kreitman test**: _Is the ratio of amino-acid-changing to silent change the same within a species as between species, or has selection moved it?_

The McDonald-Kreitman test of neutrality on a codon alignment whose sequences are labelled by species or population. Counts amino-acid-changing and silent differences and splits them into those FIXED between the labelled groups and those POLYMORPHIC within one, then reports the 2 x 2 table, the neutrality index, the adaptive fraction α, Fisher's exact p-value and the G statistic with Williams' correction. Every codon column is reported with the codons it held and the history counted for it.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The sequences are in frame, aligned codon to codon, and homologous along their length.
- Each sequence carries the species or population it was sampled from; a group of one sequence contributes divergence but no polymorphism.
- A column where no group holds more than one codon is counted as fixed divergence, otherwise as polymorphism (which is the test's definition, and which makes it sensitive to how the groups were drawn).

**Does not:**
- It names no site: the table is the whole gene, and a single strongly selected codon is diluted by the rest.
- A codon column holding a gap or an ambiguous base is reported and left out, never counted as silent.
- Where a column holds three or more distinct codons the split into replacement and silent depends on which minimal history is chosen; one is taken (fewest amino-acid changes first) and the count is a minimum.
- No polymorphism-frequency correction: this is the original 1991 count, not an asymptotic or frequency-binned α.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | any[] |  |  |  | the aligned coding sequences, gaps kept as '-': a library file of aligned records named as a whole, wired alignment rows ({ name, sequence } or { name, aligned }), or gapped sequence strings. |
| `alignment_fasta` | string |  |  |  | an aligned coding-sequence FASTA, when there is no upstream alignment to wire; every record the same length, a multiple of 3. |
| `groups` | string[] |  |  |  | the species or population each sequence belongs to, one label per sequence in the same order; groups are formed in the order the labels are first seen. |
| `group_from_name` | string |  | `"_"` |  | instead of labels: a separator, and the group is the part of each record name before its first occurrence (`_` turns Dmel_1 and Dmel_2 into Dmel). |
| `exclude_groups` | string[] |  |  |  | group labels to drop from the test entirely, sequences and all: an outgroup you do not want pooled with the rest, or a species whose sample is too small to carry polymorphism. At least two groups must remain. |
| `genetic_code_id` | number |  | `1` | 1–33 | NCBI `transl_table` id the codons are read with. |
| `alternative` | `"two.sided"` · `"less"` · `"greater"` |  | `"two.sided"` |  | which departure from neutrality Fisher's exact test is asked about. Values: less (Fewer fixed replacements), greater (More fixed replacements). |
| `correct` | `"williams"` · `"none"` |  | `"williams"` |  | Williams' correction to the G statistic, which McDonald and Kreitman applied, or none. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | any |  | the 2 x 2 table: Dn and Ds fixed between groups, Pn and Ps polymorphic within one |
| `neutralityIndex` | number or null |  | (Pn/Ps) / (Dn/Ds); below 1 is the direction adaptive protein evolution leaves |
| `alpha` | number or null |  | 1 − (Ds·Pn)/(Dn·Ps), the fraction of replacement substitutions fixed by positive selection |
| `fisherP` | number or null |  | Fisher's exact p-value on the table |
| `gP` | number or null |  | p-value of the G statistic, Williams-corrected unless told otherwise |
| `columns` | any |  | every counted codon column: its offset, the distinct codons seen, whether it was fixed, and the replacement and silent changes counted for it |
| `unreadable` | any |  | codon columns holding a gap or an ambiguous base, left out of the table |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "mcdonald_kreitman_test",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### miqe_checklist

**MIQE checklist**: _Which MIQE 2.0 items does a qPCR paper provide, and where, or why are they omitted?_

The MIQE 2.0 checklist for a qPCR paper (Bustin et al. 2025, Clin Chem 71:634, Table 1): every item in its five sections, with your answers. Each answer is Provided (yes or no) and Description/Justification: where in the article when yes, why it is omitted when no; an answer missing that is named. Returns every row, the counts and a TSV under the paper's headers. Run with no answers to read the item ids. Digital PCR has its own checklist, dMIQE 2020.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Records the author's answers; it does not check the paper.
- Digital PCR is dMIQE 2020's checklist, not this one.

**No scientific claim:** Lays the author's own answers against MIQE 2.0's published items; it computes nothing.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `answers` | object |  | `{}` |  | answers by item id, e.g. {"5.8": {"provided": "yes", "description": "Results, Table 2: standard curve over five tenfold dilutions"}, "3.5": {"provided": "no", "description": "DNase-treated RNA validated DNA-free"}}. Ids run section.item over the paper's order (1 Reagent preparation · 2 Sample preparation · 3 Reverse transcription · 4 qPCR protocol · 5 Data analysis). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rows` | any |  | one row per item, in the paper's order: section, id, item, footnotes, provided, description, and the gap footnote b would still send back |
| `answered` | number |  | items answered yes or no |
| `total` | number |  | items in the checklist |
| `incomplete` | number |  | answers without the location (yes) or reason (no) the checklist asks for |
| `tsv` | string |  | the checklist as tab-separated text under the paper's own column headers, for a journal submission |
| `notes` | any |  | the table's footnotes by letter, which qualify the items that carry them |
| `reading` | string |  | what is answered and what is still owed, generated from the answers |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "miqe_checklist",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### network_metabolite_spectra

**Network metabolite spectra**: _Which of the molecules fragmented in this run are related to each other?_

Compare every MS/MS spectrum of a run with every other by modified cosine similarity and link the ones that break alike into families of related molecules (a molecular network), with the members that match an openly licensed MassBank spectrum named. Shows relatives of a known metabolite that no library holds.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Spectra are centroided and each comes from one precursor.
- The fragment tolerance suits the analyzer: about 0.02 Da for high-resolution MS/MS, 0.5 Da for an ion trap.

**Does not:**
- A link is a similarity of spectra; it does not say how two molecules differ.
- The bundled library names 61 blood metabolites only.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** blood-metabolites.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `mzml` | string | **yes** |  |  | the text of an mzML file with MS/MS scans. |
| `tolerance` | number |  | `0.02` | 0.0001–1 | how far two fragments may differ and still be one. In Da. |
| `min_score` | number |  | `0.7` | 0–1 | two linked spectra have at least this modified cosine similarity. |
| `min_matches` | number |  | `4` | ≥ 1 | two linked spectra share at least this many. |
| `max_links` | number |  | `10` | ≥ 1 | each spectrum keeps this many links of its own, strongest first. |
| `top_n` | number |  | `20` | ≥ 1 | a link comes from among each spectrum's this many closest; at least the most links kept. |
| `linking` | `"single"` · `"mutual"` |  | `"single"` |  | whether it is enough that one spectrum has the other among its closest. Values: single (Either ranks the other), mutual (Both rank each other). |
| `merge_seconds` | number |  | `30` | ≥ 0 | of scans of one precursor this close in time, keep the strongest. In s. |
| `precursor_tolerance` | number |  | `0.02` | ≥ 0.0001 | how far two precursors may differ and still be one. In Da. |
| `min_library_score` | number |  | `0.5` | 0–1 | spectral entropy similarity a reference must reach to lend a spectrum its name. |
| `library` | string |  |  |  | reference spectra as MSP text, used for names instead of the bundled ones. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `families` | any |  | families of linked spectra, largest first, by index into `spectra` |
| `links` | any |  | every link: the two spectra, their similarity and shared fragments |
| `spectra` | any |  | every distinct spectrum: scan, precursor m/z, time, family and the reference it matches |
| `count` | number |  | families found |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "network_metabolite_spectra",
  "arguments": {
    "mzml": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### normalize_across_runs

**Normalize across runs**: _How much is each target changed against the controls, once several reference genes and the differences between plates are accounted for?_

Relative expression normalised to SEVERAL reference genes at once, with each gene's own amplification efficiency, over one plate or many. Every Cq becomes a quantity, is divided by the geometric mean of the reference genes in the same sample, and is scaled to the control samples; samples repeated on every plate (inter-run calibrators) remove the difference between plates. Errors are carried through every step. Returns each sample on each run, and samples seen on more than one run summarised with a confidence interval. Use relative_expression instead for one reference gene on one plate, or for significance tests.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The reference genes are stable across these samples; rank_reference_genes is what tests that.
- Calibrators are the same material on every run.

**Does not:**
- The interval over runs describes the runs given, and with two of them it is very wide.
- The controls set the scale, and their own error is not added to every ratio.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cq_table` | string | **yes** |  |  | a header row, then one row per replicate: `Sample`, optionally `Run` (or `Plate`), and one Cq column per gene. An empty cell or `NA` is a reaction with no Cq. |
| `reference_genes` | string | **yes** |  |  | the reference genes, separated by commas, spelled as the gene columns are. Two or three stable ones are the accepted minimum. |
| `control_samples` | string | **yes** |  |  | the samples the result is scaled to, separated by commas; their geometric mean becomes 1. |
| `calibrators` | string |  | `""` |  | samples measured on EVERY run, separated by commas, which remove the difference between runs. Leave empty for a single run. |
| `efficiencies` | string |  | `""` |  | one line per gene, `gene, factor, error`: 2 is perfect doubling and 1.9 is 90%. The error is optional. A gene left out is taken to double. |
| `scale` | `"perRun"` · `"allRuns"` |  | `"perRun"` |  | whether each run is scaled to its own controls, or every run to all the controls together. The second needs calibrators. Values: perRun (Controls of the same run), allRuns (Controls of every run together). Advanced. |
| `calibrator_error` | boolean |  | `true` |  | carry the calibration factor's own error into the result. Off treats that factor as exact. Advanced. |
| `conf_level` | number |  | `0.95` | 0.5–0.9999 | confidence level for the interval over runs. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rows` | any |  | one row per run, sample and gene: the quantity, the normalised quantity, the calibrated one and the value relative to the controls, each with its standard error |
| `biological` | any |  | samples seen on more than one run: the geometric mean over the runs and its confidence interval |
| `factors` | any |  | the normalisation factor of each sample on each run |
| `calibration` | any |  | the calibration factor of each gene on each run; empty without calibrators |
| `csv` | string |  | every quantity as CSV |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "normalize_across_runs",
  "arguments": {
    "cq_table": "<string>",
    "reference_genes": "<string>",
    "control_samples": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### normalize_cytof_beads

**Normalize cytof beads**: _How much did the instrument's sensitivity drift over these acquisitions, and what are the counts with that drift taken out?_

CATALYST normCytof bead normalization of mass cytometry acquisitions in the project, together: the beads found in every file (positive on each bead channel of the kit, negative on DNA Ir191/Ir193, by debarcoding with an estimated cutoff, then trimmed to within a number of MADs of each channel's median), each bead channel smoothed by a running median over acquisition time, each bead's least-squares slope to the baseline (the beads' mean counts) interpolated over time, and every event's counts multiplied by its slope. Per file the events, beads and removed events; the slopes; the baseline.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Every acquisition was run with the same bead kit spiked in, so the beads are a constant signal over time.
- The files are acquisitions of one panel, normalized to one baseline.

**Does not:**
- Writing the normalized files is done from the panel; this door returns the beads, slopes and baseline.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `samples` | string |  | `""` |  | the acquisitions normalized together, by name or id, comma-separated; empty for every FCS file in the project. |
| `kit` | `"dvs"` · `"beta"` |  | `"dvs"` |  | the bead kit: EQ four-element beads (Ce140, Eu151, Eu153, Ho165, Lu175) or beta beads. Values: dvs (EQ four-element). |
| `k` | number |  | `500` | ≥ 1 | the running median's window in beads (made odd, capped at the bead count). |
| `trim` | number |  | `5` | ≥ 0 | beads further than this many MADs from their channel's median are not used. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `files` | any |  | per acquisition: its events, the beads found in it and the events removed with them |
| `baseline` | any |  | per bead channel, the beads' mean counts every acquisition was normalized to |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "normalize_cytof_beads",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### normalize_flow_cytometry_batch

**Normalize flow cytometry batch**: _Do the same populations sit at the same place on each channel across these samples, and if not, by how much must each be moved?_

flowStats batch normalization over project FCS files by gaussNorm or warpSet (registration). gaussNorm: per channel, each sample's density peaks (landmarks) are found, scored by sharpness and height, matched to base landmarks (the median of each landmark class across samples), and the sample's values shifted so its landmarks land on them, each shift spread by a Gaussian around its peak; values read as flowCore reads them (linear, uncompensated) or their log10, and events at a channel's instrument range left raw. warpSet: peaks from significant curvature are grouped into landmarks by k-means and carried onto the samples' means by one smooth increasing curve per sample. Per channel the base landmarks; per sample the landmarks moved and, for gaussNorm, its confidence.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Every sample shows the same populations as density peaks on each normalized channel; both methods move peaks and cannot tell a missing population from a shifted one.

**Does not:**
- The normalized files are written to the project from the panel only; this door returns the landmarks and confidence.
- Values are not compensated first, as flowStats runs on the frames flowCore reads.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `samples` | string |  | `""` |  | the FCS files to normalize together, by name or id, comma-separated; empty for every FCS file in the project. |
| `channels` | string |  | `""` |  | the channels to normalize, comma-separated PnN; empty for every channel but scatter and time. |
| `registration` | `"gaussNorm"` · `"warpSet"` |  | `"gaussNorm"` |  | gaussNorm shifts each peak, the shift fading around it; warpSet bends the whole axis by one smooth increasing curve per sample. Values: gaussNorm (Shift peaks (gaussNorm)), warpSet (Bend the axis (warpSet)). |
| `max_lms` | number |  | `2` | 0–4 | flowStats max.lms: landmarks moved per channel; 0 leaves a channel as it is. Only when registration is gaussNorm. |
| `landmark_scale` | `"log10"` · `"linear"` |  | `"log10"` |  | the values peaks are found on: flowCore's linear values, or their log10 (every value must be above 0). |
| `peak_density_thr` | number |  | `0.05` | 0–1 | a peak lower than this share of the highest peak scores 0 (flowStats peak.density.thr). Only when registration is gaussNorm. |
| `peak_distance_thr` | number |  | `0.05` | 0–1 | of two peaks closer than this share of the range, only the better scored is kept (flowStats peak.distance.thr). Only when registration is gaussNorm. |
| `warp_breaks` | number |  | `11` | ≥ 3 | flowStats nbreaks: spline sections of the warping curve. Only when registration is warpSet. |
| `warp_bw_fac` | number |  | `2` | ≥ 0.1 | flowStats bwFac: bandwidth factor of the curvature filter; larger finds fewer, broader peaks. Only when registration is warpSet. |
| `warp_clip_range` | number |  | `0.01` | 0–0.5 | flowStats clipRange: share of the range at each end where a peak is no landmark. Only when registration is warpSet. |
| `warp_common_start` | boolean |  | `false` |  | flowStats peakNr: start k-means from the mean peaks of the samples with the commonest peak count, instead of random centers. Only when registration is warpSet. |
| `warp_seed` | number |  | `1` |  | set.seed before warpSet's k-means. Only when registration is warpSet. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `base_landmarks` | any |  | per channel, the base landmarks every sample was moved to |
| `shifts` | any |  | per channel and sample, each landmark found and the base landmark it was moved to |
| `confidence` | any |  | per sample, flowStats' confidence (1 down to 0.6^k as its landmarks sit far from the others'); none for warpSet |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "normalize_flow_cytometry_batch",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### normalize_flow_cytometry_cytonorm

**Normalize flow cytometry CytoNorm**: _How must each batch be moved so that its control sample matches the others, and what does that do to the samples of that batch?_

CytoNorm batch normalization learned from controls (a reference sample run in every batch): the controls' cells, on arcsinh(x / cofactor), build a FlowSOM map grouped into metaclusters; in each metacluster each batch's control quantiles are mapped onto a goal (the mean of the batches, or one batch) by a monotone Fritsch-Carlson spline, and every file of that batch is moved by its batch's spline in each cell's metacluster, then taken back by sinh. A sample sheet names each file's batch and role (control, sample or both). Per metacluster the control cells per batch and the batches left unnormalized; per normalized file and channel the median before and after.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- The controls are the same biological sample in every batch, so every difference between them is batch effect.
- Each metacluster holds the same cell type in every batch; a batch with 50 cells or fewer in a metacluster is left as it is there.

**Does not:**
- The normalized files are written to the project from the panel only; this door returns the model summary and the medians.
- Linear float data ($PnE 0,0), as mass and spectral cytometers write; log-amplified files are refused.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `samples` | string |  | `""` |  | the FCS files, by name or id, comma-separated; empty for every FCS file in the project (each must be named in the sample sheet). |
| `sample_sheet` | string | **yes** |  |  | a CSV in the project whose first column, headed sample, names each FCS file, with a batch column and a role column. |
| `batch_column` | string |  | `"batch"` |  | the sample sheet's column naming each file's batch. |
| `role_column` | string |  | `"role"` |  | the sample sheet's column whose value is control (trains), sample (is normalized) or both. |
| `channels` | string |  | `""` |  | the channels to normalize, comma-separated PnN; empty for every channel but scatter, time and event length. |
| `arcsinh_cofactor` | number |  | `5` | ≥ 0.01 | the arcsinh cofactor (5 for mass cytometry). |
| `n_quantiles` | number |  | `99` | 2–999 | nQ: quantiles at i / (nQ + 1) per spline. |
| `grid_x` | number |  | `15` | 2–30 | FlowSOM map width (xdim). |
| `grid_y` | number |  | `15` | 2–30 | FlowSOM map height (ydim). |
| `n_metaclusters` | number |  | `10` | 2–40 | FlowSOM nClus: the cell groups normalized separately. |
| `n_cells` | number |  | `1000000` | ≥ 100 | nCells: control events the map is built on, an equal share per file. |
| `scale_markers` | boolean |  | `false` |  | scale each channel before clustering. |
| `goal` | string |  | `"mean"` |  | 'mean' for the mean of the batches, or one batch label. |
| `map_seed` | number |  | `1` | ≥ 0 | R's set.seed for the map. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `metaclusters` | any |  | per metacluster, the control cells per batch and the batches left as they are, with the reason |
| `medians` | any |  | per channel and normalized file, the median before and after (linear units) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "normalize_flow_cytometry_cytonorm",
  "arguments": {
    "sample_sheet": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### place_sites_on_structure

**Place sites on structure**: _Where in the fold do these residues sit, and which of them are on an interface?_

Place residue positions a result singles out -- positively selected codons, CDR positions, catalytic or liability residues -- onto a three-dimensional structure, and report for each one the residue found there, its solvent-accessible area and relative accessibility (buried, intermediate or exposed) by Shrake-Rupley, and every chain it touches with the CREDO interaction types of those contacts. The positions are read in the numbering the caller names -- sequentially along the chain's amino acids, by the author residue numbers the file itself carries, or DERIVED by aligning the sequence the positions are numbered on to the chain the structure actually holds, which is what answers the usual mismatch: a UniProt entry numbers a protein from its initiator methionine and a crystal structure rarely contains one. Where a site names the residue it expects, the placement checks it and reports the mismatch rather than answering confidently in the wrong numbering.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The positions are 1-based in ONE protein's numbering, and `numbering` says which: `sequential` counts the chain's amino-acid residues, `author` reads the numbers the file carries, `aligned` reads them on `reference_sequence` and maps them onto the chain through a global alignment of the two. The first two agree only where the chain has no gap and starts at 1.
- Under `aligned`, the frame is DERIVED from the two sequences rather than typed as an offset: a position the alignment puts on a gap in the chain is reported unplaced rather than moved to a neighbour, and `agreement` still grades the result afterwards.
- Accessibility is of the structure AS GIVEN: a residue in a bound interface is buried BY its partner, so a complex reports a paratope residue as buried. The free protein's exposure is a different structure's question.
- A touch is counted against a CHAIN'S POLYMER (protein or nucleic acid). A ligand, ion or glycan is reported on its own by component id, because one sharing a chain's id is not that chain; the interaction types of a pair involving a non-standard residue are `@macromolecule/contacts`' documented gap and are reported as a distance band alone.
- Only amino-acid residues are counted and placed: a water, an ion or a glycan in the same chain would otherwise shift every sequential position after it.

**Does not:**
- Under `sequential` or `author` it places positions and aligns nothing: a site numbered on a different sequence than the chain is a numbering mismatch, which `agreement` reports and no amount of placing can fix. `aligned` is the way through, and it needs `reference_sequence` -- the sequence the positions were numbered on.
- `aligned` maps a numbering; it does not superpose anything and makes no claim that the two proteins are the same protein. A low `identity` means the mapping stands on a weak alignment, and the residue checks are what say whether to trust it.
- Relative accessibility is `null` for a residue Tien et al.'s theoretical maxima do not name (a modified residue, a ligand), because inventing a denominator would put a fabricated number under a real area.
- The first model only: an NMR ensemble's other models are not placed.
- WATER IS NOT REPORTED. A water bridging two residues is real chemistry, and typing one is a claim neither `@macromolecule/contacts` nor pdbe-arpeggio's reproducible scope grades, so a water contact is left out rather than counted as a touch, which is the same decision `antigenContacts` took, for the same reason.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `structure` | string | **yes** |  |  | the structure, as PDB or PDBx/mmCIF text. |
| `sites` | any[] | **yes** |  |  | the positions to place: wire a `residueSites` output (selected codons, CDR positions), or type positions as numbers. Each is `{ position, label?, value? }`, or a bare number. |
| `chain` | string |  |  |  | author chain id the positions are numbered on (the first chain when empty; _ for a blank id). |
| `numbering` | `"sequential"` · `"author"` · `"aligned"` |  | `"sequential"` |  | how a position is read against the chain: `sequential` counts its amino-acid residues from 1, `author` reads the residue numbers the file carries, `aligned` maps them through a global alignment of `reference_sequence` to the chain. Values: sequential (Sequential along the chain), author (Author residue numbers), aligned (Aligned to the chain). |
| `reference_sequence` | string |  |  |  | the protein sequence the positions belong to, which `aligned` maps onto the chain: wire the record or row the sites came from. A construct the structure does not hold exactly (an initiator methionine, a tag, an unresolved loop) is what this is for. |
| `interacting_cutoff` | number |  | `5` | 2–10 | atom pairs further apart than this are not reported at all (arpeggio --interacting_cutoff). In Å. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `sites` | array or null |  | every site as given, with the residue found there, its author residue number, its accessible area and relative accessibility, its exposure band, the polymer chains it touches with their atom-pair counts and interaction types, any ligand, ion or glycan it touches by component id, and any residue mismatch |
| `interface_sites` | array or null |  | the subset of the sites that touch another chain, which is what an interface figure is drawn from |
| `ligand_sites` | array or null |  | the subset of the sites that touch a ligand, ion or glycan: a binding or glycosylation site rather than a chain interface |
| `agreement` | any |  | of the sites whose label names a residue, how many the structure agrees with; null when no label named one. Well below 1 means the numbering is wrong, not that the sites are |
| `missing` | any |  | positions the chain does not hold, by position |
| `chain` | string or null |  | the author chain id the positions were placed on |
| `numbering_alignment` | any |  | under `aligned`, the frame that was derived: the identity of the alignment it rests on, the single shift every site took where they all took one, the lengths of the two sequences, and the positions the chain is gapped at |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, caveats earned by this run and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "place_sites_on_structure",
  "arguments": {
    "structure": "<string>",
    "sites": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### quantify_pcr_for_publication

**Quantify PCR for publication**: _Which of these qPCR and digital PCR results can be published, with what uncertainty, and what must be reported with them?_

Raw qPCR and/or digital PCR to a result that survives review. Calls Cq from the curves (or takes yours), quantifies every sample against its standard curve or by partition counts with an interval, runs the acceptance checks MIQE 2.0, dMIQE 2020 and the ENGL method criteria ask for, and gives each sample a pass or a fail with the reason. A sample that fails carries no quantity. Where qPCR and digital PCR measured the same sample it says whether they agree and which value is better supported. Returns the results file, the methods paragraph, and the MIQE and dMIQE checklists with the items the run can answer already filled. Absolute quantities only: `relative_expression` and `normalize_across_runs` do fold changes.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The copies assigned to the standards are right; no check here can see an error in them.
- A sample named the same in both tables is the same material.
- The partition and template volumes given are the ones used.

**Does not:**
- The acceptance limits are published defaults for method validation, and each can be changed; the methods paragraph states the ones used.
- Says nothing about extraction, inhibition, primer specificity or the biology; those stay on the checklists for the author.
- The interval of a single digital PCR well covers counting error only.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `qpcr_plate` | string |  |  |  | the qPCR plate, one row per well with a header: `Well,Sample,Target,Role,Quantity`, plus `Cq` when no curves are given. Role is unknown, standard, ntc, nrt or positive (instrument spellings are read); Quantity is a standard's copies per reaction. `Dilution` (10 for 1:10) and `Excluded` (the reason) are optional. `read_rdml_run` with table `plate` makes it from an instrument file. |
| `qpcr_curves` | string |  |  |  | the raw amplification curves, `Cycle,<well>,<well>...`. With them the Cq values are called here and a well that only drifted is told from one that amplified. |
| `dpcr_wells` | string |  |  |  | digital PCR wells, `Well,Sample,Target,Role,Positives,Partitions`. Instrument column names are read as printed, and a sample named NTC counts as a no-template control. |
| `qpcr_template_ul` | number |  | `0` | 0–200 | template in each qPCR reaction. Left at 0, qPCR results stay in copies per reaction and are not compared with digital PCR. In µL. |
| `partition_volume_nl` | number |  | `0.85` | 0.01–10 | mean volume of one partition, a constant of the platform (Bio-Rad QX200 approx 0.85 nL). In nL. |
| `dpcr_reaction_ul` | number |  | `20` | 1–200 | digital PCR reaction volume as prepared, the one the template went into. In µL. |
| `dpcr_template_ul` | number |  | `0` | 0–200 | template in each digital PCR reaction. Left at 0, digital results stay in copies per reaction. In µL. |
| `template_kind` | `"dna"` · `"rna"` |  | `"dna"` |  | what the template was. RNA adds the no-RT control to the checks. Values: rna (RNA (cDNA)). |
| `ntc_rule` | `"compare"` · `"any"` |  | `"compare"` |  | what an amplified control does. `compare` fails a sample when the control's signal is more than half the width of that sample's interval; `any` fails every sample of the assay, as a diagnostic test needs. Values: compare (Fail when it could change the result), any (Fail on any amplification (diagnostic)). |
| `require_ntc` | boolean |  | `true` |  | fail an assay that has no no-template control. |
| `max_rsd` | number |  | `0.25` | 0.01–1 | largest relative standard deviation of quantity between replicates, as a fraction (ENGL 2015: 0.25). |
| `min_replicates` | number |  | `2` | 1–12 | fewest qPCR replicates a sample may have. |
| `min_dpcr_wells` | number |  | `1` | 1–12 | fewest digital PCR wells a sample may have. |
| `slope_min` | number |  | `-3.6` | -6–-2.5 | steepest standard-curve slope accepted (ENGL 2015: -3.6). Advanced. |
| `slope_max` | number |  | `-3.1` | -5–-2 | shallowest standard-curve slope accepted (ENGL 2015: -3.1). Advanced. |
| `min_r2` | number |  | `0.98` | 0.5–1 | lowest standard-curve R squared accepted (ENGL 2015: 0.98). Advanced. |
| `min_copies` | number |  | `10` | 0–10000 | fewest copies per qPCR reaction that count as quantified (MIQE 2.0: 10). Advanced. |
| `min_partitioned_fraction` | number |  | `0.3` | 0–1 | smallest share of a digital reaction that must have been read; wells under it are left out (ENGL 2019: 0.3). Advanced. |
| `negative_partitions` | number |  | `2` | 0–100 | most positive partitions a well may have and still count as negative (ENGL 2019: 2). Advanced. |
| `cq_model` | `"l5"` · `"l4"` |  | `"l5"` |  | the curve Cq is read from; the other is tried when this one misses a well. Values: l5 (Five-parameter logistic), l4 (Four-parameter logistic). Advanced. |
| `conf_level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval. Advanced. |
| `miqe_answers` | object |  | `{}` |  | your own MIQE 2.0 answers by item id, as `miqe_checklist` takes them; they win over what the run fills in. Advanced. |
| `dmiqe_answers` | object |  | `{}` |  | your own dMIQE 2020 answers by item id, in the same shape. Ids run section.item (1 Specimen · 2 Nucleic acid extraction · 3 Nucleic acid assessment and storage · 4 Nucleic acid modification · 5 Reverse transcription · 6 dPCR oligonucleotides design and target information · 7 dPCR protocol · 8 Assay validation · 9 Data analysis). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `samples` | any |  | one row per sample, assay and method: verdict (usable, not-detected or unusable), the reason, every check with its source, and the quantity with its interval, which is null unless the sample passed |
| `comparisons` | any |  | samples measured by both methods: whether they agree, by how much, which value is better supported and why |
| `assays` | any |  | each assay's standard curve, controls and checks |
| `csv` | string |  | the results file |
| `methods` | string |  | the methods paragraph, written from the run and its settings |
| `checklists` | any |  | the MIQE 2.0 and dMIQE 2020 checklists for the methods used, as a TSV each, with the item ids the run answered and the ones still owed |
| `report` | string |  | everything above as one Markdown document |
| `wells` | any |  | every qPCR well with the Cq used, or why it has none |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "quantify_pcr_for_publication",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### quantify_standard_curve

**Quantify standard curve**: _What concentration does this sample's reading correspond to, and does the calibration curve pass?_

An immunoassay calibration curve and the samples read off it: a four- or five-parameter logistic (or a straight line in log concentration), weighted 1/Y or 1/Y² from the fitted value, with every standard back-calculated and its bias against nominal. Samples are read back by inverting the curve, with the inversion interval that counts both the curve's uncertainty and one future reading's, and a dilution factor applied; a reading past the plateaus is named rather than given a number. The acceptance verdict follows ICH M10 (January 2025): within 20%, 25% at the two limits of the range, for three quarters of at least six levels. Anchor points shape the curve without being graded. Validated against R's nls and investr 1.4-2 on all 11 DNase ELISA runs.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The standards are the concentrations put in, and the samples were read in the same assay on the same plate.
- The weighting chosen describes how the scatter grows with the signal; an immunoassay usually needs 1/Y or 1/Y².
- A blank is not part of the curve (ICH M10): give it as an anchor above zero, or leave it out.

**Does not:**
- A reading outside the plateaus corresponds to no concentration at all, and is refused rather than extrapolated.
- Selectivity, matrix effects, carry-over and stability are not assessed here: this is the calibration curve and the back-calculation only.
- The verdict is the arithmetic of M10's acceptance rules on these standards, not a regulatory opinion on the method.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the readings as a table with a header row: either a column of standard concentrations and a column of readings (with an optional column naming the standard), or standard concentrations in the first column and one column per standard, or a plate grid read against a plate map. A unit in a header, such as "dose (nM)", is carried through. |
| `layout` | `"long"` · `"wide"` · `"plate"` |  |  |  | how to read the table; left unset it is read from the header. Values: long (One row per reading), wide (Standard concentrations first, one column each), plate (Plate grid with a map). |
| `plate_map` | string |  |  |  | what each well holds, one row per well: a "well" column, a dose or concentration column, and optionally a name column and a dilution. A well named "blank" is a blank. Only when layout is plate. |
| `subtract_blank` | boolean |  | `false` |  | subtract the mean of the blank wells from every reading. Only when layout is plate. |
| `x_column` | string |  |  |  | the column holding the standard concentrations, when its header does not say so. Advanced. |
| `y_column` | string |  |  |  | the column holding the readings, when its header does not say so; naming it reads the table as one row per reading. Advanced. |
| `series_column` | string |  |  |  | the column naming the standard of each reading. Advanced. |
| `exclude` | string |  |  |  | readings to leave out of the fit, still reported: a table row (the header is row 1) or a well, with the series in front where only one is meant, separated by commas, such as `7, drug A:12`. |
| `x_unit` | string |  |  |  | the unit of the standard concentrations, printed with every value read off that axis; left unset it is read from the header. Advanced. |
| `samples` | string |  |  |  | the unknowns, one per row: a name, a reading and optionally a dilution factor. On a plate, wells the map names without a concentration are samples too. |
| `model` | `"4pl"` · `"5pl"` · `"linear-log"` |  | `"4pl"` |  | the calibration model. Values: 4pl (Four-parameter logistic: The usual immunoassay curve: two plateaus and a symmetric rise between them.), 5pl (Five-parameter logistic: A curve that bends faster at one end than the other.), linear-log (Straight line in log concentration: A range that never plateaus, read as a line against log concentration.). |
| `weighting` | `"none"` · `"1/y"` · `"1/y2"` |  | `"1/y2"` |  | how the scatter grows with the signal; the weights come from the fitted value, iterated. Values: none (None: every reading weighs the same), 1/y (1/Y: scatter grows with the signal), 1/y2 (1/Y²: scatter grows with the signal squared). |
| `anchors` | string |  |  |  | concentrations that shape the curve without being graded, separated by commas. |
| `tolerance` | number |  | `20` | 1–100 | accept a back-calculated standard within this percentage of nominal (20 in ICH M10). In %. |
| `end_tolerance` | number |  | `25` | 1–100 | the looser tolerance at the lowest and highest standard (25 in ICH M10). In %. |
| `show_readings` | `"all"` · `"mean_se"` · `"mean_sd"` |  | `"all"` |  | draw every reading, or one mark per concentration with a bar for its spread; the fit is unchanged either way. Values: all (Every reading), mean_se (Mean with standard error), mean_sd (Mean with standard deviation). |
| `level` | number |  | `0.95` | 0.5–0.9999 | confidence level of every interval reported. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `passed` | boolean or null |  | whether the curve meets the acceptance rules |
| `verdict` | any |  | the verdict with the counts behind it and every reason it failed |
| `samples` | any |  | every sample reading: its concentration, interval, position against the range and any refusal; empty when no samples are given |
| `concentrations` | any[] |  | each sample's mean concentration over its readings, with its unit; empty when no samples are given |
| `standards` | any |  | every standard back-calculated, with its bias, limit and result |
| `parameters` | any |  | the calibration curve's parameters |
| `curvePlot` | object or null |  | the calibration curve with its confidence band, the standards and the samples read off it, on a log concentration axis |
| `curvePlot.x` | number[] |  |  |
| `curvePlot.series` | object[] |  |  |
| `curvePlot.series[].name` | string |  |  |
| `curvePlot.series[].y` | (number or null)[] |  |  |
| `curvePlot.xLabel` | string |  |  |
| `curvePlot.yLabel` | string |  |  |
| `curvePlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `curvePlot.title` | string |  |  |
| `curvePlot.rules` | object[] |  |  |
| `curvePlot.rules[].y` | number |  |  |
| `curvePlot.rules[].label` | string |  |  |
| `curvePlot.xScale` | `"linear"` · `"log"` |  |  |
| `curvePlot.xRules` | object[] |  |  |
| `curvePlot.xRules[].x` | number |  |  |
| `curvePlot.xRules[].label` | string |  |  |
| `curvePlot.xRules[].name` | string |  |  |
| `curvePlot.points` | object[] |  |  |
| `curvePlot.points[].name` | string |  |  |
| `curvePlot.points[].x` | number[] |  |  |
| `curvePlot.points[].y` | number[] |  |  |
| `curvePlot.points[].excluded` | boolean[] |  |  |
| `curvePlot.points[].flagged` | boolean[] |  |  |
| `curvePlot.points[].low` | (number or null)[] |  |  |
| `curvePlot.points[].high` | (number or null)[] |  |  |
| `curvePlot.points[].places` | string[] |  |  |
| `curvePlot.bands` | object[] |  |  |
| `curvePlot.bands[].name` | string |  |  |
| `curvePlot.bands[].low` | (number or null)[] |  |  |
| `curvePlot.bands[].high` | (number or null)[] |  |  |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "quantify_standard_curve",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### rank_reference_genes

**Rank reference genes**: _Which candidate reference genes are most stable on this plate, by geNorm, NormFinder, BestKeeper, comparative delta-Ct and their consensus?_

Which candidate reference gene is actually stable, ranked by all four published algorithms at once plus the RefFinder consensus: geNorm (pairwise variation M), NormFinder (intra/inter-group variance), BestKeeper (SD of raw Cq and correlation to the index) and the comparative delta-Ct method. They disagree on real plates, which is the point of running them side by side; the consensus is the geometric mean of the four ranks. Also returns geNorm's pairwise variation V(n/n+1), whose 0.15 cutoff is what says HOW MANY genes to normalise to.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Every candidate was measured on the same samples.
- NormFinder's group structure is the experiment's groups when the grouped arm is chosen.

**Does not:**
- The four algorithms disagree on real plates; the consensus is a geometric mean of ranks, not a fifth measurement.
- A ranking always has a most stable gene; it does not say any gene is stable enough.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cq_table` | string | **yes** |  |  | the long-format table: `Target,Sample,Cq`, one row per measurement. A fourth `Group` column is optional and is what unlocks NormFinder's GROUPED arm; without it NormFinder answers a different question and the result says so. |
| `normfinder_arm` | `"auto"` · `"ungrouped"` |  | `"auto"` |  | which NormFinder to run. `auto` uses the grouped model when the table has a Group column and the ungrouped one when it does not; `ungrouped` forces the variance-only estimate even on a grouped table. They answer DIFFERENT questions (grouped separates intra- from inter-group variation, ungrouped cannot) so this is a choice, not a fallback. Values: auto (Auto (grouped when the table says so)), ungrouped (Ungrouped (force)). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ranking` | any |  | the consensus ranking, most stable first, with every algorithm's own rank beside it |
| `mostStable` | string |  | the consensus winner, named |
| `perMethod` | any |  | each algorithm's own order and 1-based ranks, so a consensus can be read back to the four opinions behind it |
| `genormM` | any |  | geNorm's stepwise elimination: the M value of every target at every step |
| `pairwiseV` | any |  | V(n/n+1), the pairwise variation that answers how many reference genes are enough. Below 0.15 an extra gene is not worth it (Vandesompele 2002) |
| `recommendedCount` | number |  | the smallest n whose V(n/n+1) falls under 0.15, or 0 when none does. A 0 means this plate does not support the usual answer, not that the run failed |
| `grouped` | string |  | whether NormFinder ran its grouped arm, and why not when it did not |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "rank_reference_genes",
  "arguments": {
    "cq_table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### read_eds_run

**Read eds run**: _What run, plate, dyes and amplification curves does this QuantStudio .eds hold?_

Read an Applied Biosystems / Thermo QuantStudio `.eds` experiment: what the run holds (its name, plate, dyes, collection points and stages) and, on request, the amplification curves as a cycle × well table ready for call_cq. read_rdml_run reads the other instrument format; an `.eds` is not an RDML document in another spelling, so it has its own reader. Nothing is sent anywhere.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The archive is a QuantStudio `.eds` as qslib reads it (both the 1.x and 2.x layouts).

**Does not:**
- Reads what the instrument wrote: a run still in progress carries fewer collection points than its programme, and says so rather than padding them.
- Which dye is the passive reference is a fact about the assay, not the file, so it is a parameter and is never guessed.

**Not read from this result:** A reader: the run as the archive records it, with nothing inferred. The readings belong to the tools that analyze the curves it hands on (call_cq, bootstrap_cq).

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `file` | string |  |  |  | the `.eds` to read, by name, from the project or the `_files` sent with the call. Empty reads the only one there. |
| `curves` | boolean |  | `false` |  | also return the amplification curves as a cycle × well table (tab-separated), which is what call_cq takes as its `table`. |
| `dye` | string |  |  |  | the reporter dye the curves are read from. Empty takes the run's first dye, and the answer says which. Only when curves is true. |
| `passive_reference` | string |  |  |  | the dye to normalize against, giving Rn (reporter ÷ passive). Empty emits the raw reporter signal and says so: picking ROX silently would be a normalization nobody chose. Only when curves is true. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | any |  | the run as the archive states it: name, specVersion, plate, wells, collection points, dyes and the stages they came from |
| `dyes` | any |  | the dyes this run carries, in the archive’s order |
| `wells` | number |  | wells the archive holds readings for |
| `points` | number |  | collection points: the cycles, which is what a curve has to be fitted over |
| `table` | string |  | the amplification curves as a tab-separated cycle × well table, when `curves` is on (empty otherwise). Wire it into call_cq |
| `normalization` | string |  | what the table carries: the reporter's raw signal, or Rn against the named passive reference. Empty when `curves` is off, since there is no table |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_eds_run",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### read_mgf

**Read MGF**: _What spectra does this MGF file hold?_

Read the MS/MS spectra of a Mascot Generic Format (MGF) file: each spectrum's title, precursor m/z, precursor intensity, declared charge states and peak list, interpreted as pyteomics reads MGF (validated on every spectrum of PXD000001). A spectrum it returns is what score_spectrum takes as mz, intensity and precursorCharge.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The file is MGF as pyteomics reads it.

**Does not:**
- Reads what the file says, including a declared charge that may be wrong.

**Not read from this result:** A reader: the spectra as the MGF file writes them, with nothing inferred; the Mass spec panel's readings are on the tools that score them.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `text` | string | **yes** |  |  | the MGF file's contents. |
| `title` | string |  |  |  | return only the spectrum with this title; empty returns every spectrum. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `spectra` | any |  | one row per spectrum: title, precursorMz, precursorIntensity, charges, mz, intensity |
| `count` | number or null |  | spectra returned |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_mgf",
  "arguments": {
    "text": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### read_mzml

**Read mzML**: _What spectra, precursors and acquisition metadata does this mzML run hold?_

Read the spectra of a PSI mzML run file: each spectrum's native id, MS level, centroid or profile, scan start time and unit, base peak, total ion current, precursor (selected ion m/z, charge, intensity, isolation window) and peak arrays, interpreted as pyteomics reads mzML (validated on every spectrum of three real runs). An MS/MS spectrum it returns is what score_spectrum takes as mz, intensity and precursorCharge.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The file is PSI mzML as pyteomics reads it.

**Does not:**
- Reads the run; it does not centroid, filter or recalibrate it.

**Not read from this result:** A reader: the spectra as the mzML file writes them, with nothing inferred; the Mass spec panel's readings are on the tools that score them.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `text` | string | **yes** |  |  | the mzML file's contents. |
| `id` | string |  |  |  | return only the spectrum with this native id; empty returns every spectrum. |
| `msLevel` | number |  | `0` |  | return only spectra at this MS level (0 returns every level). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `spectra` | any |  | one row per spectrum: id, msLevel, scanStartTime, precursors, mz, intensity |
| `count` | number or null |  | spectra returned |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_mzml",
  "arguments": {
    "text": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### read_structure

**Read structure**: _What is in this structure file: chains, sequences, ligands, solvent, disulfides, modified residues, B-factors, cell, resolution and experiment?_

Read a structure file (PDB, PDBx/mmCIF, or a core CIF small-molecule crystal structure) and report what is in it: the chains and what kind each is, their sequences, the ligands and ordered solvent, the disulfides, the residues the depositor declared modified, the temperature-factor range, the unit cell and space group, the resolution and the experiment. Use it to answer what a structure IS before deciding what to do with it, or to pull a chain's sequence out of a structure so it can be aligned, back-translated or ordered. Reading only: it never writes a structure file and never applies symmetry, so every count it reports is a count of what the file actually holds; for a core CIF that is the asymmetric unit, not the whole cell.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The file is PDB, PDBx/mmCIF or core CIF as deposited.

**Does not:**
- Reports what the depositor wrote, including declarations that may be wrong.
- Reading only: no geometry validation or refinement.

**Not read from this result:** A reader: the structure file's chains, residues and coordinates as written, with nothing inferred.

**Validated:** against the reference implementation by 4 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `text` | string | **yes** |  |  | the coordinate file's contents · a PDB flat file, a PDBx/mmCIF, or a core CIF; the format is read from the bytes, not from a name, because .cif is shared by two unrelated dictionaries. |
| `model` | number |  | `1` | ≥ 1 | which model of an ensemble to describe, 1-based. An NMR entry holds many complete conformers and they are alternatives rather than parts, so the counts always describe ONE of them. The upper bound is the FILE's, so it is not declared here: an out-of-range model is refused by name, with the range that exists. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `format` | string |  | which reader actually ran: `pdb`, `mmcif`, or `smallcif` for a core CIF (small-molecule crystallography, which shares the .cif extension with mmCIF and is a different dictionary) |
| `dialect` | string |  | the same answer in words, for a reply to quote |
| `id` | string |  | the 4-character entry id the file declares about itself, empty when it declares none |
| `title` | string |  | the entry's own title line |
| `hasPolymer` | boolean |  | whether any chain is a polymer. False for a core CIF and for a coordinate set holding only a ligand: where `chains`, `residues` and `sequences` describe a wrapper rather than a molecule, and `atoms` is a count of symmetry-independent SITES |
| `formula` | string |  | the empirical formula the file STATES about itself (`_chemical_formula_sum`), empty when it states none. For a crystal structure it describes the contents of the CELL, so it can name more atoms than the sites listed |
| `method` | string |  | the experimental technique(s) · genuinely more than one for a neutron/X-ray structure |
| `resolution` | number | Å | diffraction limit in angstroms. 0 means the entry states NONE (an NMR determination has no resolution): read `hasResolution` rather than treating 0 as sub-angstrom |
| `hasResolution` | boolean |  | whether the entry states a resolution at all |
| `models` | number |  | conformers in the file; more than one means an ensemble |
| `chains` | any |  | one row per chain: id, polymer kind, residue and atom counts, the author numbering range, and the observed one-letter sequence |
| `sequences` | any |  | the CONSTRUCT sequence per chain as the file declares it (SEQRES / _entity_poly), which includes residues that were never resolved |
| `atoms` | number |  | atoms in the model described |
| `residues` | number |  | residues in the model described, solvent included |
| `waters` | number |  | ordered solvent molecules, counted separately from ligands |
| `ligands` | any |  | non-water heteroatom components with how many copies of each: the ions, cofactors and bound compounds |
| `disulfides` | number |  | disulfide bonds the file annotates |
| `modified` | any |  | modified residues with the standard residue each stands in for, from the file's own MODRES / _pdbx_struct_mod_residue: the only authoritative source for what a component like MSE IS |
| `helices` | number |  | helices the DEPOSITOR annotated (not a calculation over the coordinates) |
| `strands` | number |  | strands the depositor annotated |
| `bFactor` | any |  | min, max and mean isotropic B over every atom, or null when the file states none |
| `extent` | number | Å | the longest side of the bounding box in angstroms: whether this will fit a pore, a groove or a box |
| `cell` | any |  | unit cell and space group, absent for a determination with no crystal |
| `warnings` | any |  | lines the reader could not parse, named rather than dropped |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_structure",
  "arguments": {
    "text": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### record_composition

**Record composition**: _What is this record made of: molecular weight under its own topology, GC and AT, how unpredictable its residues are, and the per-symbol census?_

What the subject record is MADE OF: molecular weight under its own topology and strand count, GC and AT over the resolved bases, the Shannon entropy of its composition in bits beside the most it could have reached (one measure of sequence complexity, of the composition and not of the order), and the per-symbol census with the ambiguity codes broken out. The nucleic-acid counterpart of `protein_properties`, and the same derivation the editor's Properties panel, its inspector and the alignment inspector all draw (Biopython's mass model; ProtParam for a protein subject; entropy as scipy.stats.entropy and scikit-bio report it).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Weight uses the record's topology and strand count; ambiguity codes are broken out rather than resolved.
- Entropy is taken over the standard symbols only, the same denominator as GC, so an N lowers it by not being a base rather than by being a fifth class.

**Does not:**
- Composition only: it says nothing about what the sequence does.
- Entropy is of the WHOLE record's composition, order ignored: a sequence and its shuffle score the same, and a local low-complexity stretch is invisible to it. Windowed low-complexity is `mask_sequence` (DUST) and `find_repeats`'s SEG.
- A weight over ambiguous bases is reported as a range or excluded, never silently averaged.

**Validated:** against the reference implementation by 4 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `doubleStranded` | boolean |  |  |  | weigh BOTH strands (a plasmid or any dsDNA record) rather than the one strand written in the file (an oligo, an RNA, an alignment row). The two answers differ by about a factor of two, which is why it is a parameter and not a guess. Defaults to true, or false when the record is RNA (U and no T), which is also weighed with RNA residue masses. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `molecularWeight` | number |  | molecular weight · g/mol for a nucleic acid under `doubleStranded` and the record's own topology, Da for a protein |
| `strands` | number |  | how many strands the mass was taken over: 2, 1, or 0 for a protein where the question does not arise |
| `gcPercent` | number or null | % | percent G+C over the RESOLVED A/C/G/T bases (`standardCount`), which is Biopython's gc_fraction default (ambiguous="remove"): not over the full length, so it complements `atPercent` exactly. Null for a protein |
| `atPercent` | number or null | % | percent A+T over the same denominator. Null for a protein |
| `length` | number |  | symbols in the record, non-standard ones included |
| `standardCount` | number |  | how many of `length` are standard: the denominator every share here is over |
| `shannonEntropyBits` | number or null | bits | Shannon entropy of the composition over the standard symbols: how unpredictable the next residue is. 2.0 for an even ACGT sequence, 0 for a homopolymer. Null when nothing standard was counted, because a record with no resolved residues has no distribution |
| `maxEntropyBits` | number or null | bits | log2 of the symbols actually present: the ceiling `shannonEntropyBits` is read against, so an entropy near it means an even composition |
| `composition` | any |  | one row per standard symbol: code, label, count, and its percent of `standardCount` |
| `nonStandard` | any |  | the symbols the alphabet does not define (Ns, IUPAC ambiguity codes, gaps) with counts and NO share, because they are excluded from the denominator |
| `isoelectricPoint` | number or null |  | protein subjects only (ProtParam, Bjellqvist); null otherwise |
| `extinction` | any |  | protein subjects only: e280 under both cystine conventions; null otherwise |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "record_composition",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### relative_expression

**Relative expression**: _How much does a gene's expression change between groups, by delta-delta-Ct, delta-Ct or the standard-curve model, with a significance test on request?_

Relative gene expression from a Ct table, by all THREE models the Analyze panel offers: delta-delta-Ct (normalised to a reference gene AND calibrated to a reference group), delta-Ct (calibrated to a reference group only), and the two-step standard-curve model, which fits each gene's own dilution series and converts Ct to amount before taking the ratio. Reproduces the `pcr` package's `pcr_ddct`/`pcr_dct`/`pcr_curve`, including its separate-tube and same-tube estimators, which differ in WHEN the subtraction happens and are not a display option. A significance test runs beside the model on request - Welch t-test, the equivalent linear model, the Wilcoxon rank-sum test with R's own exactness rule, or a design-matrix lm for designs the two-group form cannot express - and delta-delta-Ct's equal-efficiency assumption can be checked in the same run.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- delta-delta-Ct assumes the target and reference genes amplify with equal efficiency; the run can check it.
- The reference gene is stable across the groups compared.

**Does not:**
- A fold change is relative to the calibrator group; it is not an absolute quantity.
- The separate-tube and same-tube estimators differ in when the subtraction happens and give different answers by design.

**Validated:** against the reference implementation by 5 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `ct_table` | string | **yes** |  |  | the Ct table: a header row of gene names, then one row per sample. Tab- or comma-separated, the same table the Analyze tab takes. |
| `groups` | string | **yes** |  |  | the group each sample belongs to, one per line, in the same order as the Ct rows (e.g. six lines of `control` then six of `treated`). |
| `reference_gene` | string |  |  |  | the gene expression is normalised to. Required for delta-delta-Ct and for the standard-curve model; ignored by delta-Ct, which normalises to a group only. Only when model is not delta_ct. |
| `reference_group` | string | **yes** |  |  | the group everything is calibrated against: the untreated / time-zero / wild-type arm. |
| `model` | `"delta_delta_ct"` · `"delta_ct"` · `"relative_curve"` |  | `"delta_delta_ct"` |  | which model. `delta_delta_ct` and `relative_curve` need a reference gene, `delta_ct` does not; `relative_curve` additionally needs `standard_ct_table` and `amounts`, because it fits a real dilution series rather than assuming efficiency. Values: delta_delta_ct (Delta-delta-Ct (normalised + calibrated)), delta_ct (Delta-Ct (calibrated only)), relative_curve (Standard curve (fitted amounts)). |
| `tube` | `"separate_tube"` · `"same_tube"` |  | `"separate_tube"` |  | `separate_tube`: target and reference amplified in different wells, errors independent. `same_tube`: multiplexed in one well, subtracted per well before averaging. Advanced. |
| `standard_ct_table` | string |  |  |  | the SERIAL-DILUTION Ct table the standard curve is fitted to - a second plate, not the sample one. Required by `relative_curve`, and by `assess_efficiency` on any model. Advanced. |
| `amounts` | string |  |  |  | the input amount of each dilution row, one per row of `standard_ct_table`, whitespace- or comma-separated. The fit is against log10 of these, so every value must be positive. Advanced. |
| `assess_efficiency` | boolean |  | `false` |  | run `pcr_assess(method = 'efficiency')` beside delta-delta-Ct: delta-Ct against the reference gene regressed on log10 amount, per gene. This is how the model's equal-efficiency assumption is CHECKED rather than assumed - a slope far from zero says delta-delta-Ct is the wrong model for this plate. Needs `standard_ct_table` and `amounts`. Advanced. |
| `sig_test` | `"none"` · `"t.test"` · `"lm"` · `"wilcox.test"` · `"lm.design"` |  | `"none"` |  | which significance test runs beside the model. `t.test` is Welch's two-sample test on the normalised values; `lm` is the equivalent linear model, which reports the same p with a confidence interval; `wilcox.test` is the rank-sum test, for plates too small or too skewed to assume normality; `lm.design` fits `lm(norm ~ model_matrix + 0)` for designs the two-group form cannot express, and is reported through `design` rather than the test table. Values: t.test (Welch t-test), lm (Linear model (two-group)), wilcox.test (Wilcoxon rank-sum), lm.design (Design-matrix linear model). Advanced. |
| `wilcox_alternative` | `"two.sided"` · `"less"` · `"greater"` |  | `"two.sided"` |  | the Wilcoxon alternative hypothesis. Values: less (Less (shift < 0)), greater (Greater (shift > 0)). Only when sig_test is wilcox.test. Advanced. |
| `wilcox_exact` | `"auto"` · `"exact"` · `"normal"` |  | `"auto"` |  | which Wilcoxon null distribution. `auto` applies R's own rule (exact while both groups are under 50 and there are no ties); `exact` forces the exact distribution, which is costly on large groups; `normal` forces the approximation. Values: auto (Auto (exact if both groups < 50)), exact (Exact conditional), normal (Normal approximation). Only when sig_test is wilcox.test. Advanced. |
| `wilcox_correct` | `"none"` · `"continuity"` · `"1"` · `"2"` · `"3"` |  | `"continuity"` |  | tail refinement for the Wilcoxon normal approximation: `none`, R's `continuity` correction, or 1-3 Edgeworth terms. Ignored when the exact distribution is used. Values: 1 (Continuity + Edgeworth 1), 2 (Continuity + Edgeworth 2), 3 (Continuity + Edgeworth 3). Only when sig_test is wilcox.test. Advanced. |
| `wilcox_conf_level` | number |  | `0.95` | 0.5–0.9999 | confidence level for the Wilcoxon location-shift interval. Only when sig_test is wilcox.test. Advanced. |
| `lm_formula` | string |  | `"~ group"` |  | the design formula for `lm.design`, in R's own notation (`~ group`, `~ group + dose`, `~ group * run`). `group` is always available from `groups` with no paste at all. Only when sig_test is lm.design. Advanced. |
| `lm_variables` | string |  |  |  | extra design variables for `lm.design`: a header row of variable names, then one row per sample in the Ct table's order. A column whose every value parses as a number is a covariate, otherwise a factor - the same distinction R makes. Leave empty to model on `group` alone. Only when sig_test is lm.design. Advanced. |
| `lm_mode` | `"subtract"` · `"divide"` |  | `"subtract"` |  | how `lm.design` normalises the target against the reference gene before fitting: `subtract` the reference Ct (the delta-Ct scale), or `divide` by it. Values: subtract (Subtract (ΔCt = target − reference)), divide (Divide (target ÷ reference)). Only when sig_test is lm.design. Advanced. |
| `lm_conf_level` | number |  | `0.95` | 0.5–0.9999 | confidence level for the `lm.design` coefficient intervals. Only when sig_test is lm.design. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rows` | any |  | one row per group x gene: the normalised and calibrated delta-Ct (or fitted amount ratio), the fold change and its bounds |
| `count` | number |  | how many rows the model produced |
| `model` | string |  | the model that produced them |
| `genes` | any |  | the genes measured, reference gene excluded under delta-delta-Ct |
| `groups` | any |  | the groups, in the order the rows use |
| `test` | any |  | the significance test beside the model - one row per gene, with the statistic, p value and interval - or null when none was asked for |
| `design` | any |  | the design-matrix linear model: the formula, the columns it built, and per gene a coefficient table WITH the fit diagnostics. Null unless `sig_test` is `lm.design` |
| `trend` | any |  | the per-gene standard curve (intercept, slope, R-squared) the `relative_curve` model consumed, or null |
| `standardPoints` | any |  | the dilution observations behind that curve, with fitted values and residuals - a standard curve is judged by whether a dilution sits off the line, not by R-squared |
| `efficiency` | any |  | the equal-efficiency check: delta-Ct regressed on log10 amount per gene. A slope far from zero says delta-delta-Ct is the wrong model here. Null unless `assess_efficiency` ran |
| `referenceGene` | string or null |  | the gene every target was normalised to under delta-delta-Ct; null for the models that use none |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "relative_expression",
  "arguments": {
    "ct_table": "<string>",
    "groups": "<string>",
    "reference_group": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### repertoire_diversity

**Repertoire diversity**: _How diverse is this repertoire, how completely was it sampled, and which germline genes does it use?_

Read a repertoire's shape: clone abundance, the rank-abundance curve with a confidence interval over coverage-corrected shares, Hill diversity across the order grid (richness, exponential Shannon, inverse Simpson and beyond), Good-Turing sample coverage, Chao1 richness, rarefaction to a shallower depth, germline gene usage at allele, gene or family level per sequence or per clone, the V-J pairing matrix, and the CDR3 length spectrum both whole and split by the V gene that made each length. Validated against Alakazam 1.6.0 over every clone and every read of the golden repertoire.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Clones are the unit of diversity: a clone sequenced forty times is one lineage, not forty.

**Does not:**
- Diversity at one order is one number about one sample. Two repertoires are comparable only at the same sequencing depth, which is what rarefaction and coverage are for.
- The rank-abundance interval is the multinomial standard deviation Alakazam's bootstrap estimates, computed in closed form rather than resampled: it is the same quantity and is reproducible, where a bootstrap with no seed is not. Diversity at each order carries no interval.
- The pairing matrix is the pairs the sample saw. A pair absent from it is a pair not sequenced, which at this depth is not the same as a pair the repertoire lacks.
- Gene usage per clone takes the clone's most common gene, because one lineage used one gene and its members' disagreements are sequencing error.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rearrangements` | object[] | **yes** |  |  | the AIRR rows, carrying `clone_id`: join `define_clones`' output onto them, or pass a table that already has it. |
| `clone_id` | object |  |  |  | sequence id to clone id, as `define_clones` returns it, when the rows do not carry it. Advanced. |
| `gene_level` | `"allele"` · `"gene"` · `"family"` |  | `"gene"` |  | how finely to count germline gene usage. |
| `per_clone` | boolean |  | `true` |  | count gene usage once per clone rather than once per read. |
| `rarefy_to` | number |  |  | ≥ 1 | sample depth to rarefy richness to, for comparing with a shallower repertoire. Leave unset to skip. Advanced. |
| `ci` | number |  | `0.95` | 0.5–0.999 | confidence level for the rank-abundance interval. Advanced. |
| `spectratype_top` | number |  | `4` | 1–40 | how many V genes the CDR3 spectrum names before gathering the rest under Other. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `clones` | number |  | how many clones the repertoire holds |
| `abundance` | any |  | each clone's size and proportion, largest first |
| `diversityCurve` | object or null |  | Hill diversity against order: richness at 0, exponential Shannon at 1, inverse Simpson at 2 |
| `diversityCurve.x` | number[] |  |  |
| `diversityCurve.series` | object[] |  |  |
| `diversityCurve.series[].name` | string |  |  |
| `diversityCurve.series[].y` | (number or null)[] |  |  |
| `diversityCurve.xLabel` | string |  |  |
| `diversityCurve.yLabel` | string |  |  |
| `diversityCurve.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `diversityCurve.title` | string |  |  |
| `diversityCurve.rules` | object[] |  |  |
| `diversityCurve.rules[].y` | number |  |  |
| `diversityCurve.rules[].label` | string |  |  |
| `diversityCurve.xScale` | `"linear"` · `"log"` |  |  |
| `diversityCurve.xRules` | object[] |  |  |
| `diversityCurve.xRules[].x` | number |  |  |
| `diversityCurve.xRules[].label` | string |  |  |
| `diversityCurve.xRules[].name` | string |  |  |
| `diversityCurve.points` | object[] |  |  |
| `diversityCurve.points[].name` | string |  |  |
| `diversityCurve.points[].x` | number[] |  |  |
| `diversityCurve.points[].y` | number[] |  |  |
| `diversityCurve.points[].excluded` | boolean[] |  |  |
| `diversityCurve.points[].flagged` | boolean[] |  |  |
| `diversityCurve.points[].low` | (number or null)[] |  |  |
| `diversityCurve.points[].high` | (number or null)[] |  |  |
| `diversityCurve.points[].places` | string[] |  |  |
| `diversityCurve.bands` | object[] |  |  |
| `diversityCurve.bands[].name` | string |  |  |
| `diversityCurve.bands[].low` | (number or null)[] |  |  |
| `diversityCurve.bands[].high` | (number or null)[] |  |  |
| `coverage` | number |  | Good-Turing sample coverage: the share of the repertoire the sample represents |
| `chao1` | number |  | Chao1 estimate of the clones the repertoire holds, sampled and unsampled |
| `geneUsage` | any |  | germline gene usage at the level asked for, with counts and proportions |
| `cdr3Spectrum` | object or null |  | how many rearrangements carry each CDR3 length |
| `cdr3Spectrum.x` | number[] |  |  |
| `cdr3Spectrum.series` | object[] |  |  |
| `cdr3Spectrum.series[].name` | string |  |  |
| `cdr3Spectrum.series[].y` | (number or null)[] |  |  |
| `cdr3Spectrum.xLabel` | string |  |  |
| `cdr3Spectrum.yLabel` | string |  |  |
| `cdr3Spectrum.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `cdr3Spectrum.title` | string |  |  |
| `cdr3Spectrum.rules` | object[] |  |  |
| `cdr3Spectrum.rules[].y` | number |  |  |
| `cdr3Spectrum.rules[].label` | string |  |  |
| `cdr3Spectrum.xScale` | `"linear"` · `"log"` |  |  |
| `cdr3Spectrum.xRules` | object[] |  |  |
| `cdr3Spectrum.xRules[].x` | number |  |  |
| `cdr3Spectrum.xRules[].label` | string |  |  |
| `cdr3Spectrum.xRules[].name` | string |  |  |
| `cdr3Spectrum.points` | object[] |  |  |
| `cdr3Spectrum.points[].name` | string |  |  |
| `cdr3Spectrum.points[].x` | number[] |  |  |
| `cdr3Spectrum.points[].y` | number[] |  |  |
| `cdr3Spectrum.points[].excluded` | boolean[] |  |  |
| `cdr3Spectrum.points[].flagged` | boolean[] |  |  |
| `cdr3Spectrum.points[].low` | (number or null)[] |  |  |
| `cdr3Spectrum.points[].high` | (number or null)[] |  |  |
| `cdr3Spectrum.points[].places` | string[] |  |  |
| `cdr3Spectrum.bands` | object[] |  |  |
| `cdr3Spectrum.bands[].name` | string |  |  |
| `cdr3Spectrum.bands[].low` | (number or null)[] |  |  |
| `cdr3Spectrum.bands[].high` | (number or null)[] |  |  |
| `abundanceCurve` | any |  | the rank-abundance curve: every clone's coverage-corrected share against its rank, with the confidence interval and the clones the sample is inferred to have missed |
| `genePairing` | any |  | the V-J pairing matrix: how often each V gene was rearranged with each J gene |
| `spectratypeByGene` | any |  | the CDR3 length spectrum with each length split by the V gene that made it |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "repertoire_diversity",
  "arguments": {
    "rearrangements": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### repertoire_mutations

**Repertoire mutations**: _How much somatic hypermutation does each read carry against its germline, and is it replacing amino acids or silent?_

Count somatic hypermutation against each read's own germline: replacement and silent mutations, their rate over the positions that could be read, and the breakdown by framework and CDR region, with every mutation listed by position and base change. A mutation involving a stop codon in either direction is counted as neither replacement nor silent. Validated against SHazaM 1.4.0: the counts agree read for read over all 5,900 reads of the golden repertoire.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The germline alignment the assignment produced: mutations are counted against the read's own germline, not against a consensus.
- A mutation is classified in its CODON, so the same base change can be replacement in one read and silent in another.

**Does not:**
- A codon whose germline bases are not all readable is not classified: the junction's germline N run would otherwise score as silent at every position.
- The frequency's denominator counts the positions that could be compared, which differs from SHazaM's by at most two positions in three hundred (the counts themselves are identical).

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rearrangements` | object[] | **yes** |  |  | the AIRR rows: `assign_vdj`'s own output, or an AIRR Rearrangement TSV. |
| `by_region` | boolean |  | `true` |  | break the counts down by framework and CDR region. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `mutations` | any |  | per read: replacement and silent counts, the positions compared, the rate, every mutation with its position and base change, and the per-region breakdown |
| `replacement` | number |  | replacement mutations over the whole set |
| `silent` | number |  | silent mutations over the whole set |
| `ratio` | number or null |  | replacement over silent, which no choice of denominator can change. null when nothing is silent |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "repertoire_mutations",
  "arguments": {
    "rearrangements": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### reverse_complement

**Reverse complement**: _What is the reverse complement of this sequence, with its annotations carried over?_

Reverse-complement the subject sequence. Emits a NEW record, so downstream nodes (map, digest, gel, ORF) run on the revcomp rather than the original.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- IUPAC complementation, including the ambiguity codes.

**Does not:**
- Feature strands and coordinates flip with the sequence; qualifiers are not reinterpreted.

**Not read from this result:** A transform: the same molecule written on the other strand, with nothing inferred.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

_No arguments beyond the shared `_subject` and `_files`._

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the reverse-complemented record |
| `sequence` | string |  | reverse complement 5'→3' |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "reverse_complement",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### scan_g_quadruplexes

**Scan g quadruplexes**: _Where can one strand of this sequence fold into a G-quadruplex, how good is each candidate, and which gene does it sit by?_

Find G-quadruplex-forming sequences in DNA or RNA: four G-runs that can stack into tetrads, with bulges and mismatches allowed. Each candidate is scored by pqsfinder's model (tetrads stacked, less penalties for defects and loop length), read again by G4Hunter's G-richness and G-skew, and placed against the record's genes: inside one or upstream of its start, on the coding or the template strand. Use it for promoter and telomere quadruplexes, for RNA G4s in a UTR, or for a G-rich stretch that stalls a polymerase. The score is the model's own unit, not an energy, and says a stretch can fold, not that it does.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- pqsfinder's published scoring, whose defaults were trained on the human G4-seq map.
- G4Hunter's published per-base propensity and window average.

**Does not:**
- Intramolecular quadruplexes only: two- and four-stranded ones are not found.
- The score ranks candidates and is not a folding energy or a probability.
- A circular record is read as a line, so a candidate across its origin is missed.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA or RNA to scan - leave unset to use the open record. |
| `region_start` | number |  |  | ≥ 0 | 0-based inclusive start of the region to scan. Unset = the whole sequence; pass the selection's start to scope to it. Advanced. |
| `region_end` | number |  |  | ≥ 0 | 0-based inclusive end. Unset = the whole sequence. Advanced. |
| `strands` | `"both"` · `"forward"` · `"reverse"` |  | `"both"` |  | which strand may carry the G-runs. A C-rich stretch of the forward strand is a candidate on the reverse. |
| `min_score` | number |  | `47` | 1–400 | least pqsfinder score reported. 47 is the program's default; its documentation names 52 as the best balance on G4-seq data. |
| `max_defects` | number |  | `3` | 0–3 | most runs that may carry a bulge or a mismatch. 0 asks for four perfect G-runs. |
| `loop_max` | number |  | `30` | 0–50 | longest loop between two runs. 7 is the classical G3+N1-7 pattern's limit. |
| `run_min` | number |  | `2` | 2–11 | shortest G-run. 3 drops the two-tetrad candidates. |
| `g4hunter_threshold` | number |  | `1.5` | 1–4 | G4Hunter window mean a region must exceed. 1.2 finds more, 1.5 and above is stricter. |
| `max_length` | number |  | `50` | 10–150 | most bases from the first run to the last. Advanced. |
| `run_max` | number |  | `11` | 2–30 | longest run, bulge included. Advanced. |
| `loop_min` | number |  | `0` | 0–30 | shortest loop. At 0, one loop of the three may be empty. Advanced. |
| `max_bulges` | number |  | `3` | 0–3 | most runs that may carry a bulge. Advanced. |
| `max_mismatches` | number |  | `3` | 0–3 | most runs that may carry a mismatch. Advanced. |
| `overlapping` | boolean |  | `false` |  | list every overlapping candidate instead of the best of each cluster. Takes at most 5,000 bases. Advanced. |
| `deep` | boolean |  | `false` |  | examine every candidate, which also draws how many cover each base and the best score covering it. Takes at most 5,000 bases. Advanced. |
| `tetrad_bonus` | number |  | `40` | 1–200 | score for each stack between two tetrads. Advanced. |
| `mismatch_penalty` | number |  | `28` | 0–200 | score lost per mismatched run. Advanced. |
| `bulge_penalty` | number |  | `20` | 0–200 | score lost per bulged run. Advanced. |
| `bulge_length_factor` | number |  | `0.2` | 0–20 | factor of the bulge-length penalty. Advanced. |
| `bulge_length_exponent` | number |  | `1` | 0–5 | exponent of the bulge-length penalty. Advanced. |
| `loop_mean_factor` | number |  | `6.6` | 0–50 | factor of the mean-loop-length penalty. Advanced. |
| `loop_mean_exponent` | number |  | `0.8` | 0–5 | exponent of the mean-loop-length penalty. Advanced. |
| `g4hunter_window` | number |  | `25` | 10–50 | bases G4Hunter averages over. Advanced. |
| `upstream_window` | number |  | `1000` | 0–100000 | how many bases before a gene's start count as upstream of it. Advanced. |
| `max_results` | number |  | `500` | 1–5000 | how many candidates to return, best score first. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `quadruplexes` | any |  | the candidates, best score first: 0-based inclusive position on the sequence, strand, score, tetrads, bulged and mismatched runs, run and loop lengths, bases, G4Hunter mean, whether a G4Hunter region supports it, and the gene it lies in or upstream of |
| `count` | number |  | how many candidates were found, before `max_results` |
| `strongest` | any |  | the best-scoring candidate, or null when none cleared the minimum score |
| `strongestScore` | number or null |  | that candidate's score, for a threshold downstream. null when there is none |
| `g4HunterRegions` | any |  | G4Hunter's regions in sequence order: 0-based inclusive position, strand, mean score, most extreme window, and whether a candidate above overlaps it |
| `record` | object or null |  | the open record with every returned candidate written on as a misc_structure feature, what the panel's Annotate writes. Empty when none was found or when a sequence was given instead |
| `scorePlot` | object or null |  | the best score covering each base and how many candidates cover it (1-based positions). Only when `deep` or `overlapping` is on |
| `scorePlot.x` | number[] |  |  |
| `scorePlot.series` | object[] |  |  |
| `scorePlot.series[].name` | string |  |  |
| `scorePlot.series[].y` | (number or null)[] |  |  |
| `scorePlot.xLabel` | string |  |  |
| `scorePlot.yLabel` | string |  |  |
| `scorePlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `scorePlot.title` | string |  |  |
| `scorePlot.rules` | object[] |  |  |
| `scorePlot.rules[].y` | number |  |  |
| `scorePlot.rules[].label` | string |  |  |
| `scorePlot.xScale` | `"linear"` · `"log"` |  |  |
| `scorePlot.xRules` | object[] |  |  |
| `scorePlot.xRules[].x` | number |  |  |
| `scorePlot.xRules[].label` | string |  |  |
| `scorePlot.xRules[].name` | string |  |  |
| `scorePlot.points` | object[] |  |  |
| `scorePlot.points[].name` | string |  |  |
| `scorePlot.points[].x` | number[] |  |  |
| `scorePlot.points[].y` | number[] |  |  |
| `scorePlot.points[].excluded` | boolean[] |  |  |
| `scorePlot.points[].flagged` | boolean[] |  |  |
| `scorePlot.points[].low` | (number or null)[] |  |  |
| `scorePlot.points[].high` | (number or null)[] |  |  |
| `scorePlot.points[].places` | string[] |  |  |
| `scorePlot.bands` | object[] |  |  |
| `scorePlot.bands[].name` | string |  |  |
| `scorePlot.bands[].low` | (number or null)[] |  |  |
| `scorePlot.bands[].high` | (number or null)[] |  |  |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, cautions and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "scan_g_quadruplexes",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### scan_intrinsic_terminators

**Scan intrinsic terminators**: _Which rho-independent terminators does this bacterial sequence carry, and how good is each hairpin and tail?_

Find rho-independent (intrinsic) transcription terminators in a bacterial sequence: a stem-loop followed by a thymine-rich tail, scored by TransTermHP's published model (Kingsford, Ayanbule & Salzberg 2007). TWO NUMBERS, BOTH LOWER IS STRONGER - how well the hairpin folds and how thymine-rich the tail is - and NEITHER IS A FREE ENERGY: they are costs in this model's own scheme and must not be compared with a promoter's ΔG or a Turner ΔG. This is the question behind a downstream gene in an operon that goes quiet: a cryptic terminator inside an insert stops transcription that was meant to continue. Rho-DEPENDENT termination needs the protein and is not a sequence motif this or any such model can see. Reports every candidate clearing the two published cutoffs; TransTermHP itself lists one per position after its own overlap filters, so it reports fewer for the same sequence - a difference in reporting, not in scoring. No confidence value is given: TransTermHP's is a lookup into a table calibrated by its own GPL tooling, which is not shipped rather than approximated.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- TransTermHP's published scoring scheme (Kingsford, Ayanbule and Salzberg 2007).

**Does not:**
- Two costs in the model's own scheme, both lower is stronger, and neither is a free energy.
- Rho-dependent termination is a different mechanism and is not found here.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA to scan - leave unset to use the open record. |
| `region_start` | number |  |  | ≥ 0 | 0-based inclusive start of the region to scan. Unset = the whole sequence; pass the selection's start to scope to it. Advanced. |
| `region_end` | number |  |  | ≥ 0 | 0-based inclusive end. Unset = the whole sequence. Advanced. |
| `both_strands` | boolean |  | `true` |  | scan the reverse strand too. On by default: a terminator on the strand you did not draw still stops transcription that runs into it. |
| `max_results` | number |  | `50` | 1–500 | how many to return, best hairpin first. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `terminators` | any |  | the candidates, best hairpin first, each with its stem-loop, its tail, the stem length and both scores |
| `count` | number |  | how many are reported |
| `strongest` | any |  | the best-folding candidate, or null when none cleared both cutoffs |
| `strongestHairpin` | number or null |  | that candidate's hairpin score on its own, for a threshold downstream (lower is stronger). null when none cleared both cutoffs: there is no hairpin to score, and a 0 would pass a threshold as a measured value |
| `offset` | number |  | where the scanned stretch starts in the sequence: add it to every position above for sequence coordinates. 0 unless a region was given |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "scan_intrinsic_terminators",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### scan_sigma70_promoters

**Scan sigma70 promoters**: _Which sigma70 promoters does this bacterial sequence carry, and how strong is each by the La Fleur-Hossain-Salis biophysical model?_

Find σ70 (housekeeping) promoters in a bacterial sequence and say how strong each one is, using the published La Fleur-Hossain-Salis biophysical model - six interaction motifs (UP element, -35, spacer, extended -10, -10, discriminator) plus the R-loop strength of the first transcribed bases, fitted on 22,132 characterised promoters. THE NUMBER IS A FREE ENERGY AND MORE NEGATIVE IS STRONGER, which is the opposite direction from a score; the transcription rate beside it is the paper's own rate law over that energy. It answers "could RNA polymerase start here", not "does it": nothing here knows about regulators, supercoiling or growth phase. It is E. coli σ70 and says nothing about σ38/σ32/σ54 promoters or about another organism's polymerase.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The model's six motifs and R-loop term, as fitted on 22,132 characterised promoters in E. coli.
- The host's sigma70 holoenzyme resembles the one fitted.

**Does not:**
- The number is a free energy: more negative is stronger, and it is not a transcription rate.
- Fitted in E. coli; another organism is extrapolation.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA to scan - leave unset to use the open record. |
| `region_start` | number |  |  | ≥ 0 | 0-based inclusive start of the region to scan. Unset = the whole sequence; pass the selection's start to scope to it. Advanced. |
| `region_end` | number |  |  | ≥ 0 | 0-based inclusive end. Unset = the whole sequence. Advanced. |
| `both_strands` | boolean |  | `true` |  | scan the reverse strand too. On by default: a cryptic promoter does not care which strand your insert was drawn on, and scanning one is how one gets missed. |
| `max_dg` | number |  |  | -30–0 | report only configurations at or below this ΔG_total. UNSET BY DEFAULT and deliberately so: this model publishes no significance cutoff, so the answer is a RANKING of the strongest configurations rather than a set of calls, and inventing a floor here is the exact defect the scanner this replaces had. Set it when you have a threshold of your own. In kcal/mol. |
| `max_results` | number |  | `50` | 1–500 | how many to return, strongest (most negative) first. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `promoters` | any |  | the configurations, strongest (most negative) first, each with its six motif sequences, their positions and the per-motif energies that sum to its total |
| `count` | number |  | how many are reported (`max_results`, or fewer if the sequence is short or `max_dg` was set) |
| `strongest` | any |  | the most negative ΔG_total, or null when the sequence is too short to hold one |
| `strongestDg` | number or null |  | that hit's ΔG_total on its own, for a threshold downstream, or null when there is no hit |
| `offset` | number |  | where the scanned stretch starts in the sequence: add it to every position above for sequence coordinates. 0 unless a region was given |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "scan_sigma70_promoters",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### scan_splice_sites

**Scan splice sites**: _Which splice donors and acceptors does this sequence spell, by maximum-entropy strength and by typicality against measured Arabidopsis sites?_

Find the splice sites a sequence accidentally spells - the check a codon-optimised CDS needs before it goes into a plant or any other eukaryotic host, because a synonymous swap chosen for codon usage or GC can spell a donor or acceptor that was not there before, and the transcript is then spliced somewhere nobody intended. Every GT and AG is scored two ways that are NOT on one scale and are never combined: `maxEnt` is strength under Yeo & Burge's published maximum-entropy model, and `typicality` is log-odds against base frequencies MEASURED at the annotated splice sites of Arabidopsis thaliana TAIR10 (Ensembl Plants 63). IT RETURNS NO VERDICT and has no default threshold: neither model publishes a cutoff, so this RANKS candidates and what counts as dangerous is your call, with both numbers in front of you.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- MaxEnt is Yeo and Burge's published model with their trained tables.
- Typicality is log-odds against base frequencies measured at TAIR10's annotated sites, so it speaks for a plant host.

**Does not:**
- No verdict and no threshold: neither model publishes a cutoff, so it ranks and the call is yours.
- The two numbers are on different scales and are never combined.
- The Arabidopsis matrices have no upstream to grade them: the claim is that re-running their generator against Ensembl Plants 63 reproduces them exactly.

**Not read from this result:** The ranked splice sites with their MaxEnt bits; the Optimize panel lists them against the annotated introns and writes no sentence over them. The optimizer's reading is on optimize_sequence.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA to scan - leave unset to use the open record. |
| `strand` | `"both"` · `"forward"` · `"reverse"` |  | `"both"` |  | which strand to read. Both by default: an antisense site still splices a transcript made from the other strand, and in a construct both may be transcribed. Name the gene's own strand when you know it, and the other strand's candidates stop crowding the ranking. |
| `min_maxent` | number |  |  | -30–20 | report only sites at or above this MaxEntScan score, in bits. UNSET BY DEFAULT and deliberately so - MaxEntScan publishes no significance cutoff and the measured matrices are a description rather than a classifier, so a default here would be a decision boundary nobody has published. Set it when you have a threshold of your own. In bits. |
| `max_results` | number |  | `50` | 1–500 | how many to return, strongest first. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `sites` | any |  | the candidates, strongest MaxEnt first, each with its kind, position on the strand you passed, the window that was scored, and both scores |
| `count` | number |  | how many are reported |
| `strongest` | any |  | the highest-scoring candidate, or null when the sequence is too short to hold a window |
| `strongestMaxEnt` | number or null |  | that candidate's MaxEntScan score on its own, for a comparison downstream, or null when there is no candidate: 0 is a real MaxEntScan score |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "scan_splice_sites",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### score_metabolite_pathways

**Score metabolite pathways**: _Which pathways hold more of the changed ions than chance would put there?_

Ask which metabolic pathways changed directly from tested masses, without identifying them first: ions are tied to the compounds they could be, and each Reactome pathway is tested for holding more of the significant ones than random draws of as many ions do. Reads the `ions` compare_metabolite_groups returns.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Wrong matches scatter evenly over pathways, so they weaken a signal and do not create one.
- `ions` holds every ion tested, not only the significant ones: the others are the background.

**Does not:**
- Pathways are Reactome's human metabolism; give your own for another organism.
- Compounds are guesses from mass alone.
- Permutation p-values are per pathway, not corrected for testing many.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** pathways.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `ions` | object[] | **yes** |  |  | every ion tested, with `mz`, `p` and `rt` in seconds: the `ions` of compare_metabolite_groups. |
| `polarity` | `"positive"` · `"negative"` |  | `"positive"` |  | ionization mode the runs were recorded in; it decides which adducts are looked for. |
| `ppm` | number |  | `10` | 0.1–100 | largest difference between an ion's m/z and a compound's. In ppm. |
| `cutoff` | number |  | `0.05` | 0–1 | ions with a p-value below this count as changed; the raw p-value, since a pathway can show what single ions cannot. |
| `adduct_set` | `"common"` · `"all"` |  | `"common"` |  | which forms of a compound to look for. Values: common (Common ones), all (Every listed one, more chance matches). |
| `skip_carriers` | boolean |  | `true` |  | leave out compounds that take part in most reactions, such as ATP, NAD and water. |
| `permutations` | number |  | `100` | 10–2000 | draws of random ions each pathway is ranked against. |
| `seed` | number |  | `1` |  | fixes the draws, so the p-values are the same on every run. |
| `pathways` | string |  |  |  | searched instead of Reactome's: one compound per line as pathway, compound and neutral formula, separated by tabs. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `pathways` | any |  | every pathway with a measured compound, most active first: hits, measured, Fisher p, permutation p, and the ions behind each hit |
| `active` | number |  | pathways with a permutation p-value of 0.05 or less |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "score_metabolite_pathways",
  "arguments": {
    "ions": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### score_spectrum

**Score spectrum**: _How well does this MS/MS spectrum match this peptide, by X!Tandem HyperScore?_

Score how well an MS/MS spectrum matches a peptide with the X!Tandem HyperScore (validated against OpenMS): b and y ions are generated for the peptide, matched to the observed peaks within a tolerance, and scored as ln(1 + dot product) + ln(matched b!) + ln(matched y!).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- b and y ions explain the spectrum; peaks match within the tolerance given.

**Does not:**
- A score, not a probability: a q-value needs target_decoy_qvalues over a whole set.
- Only b and y series are scored.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `peptide` | string | **yes** |  |  | candidate peptide, one-letter residues with optional ProForma tags (a signed mass, a Unimod name, or UNIMOD:accession). |
| `mz` | number[] | **yes** |  |  | observed peak m/z values. |
| `intensity` | number[] | **yes** |  |  | observed peak intensities, one per m/z. |
| `precursorCharge` | number |  | `2` |  | precursor charge; fragments are generated at charges 1 to max(1, charge - 1). |
| `tolerance` | number |  | `0.02` |  | fragment match tolerance. |
| `toleranceUnit` | `"Da"` · `"ppm"` |  | `"Da"` |  | unit of the tolerance. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `score` | number or null |  | HyperScore (natural log scale; higher is a better match) |
| `detail` | any |  | matched b and y ion counts, mean match error, theoretical peak count |
| `matches` | any |  | one row per matched ion: ion name, theoretical and observed m/z, intensity, error in the tolerance unit |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "score_spectrum",
  "arguments": {
    "peptide": "<string>",
    "mz": [],
    "intensity": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### select_reference_genes

**Select reference genes**: _Which genes should normalise my validation qPCR, and which should it measure?_

Choose the RT-qPCR reference and validation genes for a transcriptome, from its own TPM table rather than from habit. Reference candidates are stable across every library and expressed highly enough to amplify; validation candidates move a lot and are still amplifiable. The criteria are Li et al.'s stepwise TPM filters as GSV publishes them (Mesquita et al. 2024): expressed everywhere, SD of log2 TPM under one, no library more than two from the mean, mean log2 TPM over five, and a coefficient of variation under 0.2, ranked by CV. This is the step between an RNA-seq result and the qPCR that validates it, and it is the step that catches a habitual reference gene being unstable in YOUR conditions: in the authority's own test, actin ranked 661st and GAPDH did not qualify at all.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The table is TPM, which is what makes a value comparable BETWEEN libraries; counts or RPKM would make the spread mean something else.
- One column per biological condition, replicates already averaged, as GSV's table input takes them.
- The cutoffs are the paper's recommended values and every one is a knob here, as its own filter window makes them.

**Does not:**
- It ranks candidates; it does not measure stability. The ranking is from RNA-seq, and the qPCR still has to show it, which is what geNorm, NormFinder and BestKeeper do with the Cq values, and `rank_reference_genes` runs.
- A gene can be stable and still be a poor assay: this says nothing about primer specificity, which `design_qpcr_assay` answers.
- Low-expression genes are removed on purpose, because an RT-qPCR cannot amplify them reliably: a stable gene at TPM 2 is not a usable reference.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tpm` | string | **yes** |  |  | the TPM table: genes in rows with the gene ID first, one column per library, a header row naming them. Tab, comma or semicolon separated; a decimal comma is read when the separator is not a comma. |
| `min_tpm` | number |  | `0` | ≥ 0 | Eq. 1: the TPM every library must exceed for the gene to be considered at all. |
| `sd` | number |  | `1` | ≥ 0 | Eq. 2 and Eq. 6: the SD of log2 TPM a reference must stay under, and a validation candidate must exceed. |
| `max_deviation` | number |  | `2` | ≥ 0 | Eq. 3: how far one library's log2 TPM may sit from the gene's own mean. |
| `min_mean_log2` | number |  | `5` | ≥ 0 | Eq. 4: the mean log2 TPM both lists require, which is the RT-qPCR detection limit in practice. |
| `max_cv` | number |  | `0.2` | 0–1 | Eq. 5: the coefficient of variation a reference candidate must stay under. |
| `top` | number |  | `20` | 1–500 | how many of each list to return; the counts below are of the whole list. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `reference` | any |  | the reference candidates, most stable first: rank, gene, SD of log2 TPM, mean log2 TPM and CV |
| `validation` | any |  | the validation candidates, most variable first: rank, gene, SD and mean log2 TPM |
| `genes` | any[] |  | the reference candidates' identifiers alone, in rank order, so a design tool can take them straight |
| `counts` | any |  | how many genes survived each filter, in the order the paper's Fig. 4 plots them |
| `refused` | any |  | rows that could not be read, with the reason, never dropped silently |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "select_reference_genes",
  "arguments": {
    "tpm": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### size_fragments

**Size fragments**: _What size in bases is each peak of this fragment run, against its own size standard?_

Size the peaks of a fragment-analysis run (.fsa / .hid) against its own size standard, and hand them on as lengths in bases. A fragment run carries no sequence at all (dye channels and a ladder) so this is the node that turns one into numbers a pipeline can act on: allele sizes, a peak table, and the ladder's own measured accuracy beside them.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The size standard and sizing method named, as GeneMapper and PeakScanner define them.

**Does not:**
- Sizes peaks; allele calls follow the tolerance and the kit given.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | which fragment file to read: its name (`ladder.fsa`) or its project file id. A file id is project-specific, so a template ships this unset. |
| `method` | `"local-southern"` · `"global-southern"` · `"least-squares-2"` · `"least-squares-3"` · `"cubic-spline"` |  | `"local-southern"` |  | the sizing curve. Local methods use the standard fragments nearest each peak and are the more accurate on a real ladder; the global reciprocal fit is less affected by one standard fragment running anomalously. Applied Biosystems, DNA Fragment Analysis by Capillary Electrophoresis, Ch. 5. Values: least-squares-2 (Least squares (2nd order)), least-squares-3 (Least squares (3rd order)). |
| `threshold` | number |  | `100` | 0–30000 | minimum peak height, in the channel's own units. |
| `min_size` | number |  | `0` | 0–2000 | ignore peaks sized below this. In bases. |
| `max_size` | number |  | `1000` | 1–2000 | ignore peaks sized above this. In bases. |
| `ladder_dye` | number |  |  | 1–8 | which dye carries the size standard. Left unset it is MEASURED, by matching the standard's own scans against each channel's peaks: the copy of the table in the file says nothing about which channel it ran in. Advanced. |
| `kit` | `"none"` · `"file"` · `"cordisplus"` · `"cofiler"` · `"geneprint10"` · `"globalfiler"` · `"identifilerlessils250"` · `"identifilerpluslessils250"` · `"identifilerplus"` · `"identifiler"` · `"microreaderyprime"` · `"minifiler"` · `"ngmselect"` · `"ngm"` · `"niddkfragilex1"` · `"netbioflexplex"` · `"ppfusion6c"` · `"ppfusion-v2-6"` · `"ppfusion"` · `"ppgeneprint24"` · `"pplexy23-v2-6"` · `"pplexy23"` · `"powerplex1-2"` · `"powerplex16"` · `"powerplex18d-v2-6"` · `"powerplex18d"` · `"powerplex21-v2-6"` · `"powerplex21"` · `"powerplexs5"` · `"powerplexy"` · `"powerplex-esi16-v2-6"` · `"powerplex-esi16"` · `"powerplex-esi17-v2-6"` · `"powerplex-esi17"` · `"powerplex-esx16-v2-6"` · `"powerplex-esx16"` · `"powerplex-esx17-v2-6"` · `"powerplex-esx17"` · `"profilerplus"` · `"q-investigator24plex"` · `"q-investigatorargusx12"` · `"q-investigatorargusx12-qs"` · `"ryanclarkecannabis"` · `"sefilerplus"` · `"sgmplus"` · `"yfilerplus"` · `"yfiler"` · `"iplexstrliz500less250"` · `"iplexstr"` |  | `"none"` |  | name each peak's locus and allele from a marker kit's own ladder definition. Left unset the node reports sizes, which is a complete measurement: a genotype needs a kit. Values: none (No kit · sizes only), file (A kit definition in this project), ppfusion6c (PowerPlex Fusion 6C), ppfusion-v2-6 (PowerPlex Fusion (v2.6)), ppfusion (PowerPlex Fusion), ppgeneprint24 (PowerPlex GenePrint24), pplexy23-v2-6 (PowerPlex Y23 (v2.6)), pplexy23 (PowerPlex Y23), q-investigator24plex (QiagenInvestigator24plex), q-investigatorargusx12 (QiagenArgusX12), q-investigatorargusx12-qs (QiagenArgusX12_QS), ryanclarkecannabis (Cannabis). |
| `kit_file` | string |  | `""` |  | which kit definition in this project, by file name or file id: for a kit this build does not bundle, which is the ordinary case for a regional or in-house panel. An OSIRIS `*_LadderInfo.xml`. Left empty when the project holds exactly one, it is used. Only read when `kit` is `file`. Only when kit is file. |
| `lane_standard` | string |  | `""` |  | the internal lane standard this run used, by its name (`ABI-LIZ-600-60-TO-460`, `Promega-ILS-600`, …). Only read when the FILE records no size standard of its own, which is every 3500 `.hid`: there the ruler has to be named because it was never written down. A `.fsa` carries its own table, which is a measurement of that run and always wins. NCBI OSIRIS's library, 133 standards across 24 families. |
| `ladder_run` | string |  | `""` |  | an ALLELIC LADDER of the same kit, in this project, to call against instead of the kit file's nominal sizes: its name (`identifiler-ladder.fsa`) or its file id. A kit's sizes are the manufacturer's own reference run, and yours reads them systematically long or short by length: measured on the bundled pairs, a ladder sits 0.27 bases from nominal at 175-200 and 1.40 at 300-325, and the sample beside it is off by the same amount, so comparing the two cancels what comparing to the table does not. Graded on the published 9947A profile over four kits: 24 of 42 loci exact against nominal, 35 of 44 against the ladder. A locus whose ladder does not produce all its declared alleles keeps its nominal sizes and says so rather than being labeled partly. Only when kit is not none. |
| `require_resolvable` | boolean |  | `false` |  | leave a peak unnamed when the neighboring allele is closer than twice THIS RUN's own sizing error at that length, instead of naming the nearest. Off by default: the error is measured with each size-standard fragment withheld, which is harsher than sizing a peak with all of them present, so in a sparsely anchored region it is pessimistic. On a run whose standard has a wide gap it is what stops a confident wrong allele; on an evenly anchored one it changes nothing. Every call carries the number either way. |
| `allele_tolerance` | number |  | `2` | 0.1–4 | how far a peak may sit from a ladder allele and still be called it. Above half the repeat unit (4 bases for most STR loci) a peak reaches two alleles and is reported as ambiguous rather than guessed. In bases. Only when kit is not none. Advanced. |
| `min_peak_spacing` | number |  | `0.5` | 0–2 | two maxima closer than this in one channel are one peak with a noisy top rather than two fragments: the separation is by length and no two fragments differ by less than one base. The taller is kept. 0 reports every maximum the detector finds. In bases. Advanced. |
| `adenylation_threshold` | number |  | `0.3333` | 0–1 | a peak within one base of a taller one in the same locus, below this fraction of its height, is an incompletely adenylated shoulder of it rather than an allele. 0.3333 is NCBI OSIRIS's own AdenylationThreshold default. 0 calls every peak. Only when kit is not none. Advanced. |
| `stutter_threshold` | number |  | `0.15` | 0–1 | the same test one repeat below rather than one base. 0.15 is OSIRIS's own StutterThreshold default, and the repeat unit is read off each locus's own ladder rather than typed in. 0 disables it. Only when kit is not none. Advanced. |
| `pullup_threshold` | number |  |  | 0–1 | a peak whose top sits inside the saturated top of a taller peak in ANOTHER dye, at or below this fraction of it, is named pull-up rather than called. Omitted, the kit's own published sample value from NCBI OSIRIS (0.2 for most kits; off where OSIRIS publishes none). 0 disables it. Only when kit is not none. Advanced. |
| `include_ladder_channel` | boolean |  | `false` |  | also report the size standard's own peaks. They are the ruler, so they are excluded by default. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `peaks` | any |  | every sized peak: size in bases, dye, height, scan, and whether it saturated |
| `sizes` | any |  | just the lengths in bases, ascending: the list a downstream gate reads |
| `bands` | any |  | the sized peaks as `[bp, form]` gel bands, every one linear: wire into `run_gel_plate` to draw this measured run beside a digest or PCR lane predicted from a sequence. Their uncertainty is `accuracy`, which no band carries |
| `peakCount` | number |  | how many peaks were sized |
| `accuracy` | any |  | this run's own sizing error in bases, measured by leaving each standard fragment out and sizing it from the others. A difference smaller than this is not one the run can resolve |
| `error_profile` | any |  | the run's leave-one-out error AT EACH standard fragment: the input `account_measured_bands` reads to know how wide the window is where a given band sits. Empty when no standard could be graded |
| `sizeStandard` | any |  | the ladder the sizes rest on: its fragments, the channel it was found in, and how that channel was chosen |
| `alleles` | any |  | each peak's locus and allele under the chosen kit, with the ones that could not be named and WHY. Null when no kit was named |
| `genotype` | any |  | the alleles called per locus: the readout a downstream step compares. Null when no kit was named |
| `run` | any |  | what the FILE says about itself: sample, instrument, polymer, dye names, scan count. Not the channels, which cannot ride a wire |
| `ladder_calibration` | any |  | when a ladder run was named: which loci it labeled, at what spacing correlation, which it refused and why, and how many alleles were re-expressed in this instrument's own sizes. Null when the kit's nominal sizes were used |
| `lane_standard_fit` | any |  | how a NAMED lane standard was fitted, when one was used: the peaks it matched, the correlation it reached and the threshold that had to be cleared, so a caller can see why the sizes are trusted. Null for a run whose file records its own standard |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "size_fragments",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### summarize_rows

**Summarize rows**: _What is this table column's summary: its largest, smallest, median, mean or spread, overall or per group?_

Reduce a whole TABLE column to one number: the largest band, the median guide score, the spread of a set of melting temperatures. This is what makes a CROSS-ROW check expressible: `check_rows` can only assert the same thing of every row, so "the largest fragment is at least twice the smallest" needed two summaries and a comparison and had nowhere to come from. Name a `group_field` and it summarizes each group instead of the whole table (the mean product size per template), emitting a table a gate can then check group by group; pick a pairwise operation and it relates two columns of the same rows.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The column holds comparable numbers.

**Does not:**
- A summary of the rows given, not of a population: no standard error or inference.

**No scientific claim:** Reduces a column with named arithmetic so a cross-row check can be expressed.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `items` | string[] | **yes** |  |  | the rows to summarize. Wire a json/list output (bands, guides, assays, amplicons). |
| `field` | string |  |  |  | which field of each row to reduce (e.g. `size`, `score`). Leave empty when the rows are plain numbers; a tuple row is indexed by number, so `0` is the first column. |
| `operation` | `"sum"` · `"min"` · `"max"` · `"absmin"` · `"absmax"` · `"range"` · `"count"` · `"first"` · `"last"` · `"mode"` · `"antimode"` · `"unique"` · `"collapse"` · `"countunique"` · `"mean"` · `"geomean"` · `"harmmean"` · `"trimmean"` · `"median"` · `"q1"` · `"q3"` · `"iqr"` · `"perc"` · `"pstdev"` · `"sstdev"` · `"pvar"` · `"svar"` · `"ms"` · `"rms"` · `"mad"` · `"madraw"` · `"sskew"` · `"pskew"` · `"skurt"` · `"pkurt"` · `"jarque"` · `"dpo"` · `"scov"` · `"pcov"` · `"spearson"` · `"ppearson"` |  | `"max"` |  | which summary to take. The vocabulary is GNU datamash's, so a number here is the number `datamash <op>` gives for the same column. The last four relate TWO columns and need a `second_field`. Values: min (minimum), max (maximum), absmin (smallest by magnitude), absmax (largest by magnitude), range (range (max − min)), count (count of values), first (first value), last (last value), mode (most common value), antimode (least common value), unique (the distinct values, sorted), collapse (every value, in order), countunique (count of distinct values), geomean (geometric mean), harmmean (harmonic mean), trimmean (trimmed mean), q1 (lower quartile), q3 (upper quartile), iqr (interquartile range), perc (percentile), pstdev (standard deviation (population)), sstdev (standard deviation (sample)), pvar (variance (population)), svar (variance (sample)), ms (mean square), rms (root mean square), mad (median absolute deviation, scaled), madraw (median absolute deviation, unscaled), sskew (skewness (sample)), pskew (skewness (population)), skurt (excess kurtosis (sample)), pkurt (excess kurtosis (population)), jarque (Jarque–Bera normality p-value), dpo (D'Agostino–Pearson normality p-value), scov (covariance (sample)), pcov (covariance (population)), spearson (Pearson correlation (sample)), ppearson (Pearson correlation (population)). |
| `group_field` | string |  |  |  | split the rows by this field first and summarize each group: `template` on a multiplex screen, `strand` on a guide table. Leave empty to summarize the whole table. |
| `second_field` | string |  |  |  | the second column for the pairwise operations, the one this field is related TO (e.g. `gc` against `size`). Only when operation is scov or pcov or spearson or ppearson. |
| `trim` | number |  | `0` | 0–0.5 | the fraction to drop from EACH end before averaging, 0-0.5. datamash's own bound: 0.5 keeps only the middle value. Only when operation is trimmean. |
| `percentile` | number |  | `50` | 0–100 | which percentile to take, 0–100. In %. Only when operation is perc. |
| `label` | string |  |  |  | what this summary IS, in your words. It becomes the message the run reports. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `value` | any |  | the summary itself. Wire it into a gate's `value` or its `against`; with a `group_field` this is the first group's value, and `groups` is the table you want |
| `number` | number or null |  | the same answer as a number, so it can drive a numeric port directly. Absent for the text summaries (`first`, `unique`, …) |
| `groupCount` | number or null |  | how many distinct groups the split found. Absent when nothing was grouped: an ungrouped summary has no group count, and a 0 would read as one |
| `count` | number |  | how many rows went into it: a summary of three bands and a summary of thirty are different claims |
| `used` | number |  | how many of those rows actually carried a number. Lower than `count` means the column has gaps, and the summary says so rather than implying it read them all |
| `groups` | any |  | one row per group (`{ group, value, count, used }`) when a `group_field` is set. Wire it into `check_rows` to gate every group at once |
| `message` | string |  | what was summarized, in words |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "summarize_rows",
  "arguments": {
    "items": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### synthesize_flow_cytometry

**Synthesize flow cytometry**: _What does this file support, read before any question is asked?_

What an FCS file supports before any question (dynamic synthesis): channel roles, the events at each channel's storable maximum, the logicle flowCore estimateLogicle fits to each fluorescence channel's instrument range, flowDensity deGate's density valleys per scaled channel, and every population's share of its parent with its exact (Clopper–Pearson, R binom.test) interval.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Each reading is the graded function it names, run on the same events.

**Does not:**
- Flow-rate anomalies and time drift are the Quality tools (check_flow_cytometry_quality), not repeated here.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | the FCS file in the project, by name or id. |
| `gating` | string |  | `""` |  | a Gating-ML or FlowJo .wsp in the project; empty for none. |
| `compensation` | `"auto"` · `"file"` · `"none"` · `"custom"` |  | `"auto"` |  | as analyze_flow_cytometry. |
| `compensation_method` | `"flowkit"` · `"flowcore"` |  | `"flowkit"` |  | as analyze_flow_cytometry. |
| `derived` | string |  | `""` |  | as analyze_flow_cytometry. |
| `scale` | `"logicle"` · `"fasinh"` · `"arcsinh"` · `"hyperlog"` · `"flowcore-logicle"` · `"wsp-biex"` · `"flin"` · `"flowcore-arcsinh"` · `"boxcox"` · `"linlog"` · `"flowcore-biex"` |  | `"logicle"` |  | as analyze_flow_cytometry. |
| `T` | number |  |  | ≥ 1 | as analyze_flow_cytometry. |
| `W` | number |  | `0.5` | 0–5 | as analyze_flow_cytometry. |
| `M` | number |  | `4.5` | 0.5–10 | as analyze_flow_cytometry. |
| `A` | number |  | `0` | -5–5 | as analyze_flow_cytometry. |
| `cofactor` | number |  | `150` | ≥ 0.001 | the c in asinh(x / c). |
| `biex_width` | number |  | `-10` | ≤ -1 | as analyze_flow_cytometry. |
| `biex_negative` | number |  | `0` | ≥ 0 | as analyze_flow_cytometry. |
| `asinh_a` | number |  | `1` |  | the a in asinh(a + b·x) + c. |
| `asinh_b` | number |  | `1` |  | the b in asinh(a + b·x) + c. |
| `asinh_c` | number |  | `0` |  | the c in asinh(a + b·x) + c. |
| `lambda` | number |  | `1` |  | λ of Box-Cox or linlog. |
| `biexp_a` | number |  | `0.5` |  | flowCore biexponential a. |
| `biexp_b` | number |  | `1` |  | flowCore biexponential b. |
| `biexp_c` | number |  | `0.5` |  | flowCore biexponential c. |
| `biexp_d` | number |  | `1` |  | flowCore biexponential d. |
| `biexp_w` | number |  | `0` |  | flowCore biexponential w. |
| `conf_level` | number |  | `0.95` | 0.5–0.999 | the confidence level of every population interval. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `channels` | any |  | per channel: role, events at maximum, the fitted logicle and the density valleys |
| `populations` | any |  | per population: count, % of parent and that share's exact interval |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "synthesize_flow_cytometry",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### target_decoy_qvalues

**Target decoy qvalues**: _What q-value does each peptide-spectrum match get by target-decoy competition, and how many pass a threshold?_

False discovery rate and q-values for peptide-spectrum matches by target-decoy competition (validated against pyteomics): give each match's score and whether it hit a decoy; returns every match's q-value, the whole set's FDR, and how many targets pass a q-value threshold. Supports the +1 and finite-sample corrections of Levitsky et al. 2017.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Decoys are a fair null for the targets, and the search was the same for both.

**Does not:**
- An FDR is a property of the whole set at a threshold, not a probability for one match.
- The +1 and finite-sample corrections change the numbers, and the answer says which was used.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `scores` | number[] | **yes** |  |  | one score per match. |
| `isDecoy` | boolean[] | **yes** |  |  | one flag per match: true when it is a decoy hit. |
| `higherIsBetter` | boolean |  | `true` |  | true for scores like HyperScore; false for e-values and PEPs. |
| `formula` | `1` · `2` |  | `2` |  | 1: decoys / targets. 2: (decoys + estimated false targets) / all matches. |
| `ratio` | number |  | `1` |  | decoy-to-target database size ratio. |
| `correction` | number |  | `0` |  | 0 none; 1 the +1 correction; 2 finite-sample expectation; a value in (0, 1) is a confidence level. |
| `threshold` | number |  | `0.01` |  | q-value cut-off for the accepted count. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `q` | any |  | q-value per match, in input order |
| `fdr` | number or null |  | FDR of the whole set |
| `accepted` | number or null |  | target matches at or under the q-value threshold |
| `threshold` | number or null |  | the q-value cut-off `accepted` was counted at |
| `targets` | number or null |  | how many target matches were scored |
| `decoys` | number or null |  | how many decoy matches were scored; the FDR estimate stands on this count |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "target_decoy_qvalues",
  "arguments": {
    "scores": [],
    "isDecoy": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### test_against_shuffles

**Test against shuffles**: _Is this motif, fold, reading frame or repeat more, or less, than this sequence's own composition gives by chance?_

Ask whether one property of a DNA or RNA sequence is more or less than its own composition gives by chance: how often a motif occurs, how stably it folds as RNA, its longest reading frame, repeat or hairpin, its strongest promoter or splice site. The sequence is shuffled many times with every k-letter word count kept exactly, the property is measured on each shuffle, and the p-value is the share of shuffles as extreme. Also returns the shuffled sequences themselves, to order as negative controls. For many records or many restriction sites at once, use discover_flag_rates or discover_site_avoidance, which correct for the number of tests.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- A random sequence with the same k-letter word counts is the right comparison: whatever else is known to shape the sequence (coding, a gene's position) is not held fixed.
- One property of one sequence was chosen before looking. Trying many motifs and reporting the best needs a correction this p-value does not carry.

**Does not:**
- RNA folding takes at most 600 nt, and its cost grows with the cube of the length; a run estimated to take over three minutes is refused with the number of shuffles that fits.
- A motif is at most 31 nt and must be longer than the words the shuffles keep.
- Shuffles do not keep codons, so a signal inside a gene may come from the protein it encodes.
- The smallest p-value a run can give is 1 / (shuffles + 1).

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the DNA or RNA to test. Without it the open record is tested. |
| `statistic` | `"motif"` · `"rna-fold"` · `"longest-orf"` · `"sigma70-strongest"` · `"splice-donor"` · `"splice-acceptor"` · `"homopolymer"` · `"tandem-repeat"` · `"long-repeat"` · `"inverted-repeat"` |  | `"motif"` |  | the property measured on the sequence and on every shuffle. Values: motif (Motif count), rna-fold (RNA folding energy), longest-orf (Longest open reading frame), sigma70-strongest (Strongest σ70 promoter), splice-donor (Strongest splice donor), splice-acceptor (Strongest splice acceptor), homopolymer (Longest homopolymer), tandem-repeat (Longest tandem repeat), long-repeat (Longest repeated stretch), inverted-repeat (Longest hairpin arm). |
| `motif` | string |  |  |  | the motif to count, in IUPAC letters (N any base, W A or T, R A or G). Only when statistic is motif. |
| `start` | number |  |  | ≥ 1 | first base of the stretch to test (1-based). Left unset, the whole sequence. In bp. |
| `end` | number |  |  | ≥ 1 | last base of the stretch to test (1-based, inclusive); below `start` on a circular record it runs across the origin. Left unset, the whole sequence. In bp. |
| `strand` | `"auto"` · `"both"` · `"forward"` · `"reverse"` |  | `"auto"` |  | which strands are read. Automatic: both for a motif or a reading frame, the sequence as written for a fold. Values: auto (Automatic). Only when statistic is motif or rna-fold or longest-orf. |
| `alternative` | `"auto"` · `"two.sided"` · `"greater"` · `"less"` |  | `"auto"` |  | which direction counts as a finding. Automatic: either for a motif, more stable for a fold, longer or stronger for the rest. Values: auto (Automatic), two.sided (More or less), greater (Higher values), less (Lower values). |
| `topology` | `"auto"` · `"circular"` · `"linear"` |  | `"auto"` |  | whether a motif or reading frame may cross the end of the sequence: the open record's own topology, or as given. A stretch is always linear. Values: auto (The record's own). Only when statistic is motif or longest-orf. |
| `k` | number |  | `2` | 1–6 | the shuffles keep the count of every word this long: 1 the bases, 2 the dinucleotides (what a folding energy needs), 3 the trinucleotides. |
| `shuffles` | number |  | `999` | 19–99999 | how many shuffles to draw; more give a finer p-value. |
| `controls` | number |  | `5` | 0–100 | how many of the shuffles to hand back as control sequences. |
| `seed` | number |  | `1` | ≥ 0 | the same seed draws the same shuffles. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `p` | number or null |  | p-value on the chosen side or sides: (1 + shuffles as extreme) / (1 + shuffles) |
| `observed` | number or null |  | the property on the sequence itself, in the statistic's own unit |
| `expected` | number or null |  | its mean over the shuffles |
| `z` | number or null |  | how many standard deviations of the shuffles the sequence lies from their mean; empty when every shuffle gave the same value |
| `hits` | any |  | where the motif matches, or the longest reading frame lies: 0-based start, end one past the last base, strand; empty for the other statistics |
| `controls` | string or null |  | the first shuffled sequences as FASTA, each named with its k, seed and draw |
| `null` | any |  | the property on every shuffle, in the order drawn |
| `interval` | any |  | 95% exact interval on the share of shuffles as low or lower, and as high or higher |
| `structure` | string or null |  | the minimum free energy structure in dot-bracket form (RNA folding only) |
| `plot` | object or null |  | how many shuffles gave each value, as a histogram; the sequence's own value is in its title |
| `plot.x` | number[] |  |  |
| `plot.series` | object[] |  |  |
| `plot.series[].name` | string |  |  |
| `plot.series[].y` | (number or null)[] |  |  |
| `plot.xLabel` | string |  |  |
| `plot.yLabel` | string |  |  |
| `plot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `plot.title` | string |  |  |
| `plot.rules` | object[] |  |  |
| `plot.rules[].y` | number |  |  |
| `plot.rules[].label` | string |  |  |
| `plot.xScale` | `"linear"` · `"log"` |  |  |
| `plot.xRules` | object[] |  |  |
| `plot.xRules[].x` | number |  |  |
| `plot.xRules[].label` | string |  |  |
| `plot.xRules[].name` | string |  |  |
| `plot.points` | object[] |  |  |
| `plot.points[].name` | string |  |  |
| `plot.points[].x` | number[] |  |  |
| `plot.points[].y` | number[] |  |  |
| `plot.points[].excluded` | boolean[] |  |  |
| `plot.points[].flagged` | boolean[] |  |  |
| `plot.points[].low` | (number or null)[] |  |  |
| `plot.points[].high` | (number or null)[] |  |  |
| `plot.points[].places` | string[] |  |  |
| `plot.bands` | object[] |  |  |
| `plot.bands[].name` | string |  |  |
| `plot.bands[].low` | (number or null)[] |  |  |
| `plot.bands[].high` | (number or null)[] |  |  |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, cautions and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "test_against_shuffles",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### test_cytometry_spatial_interactions

**Test cytometry spatial interactions**: _Which cell types sit next to each other more, or less, often than a random arrangement of the same cells?_

imcRtools' testInteractions on a project single-cell table (imaging mass cytometry, CODEX, MIBI): per image, a k-nearest or radius neighbor graph on the cell centroids, then for every ordered pair of cell types a neighborhood statistic (classic, histoCAT conditional, patch or interaction share) against permutations of the cell-type labels within the image; p (smaller side), z-score and the interaction or avoidance call.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed · long-running</sub>

**Assumes:**
- Cells are exchangeable within an image: the null keeps every position and permutes the labels.

**Does not:**
- The neighbor graph is exact brute force; BiocNeighbors' tie order in kNN is not reproduced. p-values are not corrected across pairs.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string |  | `""` |  | the project cell table by name (CSV or TSV, one row per cell), or a table another tool made, such as the one analyze_microscopy_image returns. |
| `image` | string |  | `""` |  | the image column; empty to guess it. |
| `x` | string |  | `""` |  | the centroid X column; empty to guess it. |
| `y` | string |  | `""` |  | the centroid Y column; empty to guess it. |
| `label` | string |  | `""` |  | the cell-type column; empty to guess it. |
| `graph` | `"knn"` · `"expansion"` |  | `"knn"` |  | k nearest cells, or every cell within a radius. |
| `neighbours` | number |  | `3` | ≥ 1 | neighbors per cell. |
| `radius` | number |  | `20` | ≥ 0 | the expansion radius, in position units. |
| `interaction_statistic` | `"classic"` · `"conditional"` · `"patch"` · `"interaction"` |  | `"classic"` |  | the neighborhood statistic. |
| `patch_size` | number |  | `3` | ≥ 1 | patch: to-type neighbors a cell needs. |
| `permutations` | number |  | `1000` | ≥ 1 | label permutations. |
| `interaction_p` | number |  | `0.01` | ≥ 0 | significance threshold. |
| `spatial_seed` | number |  | `123` |  | the R seed. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `pairs` | any |  | per image and ordered type pair: statistic, p, z and the call |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "test_cytometry_spatial_interactions",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### test_rna_covariation

**Test RNA covariation**: _Which column pairs of this RNA alignment covary beyond what the phylogeny explains, and which base pairs of its structure do they support?_

Test whether an RNA alignment supports a secondary structure: which pairs of columns change together more than their shared ancestry explains. Compensatory changes (G·C to A·U) are evidence that two positions pair, but related sequences share changes by descent, so each score is compared with alignments simulated along the tree without any pairing. Give a Stockholm file with an SS_cons line to test that structure base pair by base pair and look for covarying pairs outside it; without a structure every column pair is tested. Use it to judge a proposed riboswitch, ribozyme or lncRNA structure, or to find tertiary contacts and pseudoknots. It does not fold or predict a structure.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- The alignment is right: homologous bases share a column.
- Substitutions follow the tree, inferred by BIONJ from the alignment unless one is given.

**Does not:**
- A pair with few substitutions cannot be tested; its counts are reported, its statistical power is not.
- Reads aligned sequences. It does not align, fold or improve the structure.
- Takes at most 1,000 sequences.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `text` | string |  |  |  | the alignment file's contents: Stockholm (its SS_cons line is the structure tested), aligned FASTA, CLUSTAL, PHYLIP or MSF. Or wire `rows`. |
| `rows` | object[] |  |  |  | the ALIGNED rows, each {name, aligned}, in place of `text`. Wire `alignedSequences` from align_sequences. |
| `structure` | string |  |  |  | consensus structure to test, one character per column (dot-bracket or WUSS; letters mark pseudoknots). Leave unset to use the file's own SS_cons line. |
| `use_structure` | boolean |  | `true` |  | test the structure's pairs as a set of their own, which gives them a far lighter correction. Off, every column pair is tested alike. |
| `e_value` | number |  | `0.05` | 1e-06–10 | expected false positives a reported pair may carry. |
| `max_gap_percent` | number |  | `75` | 1–100 | a column with more gaps than this is left out. In %. |
| `classes` | `"auto"` · `"sixteen"` · `"two"` |  | `"auto"` |  | how two columns are compared. Automatic uses the 16 combinations, or canonical against other pairs when there are at most 8 sequences or 50 columns. Values: auto (Automatic), sixteen (16 base combinations), two (Canonical or not). Advanced. |
| `null_alignments` | number |  | `0` | 0–1000 | simulated alignments without pairing. 0 picks enough for the alignment's width. Advanced. |
| `seed` | number |  | `42` | 0–4294967295 | seed of the simulation. The same seed gives the same answer. Advanced. |
| `tree` | string |  |  |  | a Newick tree whose tips are the row names, in place of the inferred one. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `covarying` | any |  | column pairs at or under the E-value cutoff, best score first: 0-based columns, score, p-value, E-value, substitutions, how often the two bases can pair, the pairs seen, and how each sits beside the structure |
| `count` | number |  | how many pairs covary |
| `structurePairs` | any |  | every tested base pair of the structure in column order, with the same fields. Empty without a structure |
| `structureSupported` | number |  | how many base pairs of the structure covary |
| `stems` | any |  | the structure's stems: outer and inner columns, pairs, how many covary and how many never changed |
| `strongest` | any |  | the best-scoring covarying pair, or null when none passed |
| `substitutionPlot` | object or null |  | substitutions the tree needs in each compared column (1-based). A pair of quiet columns could not have covaried |
| `substitutionPlot.x` | number[] |  |  |
| `substitutionPlot.series` | object[] |  |  |
| `substitutionPlot.series[].name` | string |  |  |
| `substitutionPlot.series[].y` | (number or null)[] |  |  |
| `substitutionPlot.xLabel` | string |  |  |
| `substitutionPlot.yLabel` | string |  |  |
| `substitutionPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `substitutionPlot.title` | string |  |  |
| `substitutionPlot.rules` | object[] |  |  |
| `substitutionPlot.rules[].y` | number |  |  |
| `substitutionPlot.rules[].label` | string |  |  |
| `substitutionPlot.xScale` | `"linear"` · `"log"` |  |  |
| `substitutionPlot.xRules` | object[] |  |  |
| `substitutionPlot.xRules[].x` | number |  |  |
| `substitutionPlot.xRules[].label` | string |  |  |
| `substitutionPlot.xRules[].name` | string |  |  |
| `substitutionPlot.points` | object[] |  |  |
| `substitutionPlot.points[].name` | string |  |  |
| `substitutionPlot.points[].x` | number[] |  |  |
| `substitutionPlot.points[].y` | number[] |  |  |
| `substitutionPlot.points[].excluded` | boolean[] |  |  |
| `substitutionPlot.points[].flagged` | boolean[] |  |  |
| `substitutionPlot.points[].low` | (number or null)[] |  |  |
| `substitutionPlot.points[].high` | (number or null)[] |  |  |
| `substitutionPlot.points[].places` | string[] |  |  |
| `substitutionPlot.bands` | object[] |  |  |
| `substitutionPlot.bands[].name` | string |  |  |
| `substitutionPlot.bands[].low` | (number or null)[] |  |  |
| `substitutionPlot.bands[].high` | (number or null)[] |  |  |
| `explanation` | any |  | the reading of this run: conclusion, what it means, what to check next, interpretation, cautions and machinery |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "test_rna_covariation",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### test_stratified_counts

**Test stratified counts**: _Do these two factors go together within groups, and not only because the groups differ in both?_

Test whether two yes/no (or many-valued) factors go together once a third is held fixed, from a table of observations: a variant and a phenotype within ancestry groups, a treatment and an outcome within batches, a motif and a gene class within genomes. Runs the Cochran–Mantel–Haenszel test (asymptotic or exact) and returns the common odds ratio with its interval, every group's own table and odds ratio, the odds ratio with the groups ignored, and the Breslow–Day, Tarone and Woolf tests of whether the groups agree. The gap between the pooled and the within-group odds ratio is the confounding.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Observations are independent: related samples, repeated measures or clones counted separately make the p-value too small.
- The groups are the confounder. One that is not in the table is not held fixed.
- The common odds ratio means something only when the groups share one, which the homogeneity test is there to say.

**Does not:**
- The factors are read as unordered categories, at most 50 values each; there is no trend test and no covariate that is a number.
- A group in which everyone shares one value of either factor adds nothing, and is named.
- The odds ratio, the exact test and the homogeneity tests need two values in each factor.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | string | **yes** |  |  | the observations: a header line, then one line per observation, or per combination with a count column. Tab- or comma-separated. |
| `row` | string |  |  |  | the column of the exposure: a genotype, a treatment. Left unset, the first column. |
| `column` | string |  |  |  | the column of the outcome. Left unset, the next column. |
| `stratum` | string |  |  |  | the column held fixed: ancestry, batch, species. Left unset, the next column. |
| `count` | string |  |  |  | a column saying how many observations each line stands for. Left unset, each line is one. |
| `row_level` | string |  |  |  | the value of the first factor the odds ratio is for. Left unset, the first in sorted order. Advanced. |
| `column_level` | string |  |  |  | the value of the second factor whose odds are compared. Left unset, the first in sorted order. Advanced. |
| `exact` | boolean |  | `false` |  | the exact conditional test, for small counts; the common odds ratio is then the conditional maximum likelihood estimate. |
| `alternative` | `"two.sided"` · `"greater"` · `"less"` |  | `"two.sided"` |  | whether an odds ratio on either side of 1 counts, or only one side. Values: two.sided (Either side of 1), greater (Above 1), less (Below 1). Advanced. |
| `correct` | boolean |  | `true` |  | subtract a half before squaring, as R does by default; it makes the test slightly more cautious. Only when exact is false. Advanced. |
| `conf_level` | number |  | `0.95` | 0.5–0.999 | the level of every interval; one minus it is also where a p-value is read as a finding. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `p` | number or null |  | p-value of the Cochran–Mantel–Haenszel test |
| `oddsRatio` | number or null |  | the common odds ratio within groups; empty when a factor has more than two values |
| `interval` | any |  | its confidence interval: low, high |
| `pooled` | any |  | the same comparison with the groups ignored: table, odds ratio with interval, chi-squared and p |
| `groups` | any |  | every group: its table, size, odds ratio with interval, and why it adds nothing when it does not |
| `agreement` | any |  | whether the groups share one odds ratio: Breslow–Day, Tarone's correction and Woolf; empty when fewer than two groups can say |
| `test` | any |  | the test in full: method, statistic, degrees of freedom, p, common odds ratio and interval |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, cautions and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "test_stratified_counts",
  "arguments": {
    "table": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### track_microscopy_movie

**Track microscopy movie**: _Where does each cell go, how fast, does it divide, and how does its signal change?_

Follow every cell of a fluorescence time-lapse: find the nuclei at each time point, link them into tracks (linear assignment, as in TrackMate and LapTrack), and report speed, distance, straightness, mean squared displacement, divisions, and each cell’s brightness and nucleus-to-cytoplasm ratio over time. For migration, wound closure and live reporters.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Nuclei are brighter than their surroundings in the nucleus channel, and roughly round.
- Between two time points a cell moves less than the distance to its neighbors.
- The stage does not drift: movement of the whole image counts as movement of every cell.

**Does not:**
- Flat images only: a z-stack is flattened at each time point.
- A nucleus lost or cut in two by the outlining breaks a track or fakes a division.
- Links use position alone, not size or brightness.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `image` | string |  | `""` |  | the project’s TIFF, OME-TIFF, CZI, LIF or ND2 time-lapse, by name or id; may be empty when there is only one image. |
| `series` | number |  | `1` | ≥ 1 | which image of a file that holds several, by its number in describe_microscopy_image. |
| `max_distance` | number |  | `15` | ≥ 1 | a little more than the longest real step between time points, and less than the distance between neighbors. In px. |
| `split_distance` | number |  | `0` | ≥ 0 | a new nucleus this close to an old one may be its daughter; 0 does not look for divisions. In px. |
| `interval` | number |  | `0` | ≥ 0 | minutes from one time point to the next when the file does not say; 0 leaves speeds per time point. In min. |
| `min_length` | number |  | `5` | ≥ 1 | tracks seen in fewer time points are listed but left out of the medians. In time points. |
| `gap_distance` | number |  | `15` | ≥ 0 | a track that was lost goes on if a nucleus appears this close to where it ended; 0 never rejoins. In px. Advanced. |
| `gap_frames` | number |  | `2` | ≥ 1 | how many time points on a lost track may be found again. In time points. Only when gap_distance is set. Advanced. |
| `merge_distance` | number |  | `0` | ≥ 0 | let two tracks run into one nucleus this close; 0 does not. In px. Advanced. |
| `first_time` | number |  | `1` | ≥ 1 | where to start, counted from 1. Advanced. |
| `last_time` | number |  | `0` | ≥ 0 | where to stop; 0 goes to the end. Advanced. |
| `settings` | object |  |  |  | settings of analyze_microscopy_image by the names they have there, such as {"threshold": "li", "min_area": 80}; what is left out keeps its default. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `tracks` | number |  | tracks found |
| `summary` | any |  | the movie as one row: tracks, divisions, nuclei at both ends, median speed, displacement and straightness, and the exponent of the mean squared displacement |
| `table` | string |  | one CSV row per track: when, how far, how fast, how straight, and its parent |
| `points` | string |  | one CSV row per nucleus per time point: its track, position, size, brightness and ratio |
| `overTime` | object or null |  | nuclei at each time point, and the median nucleus-to-cytoplasm ratio when a second stain was measured |
| `overTime.x` | number[] |  |  |
| `overTime.series` | object[] |  |  |
| `overTime.series[].name` | string |  |  |
| `overTime.series[].y` | (number or null)[] |  |  |
| `overTime.xLabel` | string |  |  |
| `overTime.yLabel` | string |  |  |
| `overTime.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `overTime.title` | string |  |  |
| `overTime.rules` | object[] |  |  |
| `overTime.rules[].y` | number |  |  |
| `overTime.rules[].label` | string |  |  |
| `overTime.xScale` | `"linear"` · `"log"` |  |  |
| `overTime.xRules` | object[] |  |  |
| `overTime.xRules[].x` | number |  |  |
| `overTime.xRules[].label` | string |  |  |
| `overTime.xRules[].name` | string |  |  |
| `overTime.points` | object[] |  |  |
| `overTime.points[].name` | string |  |  |
| `overTime.points[].x` | number[] |  |  |
| `overTime.points[].y` | number[] |  |  |
| `overTime.points[].excluded` | boolean[] |  |  |
| `overTime.points[].flagged` | boolean[] |  |  |
| `overTime.points[].low` | (number or null)[] |  |  |
| `overTime.points[].high` | (number or null)[] |  |  |
| `overTime.points[].places` | string[] |  |  |
| `overTime.bands` | object[] |  |  |
| `overTime.bands[].name` | string |  |  |
| `overTime.bands[].low` | (number or null)[] |  |  |
| `overTime.bands[].high` | (number or null)[] |  |  |
| `figure` | string |  | the last time point with every track drawn over it |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "track_microscopy_movie",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### translate_sequence

**Translate sequence**: _What protein does this DNA encode, under the genetic code chosen?_

Translate the subject DNA to protein (Biopython `Bio.Seq.translate` semantics). The SUBJECT is the selection when there is one, the named feature when `feature` is given, and the whole record otherwise: the `region` output says which, so never paste bases in to scope it.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The region translated is in frame, as the `region` output states.
- Biopython's translate semantics for ambiguity, stops and partial codons.

**Does not:**
- Translates what it is given; it does not find the reading frame or the start codon.

**Not read from this result:** A transform: the protein a reading frame encodes under the genetic code given, with nothing inferred.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `table` | number |  | `1` | 1–33 | NCBI genetic-code table id (1 = standard). |
| `to_stop` | boolean |  | `false` |  | stop at the first stop codon instead of emitting the stop symbol. |
| `cds` | boolean |  | `false` |  | strict CDS: require a length multiple of 3, a start codon and a terminal stop (errors otherwise). Advanced. |
| `feature` | string |  |  |  | translate this annotated coding feature by NAME instead of the selection (e.g. "ADH1"). A name the record does not annotate is refused with the names it does. |
| `reverse` | boolean |  |  |  | read the region as the reverse complement. Stated explicitly this always wins; left out, the selection's or the feature's own strand decides. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `protein` | string |  | the translated protein |
| `length` | number |  | protein length in residues |
| `region` | string |  | what was translated, and on which strand |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "translate_sequence",
  "arguments": {
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---
