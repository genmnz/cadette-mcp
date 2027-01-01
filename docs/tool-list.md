# Every tool, as plain text

All **493** tools `tools/list` serves, each once, as `name: what it answers`, for pasting into a form or a prompt. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. Arguments and outputs: [tool reference](tools/README.md).

## Novelty discovery

```text
audit_cds_annotations: Does every annotated CDS of a map translate cleanly from its own bases and genetic code?
cancel_research_run: Which pending hypotheses of a research run should never run?
check_assay_decay: How often do a published assay's oligos mismatch the genomes circulating now, and where in each oligo do the mismatches sit?
confirm_literature_hit: Has a paper someone read already reported this supported hypothesis?
describe_discovery_corpus: What does a discovery corpus hold, before any test is run on it?
discover_annotation_contradictions: Which signal peptides or transmembrane segments in reviewed human UniProt does a sequence predictor contradict?
discover_codon_outliers: Which genes of a genome use synonymous codons in a way the genome's own average does not explain?
discover_defect_rates: How often does a published plasmid map carry each auditable defect, and is any of them as common as the design errors a published survey measured?
discover_flag_rates: How often does a corpus of maps carry a cryptic promoter, splice site or synthesis-breaking repeat more extreme than chance?
discover_gene_tree_discordance: Which genes' own alignments reject the species tree (Shimodaira-Hasegawa test against its nearest-neighbour rearrangements)?
discover_reference_stability: Are candidate reference genes more or less variable across human tissues than genes of the same abundance?
discover_site_avoidance: Which exact restriction sites does each sequence carry far less, or far more, often than a stated null predicts?
discover_target_validation: Does the evidence in a set of gene-level tables support a hypothesis that one gene drives a phenotype, by sequential falsification?
discover_tree_incongruence: Do some loci of a multi-locus alignment have a different history from the rest (incongruence length difference test)?
list_research_runs: Which research runs are there, and what state is each in?
rank_next_tests: Which candidate experiment would teach the most about the hypothesis it is registered against, and how much of it is worth running?
research_run_status: What state is a research run in, and what would resuming it do?
resume_research_run: What verdicts does a research run reach once its failed, deferred and never-attempted hypotheses have run?
run_discovery_programme: Which pre-registered hypotheses does a program of falsification tests support, with the false discovery rate controlled across all of them?
test_against_shuffles: Is this motif, fold, reading frame or repeat more, or less, than this sequence's own composition gives by chance?
test_stratified_counts: Do these two factors go together within groups, and not only because the groups differ in both?
validate_gene_trait: Does public expression and GWAS evidence support a hypothesis that a gene is involved in a trait, by sequential falsification?
```

## Experimental design

```text
calculate_power: How many replicates does a planned test need to detect an effect, or what power, detectable effect or significance level does a fixed design give?
calculate_rnaseq_power: How many biological replicates, or how much sequencing depth, does an RNA-seq comparison need to detect a fold change in one gene?
estimate_effect_size: How large is the effect in pilot data, standardized, with a confidence interval, ready to size the full experiment?
plan_rnaseq_experiment: For an RNA-seq experiment testing thousands of genes at a target false discovery rate, how many biological replicates per group are needed, and what power does a given number give?
rank_tradeoffs: Which candidates in a table does no other candidate beat on every objective at once, how deep does each of the rest sit, and which candidate beats it?
simulate_rnaseq_power: For a two-group RNA-seq experiment analyzed with edgeR, what power and false discovery rate does each number of replicates actually achieve, for genes at each expression level, and how would more sequencing depth change it?
```

## Public data & literature

```text
extract_paper_facts: Which entities, accessions and reported values does this paper carry, verbatim?
fetch_article: Give me this paper's open-access full text.
fetch_clinvar_vcf: Which ClinVar records does this release VCF hold in this region?
fetch_record: Give me this accession's record from the archive named.
find_accessions: Which archive records does this text name?
find_assemblies: Which published genome assemblies, and which replicons in each, does NCBI hold for this organism?
find_single_cell_data: Which published single-cell files are there for this tissue, disease or study?
list_databases: Which authoritative databases are available, and what does each cover?
lookup_clinical: What does the authority named return for this clinical or translational question?
lookup_compound: What does the authority named return for this compound or drug?
lookup_gene: What does the authority named return for this gene or genomic region?
lookup_omics: What does the authority named return for this omics or regulation record?
lookup_ontology: What does the authority named return for this ontology term, pathway or cell type?
lookup_protein: What does the authority named return for this protein?
lookup_variant: What does the authority named return for this variant?
query_database: What does this authoritative database return for this query?
screen_literature: What did this search find, how many were duplicates, which records do the stated rules remove and why, and what is left for a reviewer to screen?
search_literature: What does the authority named return for this literature search?
search_literature_works: Which distinct papers do these literature providers return for this query?
search_records: Which archive records match this text?
```

## BLAST & EMBL-EBI services

```text
blast_project_sequences: Which of this project's own records carry this span, with what E-values?
blast_search: Which public sequences resemble this one, with what E-values?
build_blast_hit_network: At this identity cut-off, how many groups do these hits fall into?
build_blast_hit_tree: How do this search's hits relate to each other and to the query?
collect_ebi_job: What did this EMBL-EBI job find, or is it still running?
ebi_align: What does the EMBL-EBI reference tool named return for these sequences?
```

## Planning & decision support

```text
compare_targets: Of these genes, which is further along as a drug target, and on whose evidence?
compile_target_dossier: Is this gene worth pursuing as a drug target, and on whose evidence?
design_knockout_package: What does a complete knockout or knock-in build need: guides, an off-target census, a repair template with arms, screening primers outside the arms, the protocol, and what to buy?
rank_strategies: Which assembly chemistries can build a construct from these parts, and what does each cost and risk?
```

## Phylogenetics

```text
build_tree: What phylogeny do these aligned sequences support, under a distance, parsimony, maximum-likelihood or Bayesian method, with branch support?
compare_trees: How far apart are these trees over the same taxa, and what topology do they share?
export_tree: What does this tree look like in Newick, NEXUS, PhyloXML or NeXML?
select_substitution_model: Which substitution model do these data prefer, by AIC, AICc or BIC with Akaike weights?
test_tree_topologies: Of these candidate trees, which does the alignment reject, by the AU test and its companions?
transform_tree: What does this tree look like re-rooted, pruned, ladderized, or with weak branches collapsed?
tree_statistics: What shape does this tree have: tips, height, balance, the gamma statistic, lineages through time, and the patristic distances?
tree_taxon_annotations: What does this NeXML file say about each of its taxa?
```

## Selection (dN/dS)

```text
codon_pattern_null: Is this arrangement of codons beyond chance, given the protein it spells and the codons it spells it with?
codon_site_models: Does any site, or any site on one lineage, show more amino-acid-changing change than silent change, and which codons are they?
estimate_dn_ds: How fast have these coding sequences changed at amino-acid-altering sites relative to silent ones, pair by pair?
estimate_pool_pin_pis: Is each gene's within-sample diversity skewed toward amino-acid changes (πN/πS > 1) or away from them (purifying selection)?
mcdonald_kreitman_test: Is the ratio of amino-acid-changing to silent change the same within a species as between species, or has selection moved it?
```

## Repeats & mobile elements

```text
find_repeats: Where does this sequence repeat itself: which stems can fold back, which stretches are palindromic across a loop, which are tandem arrays of a period, which stretches occur again elsewhere in the same orientation, where a transposon's two inverted ends and the duplication beside them lie, and whether the sequenced molecules carry each annotated mobile element or have lost it, and does each end of the sequence reach a telomere?
```

## Genetic code inference

```text
infer_genetic_code: What does each of the 64 codons mean in this genome, which of them depart from the standard code, and which published translation table is it nearest?
```

## Gene finding

```text
find_genes: Where are the protein-coding, tRNA, tmRNA and other non-coding RNA genes on this unannotated prokaryotic sequence?
```

## Population genetics

```text
compare_phasings: How far apart are two phasings of one sample, and where do they disagree?
genotype_from_reads: What genotype do the reads support at each variant, how sure is that, and where does it disagree with the calls I have?
genotype_pca: What population structure do these genotypes show in their principal components, and how many components stand above noise?
haplotag_reads: Which haplotype did each read come from?
linkage_disequilibrium: How much linkage disequilibrium is there between each pair of biallelic sites, and which sites survive pruning?
phase_from_tagged_reads: Which haplotype carries each allele of the variants the first phasing left unphased?
phase_haplotypes: Which alleles of each heterozygous variant sit on the same chromosome copy, and over which stretches can that be said?
phase_polyploid_haplotypes: Which alleles sit together on each chromosome copy of a triploid, tetraploid or higher sample, and where does that become uncertain?
population_ancestry: What mixture of K ancestral populations does each sample look like, and which K does cross-entropy prefer?
population_diversity: How diverse is each population along this region, does its site-frequency spectrum depart from neutral equilibrium (Tajima's D), and how divergent are the populations from each other?
population_fst: How differentiated are these populations, per site and averaged, with a jackknife standard error?
population_site_stats: What are this call set's per-site and per-sample genotype statistics, including heterozygosity, F and the exact Hardy-Weinberg test?
remove_phasing: What are these calls with no phase in them?
split_reads_by_haplotype: Which reads belong to each haplotype, as separate files?
```

## Plasmid map

```text
enzyme_cut_counts: How many times does each enzyme cut this molecule?
```

## Digests & gels

```text
account_measured_bands: Which predicted fragment does each measured band account for, and what is missing?
check_methylation_block: Does the host's methylation block these enzymes at each of their sites on this molecule?
digest_fragments: Which fragments, with which ends, does a digest of this molecule produce?
digest_reaction_conditions: Which buffer, temperature, cofactors and heat inactivation does a digest with these enzymes need, by NEB's own data?
find_restriction_sites: Where do these enzymes cut this molecule, on which strand, and what end does each cut leave?
find_star_sites: Where else could these enzymes cut this molecule under star conditions, by REBASE's star-activity list and its one-base rule?
plan_diagnostic_digest: Which digest shows whether this clone is the right one, and what will I see if it is not?
read_gel_image: What sizes are the bands on this gel photograph, and do they match the digest planned?
run_gel_lane: Which bands, and in which DNA form, does a ladder, plasmid, digest or PCR lane of this molecule give?
run_gel_plate: Where does each band run on this agarose gel, lane by lane?
```

## Ligation

```text
ligate_fragments: What products do these fragments make when their ends are ligated (after any per-fragment digest)?
restriction_ligate: What products survive a one-pot restriction-ligation, where re-formed sites are cut again?
```

## Gibson & LIC

```text
assemble_multiple_inserts: Which construct does this backbone, opened at several sites, make with these inserts placed at once?
design_combinatorial_library: Which constructs does this set of part bins make, member by member, and which combinations did a design rule forbid?
design_gibson_primers: Which primers amplify each fragment with the 5' overhang that fuses it to its neighbour, Tm-matched within each pair?
design_ligation_independent_primers: Which primers amplify each fragment with the arm that makes a junction this method's chemistry can close, and is that arm one its own authority stands behind?
gibson_assemble: What construct do these fragments make when they are joined by their terminal homology (Gibson, NEBuilder, In-Fusion)?
ligation_independent_clone: What does this set of fragments give under LIC, SLIC, In-Fusion, CPEC or USER, and is the homology arm one the method's own authority stands behind?
```

## Golden Gate & MoClo

```text
build_assembly_report: What does DnaCauldron's assembly report say about this assembly result?
check_golden_gate_parts: Which of each part's Type-IIS sites are the flanking sites the assembly needs and which are internal sites that will mis-cut it?
design_fusion_site_primers: Which primers add a Type-IIS site, spacer and chosen overhang to a part on a Tm-matched annealing footprint?
design_overhang_set: Which overhang set of a given size ligates with high fidelity by measured data, keeping any junctions that cannot change?
design_split_sites: Where should one sequence be cut into Golden Gate fragments so that the overhangs the cuts create ligate efficiently and faithfully?
domesticate_part: Which silent codon changes remove a part's internal Type-IIS sites without changing its protein?
golden_gate_assemble: What construct do these parts make in a Type-IIS (Golden Gate, MoClo) reaction?
score_overhang_fidelity: What fraction of assemblies will ligate every junction correctly with this overhang set, by measured T4 ligase data?
```

## Recombination

```text
recombine: What products does a site-specific or homologous recombination between these molecules give (Gateway BP/LR, Cre/loxP, a serine integrase, homology arms, CRISPR knock-in)?
```

## Assembly plans

```text
assembly_plan_simulate: What final construct does a multi-level assembly plan give, each level's products becoming the next level's parts?
```

## Annotation

```text
auto_annotate: Which known parts (vector elements, origins, markers, tags, lox and att sites) does this sequence carry, and where?
discover_motifs: Which ungapped motifs do these sequences share more than chance allows, where are their sites, and which known transcription factors do they look like?
find_insertion_sequences: Which insertion sequences does this record carry, of which families, where exactly do they start and end, and which are whole enough to move?
match_part_by_sequence: Which published iGEM part carries exactly these bases?
```

## Feature files

```text
apply_feature_file: Which features from this GTF land on the record, and which do not fit?
```

## Construct provenance

```text
assemble_construct_dossier: What is the complete, evidenced record of this construct, and what is missing from it?
compare_constructions: Were these two constructs built the same way, step by step?
export_construction_record: Write this construct's recorded build as the document named.
get_construction_history: What was this construct built from, by which recorded operations?
history_protocol: What numbered bench protocol does a construct's build history describe?
```

## Submission & export

```text
build_addgene_deposit: Fill Addgene's deposit spreadsheet from this record.
build_deposit_pack: What does Addgene need to accept this construct, and what is still missing?
build_ena_submission: What flat file and manifest does ENA's Webin-CLI take for this record, and what would its validator refuse?
build_genbank_submission: What submission set (fasta with source modifiers and a feature table) does NCBI's table2asn take for this record, and what had to be refused or migrated?
export_map_svg: What does this molecule's map look like as a publication figure, circular or linear?
```

## Primer design

```text
build_oligo_order_pack: What exactly do I upload to order these oligos, and what in the design cannot be ordered as it stands?
check_primer_specificity: Do these primer pairs make products off their template, and which pair ranks best by it?
design_bisulfite_primers: Which BSP or MSP primers work on the bisulfite-converted strands, and where are the CpG islands?
design_codehop: Which hybrid degenerate-core primers does a block of aligned protein give, for homologues too diverged for nucleotide design?
design_degenerate_primers: Which degenerate primers amplify every member of this aligned family, and how much of it does each cover?
design_lamp_primers: Which four core LAMP oligos, and optional loop primers, does this template give, judged against PrimerExplorer V5's criteria?
design_oligo_plate_order: In which wells, in the supplier's own fill order, does an oligo set go on a plate order?
design_primer_pairs: Which primer pairs in this window score best on Tm, dimers, hairpins, 3' stability, repeats, clamp and specificity under these weights?
design_primers: Which primer pair amplifies this region, at what Tm, annealing temperature and cycling programme?
design_sequencing_primers: Which walk of primers reads this whole region, with what overlap, and what cannot be reached?
find_primer_snps: Which known dbSNP variants sit under these primers, and how far is each from the 3' end?
prepare_oligo_pool: What file do I upload to order these oligos as a Twist pool?
primer_check: Where does a primer anneal on this molecule, and how well does each site match?
screen_oligo_structure: Which oligos in a set form hairpins, self-dimers or cross-dimers, at any position and at the 3' end?
screen_primer_library: Which primers in this set give a clean product on these templates, and which pair distinguishes them?
```

## PCR simulation

```text
analyze_rt_pcr: Does this primer pair span an exon junction, and would genomic DNA amplify too?
fusion_pcr: What single product does overlap-extension PCR give from fragments that share terminal homology?
multiplex_pcr: What does a primer pool do on these templates: products, off-target binding, template-distinguishing pairs, and the dimer matrix?
pcr_amplify: What product does this primer pair amplify from the template?
plan_thermocycler_program: What cycling program does this amplicon need on this polymerase, by its manufacturer's protocol?
```

## Melting temperature

```text
melt_profile: How does this molecule melt: the helicity curve, its Tm50, and the domains that melt together behind each HRM peak?
melting_temperature: What is this oligo's melting temperature in this buffer under this model, step by step?
```

## qPCR & digital PCR

```text
analyze_melt_curves: What is each reaction's melting temperature, and does its melt show the product, an artifact, or no amplification?
bootstrap_cq: How tightly do one reaction's observations pin down its Cq, efficiency and fitted coefficients?
call_cq: What is each reaction's Cq and amplification efficiency, read off a fitted sigmoid under a named Cq definition?
check_qpcr_multiplex: Which of these qPCR assays can be pooled in one reaction, and which pair clashes?
check_scorpion_stem: Does a Scorpion probe's stem melt below the loop-target duplex by the margin the design needs?
classify_droplets: Which population (NN, NP, PN, PP) does each two-channel ddPCR droplet belong to, under a fixed grid, k-means or a k-nearest-neighbour vote?
design_qpcr_assay: Which primer pair and hydrolysis probe make a qPCR assay on this target, ranked by penalty?
discover_reference_concordance: Does a reference-gene stability ranking hold across conditions, and which candidates rank well everywhere?
estimate_detection_limits: How few copies does this qPCR assay detect reliably, and how few can it still count?
gate_droplets: What is the template concentration in each ddPCR well, from the raw droplet amplitudes rather than the instrument's count?
miqe_checklist: Which MIQE 2.0 items does a qPCR paper provide, and where, or why are they omitted?
normalize_across_runs: How much is each target changed against the controls, once several reference genes and the differences between plates are accounted for?
plan_qpcr_standards: What DNA do I order as the standard for this assay, and how do I dilute it to known copies per reaction?
propagate_uncertainty: How uncertain is a reported qPCR quantity, given the uncertainty of each measurement in it, and which measurement contributes most?
quantify_dpcr: What is the absolute concentration of a target from digital PCR partition counts, with a confidence interval?
quantify_pcr_for_publication: Which of these qPCR and digital PCR results can be published, with what uncertainty, and what must be reported with them?
rank_reference_genes: Which candidate reference genes are most stable on this plate, by geNorm, NormFinder, BestKeeper, comparative delta-Ct and their consensus?
read_eds_run: What run, plate, dyes and amplification curves does this QuantStudio .eds hold?
read_rdml_run: What does an RDML export hold, and what are one run's curves, Cq values, melts and partition counts as tables?
relative_expression: How much does a gene's expression change between groups, by delta-delta-Ct, delta-Ct or the standard-curve model, with a significance test on request?
simulate_taqman_curve: What amplification curve and Cq will a singleplex hydrolysis-probe qPCR assay draw, from its sequences and thermocycling programme?
```

## Fragment analysis

```text
size_fragments: What size in bases is each peak of this fragment run, against its own size standard?
```

## CRISPR

```text
crispr_analyze_screen: Which genes are hits in a pooled CRISPR screen, by gene-level Bayes factor?
crispr_design_guides: Which CRISPR guides can be made against this target, and how good is each one on-target and off-target?
crispr_design_library: Which oligos should be ordered for an sgRNA pool against these targets, with the vector's overhangs and optional barcodes?
crispr_quantify_edits: How much of the edited population carries which indels, from a control and an edited trace (ICE)?
crispr_score_deephf: What knockout efficiency does DeepHF predict for each guide under this nuclease and promoter?
crispr_score_deepspcas9: What indel frequency does DeepSpCas9 predict for each 30-nt context?
crispr_score_rule_set_3: What does Rule Set 3 predict for each guide, under the tracrRNA it will be expressed with?
design_knock_in_donor: What exact molecule do I order to make this edit by homology-directed repair, and will the vendor make it?
find_crispr_spacer_targets: Which phages, plasmids or host loci do this genome's CRISPR spacers target, and what motif flanks the protospacers?
fold_guide: Does a spacer base-pair into its sgRNA scaffold, and what does the whole guide RNA fold into?
list_sgrna_scaffolds: Which sgRNA scaffolds has this workbench sourced, for which nucleases, from which publication?
screen_guides: Which guide spacers fail the pre-acceptance screens: GC, self-complementary hairpins, and hairpins against the sgRNA backbone?
search_off_targets: Which sites in this sequence could a guide also cut, and how specific is the guide within it?
survey_off_targets: How many off-target sites, by mismatch class, does each of these spacers have in this sequence?
tide_quantify_indels: How abundant is each indel size in the edited population (TIDE)?
```

## Mutagenesis

```text
design_codon_tiling_primers: Which primers tile this CDS, one degenerate codon per position, inside a Tm window?
design_indel_primers: Which back-to-back primers delete, insert or replace these residues, and what product do they make?
design_multisite_primers: Which one-reaction QCLM primers make several mutations at once, with codons from an organism's usage table?
design_mutagenesis_primers: Which primers introduce this point change in a CDS by SOE-PCR or QuikChange?
design_saturation_primers: Which overlapping primer pairs, one per site, carry a degenerate codon at every site in one reaction?
score_variant_effect: How much less (or more) likely does ESM-2 find each substitution than the wild-type residue?
```

## Deep mutational scanning

```text
check_library_coverage: Was the library we designed the library we screened?
combine_scan_replicates: What is this variant's score across the replicates, and which variants differ from the wild type?
map_variant_scores: Which positions in this protein tolerate change, and which substitutions do not?
score_variant_scan: What does each variant in this library do, and how sure is that number?
```

## Sequence optimisation

```text
check_invariants: Is this designed sequence admissible: protein unchanged, forbidden sites absent, frame intact, length, GC and CAI within bounds?
check_manufacturability: Does this sequence meet what a named synthesis vendor publishes it can make: length, GC, homopolymers and repeats?
design_expression_variants: Which codon-optimised variants of this CDS does an expression trial need, and how do they differ?
design_gene_fragment_order: What sheet does IDT's gene-fragment plate upload take for these fragments, and which of them can the product not be ordered as?
optimize_sequence: What sequence satisfies these constraints and scores best on these objectives?
scan_motif_sites: Where does a transcription-factor matrix match this sequence, on either strand, and how likely is each match by chance?
scan_splice_sites: Which splice donors and acceptors does this sequence spell, by maximum-entropy strength and by typicality against measured Arabidopsis sites?
scrub_restriction_sites: Which fewest silent codon changes remove the forbidden restriction sites from a CDS?
validate_twist_mgf_pool: Does this MGF pool and its flanks meet Twist's orderable design constraints, and if not, which fragment or flank breaks which rule?
```

## Codon usage

```text
build_codon_table_from_cds: What codon usage does this genome show, across its highly-expressed genes or all of them?
codon_optimality: What share of this CDS's codons are the optimal ones for this host (Fop)?
codon_table_fetch: What is this organism's codon usage, counted from its annotated CDS or as a published table?
codon_trna_adaptation: How well does this CDS match a genome's tRNA pool: tAI, and Fop on that pool?
codon_usage_analysis: How does this CDS's codon usage compare with an organism's: CAI, GC, rare codons, and the two reference-free bias measures?
codon_usage_distance: How far is this region's codon usage from the record's other genes (CUFS)?
```

## Back-translation

```text
back_translate: What coding sequence encodes this protein under this host's codon usage and this rule?
```

## RBS & operons

```text
assemble_operon: What does an operon of these CDSs look like with a fresh RBS in front of each, designed against its real upstream context?
design_rbs: Which 5'UTR puts a CDS's translation initiation at a target strength?
scan_g_quadruplexes: Where can one strand of this sequence fold into a G-quadruplex, how good is each candidate, and which gene does it sit by?
score_rbs: How strong is the ribosome-binding site already in front of this start codon, and what sets that strength?
```

## Genetic circuits

```text
characterize_gate_response: What are this gate's ymin, ymax, K and n, measured rather than assumed?
design_genetic_circuit: Which characterised repressor gates compute this logic function (given as a named gate, a truth table or a Verilog module) with what ON/OFF dynamic range, and what DNA does the circuit need?
```

## DNA origami & nanotech

```text
compute_strand_equilibrium: At this temperature and these concentrations, how much of each strand is paired with the other, with itself, or free?
design_origami_rectangle: What is the scaffold and staple routing of a rectangle of this many helices and 16-base columns?
design_origami_staples: Which staple sequences does this scaffold give this origami design, and where does each one pair on the scaffold?
design_origami_wireframe: What scaffolded DNA origami folds this 2D mesh, with every edge a DX tile of this many base pairs?
enumerate_strand_displacement: Which complexes and reactions can this strand-displacement system reach, how fast, and what does it condense to between resting states?
export_origami_oxdna: Where does each nucleotide of this origami design sit in oxDNA's coarse-grained model, as files oxDNA and oxView read?
simulate_origami_oxdna: Where does this structure go under oxDNA's coarse-grained model, and how does its energy change on the way?
```

## Barcodes & indexes

```text
assemble_index_oligos: What oligos does a synthesizer make for these indexes on these adapter arms or primer?
audit_barcodes: What minimum distance does this index set have, how many errors does that correct, and which subset survives a stricter budget?
check_color_balance: Will the sequencer see a signal in every channel at every index cycle for these indexes, on each chemistry?
check_demultiplex_tolerance: At this mismatch tolerance, will the demultiplexer accept the set, and which pairs collide?
check_index_pool: Will this pool of sample indexes sequence: duplicates, length, pairwise distance, color balance and hopping risk?
demultiplex_reads: Which index did each read come from, and how many cannot be assigned reliably?
design_barcodes: Which index set of this size has a guaranteed minimum distance, and what does it actually correct?
design_free_codes: Which barcodes of this length correct this many insertions, deletions and substitutions?
export_barcodes: What does this index set look like as an order sheet, a FASTA, a SampleSheet, or the actual oligos?
```

## In-situ probes

```text
design_hcr_probes: Which HCR v3.0 split-initiator probe pairs tile this target within their composition and free-energy windows?
design_ish_probes: Which oligo set images this target best: tiled candidates meeting Tm, GC and composition, screened for off-target binding and abundant k-mers, and gathered into a set?
design_merfish_probes: Which encoding probes make this transcript readable in a MERFISH experiment under this codeword, and how specific is each?
design_padlock_probes: Which padlock probes target this transcript for in-situ sequencing, and which junctions could be ligated on another transcript?
design_xenium_probes: Which 40 nt targets of this transcript meet 10x's Xenium custom-panel rules, and which would another transcript also bind?
```

## Sanger traces

```text
adopt_trace_calls: Replace the open read's calls with TraceTuner's.
assemble_sanger_contig: What contig do these forward and reverse Sanger reads of one amplicon make, and where does each read disagree with it?
assemble_sanger_pool: Which of these Sanger reads come from the same molecule, which strand is each on, and what contig does each set make?
call_bases_from_trace: What bases does the signal call, independent of the instrument's calls?
call_mixed_bases_from_trace: Where does a second allele sit under the primary call?
consensus_from_traces: What is the consensus of these one or two reads?
detect_trace_indel: Does this trace split into two reads of different length, as a heterozygous indel does?
draw_trace: Draw this window of the read as a figure.
export_trace: Write this read in the format named.
load_trace: What bases, qualities and trim bounds does this Sanger trace carry?
quantify_base_editing: What fraction of each base in the guide window was edited, from one trace (EditR)?
recompute_trace_quality: What Phred quality does each of this trace's calls earn, measured from its peaks?
restore_trace_file_calls: Put the open read back on its file's own calls.
trace_raw_signal: What did the instrument record before processing: scans, baselines and peak values per channel?
trim_trace: Where should this read's low-quality ends be cut, by the method named?
```

## Clone verification

```text
align_read: How does one sequencing read align to the reference, as two gapped rows?
certify_construct: Do these sequencing reads show that this construct is the one on the map, base by base?
classify_grammar_part: Which Golden Braid, MoClo or Yeast ToolKit grammar, position and level does this record represent?
notebook_cross_refs: Which plasmids, actions and gels does a notebook entry refer to?
plan_colony_screen: Which PCR or digest, read on which gel, tells a correct clone from every wrong one this cloning can make?
plan_primer_walk: Which sequencing reactions, with which primers, read every base of this construct that is still open?
read_sequencing_qc: Is a disappointing read the clone's fault or the run's, from the provider's coverage table or summary?
verify_construct: Where does the sequencing result differ from the designed construct, and what does each difference land in?
verify_read: Does a sequencing read verify the reference, and which differences does it show?
```

## Alignment

```text
align_pair: How do these two sequences line up on their own, end to end or over their best-matching stretch?
align_sequences: How do these sequences line up column by column, by partial-order alignment (a pile of reads over one locus) or progressive alignment (a family of homologous genes)?
alignment_pca: How do the rows of this alignment group, on the principal axes of their pairwise similarity or on a PaSiMap embedding of their pairwise alignment scores?
alignment_redundancy: Which rows of this alignment are near-copies of a longer row, at what identity?
compare_reads_to_reference: Where do this set of reads, aligned in one frame, differ from the reference, and what does each change do to the protein?
hmm_build: What profile HMM does hmmbuild make of this alignment, and with what E-value statistics?
hmm_search: How well does each sequence score against this profile HMM, where does the model match, and does it clear the family’s own gathering cutoff?
read_structure_consensus: Which base pairs does a Stockholm alignment's consensus structure state, and how many aligned rows actually form each one?
test_rna_covariation: Which column pairs of this RNA alignment covary beyond what the phylogeny explains, and which base pairs of its structure do they support?
```

## Read mapping

```text
assemble_reads: What sequence do these reads come from, with no reference to map them to?
map_reads: Where on the reference does each read or contig align, with what MAPQ, as SAM?
trim_reads: What do these FASTQ reads look like after the adapters and low-quality ends are trimmed, and how much was removed?
```

## BAM & SAM

```text
alignment_agreement: How well do the reads in this window agree with the reference beneath them?
alignment_window: Which reads, what depth and what pairing does this window of the BAM or SAM hold?
```

## Contamination screen

```text
mask_sequence: Which stretches of this sequence should a similarity search not seed on?
screen_contamination: Does this sequence carry vector, adapter, linker or primer contamination from UniVec, and how strong is each match?
```

## Methylation & base modification

```text
call_base_modifications: How modified is each CpG (or other context) in this region, on each strand and haplotype, according to these reads' MM/ML calls?
call_bisulfite_methylation: What fraction of reads reads each cytosine of this region as methylated, per context and strand, in this bisulfite or EM-seq library?
detect_kinetic_modifications: Which bases of this reference make the polymerase pause longer than unmodified DNA would according to these PacBio subreads' kinetics, which modification (m6A, m4C, 5mC) explains each pause, and in what fraction of the molecules?
discover_methylation_motifs: Which sequence motifs are methylated in this genome, on which base, and which known methyltransferase specificities do they match?
profile_methylation_bias: Does the methylation level depend on the position along the read in this bisulfite library, and which read ends should be left out of calling?
summarise_read_methylation: Is each molecule over this region methylated as a whole, unmethylated as a whole, or partly, and do the reads fall into separate populations?
```

## Dot plots

```text
dot_plot: Where does this sequence resemble itself or another, as a dot plot of repeats, inversions and shared regions?
dot_plot_grid: Which members of this sequence set share material with which, as an all-against-all grid of dot plots?
```

## Sequence properties

```text
record_composition: What is this record made of: molecular weight under its own topology, GC and AT, how unpredictable its residues are, and the per-symbol census?
```

## cgMLST typing

```text
build_cgmlst_scheme: Which loci do these genomes define, and which of them does nearly every genome carry?
call_cgmlst_alleles: Which allele does each strain carry at each locus of this scheme, and why has a locus none?
compare_strain_profiles: How many loci separate these strains, and which strain is each one closest to?
fetch_typing_scheme: What are this scheme’s loci and alleles today, and under what terms?
list_typing_schemes: Which typing schemes exist for this organism, and how large is each?
```

## Variants

```text
apply_variant_call: What sequence results from substituting this called ALT allele?
read_variant_calls: Which records of this VCF or BCF match this query?
triage_variant_confirmation: Which of these calls does the published quality policy clear, which need Sanger, and which need a copy-number method instead?
variant_call_summary: What does bcftools stats say about this call set?
variant_consequences: What does each call in this VCF do to the transcripts of its reference?
```

## Copy number

```text
annotate_region: What genes, transcripts and dosage-sensitive regions does this genomic region overlap or contain?
browse_region: What does this window of the genome hold: bands, transcripts and nuclease sites?
copy_number_allele_split: What major and minor allele copy number does each segment carry?
copy_number_compare: Which copy-number events do two samples share, and which only one carries?
copy_number_findings: Which gains, losses and runs of homozygosity did the file's producer call?
copy_number_loh: Where is heterozygosity lost, recomputed from the array's own genotype calls?
copy_number_mosaicism: Which mosaic fraction class is each region of this chromosome closest to?
copy_number_read: What does this Affymetrix copy-number file hold: algorithm, array, data sets and per-marker values?
copy_number_regions: Which of the sample's own calls fall in each ClinGen curated region?
copy_number_segment: Where are the breakpoints in this chromosome's copy-number signal, by each method named?
copy_number_somatic: What somatic-mutation calls does this array result carry?
```

## RNA-seq & enrichment

```text
differential_expression: Differential expression from raw RNA-seq read counts, by one of the three standard count models.
gene_set_camera: Competitive gene set test that accounts for inter-gene correlation (camera; Wu & Smyth 2012), as limma 3.68.5 runs it: is a set more differentially expressed than the genes outside it, with the variance of its mean statistic inflated by the correlation between its genes instead of treating them as independent.
gene_set_enrichment: Preranked gene set enrichment analysis (GSEA; Subramanian et al. 2005) with fgsea's multilevel p-values (Korotkevich et al.), either as clusterProfiler's GSEA() runs it (enrichit 0.2.6, with q-values; or its fixed-count or adaptive sample and permute tests) or as fgsea 1.38 itself runs it (fgseaMultilevel, or fgseaSimple with a permutation count): weighted running-sum enrichment score, normalized ES against size-matched permutations, multilevel Monte Carlo p-values down to eps, adjusted p, log2err, rank at maximum, leading-edge genes.
gene_set_overrepresentation: Over-representation analysis (ORA): which gene sets hold more of a gene list than chance, by the one-sided hypergeometric test against a background, as clusterProfiler's enricher() runs it (enrichit 0.2.6).
resolve_gene_sets: Which gene sets do GO or Reactome define for this organism right now?
select_reference_genes: Which genes should normalise my validation qPCR, and which should it measure?
```

## Splice junctions

```text
analyze_splice_junctions: Which introns do these RNA reads splice out, how often, on which strand, are they annotated, which ones compete for a splice site, which alternative-splicing events does the annotation hold, for full-length reads, which whole isoforms do the reads carry, given a donor sequence, which acceptors is it trans-spliced to, and, given genomic DNA reads, which gaps are deletions rather than splicing?
test_differential_splicing: Which intron clusters are spliced differently between these two groups of samples, how strongly, and which introns gain or lose usage?
```

## RNA editing

```text
call_rna_editing: Which positions does the RNA read differently from the genome, and what does each change do to the protein?
```

## Ribosome profiling

```text
profile_ribosome_footprints: Where in these footprints is the ribosome's P site, are they 3-nt periodic, and which ORFs on this transcript are translated?
scan_noncanonical_translation: Does a ribosome change frame, read through a stop codon, or translate a short ORF on any of these transcripts?
scan_read_end_periodicity: Do these reads end at regular intervals, at which period and in which register, and do they end at a fixed distance from a motif?
scan_small_rna_signature: Do these small RNAs show a 10-nt ping-pong overlap, and how are their lengths and strands distributed?
```

## Single cell

```text
analyze_single_cells: What groups of cells are in these samples, which genes mark each one, and what kind of cell is it?
describe_single_cell_file: What is in this single-cell file, and what can an analysis of it start from?
```

## Protein properties

```text
protein_disorder: Which stretches of this protein does FoldIndex predict unfolded?
protein_disorder_metapredict: What is this protein's per-residue disorder score, and which regions are IDRs, by metapredict?
protein_membrane_profile: Which windows of this protein look transmembrane, globular or surface-seeking on an Eisenberg hydrophobic-moment plot?
protein_profile: How does a chosen physicochemical scale vary along this protein?
protein_properties: What are this protein's mass, formula, isoelectric point, instability index and amphipathicity?
protein_signal_peptide: Where would signal peptidase cut this protein, by von Heijne's weight matrix?
```

## Domains & motifs

```text
delta_blast_smart: Which of these subject proteins resemble this one, by a profile built from its SMART domains?
find_linear_motifs: Which short linear motifs from ELM does this protein carry, after ELM's own filters?
hmmscan: Which of these profile HMMs does the protein carry, in which domains, with what E-values?
jackhmmer: Which proteins in this database are homologs of the query, including the remote ones an iterated profile finds and a single search misses?
lookup_residue_sites: Which catalytic, binding and interface residues do member databases annotate in this protein's domains?
rps_blast_cdd: Which conserved domains does NCBI's CD-Search find in this protein?
rps_blast_smart: Which SMART domain models does this protein hit?
rpstblastn_smart: Which SMART domains does this DNA encode in any of its six frames?
scan_protein_domains: Which domains and families does InterProScan find in this protein?
```

## Protein families

```text
cluster_proteins: Which of these proteins belong together at this identity and coverage, and which one stands for each group?
fetch_proteins: Which proteins does this database hold for this query, organism or accession list?
search_proteins: Does this set of proteins hold a homologue of the query, how alike are they, and which residues align?
```

## Protease digest

```text
protein_digest: Which peptides, masses and m/z values does a proteolytic digest of this protein give?
```

## Proteomics

```text
bayesian_protein_inference: What is the posterior probability that each protein, group and match is present?
fragment_ions: Which theoretical fragment ions does this peptide give, at each charge?
infer_proteins: Which proteins do these peptide-spectrum matches support, and which cannot be told apart?
isotope_envelope: What coarse isotope pattern does this peptide or formula show: the heights and masses of M, M+1, M+2 and beyond?
isotopic_composition: Which isotopic composition is this peptide most likely to carry, and how abundant is it?
peptide_mass: What is this peptide's monoisotopic and average mass, and its m/z at each charge?
place_peptides_on_record: Where on this record did these peptides come from, and which of them does its annotation fail to explain?
quantify_reporters: How much of each spectrum's peptide, and of each protein, came from each labeled sample?
read_mgf: What spectra does this MGF file hold?
read_mzml: What spectra, precursors and acquisition metadata does this mzML run hold?
score_spectrum: How well does this MS/MS spectrum match this peptide, by X!Tandem HyperScore?
search_spectra: Which peptide of this protein database does each spectrum of the run match best, and how many matches can be trusted?
target_decoy_qvalues: What q-value does each peptide-spectrum match get by target-decoy competition, and how many pass a threshold?
```

## Metabolomics

```text
annotate_metabolite_masses: Which known compounds have the mass of this ion, and as which adduct?
compare_metabolite_groups: Which ions differ between these groups of samples, and do the samples separate at all?
correct_metabolite_drift: How much of the variation in this table is the instrument, and what is left without it?
find_metabolite_features: Which ions are in these LC-MS runs, at what mass and retention time, and how much of each is in every sample?
match_metabolite_spectrum: Which reference compound does this fragment spectrum look like?
network_metabolite_spectra: Which of the molecules fragmented in this run are related to each other?
score_metabolite_pathways: Which pathways hold more of the changed ions than chance would put there?
```

## Antibodies

```text
antibody_canonical_classes: Which known loop conformation does each CDR of this antibody's variable domain most likely adopt?
antibody_isotype: Which immunoglobulin gene and allele is this chain's constant region, and where does each IMGT domain sit on it?
antibody_liabilities: Which sequence liabilities does this variable domain carry, and in which IMGT region does each sit?
antibody_molecule: What are an assembled Fab's or IgG's mass, isoelectric point, charge at a pH, and extinction coefficient reduced and oxidised?
antibody_position_frequencies: Which residues of this variable domain are unusual at their IMGT position, measured against the species' germline alleles or an expressed repertoire?
compare_antibodies: How do these antibodies' heavy (or light) variable domains differ position by position, and how do their lengths, pI, charge, hydropathy, extinction and CDR charge compare?
graft_antibody_cdrs: Which human germline framework accepts this domain's CDRs, and what is the grafted sequence?
humanize_antibody: Which framework mutations does Sapiens make to humanize this variable domain, keeping the parental CDRs?
number_antibody: Which antibody or TCR variable domains does this protein hold, where, of what chain and species, and how close is each to its closest germline?
```

## Structure comparison

```text
align_structure_family: Do these structures share one fold, which residues line up across all of them, where is their common core, and which member fits the family least?
align_structures: Do these two protein or nucleic-acid chains (or whole complexes) share a fold, how much of it, and which residues and chains correspond?
compare_interfaces: Does this model complex put its chains together the way the native complex does, interface by interface, and how good is it by the CAPRI criteria?
place_sites_on_structure: Where in the fold do these residues sit, and which of them are on an interface?
search_fold_databases: Which known structures share the fold of this chain?
```

## Structure files & complexes

```text
antibody_antigen_contacts: Which antibody residues touch which antigen residues in this complex, how close, and what kind of interaction is each?
read_structure: What is in this structure file: chains, sequences, ligands, solvent, disulfides, modified residues, B-factors, cell, resolution and experiment?
```

## Cheminformatics

```text
activity_cliffs: Which pairs of similar molecules differ most in activity (SALI)?
assess_small_molecule: What are this molecule's RDKit descriptors, drug-likeness rule results and structural alerts?
canonical_tautomer: Which tautomers does this molecule have, and which is canonical?
cluster_molecules: How do these molecules cluster, or which are most diverse, on Morgan fingerprints?
compare_molecules: How similar are these two molecules under each fingerprint?
decompose_r_groups: What R-groups does each molecule carry on this core?
enumerate_protonation_states: Which protonation states does this molecule take across this pH window?
enumerate_reaction: What products does this reaction SMARTS give over these reactants?
find_common_substructure: What is the largest substructure all of these molecules share?
generate_conformers: What 3D conformers does this molecule take, and how is each scored?
helm_oligo: What is this modified oligo, strand by strand, and how do its strands pair?
map_chemical_space: Where does each molecule sit on the principal components of the property table or fingerprint bits?
map_reaction_atoms: Which reactant atom does each product atom come from?
matched_molecular_pairs: Which pairs of these molecules differ by one small change?
scaffold_network: What is the scaffold network of these molecules?
screen_molecule_library: How does each structure of this library fare against these rules and alerts?
search_molecule_library: Which of these molecules contain this SMARTS substructure?
write_structure_library: Write these molecules as one structure file.
```

## Flow & mass cytometry

```text
analyze_flow_cytometry: How many events fall in each gated population of this FCS file, and what are their per-channel intensities?
analyze_flow_cytometry_ploidy: What are the cell-cycle phases and DNA content in this DNA-stained sample?
auto_gate_flow_cytometry: Where would openCyto place its automated gates on these two channels, and how many events fall on each side?
batch_flow_cytometry: How does each population change across samples, and between groups of samples?
calibrate_flow_cytometry_beads: Which bead population is each event, and how does each channel map to MEF?
check_flow_cytometry_quality: Which stretches of this acquisition were unstable, and which events should be removed?
classify_flow_cytometry_events: Which population would a model trained on the gated ones assign each event to, or where does the density put a 2-D gate?
cluster_flow_cytometry_events: Which clusters do the events of this population form, and how large is each?
cluster_flow_cytometry_flowsom: Which cell populations does FlowSOM find in this file, and how large is each?
cluster_flow_cytometry_spade: Which cell populations does SPADE find in this file, and how are they related?
compare_flow_cytometry_populations: Does this channel differ between these two populations, and by which test?
correct_flow_cytometry_batches_cycombine: Where must each cell move so that the batches agree within every group of similar cells, without a control sample?
debarcode_mass_cytometry: Which barcoded sample does each event of a pooled mass cytometry acquisition belong to?
differential_abundance_flow_cytometry: Which cell populations change in abundance between two groups of samples?
estimate_cytof_spillover: How much does each metal channel of this mass cytometry panel spill into the others?
estimate_flow_cytometry_scale: Which transform parameters does this data itself support?
estimate_spectra_from_controls: What spectral signatures do these single-stain controls imply?
estimate_spillover_from_controls: What spillover matrix do these compensation controls imply?
export_flow_cytometry_population: Give me this population's events as a file another tool can open.
extract_autofluorescence_spectra: Which autofluorescence profiles does this unstained sample hold?
extract_spectral_variants: How much does each fluorophore’s spectrum vary from cell to cell, and which fluorophores need per-cell optimization?
fit_flow_cytometry_cell_cycle: What share of these DNA-stained cells is in G1, S and G2/M?
fit_flow_cytometry_compass: Which cytokine combinations respond to stimulation in each subject, and how polyfunctional is the response?
fit_flow_cytometry_proliferation: How many divisions have these dye-labeled cells gone through, and what share sits in each generation?
fit_flow_cytometry_trajectory: Which developmental paths run through these clusters, and how far along each path is every event?
flow_cytometry_kinetics: How does this channel change over the acquisition, and what are its peak, slope and area in each time range?
impute_flow_cytometry_infinity: What would every Infinity marker of the screen read on each cell, from the backbone alone?
normalize_cytof_beads: How much did the instrument's sensitivity drift over these acquisitions, and what are the counts with that drift taken out?
normalize_flow_cytometry_batch: Do the same populations sit at the same place on each channel across these samples, and if not, by how much must each be moved?
normalize_flow_cytometry_cytonorm: How must each batch be moved so that its control sample matches the others, and what does that do to the samples of that batch?
synthesize_flow_cytometry: What does this file support, read before any question is asked?
test_cytometry_spatial_interactions: Which cell types sit next to each other more, or less, often than a random arrangement of the same cells?
```

## Bench calculations

```text
convert_mass_moles: How many picomoles, or how many copies, is this much of this molecule?
plan_buffer: How do I make this buffer, and what pH will it read at the temperature I use it at?
plan_master_mix: How much of each reagent goes into a master mix for this many reactions?
plan_reaction_setup_sheet: What do I pipette, in what order, to set this build up at the bench?
plan_serial_dilution: How do I make a dilution series from this stock?
solve_dilution: How much stock, diluent or final concentration does a dilution need?
```

## Curve fitting

```text
fit_dose_response: What dose gives half the effect, and how sure is that number?
fit_enzyme_kinetics: What are Vmax, Km and the inhibition constant, and which mechanism do these rates support?
fit_growth_curves: How fast is this culture growing, after what lag, and where does it level off?
fit_thermal_shift: At what temperature does this protein melt, and how far does the ligand move it?
quantify_standard_curve: What concentration does this sample's reading correspond to, and does the calibration curve pass?
```

## Microscopy

```text
analyze_microscopy_image: How many nuclei, cells and spots are in this image, how big and bright is each, and where does the measured protein sit?
analyze_microscopy_volume: How many nuclei are in this stack, where is each, and how big and bright is it?
compare_microscopy_images: How do nucleus count, protein location and spots change from image to image?
describe_microscopy_image: What is in this image file, and is it fit to measure?
track_microscopy_movie: Where does each cell go, how fast, does it divide, and how does its signal change?
```

## Everyday sequence work

```text
fastq_qc: Is this FASTQ run fit to use, module by module, the way a FastQC report would grade it?
find_orfs: Which open reading frames does this molecule carry, on both strands?
fold_rna: What is the minimum-free-energy secondary structure of this sequence, and its free energy?
gc_content: What is this sequence's GC fraction, overall or along a sliding window?
reverse_complement: What is the reverse complement of this sequence, with its annotations carried over?
scan_intrinsic_terminators: Which rho-independent terminators does this bacterial sequence carry, and how good is each hairpin and tail?
scan_sigma70_promoters: Which sigma70 promoters does this bacterial sequence carry, and how strong is each by the La Fleur-Hossain-Salis biophysical model?
translate_sequence: What protein does this DNA encode, under the genetic code chosen?
```

## Pipelines & checks

```text
check_rows: Does every row of this table satisfy the rule, and which rows broke it?
export_run_record: A record of the work so far that a colleague can open without this conversation: pass each call you made (tool, arguments, receipt) and get a Jupyter notebook whose cells re-run them, or a Markdown log.
filter_items: Which rows of this table meet the condition, and how many were dropped?
list_workflow_templates: The built-in starter workflows: id, name, what each does and which tools it chains.
read_answer_window: Read one window of an answer that came back cut to the size budget: the tool, the same arguments, the field its notice named, and which items or characters to return.
run_workflow: Run a workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, $whenExpression to make a step conditional, and scatter to run a step once per element of a list.
summarize_rows: What is this table column's summary: its largest, smallest, median, mean or spread, overall or per group?
validate_workflow: Would this workflow graph run?
```

## Figures

```text
draw_alignment: What does this window of an alignment look like as a figure?
draw_gel: Where does each lane's fragments run on an agarose gel against the marker ladder?
draw_tree: What does this tree look like as a figure?
```

## Getting data in

```text
list_samples: Which bundled sample files can a project start from?
```

## Clone picks

```text
pick_edited_clones: Which of these edited clones should be carried forward, and which discarded or read again?
```

## Design check

```text
check_design: Should this construct, assembly or primer set go to the bench, and what exactly would I change so it can?
```

## Genome comparison

```text
compare_genomes: Which stretches and genes do these genomes share, which are inverted or missing, and which genomes are most alike?
```

## Immune repertoire

```text
assign_vdj: Which germline V, D and J genes did this read rearrange, where are its framework and CDR regions, and is it productive?
define_clones: Which of these rearrangements descend from the same original V(D)J recombination, and at what distance was that decided?
lineage_tree: Within this clone, which sequence gave rise to which, and how many mutations lie on each branch?
repertoire_diversity: How diverse is this repertoire, how completely was it sampled, and which germline genes does it use?
repertoire_mutations: How much somatic hypermutation does each read carry against its germline, and is it replacing amino acids or silent?
```

## Strain archive

```text
plan_glycerol_stock: What do I grow, what do I mix it with, where does the vial go, and what does the log say it rests on?
```

## Transformation

```text
plan_transformation_selection: Which plates do I pour, how much do I spread on them, and what do I plate beside them?
```

## Variant shortlist

```text
shortlist_cohort_variants: Which calls in this cohort are worth bench time, what does each one rest on, and what experiment would settle it?
```

## Session and server helpers

```text
check_value: Does this value meet its threshold, and should the pipeline continue?
describe_project: What files does this project hold, what does each carry, and which tool reads it?
describe_tools: The full description of each named tool: what it computes, its models and options, and what it refuses.
get_open_record: Which record is open in the editor?
get_selection: What is the region selected on the canvas, as a record?
list_library: Which sequence documents does the project hold?
list_protocols: Which whole pieces of work can be run in one call, and what does each one hand back?
list_traces: Which Sanger trace files does this project hold?
load_record: What does a named project document hold, as a record?
pick_first: Which branch of a conditional pipeline actually ran?
plan_next_tools: Which tools can run on what this run produced, what would each add, and what is the shortest chain to the output I want?
run_protocol: What does this whole protocol produce on the record, as files, and what did each step do?
```
