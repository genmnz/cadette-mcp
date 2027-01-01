# What do you want to do? A task-to-tool index

Every row is something a scientist says at the bench, the tool that answers it, and what that tool
needs from you. The tool names are the ones the live server serves, checked against its own
`tools/list` on 2026-12-25; nothing here was written from memory.

Tools take the molecule as `_subject` (one of `sequence`, `accession` + `source`, `sample` or
`file`), except where the row says otherwise.

**A row that asks for several records, or for a trace, still works without a project.** Pass them in
`_files`, each with a `name`, and name them in the argument that wants them — `fragments`, `parts`,
`cds`, `sequences`, `design`, `result`, or `document` for a chromatogram. Worked examples are under
[More records: `_files`](protocol.md#more-records-_files). A refusal saying no project is open means
no file was named, not that the endpoint cannot do it.

**Before you compare a coordinate or a unit with another tool's**, read
[Coordinates, units and the conventions behind them](protocol.md#coordinates-units-and-the-conventions-behind-them).
Cut sites and features are 0-based, a fragment's `end` is exclusive where a feature's is inclusive,
alignment spans are 1-based, `gc_content` reports a fraction where `record_composition` reports a
percentage, and `convert_mass_moles` answers in picomoles unless told otherwise. Each of those was
established by calling the tool on an input whose answer was known in advance.

The calling contract is in
[protocol.md](protocol.md); every argument and output is in [tools/](tools/README.md); three worked
examples are in [quickstart.md](quickstart.md).

## Look something up

| I want to … | Tool | What it needs |
|---|---|---|
| Get a plasmid or gene by its accession | `fetch_record` | `accession` plus the archive in `source` |
| Find an accession when I only know the name | `search_records` | `query` as free text |
| Look up a gene record, its coordinates or its expression | `lookup_gene` | `query` and a `source` such as `ncbi-gene` or `ensembl` |
| Look up a protein, its domains or its structure | `lookup_protein` | `query` and a `source` such as `uniprot` |
| Look up a variant's frequency or clinical call | `lookup_variant` | `query` and a `source` such as `clinvar` or `gnomad` |
| Find papers on a question | `search_literature` | `query` and a `source` such as `pubmed` |
| Read a paper's full text | `fetch_article` | `id`, a PMCID or PMID; Europe PMC's open-access subset only |
| See which databases are reachable | `list_databases` | nothing |

## Read a sequence

| I want to … | Tool | What it needs |
|---|---|---|
| Reverse-complement it | `reverse_complement` | the record in `_subject` |
| Translate it to protein | `translate_sequence` | the record; `feature` or a selection scopes it |
| Get its GC content, whole or in a window | `gc_content` | the record |
| See what it is made of, base by base | `record_composition` | the record |
| Find its open reading frames | `find_orfs` | the record; both strands, origin-spanning when circular |
| Find genes on a raw contig | `find_genes` | the record; prokaryotic, Prodigal plus tRNA models |
| Name the known features on it | `auto_annotate` | the record; exact match, local alignment or both |
| Find its repeats, inverted repeats and tandem arrays | `find_repeats` | the record |
| Compare it with itself or another as a dot plot | `dot_plot` | the record |
| Work out which genetic code it uses | `infer_genetic_code` | the record |

## Cut and clone

| I want to … | Tool | What it needs |
|---|---|---|
| Find where my enzymes cut | `find_restriction_sites` | the record and `enzymes` |
| Count cuts per enzyme, to find the single cutters | `enzyme_cut_counts` | the record and `enzymes` |
| Get the real fragments, with their overhangs | `digest_fragments` | the record and `enzymes` |
| Check the host's methylation will not block the cut | `check_methylation_block` | the record and `enzymes` |
| Check for star-activity sites under the wrong buffer | `find_star_sites` | the record and `enzymes` |
| Pick the buffer and temperature for the digest | `digest_reaction_conditions` | `enzymes` |
| Run the fragments out on a gel | `run_gel_plate` | `lanes`, each one a list of `[bp, form]` bands |
| Ligate fragments by their overhangs | `ligate_fragments` | the fragments in `_files` |
| Assemble by Gibson, NEBuilder or In-Fusion | `gibson_assemble` | fragments that already share terminal homology |
| Design the primers that create that homology | `design_gibson_primers` | the `fragments`, in assembly order |
| Assemble with a Type-IIS enzyme (Golden Gate, MoClo) | `golden_gate_assemble` | the parts in `_files` |
| Check my parts for internal Type-IIS sites first | `check_golden_gate_parts` | the parts and the enzyme |
| Remove an internal site without changing the protein | `domesticate_part` | `cds_start`, `cds_end`, and a codon table as `table_tsv` (a host name is refused here) |
| Design a high-fidelity overhang set | `design_overhang_set` | `size`, and a `dataset` such as `BsaI-HFv2` |
| Score the overhang set I already have | `score_overhang_fidelity` | `overhangs` |
| Recombine by Gateway, Cre/loxP or an integrase | `recombine` | the molecules and the method |
| Cut and ligate in one pot | `restriction_ligate` | the inputs and the enzymes |
| Compare every assembly chemistry against my parts | `rank_strategies` | the parts |

## Primers and PCR

| I want to … | Tool | What it needs |
|---|---|---|
| Design a primer pair to amplify this | `design_primers` | the record; `target_tm` optional |
| Search the record for the best pairs in a window | `design_primer_pairs` | the record and the size, Tm and GC windows |
| Get an oligo's melting temperature, with the working | `melting_temperature` | `oligo`; set `conditions` to your buffer |
| Check where a primer anneals on my plasmid | `primer_check` | the record and `primer` |
| Check my primers do not bind elsewhere | `check_primer_specificity` | the primer pair, and your own contact email, which EBI requires |
| Check for SNPs under my primers | `find_primer_snps` | `assembly` (`hg38`, `mm39` …) and `position` as `chr:pos`, a string, plus `forward` and `reverse` |
| Simulate the PCR | `pcr_amplify` | the template record, `forward` and `reverse` |
| Join fragments by overlap-extension PCR | `fusion_pcr` | fragments sharing terminal homology |
| Plan the cycling programme for a named enzyme | `plan_thermocycler_program` | `amplicon_bp`, `gc_percent`, `anneal_c` |
| Scale one reaction into a master mix | `plan_master_mix` | `reactions` and `reaction_volume` |
| Fold my oligos and check them against each other | `screen_oligo_structure` | `oligos` |
| Screen a whole primer pool for dimers and off-products | `multiplex_pcr` | the pool and the templates |
| Design primers for a point mutation | `design_mutagenesis_primers` | `cds` and `mutation`, such as `K3A` |
| Design primers that delete, insert or replace residues | `design_indel_primers` | the CDS and the edit |
| Design a walk of sequencing primers over a region | `design_sequencing_primers` | the record and the region |
| Design degenerate primers from an alignment | `design_degenerate_primers` | an alignment, not a single sequence |
| Design LAMP primer sets | `design_lamp_primers` | the record |

## Design a construct

| I want to … | Tool | What it needs |
|---|---|---|
| Optimise a sequence under real constraints | `optimize_sequence` | the record and the constraints or objectives |
| Give me expression variants of one protein | `design_expression_variants` | `cds`, `postures` (`max_cai`, `match_usage`, `harmonize` …) and a whole codon table as `host_table_tsv`, covering every amino acid |
| Back-translate a protein for a host | `back_translate` | `protein` and a `host` |
| Score the codon usage of a CDS | `codon_usage_analysis` | the record, in frame |
| Fetch a real codon-usage table for an organism | `codon_table_fetch` | the organism |
| Remove forbidden sites by silent edits | `scrub_restriction_sites` | `dna`, `protein`, and a codon table as `table_tsv`; it takes no `enzymes` |
| Design a ribosome-binding site to a target strength | `design_rbs` | the CDS and `target_strength` |
| Score the RBS already in front of my start codon | `score_rbs` | the record and `start_pos` |
| Stack several CDSs into an operon | `assemble_operon` | the CDSs in `_files`, named in `cds` in order |
| Check a cryptic promoter has not appeared | `scan_sigma70_promoters` | the record |
| Check I have not spelled a splice site | `scan_splice_sites` | the record |
| Check a vendor can actually synthesise it | `check_manufacturability` | the record and the vendor |
| Design a genetic circuit from a logic function | `design_genetic_circuit` | the function, as a gate, truth table or Verilog |

## CRISPR

| I want to … | Tool | What it needs |
|---|---|---|
| Design and score guides | `crispr_design_guides` | the record; `nuclease` defaults to SpCas9 |
| Count every guide's off-targets in one pass | `survey_off_targets` | the spacers and the sequence |
| Look at one guide's off-target sites | `search_off_targets` | the spacer and the sequence |
| Screen spacers before accepting them | `screen_guides` | the spacers |
| Fold the guide against its scaffold | `fold_guide` | the spacer and the scaffold |
| Build the whole knockout package | `design_knockout_package` | the target record, `target_start`, `target_end`, `arm_length` and `screen_flank`, with enough flank either side |
| Turn targets into an orderable oligo pool | `crispr_design_library` | the annotated record and the vector overhangs |
| Quantify an edit from Sanger traces | `crispr_quantify_edits` | both traces in `_files`, named in `control` and `edited`, plus `guides` |
| Quantify base editing from one trace | `quantify_base_editing` | the trace in `_files`, named in `document`, plus the `guide` |
| Call hits from a pooled screen | `crispr_analyze_screen` | the per-guide `read_counts`, the two gene lists, and `control_columns` naming the T0 column |

## Sanger and reads

| I want to … | Tool | What it needs |
|---|---|---|
| Call the bases from a trace | `call_bases_from_trace` | the .ab1 in `_files`, named in `document` |
| Call mixed bases, for a second allele | `call_mixed_bases_from_trace` | the trace, as above |
| Trim the low-quality ends | `trim_trace` | the trace, as above |
| Merge reads into a consensus | `consensus_from_traces` | one or two traces in `_files`, named in `forward` and `reverse` |
| Assemble a contig from several reads | `assemble_sanger_contig` | the reads, named with the forward and reverse suffixes it expects (`_F`, `_R`) |
| Check a sequencing result against my design | `verify_construct` | both records in `_files`, named in `design` and `result` |
| Draw the trace as a figure | `draw_trace` | the trace, as above, and the window |
| Check reads for an indel | `detect_trace_indel` | the trace, as above |
| Map reads to a reference | `map_reads` | the reads and the reference |
| Trim adapters off FASTQ reads | `trim_reads` | the FASTQ |
| Run FastQC on my reads | `fastq_qc` | the FASTQ |

## qPCR and dPCR

| I want to … | Tool | What it needs |
|---|---|---|
| Fold change between treated and control | `relative_expression` | `ct_table`, `groups`, `reference_group`, and `reference_gene` unless you set `model: delta_ct` |
| Read Cq off the amplification curves | `call_cq` | `curves`, one row per reaction |
| Which reference gene is actually stable | `rank_reference_genes` | `cq_table` with Target, Sample and Cq columns |
| Absolute concentration from a dPCR run | `quantify_dpcr` | `wells` as a table of text, one row per well |
| Classify ddPCR droplets myself | `classify_droplets` | two amplitude columns, Ch1 then Ch2, one row per droplet |
| Melt curves to a melting temperature | `analyze_melt_curves` | the curves |
| Design a qPCR assay with a probe | `design_qpcr_assay` | the record |
| Can these assays share a tube | `check_qpcr_multiplex` | the assays |
| Read my instrument's RDML or EDS export | `read_rdml_run` | the file |
| Propagate the uncertainty properly | `propagate_uncertainty` | `expression`, and `variables` as text, each with its mean and SD |
| Fill in the MIQE checklist | `miqe_checklist` | your answers |

## Protein

| I want to … | Tool | What it needs |
|---|---|---|
| Molecular weight, pI and stability | `protein_properties` | `protein` |
| Digest it in silico | `protein_digest` | `protein` and the protease |
| Mass and m/z of a peptide | `peptide_mass` | the peptide in `sequence`, optionally with ProForma tags |
| Domains and families | `scan_protein_domains` | `protein`, and your own `email`, which EBI requires as an abuse contact |
| Signal peptide cleavage site | `protein_signal_peptide` | `protein` |
| Disorder along the sequence | `protein_disorder_metapredict` | `protein` |
| Number an antibody and name its CDRs | `number_antibody` | the variable-domain sequence |
| Humanise an antibody | `humanize_antibody` | the variable domain |
| Score a substitution with a protein language model | `score_variant_effect` | the protein and the substitutions |

## Trees and populations

| I want to … | Tool | What it needs |
|---|---|---|
| Align several sequences | `align_sequences` | `sequences`, two or more |
| Build a tree from the alignment | `build_tree` | three or more aligned records, in `_files` and named in `sequences` |
| Pick the substitution model first | `select_substitution_model` | `sequences`, the aligned sequences as plain strings |
| Compare two trees, or make a consensus | `compare_trees` | the trees |
| Draw the tree | `draw_tree` | the tree |
| Re-root, prune or ladderize it | `transform_tree` | the tree |
| Estimate dN/dS | `estimate_dn_ds` | `sequences`, already aligned in frame, or `alignment_fasta` |
| Test for positive selection at sites | `codon_site_models` | the codon alignment, as `alignment_fasta` or records named in `sequences` |
| Diversity and Tajima's D along a chromosome | `population_diversity` | the `vcf` as text, with its genotype columns |
| Differentiation between populations | `population_fst` | the `vcf`, and `populations` as a table whose header starts with `sample` |

## Barcodes and pools

| I want to … | Tool | What it needs |
|---|---|---|
| Design a barcode set with a distance guarantee | `design_barcodes` | `length` and `min_distance` |
| Check the set I already have | `audit_barcodes` | `barcodes` |
| Will this pool actually sequence | `check_index_pool` | `pool`, and the `instrument` or `kit` |
| Will the sequencer see these indexes | `check_color_balance` | the indexes and the chemistry |
| Assign reads to their index | `demultiplex_reads` | the reads and the index set |
| Write the set out as an order sheet | `export_barcodes` | the set and the format |

## Assays and curves

| I want to … | Tool | What it needs |
|---|---|---|
| Get an IC50 or EC50 with its interval | `fit_dose_response` | `table`: dose, response and, for several compounds, a name column |
| Get Km, Vmax or the inhibition mechanism | `fit_enzyme_kinetics` | `table` of initial rates |
| Get a growth rate, lag and doubling time | `fit_growth_curves` | `table` of time and optical density |
| Read ELISA concentrations off a standard curve | `quantify_standard_curve` | `table` of standards and samples |
| See whether a ligand shifts a protein's melting point | `fit_thermal_shift` | `table` of temperature and fluorescence |

## Images

| I want to … | Tool | What it needs |
|---|---|---|
| See what a microscope file holds | `describe_microscopy_image` | the image in `_files`, named in `image` |
| Count nuclei and measure each cell | `analyze_microscopy_image` | the image in `_files`, named in `image` |
| Compare images measured the same way | `compare_microscopy_images` | the images in `_files`, named in `images` |
| Measure a z-stack in 3-D | `analyze_microscopy_volume` | the stack in `_files`, named in `image` |
| Follow cells through a movie | `track_microscopy_movie` | the movie in `_files`, named in `image` |
| Size the bands on a gel photograph | `read_gel_image` | the photo in `_files`, named in `document`; the ladder and its lane |

## Single cells, metabolites and variant scans

| I want to … | Tool | What it needs |
|---|---|---|
| See what a single-cell file holds | `describe_single_cell_file` | the matrix in `_files`, named in `document` |
| Cluster cells and name the cell types | `analyze_single_cells` | the matrix in `_files`, named in `document` |
| Turn LC-MS runs into a feature table | `find_metabolite_features` | centroided mzML files in `runs` |
| Find the ions that differ between groups | `compare_metabolite_groups` | the feature `table` and `groups` |
| Name an ion by its mass, or by its MS/MS spectrum | `annotate_metabolite_masses`, `match_metabolite_spectrum` | `mz`; for a spectrum also `intensity` and `precursor_mz` |
| See which pathways changed | `score_metabolite_pathways` | the tested `ions` |
| Score every variant of a mutational scan | `score_variant_scan` | `counts` per variant and timepoint |
| Combine the replicates of a scan | `combine_scan_replicates` | `replicates`: the score tables one after another, separated by `---`, each with `variant`, score and standard-error columns |
| Check a library against its design | `check_library_coverage` | `design` and `scores` |
| Group proteins into families | `cluster_proteins` | `proteins` as FASTA |

## At the bench

| I want to … | Tool | What it needs |
|---|---|---|
| Solve C1V1 = C2V2 | `solve_dilution` | leave the unknown of the four empty |
| Plan a serial dilution | `plan_serial_dilution` | `stock_concentration` and `tube_volume` |
| Nanograms to femtomoles, or back | `convert_mass_moles` | the record and either `mass` or `amount` |
| Make a buffer at the pH it will be used at | `plan_buffer` | the buffer, pH and temperature |

## Show it and hand it on

| I want to … | Tool | What it needs |
|---|---|---|
| Export the map as an SVG | `export_map_svg` | the record |
| Draw the gel as a photograph | `draw_gel` | `lanes`, each `{name, lengths: [bp, …]}` |
| Draw a block of the alignment | `draw_alignment` | the alignment and the block |
| Convert a tree between formats | `export_tree` | the tree and the target format |
| Fill in Addgene's deposit sheet | `build_addgene_deposit` | `genbank`, and your `answers` for its drop-downs |
| Build an ENA or GenBank submission | `build_genbank_submission` | the record and its source modifiers |
| Chain several tools into one call | `run_workflow` | the graph of nodes and wires |
| See the starter workflows | `list_workflow_templates` | nothing |

## Every other tool

The tables above are the everyday asks. This is the rest of the catalogue, by domain, in the question each
tool declares it answers. It is generated from the live server, so a new tool appears here by itself.

<!-- REST:START -->
### Novelty discovery

| The question | Tool | Required arguments |
|---|---|---|
| Does every annotated CDS of a map translate cleanly from its own bases and genetic code? | [`audit_cds_annotations`](tools/design.md#audit_cds_annotations) | `genbank` |
| Which pending hypotheses of a research run should never run? | [`cancel_research_run`](tools/data.md#cancel_research_run) | `run` |
| How often do a published assay's oligos mismatch the genomes circulating now, and where in each oligo do the mismatches sit? | [`check_assay_decay`](tools/analyze.md#check_assay_decay) | `sequences` |
| Has a paper someone read already reported this supported hypothesis? | [`confirm_literature_hit`](tools/data.md#confirm_literature_hit) | `run`, `hypothesis`, `paper` |
| What does a discovery corpus hold, before any test is run on it? | [`describe_discovery_corpus`](tools/discovery.md#describe_discovery_corpus) | none by name; see its entry |
| Which signal peptides or transmembrane segments in reviewed human UniProt does a sequence predictor contradict? | [`discover_annotation_contradictions`](tools/design.md#discover_annotation_contradictions) | none by name; see its entry |
| Which genes of a genome use synonymous codons in a way the genome's own average does not explain? | [`discover_codon_outliers`](tools/design.md#discover_codon_outliers) | none by name; see its entry |
| How often does a published plasmid map carry each auditable defect, and is any of them as common as the design errors a published survey measured? | [`discover_defect_rates`](tools/discovery.md#discover_defect_rates) | none by name; see its entry |
| How often does a corpus of maps carry a cryptic promoter, splice site or synthesis-breaking repeat more extreme than chance? | [`discover_flag_rates`](tools/discovery.md#discover_flag_rates) | none by name; see its entry |
| Which genes' own alignments reject the species tree (Shimodaira-Hasegawa test against its nearest-neighbour rearrangements)? | [`discover_gene_tree_discordance`](tools/phylo.md#discover_gene_tree_discordance) | `alignments`, `species_tree` |
| Are candidate reference genes more or less variable across human tissues than genes of the same abundance? | [`discover_reference_stability`](tools/discovery.md#discover_reference_stability) | `genes` |
| Which exact restriction sites does each sequence carry far less, or far more, often than a stated null predicts? | [`discover_site_avoidance`](tools/discovery.md#discover_site_avoidance) | none by name; see its entry |
| Does the evidence in a set of gene-level tables support a hypothesis that one gene drives a phenotype, by sequential falsification? | [`discover_target_validation`](tools/discovery.md#discover_target_validation) | `gene`, `tables` |
| Do some loci of a multi-locus alignment have a different history from the rest (incongruence length difference test)? | [`discover_tree_incongruence`](tools/phylo.md#discover_tree_incongruence) | `loci` |
| Which research runs are there, and what state is each in? | [`list_research_runs`](tools/data.md#list_research_runs) | none by name; see its entry |
| Which candidate experiment would teach the most about the hypothesis it is registered against, and how much of it is worth running? | [`rank_next_tests`](tools/design.md#rank_next_tests) | none by name; see its entry |
| What state is a research run in, and what would resuming it do? | [`research_run_status`](tools/data.md#research_run_status) | `run` |
| What verdicts does a research run reach once its failed, deferred and never-attempted hypotheses have run? | [`resume_research_run`](tools/data.md#resume_research_run) | `run` |
| Which pre-registered hypotheses does a program of falsification tests support, with the false discovery rate controlled across all of them? | [`run_discovery_programme`](tools/discovery.md#run_discovery_programme) | none by name; see its entry |
| Is this motif, fold, reading frame or repeat more, or less, than this sequence's own composition gives by chance? | [`test_against_shuffles`](tools/analyze.md#test_against_shuffles) | none by name; see its entry |
| Do these two factors go together within groups, and not only because the groups differ in both? | [`test_stratified_counts`](tools/analyze.md#test_stratified_counts) | `table` |
| Does public expression and GWAS evidence support a hypothesis that a gene is involved in a trait, by sequential falsification? | [`validate_gene_trait`](tools/discovery.md#validate_gene_trait) | `gene`, `categories` |

### Experimental design

| The question | Tool | Required arguments |
|---|---|---|
| How many replicates does a planned test need to detect an effect, or what power, detectable effect or significance level does a fixed design give? | [`calculate_power`](tools/design.md#calculate_power) | `test` |
| How many biological replicates, or how much sequencing depth, does an RNA-seq comparison need to detect a fold change in one gene? | [`calculate_rnaseq_power`](tools/design.md#calculate_rnaseq_power) | none by name; see its entry |
| How large is the effect in pilot data, standardized, with a confidence interval, ready to size the full experiment? | [`estimate_effect_size`](tools/design.md#estimate_effect_size) | `table`, `value` |
| For an RNA-seq experiment testing thousands of genes at a target false discovery rate, how many biological replicates per group are needed, and what power does a given number give? | [`plan_rnaseq_experiment`](tools/pipelines.md#plan_rnaseq_experiment) | none by name; see its entry |
| Which candidates in a table does no other candidate beat on every objective at once, how deep does each of the rest sit, and which candidate beats it? | [`rank_tradeoffs`](tools/design.md#rank_tradeoffs) | `table` |
| For a two-group RNA-seq experiment analyzed with edgeR, what power and false discovery rate does each number of replicates actually achieve, for genes at each expression level, and how would more sequencing depth change it? | [`simulate_rnaseq_power`](tools/design.md#simulate_rnaseq_power) | none by name; see its entry |

### Public data & literature

| The question | Tool | Required arguments |
|---|---|---|
| Which entities, accessions and reported values does this paper carry, verbatim? | [`extract_paper_facts`](tools/data.md#extract_paper_facts) | `id` |
| Which ClinVar records does this release VCF hold in this region? | [`fetch_clinvar_vcf`](tools/data.md#fetch_clinvar_vcf) | `chrom`, `start`, `end` |
| Which archive records does this text name? | [`find_accessions`](tools/data.md#find_accessions) | `text` |
| Which published genome assemblies, and which replicons in each, does NCBI hold for this organism? | [`find_assemblies`](tools/cloning.md#find_assemblies) | `organism` |
| Which published single-cell files are there for this tissue, disease or study? | [`find_single_cell_data`](tools/data.md#find_single_cell_data) | `query` |
| What does the authority named return for this clinical or translational question? | [`lookup_clinical`](tools/data.md#lookup_clinical) | `source`, `query` |
| What does the authority named return for this compound or drug? | [`lookup_compound`](tools/chem.md#lookup_compound) | `source`, `query` |
| What does the authority named return for this omics or regulation record? | [`lookup_omics`](tools/data.md#lookup_omics) | `source`, `query` |
| What does the authority named return for this ontology term, pathway or cell type? | [`lookup_ontology`](tools/data.md#lookup_ontology) | `source`, `query` |
| What does this authoritative database return for this query? | [`query_database`](tools/data.md#query_database) | `authority`, `query` |
| What did this search find, how many were duplicates, which records do the stated rules remove and why, and what is left for a reviewer to screen? | [`screen_literature`](tools/crispr.md#screen_literature) | `query` |
| Which distinct papers do these literature providers return for this query? | [`search_literature_works`](tools/data.md#search_literature_works) | `query` |

### BLAST & EMBL-EBI services

| The question | Tool | Required arguments |
|---|---|---|
| Which of this project's own records carry this span, with what E-values? | [`blast_project_sequences`](tools/analyze.md#blast_project_sequences) | none by name; see its entry |
| Which public sequences resemble this one, with what E-values? | [`blast_search`](tools/analyze.md#blast_search) | none by name; see its entry |
| At this identity cut-off, how many groups do these hits fall into? | [`build_blast_hit_network`](tools/analyze.md#build_blast_hit_network) | none by name; see its entry |
| How do this search's hits relate to each other and to the query? | [`build_blast_hit_tree`](tools/phylo.md#build_blast_hit_tree) | none by name; see its entry |
| What did this EMBL-EBI job find, or is it still running? | [`collect_ebi_job`](tools/analyze.md#collect_ebi_job) | `job_id` |
| What does the EMBL-EBI reference tool named return for these sequences? | [`ebi_align`](tools/phylo.md#ebi_align) | none by name; see its entry |

### Planning & decision support

| The question | Tool | Required arguments |
|---|---|---|
| Is this gene worth pursuing as a drug target, and on whose evidence? | [`compile_target_dossier`](tools/analyze.md#compile_target_dossier) | `symbol` |
| Of these genes, which is further along as a drug target, and on whose evidence? | [`compare_targets`](tools/analyze.md#compare_targets) | `symbols` |

### Phylogenetics

| The question | Tool | Required arguments |
|---|---|---|
| Of these candidate trees, which does the alignment reject, by the AU test and its companions? | [`test_tree_topologies`](tools/phylo.md#test_tree_topologies) | `sequences`, `trees` |
| What shape does this tree have: tips, height, balance, the gamma statistic, lineages through time, and the patristic distances? | [`tree_statistics`](tools/phylo.md#tree_statistics) | `newick` |
| What does this NeXML file say about each of its taxa? | [`tree_taxon_annotations`](tools/design.md#tree_taxon_annotations) | `nexml` |

### Selection (dN/dS)

| The question | Tool | Required arguments |
|---|---|---|
| Is this arrangement of codons beyond chance, given the protein it spells and the codons it spells it with? | [`codon_pattern_null`](tools/design.md#codon_pattern_null) | none by name; see its entry |
| Is each gene's within-sample diversity skewed toward amino-acid changes (πN/πS > 1) or away from them (purifying selection)? | [`estimate_pool_pin_pis`](tools/analyze.md#estimate_pool_pin_pis) | `vcf` |
| Is the ratio of amino-acid-changing to silent change the same within a species as between species, or has selection moved it? | [`mcdonald_kreitman_test`](tools/analyze.md#mcdonald_kreitman_test) | none by name; see its entry |

### Population genetics

| The question | Tool | Required arguments |
|---|---|---|
| How far apart are two phasings of one sample, and where do they disagree? | [`compare_phasings`](tools/sequencing.md#compare_phasings) | `vcfs` |
| What genotype do the reads support at each variant, how sure is that, and where does it disagree with the calls I have? | [`genotype_from_reads`](tools/sequencing.md#genotype_from_reads) | `vcf`, `alignments` |
| What population structure do these genotypes show in their principal components, and how many components stand above noise? | [`genotype_pca`](tools/analyze.md#genotype_pca) | `vcf` |
| Which haplotype did each read come from? | [`haplotag_reads`](tools/sequencing.md#haplotag_reads) | `vcf`, `alignment` |
| How much linkage disequilibrium is there between each pair of biallelic sites, and which sites survive pruning? | [`linkage_disequilibrium`](tools/analyze.md#linkage_disequilibrium) | `vcf` |
| Which haplotype carries each allele of the variants the first phasing left unphased? | [`phase_from_tagged_reads`](tools/sequencing.md#phase_from_tagged_reads) | `vcf`, `alignment` |
| Which alleles of each heterozygous variant sit on the same chromosome copy, and over which stretches can that be said? | [`phase_haplotypes`](tools/sequencing.md#phase_haplotypes) | `vcf` |
| Which alleles sit together on each chromosome copy of a triploid, tetraploid or higher sample, and where does that become uncertain? | [`phase_polyploid_haplotypes`](tools/sequencing.md#phase_polyploid_haplotypes) | `vcf`, `alignments` |
| What mixture of K ancestral populations does each sample look like, and which K does cross-entropy prefer? | [`population_ancestry`](tools/variants.md#population_ancestry) | `vcf` |
| What are this call set's per-site and per-sample genotype statistics, including heterozygosity, F and the exact Hardy-Weinberg test? | [`population_site_stats`](tools/variants.md#population_site_stats) | `vcf` |
| What are these calls with no phase in them? | [`remove_phasing`](tools/sequencing.md#remove_phasing) | `vcf` |
| Which reads belong to each haplotype, as separate files? | [`split_reads_by_haplotype`](tools/sequencing.md#split_reads_by_haplotype) | `reads`, `haplotag_list` |

### Digests & gels

| The question | Tool | Required arguments |
|---|---|---|
| Which predicted fragment does each measured band account for, and what is missing? | [`account_measured_bands`](tools/analyze.md#account_measured_bands) | `measured`, `predicted`, `error_profile` |
| Which digest shows whether this clone is the right one, and what will I see if it is not? | [`plan_diagnostic_digest`](tools/cloning.md#plan_diagnostic_digest) | none by name; see its entry |
| Which bands, and in which DNA form, does a ladder, plasmid, digest or PCR lane of this molecule give? | [`run_gel_lane`](tools/cloning.md#run_gel_lane) | `source` |

### Gibson & LIC

| The question | Tool | Required arguments |
|---|---|---|
| Which construct does this backbone, opened at several sites, make with these inserts placed at once? | [`assemble_multiple_inserts`](tools/cloning.md#assemble_multiple_inserts) | `enzymes`, `inserts` |
| Which constructs does this set of part bins make, member by member, and which combinations did a design rule forbid? | [`design_combinatorial_library`](tools/cloning.md#design_combinatorial_library) | `bins` |
| Which primers amplify each fragment with the arm that makes a junction this method's chemistry can close, and is that arm one its own authority stands behind? | [`design_ligation_independent_primers`](tools/cloning.md#design_ligation_independent_primers) | none by name; see its entry |
| What does this set of fragments give under LIC, SLIC, In-Fusion, CPEC or USER, and is the homology arm one the method's own authority stands behind? | [`ligation_independent_clone`](tools/cloning.md#ligation_independent_clone) | none by name; see its entry |

### Golden Gate & MoClo

| The question | Tool | Required arguments |
|---|---|---|
| What does DnaCauldron's assembly report say about this assembly result? | [`build_assembly_report`](tools/cloning.md#build_assembly_report) | none by name; see its entry |
| Which primers add a Type-IIS site, spacer and chosen overhang to a part on a Tm-matched annealing footprint? | [`design_fusion_site_primers`](tools/cloning.md#design_fusion_site_primers) | `left_overhang`, `right_overhang` |
| Where should one sequence be cut into Golden Gate fragments so that the overhangs the cuts create ligate efficiently and faithfully? | [`design_split_sites`](tools/cloning.md#design_split_sites) | none by name; see its entry |

### Assembly plans

| The question | Tool | Required arguments |
|---|---|---|
| What final construct does a multi-level assembly plan give, each level's products becoming the next level's parts? | [`assembly_plan_simulate`](tools/cloning.md#assembly_plan_simulate) | `plan` |

### Annotation

| The question | Tool | Required arguments |
|---|---|---|
| Which ungapped motifs do these sequences share more than chance allows, where are their sites, and which known transcription factors do they look like? | [`discover_motifs`](tools/protein.md#discover_motifs) | none by name; see its entry |
| Which insertion sequences does this record carry, of which families, where exactly do they start and end, and which are whole enough to move? | [`find_insertion_sequences`](tools/analyze.md#find_insertion_sequences) | none by name; see its entry |
| Which published iGEM part carries exactly these bases? | [`match_part_by_sequence`](tools/analyze.md#match_part_by_sequence) | `sequence` |

### Feature files

| The question | Tool | Required arguments |
|---|---|---|
| Which features from this GTF land on the record, and which do not fit? | [`apply_feature_file`](tools/data.md#apply_feature_file) | none by name; see its entry |

### Construct provenance

| The question | Tool | Required arguments |
|---|---|---|
| What is the complete, evidenced record of this construct, and what is missing from it? | [`assemble_construct_dossier`](tools/cloning.md#assemble_construct_dossier) | none by name; see its entry |
| Were these two constructs built the same way, step by step? | [`compare_constructions`](tools/pipelines.md#compare_constructions) | `against` |
| Write this construct's recorded build as the document named. | [`export_construction_record`](tools/pipelines.md#export_construction_record) | none by name; see its entry |
| What was this construct built from, by which recorded operations? | [`get_construction_history`](tools/pipelines.md#get_construction_history) | none by name; see its entry |
| What numbered bench protocol does a construct's build history describe? | [`history_protocol`](tools/data.md#history_protocol) | `root` |

### Submission & export

| The question | Tool | Required arguments |
|---|---|---|
| What does Addgene need to accept this construct, and what is still missing? | [`build_deposit_pack`](tools/pipelines.md#build_deposit_pack) | none by name; see its entry |
| What flat file and manifest does ENA's Webin-CLI take for this record, and what would its validator refuse? | [`build_ena_submission`](tools/design.md#build_ena_submission) | `genbank` |

### Primer design

| The question | Tool | Required arguments |
|---|---|---|
| What exactly do I upload to order these oligos, and what in the design cannot be ordered as it stands? | [`build_oligo_order_pack`](tools/cloning.md#build_oligo_order_pack) | `oligos`, `names` |
| Which BSP or MSP primers work on the bisulfite-converted strands, and where are the CpG islands? | [`design_bisulfite_primers`](tools/amplify.md#design_bisulfite_primers) | none by name; see its entry |
| Which hybrid degenerate-core primers does a block of aligned protein give, for homologues too diverged for nucleotide design? | [`design_codehop`](tools/amplify.md#design_codehop) | `table` |
| In which wells, in the supplier's own fill order, does an oligo set go on a plate order? | [`design_oligo_plate_order`](tools/design.md#design_oligo_plate_order) | `oligos`, `names` |
| What file do I upload to order these oligos as a Twist pool? | [`prepare_oligo_pool`](tools/cloning.md#prepare_oligo_pool) | `oligos` |
| Which primers in this set give a clean product on these templates, and which pair distinguishes them? | [`screen_primer_library`](tools/crispr.md#screen_primer_library) | `primers` |

### PCR simulation

| The question | Tool | Required arguments |
|---|---|---|
| Does this primer pair span an exon junction, and would genomic DNA amplify too? | [`analyze_rt_pcr`](tools/analyze.md#analyze_rt_pcr) | `forward`, `reverse` |

### Melting temperature

| The question | Tool | Required arguments |
|---|---|---|
| How does this molecule melt: the helicity curve, its Tm50, and the domains that melt together behind each HRM peak? | [`melt_profile`](tools/qpcr.md#melt_profile) | none by name; see its entry |

### qPCR & digital PCR

| The question | Tool | Required arguments |
|---|---|---|
| How tightly do one reaction's observations pin down its Cq, efficiency and fitted coefficients? | [`bootstrap_cq`](tools/qpcr.md#bootstrap_cq) | `curves` |
| Does a Scorpion probe's stem melt below the loop-target duplex by the margin the design needs? | [`check_scorpion_stem`](tools/design.md#check_scorpion_stem) | `probe`, `target` |
| Does a reference-gene stability ranking hold across conditions, and which candidates rank well everywhere? | [`discover_reference_concordance`](tools/discovery.md#discover_reference_concordance) | `cq_table` |
| How few copies does this qPCR assay detect reliably, and how few can it still count? | [`estimate_detection_limits`](tools/analyze.md#estimate_detection_limits) | `standards` |
| What is the template concentration in each ddPCR well, from the raw droplet amplitudes rather than the instrument's count? | [`gate_droplets`](tools/qpcr.md#gate_droplets) | `files` |
| How much is each target changed against the controls, once several reference genes and the differences between plates are accounted for? | [`normalize_across_runs`](tools/analyze.md#normalize_across_runs) | `cq_table`, `reference_genes`, `control_samples` |
| What DNA do I order as the standard for this assay, and how do I dilute it to known copies per reaction? | [`plan_qpcr_standards`](tools/qpcr.md#plan_qpcr_standards) | none by name; see its entry |
| Which of these qPCR and digital PCR results can be published, with what uncertainty, and what must be reported with them? | [`quantify_pcr_for_publication`](tools/analyze.md#quantify_pcr_for_publication) | none by name; see its entry |
| What run, plate, dyes and amplification curves does this QuantStudio .eds hold? | [`read_eds_run`](tools/analyze.md#read_eds_run) | none by name; see its entry |
| What amplification curve and Cq will a singleplex hydrolysis-probe qPCR assay draw, from its sequences and thermocycling programme? | [`simulate_taqman_curve`](tools/qpcr.md#simulate_taqman_curve) | `amplicon`, `forward_primer`, `reverse_primer`, `probe` |

### Fragment analysis

| The question | Tool | Required arguments |
|---|---|---|
| What size in bases is each peak of this fragment run, against its own size standard? | [`size_fragments`](tools/analyze.md#size_fragments) | none by name; see its entry |

### CRISPR

| The question | Tool | Required arguments |
|---|---|---|
| What knockout efficiency does DeepHF predict for each guide under this nuclease and promoter? | [`crispr_score_deephf`](tools/crispr.md#crispr_score_deephf) | `protospacers` |
| What indel frequency does DeepSpCas9 predict for each 30-nt context? | [`crispr_score_deepspcas9`](tools/crispr.md#crispr_score_deepspcas9) | `contexts` |
| What does Rule Set 3 predict for each guide, under the tracrRNA it will be expressed with? | [`crispr_score_rule_set_3`](tools/crispr.md#crispr_score_rule_set_3) | `contexts` |
| What exact molecule do I order to make this edit by homology-directed repair, and will the vendor make it? | [`design_knock_in_donor`](tools/design.md#design_knock_in_donor) | `edit_at` |
| Which phages, plasmids or host loci do this genome's CRISPR spacers target, and what motif flanks the protospacers? | [`find_crispr_spacer_targets`](tools/crispr.md#find_crispr_spacer_targets) | none by name; see its entry |
| Which sgRNA scaffolds has this workbench sourced, for which nucleases, from which publication? | [`list_sgrna_scaffolds`](tools/crispr.md#list_sgrna_scaffolds) | none by name; see its entry |
| How abundant is each indel size in the edited population (TIDE)? | [`tide_quantify_indels`](tools/crispr.md#tide_quantify_indels) | `control`, `edited`, `guide` |

### Mutagenesis

| The question | Tool | Required arguments |
|---|---|---|
| Which primers tile this CDS, one degenerate codon per position, inside a Tm window? | [`design_codon_tiling_primers`](tools/design.md#design_codon_tiling_primers) | none by name; see its entry |
| Which one-reaction QCLM primers make several mutations at once, with codons from an organism's usage table? | [`design_multisite_primers`](tools/cloning.md#design_multisite_primers) | `cds`, `mutations` |
| Which overlapping primer pairs, one per site, carry a degenerate codon at every site in one reaction? | [`design_saturation_primers`](tools/cloning.md#design_saturation_primers) | `cds`, `sites` |

### Deep mutational scanning

| The question | Tool | Required arguments |
|---|---|---|
| Which positions in this protein tolerate change, and which substitutions do not? | [`map_variant_scores`](tools/variants.md#map_variant_scores) | `scores` |

### Sequence optimisation

| The question | Tool | Required arguments |
|---|---|---|
| Is this designed sequence admissible: protein unchanged, forbidden sites absent, frame intact, length, GC and CAI within bounds? | [`check_invariants`](tools/variants.md#check_invariants) | none by name; see its entry |
| What sheet does IDT's gene-fragment plate upload take for these fragments, and which of them can the product not be ordered as? | [`design_gene_fragment_order`](tools/design.md#design_gene_fragment_order) | none by name; see its entry |
| Where does a transcription-factor matrix match this sequence, on either strand, and how likely is each match by chance? | [`scan_motif_sites`](tools/protein.md#scan_motif_sites) | `motifs` |
| Does this MGF pool and its flanks meet Twist's orderable design constraints, and if not, which fragment or flank breaks which rule? | [`validate_twist_mgf_pool`](tools/design.md#validate_twist_mgf_pool) | `fragments` |

### Codon usage

| The question | Tool | Required arguments |
|---|---|---|
| What codon usage does this genome show, across its highly-expressed genes or all of them? | [`build_codon_table_from_cds`](tools/design.md#build_codon_table_from_cds) | none by name; see its entry |
| What share of this CDS's codons are the optimal ones for this host (Fop)? | [`codon_optimality`](tools/design.md#codon_optimality) | none by name; see its entry |
| How well does this CDS match a genome's tRNA pool: tAI, and Fop on that pool? | [`codon_trna_adaptation`](tools/design.md#codon_trna_adaptation) | none by name; see its entry |
| How far is this region's codon usage from the record's other genes (CUFS)? | [`codon_usage_distance`](tools/design.md#codon_usage_distance) | none by name; see its entry |

### RBS & operons

| The question | Tool | Required arguments |
|---|---|---|
| Where can one strand of this sequence fold into a G-quadruplex, how good is each candidate, and which gene does it sit by? | [`scan_g_quadruplexes`](tools/analyze.md#scan_g_quadruplexes) | none by name; see its entry |

### Genetic circuits

| The question | Tool | Required arguments |
|---|---|---|
| What are this gate's ymin, ymax, K and n, measured rather than assumed? | [`characterize_gate_response`](tools/analyze.md#characterize_gate_response) | `inputs`, `outputs` |

### DNA origami & nanotech

| The question | Tool | Required arguments |
|---|---|---|
| At this temperature and these concentrations, how much of each strand is paired with the other, with itself, or free? | [`compute_strand_equilibrium`](tools/design.md#compute_strand_equilibrium) | `strand_a`, `strand_b` |
| What is the scaffold and staple routing of a rectangle of this many helices and 16-base columns? | [`design_origami_rectangle`](tools/design.md#design_origami_rectangle) | none by name; see its entry |
| Which staple sequences does this scaffold give this origami design, and where does each one pair on the scaffold? | [`design_origami_staples`](tools/design.md#design_origami_staples) | `design` |
| What scaffolded DNA origami folds this 2D mesh, with every edge a DX tile of this many base pairs? | [`design_origami_wireframe`](tools/design.md#design_origami_wireframe) | `mesh` |
| Which complexes and reactions can this strand-displacement system reach, how fast, and what does it condense to between resting states? | [`enumerate_strand_displacement`](tools/design.md#enumerate_strand_displacement) | `pil` |
| Where does each nucleotide of this origami design sit in oxDNA's coarse-grained model, as files oxDNA and oxView read? | [`export_origami_oxdna`](tools/pipelines.md#export_origami_oxdna) | `design` |
| Where does this structure go under oxDNA's coarse-grained model, and how does its energy change on the way? | [`simulate_origami_oxdna`](tools/design.md#simulate_origami_oxdna) | `top`, `dat` |

### Barcodes & indexes

| The question | Tool | Required arguments |
|---|---|---|
| What oligos does a synthesizer make for these indexes on these adapter arms or primer? | [`assemble_index_oligos`](tools/cloning.md#assemble_index_oligos) | `barcodes` |
| At this mismatch tolerance, will the demultiplexer accept the set, and which pairs collide? | [`check_demultiplex_tolerance`](tools/design.md#check_demultiplex_tolerance) | `barcodes` |
| Which barcodes of this length correct this many insertions, deletions and substitutions? | [`design_free_codes`](tools/design.md#design_free_codes) | none by name; see its entry |

### In-situ probes

| The question | Tool | Required arguments |
|---|---|---|
| Which HCR v3.0 split-initiator probe pairs tile this target within their composition and free-energy windows? | [`design_hcr_probes`](tools/design.md#design_hcr_probes) | none by name; see its entry |
| Which oligo set images this target best: tiled candidates meeting Tm, GC and composition, screened for off-target binding and abundant k-mers, and gathered into a set? | [`design_ish_probes`](tools/design.md#design_ish_probes) | none by name; see its entry |
| Which encoding probes make this transcript readable in a MERFISH experiment under this codeword, and how specific is each? | [`design_merfish_probes`](tools/design.md#design_merfish_probes) | none by name; see its entry |
| Which padlock probes target this transcript for in-situ sequencing, and which junctions could be ligated on another transcript? | [`design_padlock_probes`](tools/design.md#design_padlock_probes) | none by name; see its entry |
| Which 40 nt targets of this transcript meet 10x's Xenium custom-panel rules, and which would another transcript also bind? | [`design_xenium_probes`](tools/design.md#design_xenium_probes) | none by name; see its entry |

### Sanger traces

| The question | Tool | Required arguments |
|---|---|---|
| Replace the open read's calls with TraceTuner's. | [`adopt_trace_calls`](tools/sequencing.md#adopt_trace_calls) | none by name; see its entry |
| Which of these Sanger reads come from the same molecule, which strand is each on, and what contig does each set make? | [`assemble_sanger_pool`](tools/cloning.md#assemble_sanger_pool) | `reads` |
| Write this read in the format named. | [`export_trace`](tools/pipelines.md#export_trace) | none by name; see its entry |
| What bases, qualities and trim bounds does this Sanger trace carry? | [`load_trace`](tools/analyze.md#load_trace) | none by name; see its entry |
| What Phred quality does each of this trace's calls earn, measured from its peaks? | [`recompute_trace_quality`](tools/sequencing.md#recompute_trace_quality) | none by name; see its entry |
| Put the open read back on its file's own calls. | [`restore_trace_file_calls`](tools/sequencing.md#restore_trace_file_calls) | none by name; see its entry |
| What did the instrument record before processing: scans, baselines and peak values per channel? | [`trace_raw_signal`](tools/sequencing.md#trace_raw_signal) | none by name; see its entry |

### Clone verification

| The question | Tool | Required arguments |
|---|---|---|
| How does one sequencing read align to the reference, as two gapped rows? | [`align_read`](tools/phylo.md#align_read) | `read` |
| Do these sequencing reads show that this construct is the one on the map, base by base? | [`certify_construct`](tools/sequencing.md#certify_construct) | none by name; see its entry |
| Which Golden Braid, MoClo or Yeast ToolKit grammar, position and level does this record represent? | [`classify_grammar_part`](tools/cloning.md#classify_grammar_part) | none by name; see its entry |
| Which plasmids, actions and gels does a notebook entry refer to? | [`notebook_cross_refs`](tools/data.md#notebook_cross_refs) | `body_md` |
| Which PCR or digest, read on which gel, tells a correct clone from every wrong one this cloning can make? | [`plan_colony_screen`](tools/cloning.md#plan_colony_screen) | none by name; see its entry |
| Which sequencing reactions, with which primers, read every base of this construct that is still open? | [`plan_primer_walk`](tools/sequencing.md#plan_primer_walk) | none by name; see its entry |
| Is a disappointing read the clone's fault or the run's, from the provider's coverage table or summary? | [`read_sequencing_qc`](tools/sequencing.md#read_sequencing_qc) | `text` |
| Does a sequencing read verify the reference, and which differences does it show? | [`verify_read`](tools/sequencing.md#verify_read) | `aligned_read`, `aligned_ref`, `target_len` |

### Alignment

| The question | Tool | Required arguments |
|---|---|---|
| How do these two sequences line up on their own, end to end or over their best-matching stretch? | [`align_pair`](tools/phylo.md#align_pair) | `sequences` |
| How do the rows of this alignment group, on the principal axes of their pairwise similarity or on a PaSiMap embedding of their pairwise alignment scores? | [`alignment_pca`](tools/phylo.md#alignment_pca) | `rows` |
| Which rows of this alignment are near-copies of a longer row, at what identity? | [`alignment_redundancy`](tools/phylo.md#alignment_redundancy) | `rows` |
| Where do this set of reads, aligned in one frame, differ from the reference, and what does each change do to the protein? | [`compare_reads_to_reference`](tools/sequencing.md#compare_reads_to_reference) | none by name; see its entry |
| What profile HMM does hmmbuild make of this alignment, and with what E-value statistics? | [`hmm_build`](tools/analyze.md#hmm_build) | none by name; see its entry |
| How well does each sequence score against this profile HMM, where does the model match, and does it clear the family’s own gathering cutoff? | [`hmm_search`](tools/analyze.md#hmm_search) | none by name; see its entry |
| Which base pairs does a Stockholm alignment's consensus structure state, and how many aligned rows actually form each one? | [`read_structure_consensus`](tools/sequencing.md#read_structure_consensus) | `text` |
| Which column pairs of this RNA alignment covary beyond what the phylogeny explains, and which base pairs of its structure do they support? | [`test_rna_covariation`](tools/analyze.md#test_rna_covariation) | none by name; see its entry |

### Read mapping

| The question | Tool | Required arguments |
|---|---|---|
| What sequence do these reads come from, with no reference to map them to? | [`assemble_reads`](tools/cloning.md#assemble_reads) | `reads` |

### BAM & SAM

| The question | Tool | Required arguments |
|---|---|---|
| How well do the reads in this window agree with the reference beneath them? | [`alignment_agreement`](tools/phylo.md#alignment_agreement) | none by name; see its entry |
| Which reads, what depth and what pairing does this window of the BAM or SAM hold? | [`alignment_window`](tools/phylo.md#alignment_window) | none by name; see its entry |

### Contamination screen

| The question | Tool | Required arguments |
|---|---|---|
| Which stretches of this sequence should a similarity search not seed on? | [`mask_sequence`](tools/analyze.md#mask_sequence) | none by name; see its entry |
| Does this sequence carry vector, adapter, linker or primer contamination from UniVec, and how strong is each match? | [`screen_contamination`](tools/crispr.md#screen_contamination) | none by name; see its entry |

### Methylation & base modification

| The question | Tool | Required arguments |
|---|---|---|
| How modified is each CpG (or other context) in this region, on each strand and haplotype, according to these reads' MM/ML calls? | [`call_base_modifications`](tools/sequencing.md#call_base_modifications) | `alignment_sam` |
| What fraction of reads reads each cytosine of this region as methylated, per context and strand, in this bisulfite or EM-seq library? | [`call_bisulfite_methylation`](tools/sequencing.md#call_bisulfite_methylation) | `alignment_sam` |
| Which bases of this reference make the polymerase pause longer than unmodified DNA would according to these PacBio subreads' kinetics, which modification (m6A, m4C, 5mC) explains each pause, and in what fraction of the molecules? | [`detect_kinetic_modifications`](tools/sequencing.md#detect_kinetic_modifications) | `alignment_sam` |
| Which sequence motifs are methylated in this genome, on which base, and which known methyltransferase specificities do they match? | [`discover_methylation_motifs`](tools/protein.md#discover_methylation_motifs) | `pileup_bedmethyl` |
| Does the methylation level depend on the position along the read in this bisulfite library, and which read ends should be left out of calling? | [`profile_methylation_bias`](tools/sequencing.md#profile_methylation_bias) | `alignment_sam` |
| Is each molecule over this region methylated as a whole, unmethylated as a whole, or partly, and do the reads fall into separate populations? | [`summarise_read_methylation`](tools/sequencing.md#summarise_read_methylation) | `alignment_sam` |

### Dot plots

| The question | Tool | Required arguments |
|---|---|---|
| Which members of this sequence set share material with which, as an all-against-all grid of dot plots? | [`dot_plot_grid`](tools/phylo.md#dot_plot_grid) | `sequences` |

### cgMLST typing

| The question | Tool | Required arguments |
|---|---|---|
| Which loci do these genomes define, and which of them does nearly every genome carry? | [`build_cgmlst_scheme`](tools/analyze.md#build_cgmlst_scheme) | `genomes` |
| Which allele does each strain carry at each locus of this scheme, and why has a locus none? | [`call_cgmlst_alleles`](tools/analyze.md#call_cgmlst_alleles) | `scheme`, `cds` |
| How many loci separate these strains, and which strain is each one closest to? | [`compare_strain_profiles`](tools/analyze.md#compare_strain_profiles) | none by name; see its entry |
| What are this scheme’s loci and alleles today, and under what terms? | [`fetch_typing_scheme`](tools/data.md#fetch_typing_scheme) | `organism`, `scheme` |
| Which typing schemes exist for this organism, and how large is each? | [`list_typing_schemes`](tools/data.md#list_typing_schemes) | none by name; see its entry |

### Variants

| The question | Tool | Required arguments |
|---|---|---|
| What sequence results from substituting this called ALT allele? | [`apply_variant_call`](tools/variants.md#apply_variant_call) | `sequence`, `contig`, `pos` |
| Which records of this VCF or BCF match this query? | [`read_variant_calls`](tools/variants.md#read_variant_calls) | none by name; see its entry |
| Which of these calls does the published quality policy clear, which need Sanger, and which need a copy-number method instead? | [`triage_variant_confirmation`](tools/variants.md#triage_variant_confirmation) | `variants` |
| What does bcftools stats say about this call set? | [`variant_call_summary`](tools/variants.md#variant_call_summary) | none by name; see its entry |
| What does each call in this VCF do to the transcripts of its reference? | [`variant_consequences`](tools/variants.md#variant_consequences) | none by name; see its entry |

### Copy number

| The question | Tool | Required arguments |
|---|---|---|
| What genes, transcripts and dosage-sensitive regions does this genomic region overlap or contain? | [`annotate_region`](tools/design.md#annotate_region) | `build`, `chromosome`, `start`, `end` |
| What does this window of the genome hold: bands, transcripts and nuclease sites? | [`browse_region`](tools/variants.md#browse_region) | `assembly` |
| What major and minor allele copy number does each segment carry? | [`copy_number_allele_split`](tools/variants.md#copy_number_allele_split) | none by name; see its entry |
| Which copy-number events do two samples share, and which only one carries? | [`copy_number_compare`](tools/variants.md#copy_number_compare) | `compare` |
| Which gains, losses and runs of homozygosity did the file's producer call? | [`copy_number_findings`](tools/variants.md#copy_number_findings) | none by name; see its entry |
| Where is heterozygosity lost, recomputed from the array's own genotype calls? | [`copy_number_loh`](tools/variants.md#copy_number_loh) | none by name; see its entry |
| Which mosaic fraction class is each region of this chromosome closest to? | [`copy_number_mosaicism`](tools/variants.md#copy_number_mosaicism) | none by name; see its entry |
| What does this Affymetrix copy-number file hold: algorithm, array, data sets and per-marker values? | [`copy_number_read`](tools/variants.md#copy_number_read) | none by name; see its entry |
| Which of the sample's own calls fall in each ClinGen curated region? | [`copy_number_regions`](tools/variants.md#copy_number_regions) | none by name; see its entry |
| Where are the breakpoints in this chromosome's copy-number signal, by each method named? | [`copy_number_segment`](tools/variants.md#copy_number_segment) | none by name; see its entry |
| What somatic-mutation calls does this array result carry? | [`copy_number_somatic`](tools/variants.md#copy_number_somatic) | none by name; see its entry |

### RNA-seq & enrichment

| The question | Tool | Required arguments |
|---|---|---|
| Differential expression from raw RNA-seq read counts, by one of the three standard count models. | [`differential_expression`](tools/discovery.md#differential_expression) | `counts`, `samples` |
| Competitive gene set test that accounts for inter-gene correlation (camera; Wu & Smyth 2012), as limma 3.68.5 runs it: is a set more differentially expressed than the genes outside it, with the variance of its mean statistic inflated by the correlation between its genes instead of treating them as independent. | [`gene_set_camera`](tools/discovery.md#gene_set_camera) | `geneSets` |
| Preranked gene set enrichment analysis (GSEA; Subramanian et al. 2005) with fgsea's multilevel p-values (Korotkevich et al.), either as clusterProfiler's GSEA() runs it (enrichit 0.2.6, with q-values; or its fixed-count or adaptive sample and permute tests) or as fgsea 1.38 itself runs it (fgseaMultilevel, or fgseaSimple with a permutation count): weighted running-sum enrichment score, normalized ES against size-matched permutations, multilevel Monte Carlo p-values down to eps, adjusted p, log2err, rank at maximum, leading-edge genes. | [`gene_set_enrichment`](tools/discovery.md#gene_set_enrichment) | `ranked`, `geneSets` |
| Over-representation analysis (ORA): which gene sets hold more of a gene list than chance, by the one-sided hypergeometric test against a background, as clusterProfiler's enricher() runs it (enrichit 0.2.6). | [`gene_set_overrepresentation`](tools/discovery.md#gene_set_overrepresentation) | `genes`, `geneSets` |
| Which gene sets do GO or Reactome define for this organism right now? | [`resolve_gene_sets`](tools/discovery.md#resolve_gene_sets) | `organism` |
| Which genes should normalise my validation qPCR, and which should it measure? | [`select_reference_genes`](tools/analyze.md#select_reference_genes) | `tpm` |

### Splice junctions

| The question | Tool | Required arguments |
|---|---|---|
| Which introns do these RNA reads splice out, how often, on which strand, are they annotated, which ones compete for a splice site, which alternative-splicing events does the annotation hold, for full-length reads, which whole isoforms do the reads carry, given a donor sequence, which acceptors is it trans-spliced to, and, given genomic DNA reads, which gaps are deletions rather than splicing? | [`analyze_splice_junctions`](tools/sequencing.md#analyze_splice_junctions) | `alignment_sam` |
| Which intron clusters are spliced differently between these two groups of samples, how strongly, and which introns gain or lose usage? | [`test_differential_splicing`](tools/discovery.md#test_differential_splicing) | `counts_table`, `groups` |

### RNA editing

| The question | Tool | Required arguments |
|---|---|---|
| Which positions does the RNA read differently from the genome, and what does each change do to the protein? | [`call_rna_editing`](tools/sequencing.md#call_rna_editing) | `rna_sam` |

### Ribosome profiling

| The question | Tool | Required arguments |
|---|---|---|
| Where in these footprints is the ribosome's P site, are they 3-nt periodic, and which ORFs on this transcript are translated? | [`profile_ribosome_footprints`](tools/sequencing.md#profile_ribosome_footprints) | `alignment_sam` |
| Does a ribosome change frame, read through a stop codon, or translate a short ORF on any of these transcripts? | [`scan_noncanonical_translation`](tools/sequencing.md#scan_noncanonical_translation) | `coverage_plus_wig`, `coverage_minus_wig`, `genome_fasta`, `annotation_gtf` |
| Do these reads end at regular intervals, at which period and in which register, and do they end at a fixed distance from a motif? | [`scan_read_end_periodicity`](tools/sequencing.md#scan_read_end_periodicity) | none by name; see its entry |
| Do these small RNAs show a 10-nt ping-pong overlap, and how are their lengths and strands distributed? | [`scan_small_rna_signature`](tools/sequencing.md#scan_small_rna_signature) | `alignment_sam` |

### Protein properties

| The question | Tool | Required arguments |
|---|---|---|
| Which stretches of this protein does FoldIndex predict unfolded? | [`protein_disorder`](tools/protein.md#protein_disorder) | `protein` |
| Which windows of this protein look transmembrane, globular or surface-seeking on an Eisenberg hydrophobic-moment plot? | [`protein_membrane_profile`](tools/protein.md#protein_membrane_profile) | `protein` |
| How does a chosen physicochemical scale vary along this protein? | [`protein_profile`](tools/protein.md#protein_profile) | `protein` |

### Domains & motifs

| The question | Tool | Required arguments |
|---|---|---|
| Which of these subject proteins resemble this one, by a profile built from its SMART domains? | [`delta_blast_smart`](tools/protein.md#delta_blast_smart) | `protein` |
| Which short linear motifs from ELM does this protein carry, after ELM's own filters? | [`find_linear_motifs`](tools/protein.md#find_linear_motifs) | `protein` |
| Which of these profile HMMs does the protein carry, in which domains, with what E-values? | [`hmmscan`](tools/analyze.md#hmmscan) | none by name; see its entry |
| Which proteins in this database are homologs of the query, including the remote ones an iterated profile finds and a single search misses? | [`jackhmmer`](tools/analyze.md#jackhmmer) | none by name; see its entry |
| Which catalytic, binding and interface residues do member databases annotate in this protein's domains? | [`lookup_residue_sites`](tools/protein.md#lookup_residue_sites) | `accession` |
| Which conserved domains does NCBI's CD-Search find in this protein? | [`rps_blast_cdd`](tools/protein.md#rps_blast_cdd) | none by name; see its entry |
| Which SMART domain models does this protein hit? | [`rps_blast_smart`](tools/protein.md#rps_blast_smart) | `protein` |
| Which SMART domains does this DNA encode in any of its six frames? | [`rpstblastn_smart`](tools/protein.md#rpstblastn_smart) | none by name; see its entry |

### Protein families

| The question | Tool | Required arguments |
|---|---|---|
| Which proteins does this database hold for this query, organism or accession list? | [`fetch_proteins`](tools/protein.md#fetch_proteins) | none by name; see its entry |
| Does this set of proteins hold a homologue of the query, how alike are they, and which residues align? | [`search_proteins`](tools/protein.md#search_proteins) | `query` |

### Proteomics

| The question | Tool | Required arguments |
|---|---|---|
| What is the posterior probability that each protein, group and match is present? | [`bayesian_protein_inference`](tools/protein.md#bayesian_protein_inference) | `psms`, `database` |
| Which theoretical fragment ions does this peptide give, at each charge? | [`fragment_ions`](tools/analyze.md#fragment_ions) | `sequence` |
| Which proteins do these peptide-spectrum matches support, and which cannot be told apart? | [`infer_proteins`](tools/protein.md#infer_proteins) | `psms`, `database` |
| What coarse isotope pattern does this peptide or formula show: the heights and masses of M, M+1, M+2 and beyond? | [`isotope_envelope`](tools/analyze.md#isotope_envelope) | none by name; see its entry |
| Which isotopic composition is this peptide most likely to carry, and how abundant is it? | [`isotopic_composition`](tools/analyze.md#isotopic_composition) | `sequence` |
| Where on this record did these peptides come from, and which of them does its annotation fail to explain? | [`place_peptides_on_record`](tools/crispr.md#place_peptides_on_record) | `peptides` |
| How much of each spectrum's peptide, and of each protein, came from each labeled sample? | [`quantify_reporters`](tools/pipelines.md#quantify_reporters) | `run`, `kit` |
| What spectra does this MGF file hold? | [`read_mgf`](tools/analyze.md#read_mgf) | `text` |
| What spectra, precursors and acquisition metadata does this mzML run hold? | [`read_mzml`](tools/analyze.md#read_mzml) | `text` |
| How well does this MS/MS spectrum match this peptide, by X!Tandem HyperScore? | [`score_spectrum`](tools/analyze.md#score_spectrum) | `peptide`, `mz`, `intensity` |
| Which peptide of this protein database does each spectrum of the run match best, and how many matches can be trusted? | [`search_spectra`](tools/data.md#search_spectra) | `run`, `database` |
| What q-value does each peptide-spectrum match get by target-decoy competition, and how many pass a threshold? | [`target_decoy_qvalues`](tools/analyze.md#target_decoy_qvalues) | `scores`, `isDecoy` |

### Metabolomics

| The question | Tool | Required arguments |
|---|---|---|
| How much of the variation in this table is the instrument, and what is left without it? | [`correct_metabolite_drift`](tools/analyze.md#correct_metabolite_drift) | `table`, `groups` |
| Which of the molecules fragmented in this run are related to each other? | [`network_metabolite_spectra`](tools/analyze.md#network_metabolite_spectra) | `mzml` |

### Antibodies

| The question | Tool | Required arguments |
|---|---|---|
| Which known loop conformation does each CDR of this antibody's variable domain most likely adopt? | [`antibody_canonical_classes`](tools/protein.md#antibody_canonical_classes) | `protein` |
| Which immunoglobulin gene and allele is this chain's constant region, and where does each IMGT domain sit on it? | [`antibody_isotype`](tools/protein.md#antibody_isotype) | `protein` |
| Which sequence liabilities does this variable domain carry, and in which IMGT region does each sit? | [`antibody_liabilities`](tools/protein.md#antibody_liabilities) | `protein` |
| What are an assembled Fab's or IgG's mass, isoelectric point, charge at a pH, and extinction coefficient reduced and oxidised? | [`antibody_molecule`](tools/protein.md#antibody_molecule) | `heavy`, `light` |
| Which residues of this variable domain are unusual at their IMGT position, measured against the species' germline alleles or an expressed repertoire? | [`antibody_position_frequencies`](tools/protein.md#antibody_position_frequencies) | `protein` |
| How do these antibodies' heavy (or light) variable domains differ position by position, and how do their lengths, pI, charge, hydropathy, extinction and CDR charge compare? | [`compare_antibodies`](tools/analyze.md#compare_antibodies) | none by name; see its entry |
| Which human germline framework accepts this domain's CDRs, and what is the grafted sequence? | [`graft_antibody_cdrs`](tools/protein.md#graft_antibody_cdrs) | `protein` |

### Structure comparison

| The question | Tool | Required arguments |
|---|---|---|
| Do these structures share one fold, which residues line up across all of them, where is their common core, and which member fits the family least? | [`align_structure_family`](tools/phylo.md#align_structure_family) | `structures` |
| Do these two protein or nucleic-acid chains (or whole complexes) share a fold, how much of it, and which residues and chains correspond? | [`align_structures`](tools/phylo.md#align_structures) | `moving_structure`, `reference_structure` |
| Does this model complex put its chains together the way the native complex does, interface by interface, and how good is it by the CAPRI criteria? | [`compare_interfaces`](tools/analyze.md#compare_interfaces) | `model_structure`, `native_structure` |
| Where in the fold do these residues sit, and which of them are on an interface? | [`place_sites_on_structure`](tools/analyze.md#place_sites_on_structure) | `structure`, `sites` |
| Which known structures share the fold of this chain? | [`search_fold_databases`](tools/data.md#search_fold_databases) | `structure` |

### Structure files & complexes

| The question | Tool | Required arguments |
|---|---|---|
| What is in this structure file: chains, sequences, ligands, solvent, disulfides, modified residues, B-factors, cell, resolution and experiment? | [`read_structure`](tools/analyze.md#read_structure) | `text` |
| Which antibody residues touch which antigen residues in this complex, how close, and what kind of interaction is each? | [`antibody_antigen_contacts`](tools/protein.md#antibody_antigen_contacts) | `text` |

### Cheminformatics

| The question | Tool | Required arguments |
|---|---|---|
| Which pairs of similar molecules differ most in activity (SALI)? | [`activity_cliffs`](tools/chem.md#activity_cliffs) | `molecules`, `activities` |
| What are this molecule's RDKit descriptors, drug-likeness rule results and structural alerts? | [`assess_small_molecule`](tools/chem.md#assess_small_molecule) | `molecule` |
| Which tautomers does this molecule have, and which is canonical? | [`canonical_tautomer`](tools/chem.md#canonical_tautomer) | `molecule` |
| How do these molecules cluster, or which are most diverse, on Morgan fingerprints? | [`cluster_molecules`](tools/chem.md#cluster_molecules) | `molecules` |
| How similar are these two molecules under each fingerprint? | [`compare_molecules`](tools/chem.md#compare_molecules) | `molecule`, `other` |
| What R-groups does each molecule carry on this core? | [`decompose_r_groups`](tools/chem.md#decompose_r_groups) | `molecules`, `core` |
| Which protonation states does this molecule take across this pH window? | [`enumerate_protonation_states`](tools/chem.md#enumerate_protonation_states) | `molecule` |
| What products does this reaction SMARTS give over these reactants? | [`enumerate_reaction`](tools/chem.md#enumerate_reaction) | `reactants` |
| What is the largest substructure all of these molecules share? | [`find_common_substructure`](tools/analyze.md#find_common_substructure) | `molecules` |
| What 3D conformers does this molecule take, and how is each scored? | [`generate_conformers`](tools/chem.md#generate_conformers) | `molecule` |
| What is this modified oligo, strand by strand, and how do its strands pair? | [`helm_oligo`](tools/analyze.md#helm_oligo) | none by name; see its entry |
| Where does each molecule sit on the principal components of the property table or fingerprint bits? | [`map_chemical_space`](tools/chem.md#map_chemical_space) | `molecules` |
| Which reactant atom does each product atom come from? | [`map_reaction_atoms`](tools/chem.md#map_reaction_atoms) | `reaction` |
| Which pairs of these molecules differ by one small change? | [`matched_molecular_pairs`](tools/chem.md#matched_molecular_pairs) | `molecules` |
| What is the scaffold network of these molecules? | [`scaffold_network`](tools/chem.md#scaffold_network) | `molecules` |
| How does each structure of this library fare against these rules and alerts? | [`screen_molecule_library`](tools/crispr.md#screen_molecule_library) | `molecules` |
| Which of these molecules contain this SMARTS substructure? | [`search_molecule_library`](tools/chem.md#search_molecule_library) | `molecules`, `smarts` |
| Write these molecules as one structure file. | [`write_structure_library`](tools/chem.md#write_structure_library) | `molecules` |

### Flow & mass cytometry

| The question | Tool | Required arguments |
|---|---|---|
| How many events fall in each gated population of this FCS file, and what are their per-channel intensities? | [`analyze_flow_cytometry`](tools/analyze.md#analyze_flow_cytometry) | none by name; see its entry |
| What are the cell-cycle phases and DNA content in this DNA-stained sample? | [`analyze_flow_cytometry_ploidy`](tools/analyze.md#analyze_flow_cytometry_ploidy) | none by name; see its entry |
| Where would openCyto place its automated gates on these two channels, and how many events fall on each side? | [`auto_gate_flow_cytometry`](tools/analyze.md#auto_gate_flow_cytometry) | none by name; see its entry |
| How does each population change across samples, and between groups of samples? | [`batch_flow_cytometry`](tools/analyze.md#batch_flow_cytometry) | none by name; see its entry |
| Which bead population is each event, and how does each channel map to MEF? | [`calibrate_flow_cytometry_beads`](tools/analyze.md#calibrate_flow_cytometry_beads) | `tube`, `mef` |
| Which stretches of this acquisition were unstable, and which events should be removed? | [`check_flow_cytometry_quality`](tools/analyze.md#check_flow_cytometry_quality) | none by name; see its entry |
| Which population would a model trained on the gated ones assign each event to, or where does the density put a 2-D gate? | [`classify_flow_cytometry_events`](tools/analyze.md#classify_flow_cytometry_events) | none by name; see its entry |
| Which clusters do the events of this population form, and how large is each? | [`cluster_flow_cytometry_events`](tools/analyze.md#cluster_flow_cytometry_events) | none by name; see its entry |
| Which cell populations does FlowSOM find in this file, and how large is each? | [`cluster_flow_cytometry_flowsom`](tools/analyze.md#cluster_flow_cytometry_flowsom) | none by name; see its entry |
| Which cell populations does SPADE find in this file, and how are they related? | [`cluster_flow_cytometry_spade`](tools/analyze.md#cluster_flow_cytometry_spade) | none by name; see its entry |
| Does this channel differ between these two populations, and by which test? | [`compare_flow_cytometry_populations`](tools/variants.md#compare_flow_cytometry_populations) | none by name; see its entry |
| Where must each cell move so that the batches agree within every group of similar cells, without a control sample? | [`correct_flow_cytometry_batches_cycombine`](tools/analyze.md#correct_flow_cytometry_batches_cycombine) | `sample_sheet` |
| Which barcoded sample does each event of a pooled mass cytometry acquisition belong to? | [`debarcode_mass_cytometry`](tools/design.md#debarcode_mass_cytometry) | none by name; see its entry |
| Which cell populations change in abundance between two groups of samples? | [`differential_abundance_flow_cytometry`](tools/discovery.md#differential_abundance_flow_cytometry) | `sample_sheet`, `condition` |
| How much does each metal channel of this mass cytometry panel spill into the others? | [`estimate_cytof_spillover`](tools/analyze.md#estimate_cytof_spillover) | `beads`, `masses` |
| Which transform parameters does this data itself support? | [`estimate_flow_cytometry_scale`](tools/analyze.md#estimate_flow_cytometry_scale) | none by name; see its entry |
| What spectral signatures do these single-stain controls imply? | [`estimate_spectra_from_controls`](tools/analyze.md#estimate_spectra_from_controls) | `tubes`, `groups`, `autofluorescence` |
| What spillover matrix do these compensation controls imply? | [`estimate_spillover_from_controls`](tools/analyze.md#estimate_spillover_from_controls) | `tubes` |
| Give me this population's events as a file another tool can open. | [`export_flow_cytometry_population`](tools/variants.md#export_flow_cytometry_population) | none by name; see its entry |
| Which autofluorescence profiles does this unstained sample hold? | [`extract_autofluorescence_spectra`](tools/analyze.md#extract_autofluorescence_spectra) | `unstained`, `spectral_matrix` |
| How much does each fluorophore’s spectrum vary from cell to cell, and which fluorophores need per-cell optimization? | [`extract_spectral_variants`](tools/variants.md#extract_spectral_variants) | `unstained`, `spectral_matrix`, `controls` |
| What share of these DNA-stained cells is in G1, S and G2/M? | [`fit_flow_cytometry_cell_cycle`](tools/analyze.md#fit_flow_cytometry_cell_cycle) | none by name; see its entry |
| Which cytokine combinations respond to stimulation in each subject, and how polyfunctional is the response? | [`fit_flow_cytometry_compass`](tools/analyze.md#fit_flow_cytometry_compass) | none by name; see its entry |
| How many divisions have these dye-labeled cells gone through, and what share sits in each generation? | [`fit_flow_cytometry_proliferation`](tools/analyze.md#fit_flow_cytometry_proliferation) | none by name; see its entry |
| Which developmental paths run through these clusters, and how far along each path is every event? | [`fit_flow_cytometry_trajectory`](tools/analyze.md#fit_flow_cytometry_trajectory) | none by name; see its entry |
| How does this channel change over the acquisition, and what are its peak, slope and area in each time range? | [`flow_cytometry_kinetics`](tools/analyze.md#flow_cytometry_kinetics) | none by name; see its entry |
| What would every Infinity marker of the screen read on each cell, from the backbone alone? | [`impute_flow_cytometry_infinity`](tools/analyze.md#impute_flow_cytometry_infinity) | none by name; see its entry |
| How much did the instrument's sensitivity drift over these acquisitions, and what are the counts with that drift taken out? | [`normalize_cytof_beads`](tools/analyze.md#normalize_cytof_beads) | none by name; see its entry |
| Do the same populations sit at the same place on each channel across these samples, and if not, by how much must each be moved? | [`normalize_flow_cytometry_batch`](tools/analyze.md#normalize_flow_cytometry_batch) | none by name; see its entry |
| How must each batch be moved so that its control sample matches the others, and what does that do to the samples of that batch? | [`normalize_flow_cytometry_cytonorm`](tools/analyze.md#normalize_flow_cytometry_cytonorm) | `sample_sheet` |
| What does this file support, read before any question is asked? | [`synthesize_flow_cytometry`](tools/analyze.md#synthesize_flow_cytometry) | none by name; see its entry |
| Which cell types sit next to each other more, or less, often than a random arrangement of the same cells? | [`test_cytometry_spatial_interactions`](tools/analyze.md#test_cytometry_spatial_interactions) | none by name; see its entry |

### Bench calculations

| The question | Tool | Required arguments |
|---|---|---|
| What do I pipette, in what order, to set this build up at the bench? | [`plan_reaction_setup_sheet`](tools/chem.md#plan_reaction_setup_sheet) | none by name; see its entry |

### Everyday sequence work

| The question | Tool | Required arguments |
|---|---|---|
| What is the minimum-free-energy secondary structure of this sequence, and its free energy? | [`fold_rna`](tools/analyze.md#fold_rna) | `seq` |
| Which rho-independent terminators does this bacterial sequence carry, and how good is each hairpin and tail? | [`scan_intrinsic_terminators`](tools/analyze.md#scan_intrinsic_terminators) | none by name; see its entry |

### Pipelines & checks

| The question | Tool | Required arguments |
|---|---|---|
| Would this workflow graph run? | [`validate_workflow`](tools/pipelines.md#validate_workflow) | `graph` |
| Read one window of an answer that came back cut to the size budget: the tool, the same arguments, the field its notice named, and which items or characters to return. | [`read_answer_window`](tools/pipelines.md#read_answer_window) | `tool`, `field` |
| A record of the work so far that a colleague can open without this conversation: pass each call you made (tool, arguments, receipt) and get a Jupyter notebook whose cells re-run them, or a Markdown log. | [`export_run_record`](tools/pipelines.md#export_run_record) | `runs` |
| Does every row of this table satisfy the rule, and which rows broke it? | [`check_rows`](tools/analyze.md#check_rows) | `items` |
| Which rows of this table meet the condition, and how many were dropped? | [`filter_items`](tools/analyze.md#filter_items) | `items` |
| What is this table column's summary: its largest, smallest, median, mean or spread, overall or per group? | [`summarize_rows`](tools/analyze.md#summarize_rows) | `items` |

### Getting data in

| The question | Tool | Required arguments |
|---|---|---|
| Which bundled sample files can a project start from? | [`list_samples`](tools/data.md#list_samples) | none by name; see its entry |

### Clone picks

| The question | Tool | Required arguments |
|---|---|---|
| Which of these edited clones should be carried forward, and which discarded or read again? | [`pick_edited_clones`](tools/sequencing.md#pick_edited_clones) | `control`, `clones`, `guides` |

### Design check

| The question | Tool | Required arguments |
|---|---|---|
| Should this construct, assembly or primer set go to the bench, and what exactly would I change so it can? | [`check_design`](tools/cloning.md#check_design) | none by name; see its entry |

### Genome comparison

| The question | Tool | Required arguments |
|---|---|---|
| Which stretches and genes do these genomes share, which are inverted or missing, and which genomes are most alike? | [`compare_genomes`](tools/analyze.md#compare_genomes) | none by name; see its entry |

### Immune repertoire

| The question | Tool | Required arguments |
|---|---|---|
| Which germline V, D and J genes did this read rearrange, where are its framework and CDR regions, and is it productive? | [`assign_vdj`](tools/analyze.md#assign_vdj) | none by name; see its entry |
| Which of these rearrangements descend from the same original V(D)J recombination, and at what distance was that decided? | [`define_clones`](tools/analyze.md#define_clones) | `rearrangements` |
| Within this clone, which sequence gave rise to which, and how many mutations lie on each branch? | [`lineage_tree`](tools/phylo.md#lineage_tree) | `rearrangements` |
| How diverse is this repertoire, how completely was it sampled, and which germline genes does it use? | [`repertoire_diversity`](tools/analyze.md#repertoire_diversity) | `rearrangements` |
| How much somatic hypermutation does each read carry against its germline, and is it replacing amino acids or silent? | [`repertoire_mutations`](tools/analyze.md#repertoire_mutations) | `rearrangements` |

### Strain archive

| The question | Tool | Required arguments |
|---|---|---|
| What do I grow, what do I mix it with, where does the vial go, and what does the log say it rests on? | [`plan_glycerol_stock`](tools/cloning.md#plan_glycerol_stock) | none by name; see its entry |

### Transformation

| The question | Tool | Required arguments |
|---|---|---|
| Which plates do I pour, how much do I spread on them, and what do I plate beside them? | [`plan_transformation_selection`](tools/cloning.md#plan_transformation_selection) | none by name; see its entry |

### Variant shortlist

| The question | Tool | Required arguments |
|---|---|---|
| Which calls in this cohort are worth bench time, what does each one rest on, and what experiment would settle it? | [`shortlist_cohort_variants`](tools/variants.md#shortlist_cohort_variants) | `vcf` |
<!-- REST:END -->

## How much of this was checked by running it

**All 156 rows of the hand-written tables have been called against the live server** (the generated tables
under *Every other tool* have not). The 21 under *Assays and curves*, *Images* and
*Single cells, metabolites and variant scans* were added on 2026-12-24 and each ran on real published data. Of the
136 written before them, 23 went first — every sixth row, counted
down the table in the order above, chosen that way before any of them was run so the sample could
not be picked for being easy — and the remaining 113 followed, each with the arguments its own input
schema declares. The point of the second pass was not a real answer from every tool, which several
cannot give without real data, but confirmation that the arguments in the row are the ones the
server accepts, and that someone with no open project can get that far.

**39 rows were wrong and have been corrected: 11 of the first 23, and 28 of the other 113.** The
first 23 are accounted for in the commit that added this file: six named the wrong argument, three
claimed an open project was needed, one needed a contact email, and in one the test input was wrong
rather than the row. The 28 from the second pass:

| what was wrong | rows | examples |
|---|---|---|
| **the row wrongly implied an open project** | 12 | every Sanger trace tool, and the rows that take several records. Pass the .ab1 in `_files` and name it in `document` and they all run: `trim_trace`, which the first pass recorded as unreachable, returns a trimmed read. That correction is the second pass's own, against the first pass's claim |
| the row was short of a required argument | 6 | `relative_expression` also needs `reference_gene`; `crispr_analyze_screen` needs `control_columns`; `design_knockout_package` needs its target span and arm length; `scrub_restriction_sites` needs a codon table and takes no `enzymes` |
| the row named the wrong argument or the wrong type | 4 | `find_primer_snps` wants `position` as the string `chr:pos`; `select_substitution_model` wants plain sequences, not records; `draw_gel` wants `{name, lengths}` objects where `run_gel_plate` wants lists |
| the row did not say what shape the table must be | 3 | `rank_reference_genes` needs Target, Sample and Cq columns; `classify_droplets` needs Ch1 then Ch2, one row per droplet; `population_fst` needs a `sample` header |
| the tool needs something only you can give | 1 | `check_primer_specificity` needs a contact email, which EBI requires as an abuse contact |
| the tool cannot run here at all | 1 | `protein_topology`: the server no longer lists it, so its row is gone |
| the wording was loose | 1 | `peptide_mass` takes a peptide, with ProForma tags allowed |

**One row is limited and says so:** `fetch_article` cannot read anything outside Europe PMC's open-access
subset. `protein_topology`, which only the browser workbench can run, was left out of the server's
listing on 2026-12-24 and out of this index with it.

**What this does and does not tell you.** Every tool name resolves against the live catalogue and
every row's arguments have now been put to the server and accepted, so no
row sends you at a tool that does not exist or an argument it does not take. What a passing call does not prove is that the tool
answers the task in the left-hand column well, or that the defaults suit your molecule: for that,
read the tool's own page under [tools/](tools/README.md).
