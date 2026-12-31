# The nine domains opened on 2026-12-18

Opened on 2026-12-18; updated 2026-12-25. **All nine are now served by
`https://cadette.by-pm.workers.dev/mcp`**, each with its own endpoint (`/mcp/<domain>`) and its tools in the
[tool reference](tools/README.md). This page says what each answers and why it was chosen.

## Why these nine

We counted every tool, database and method used by the 270 published
[Claude Conjectures](https://conjectures.claude.com) experiments, then ranked the capabilities Cadette lacked
by how many of those experiments need them. These nine came out on top and can be built to Cadette's
standard: each engine is a faithful port of the field's reference program, graded against that program's
own output before it ships.

## Status at a glance

| Domain | Question it answers | Experiments that need it | State | Tool |
|---|---|---|---|---|
| [Genetic code inference](#genetic-code-inference) | Which amino acid does each codon actually encode in this organism? | 64 of 270 | 🟢 Live · `/mcp/genetic-code` | `infer_genetic_code` |
| [Base modification](#base-modification) | What fraction of reads carry a modified base at each position? | 57 of 270 | 🟢 Live · `/mcp/base-modification` | `call_base_modifications`, `call_bisulfite_methylation`, `detect_kinetic_modifications`, `discover_methylation_motifs` and more |
| [Repeats & mobile elements](#repeats--mobile-elements) | What repeats does this sequence carry, and where does a mobile element begin and end? | 48 of 270 | 🟢 Live · `/mcp/repeats-mobile-elements` | `find_repeats` |
| [Selection (dN/dS)](#selection-dnds) | Is this gene under purifying, neutral or positive selection? | 45 of 270 | 🟢 Live · `/mcp/selection-dnds` | `estimate_dn_ds`, `codon_site_models`, `mcdonald_kreitman_test` |
| [Structure comparison](#structure-comparison) | Do two structures share a fold, how much of it, and which residues correspond? | 44 of 270 | 🟢 Live · `/mcp/structure-comparison` | `align_structures`, `align_structure_family`, `compare_interfaces`, `search_fold_databases` |
| [Splice junctions](#splice-junctions) | Which introns are spliced out, how often, and joined to what? | 37 of 270 | 🟢 Live · `/mcp/splice-junctions` | `analyze_splice_junctions`, `test_differential_splicing` |
| [Ribosome profiling](#ribosome-profiling) | Where are ribosomes on this transcript, and in which frame? | 30 of 270 | 🟢 Live · `/mcp/ribosome-profiling` | `profile_ribosome_footprints`, `scan_noncanonical_translation`, `scan_small_rna_signature` |
| [Gene finding](#gene-finding) | Where are the protein and tRNA genes on this unannotated contig? | 20+ of 270 | 🟢 Live · `/mcp/gene-finding` (Prodigal and ARAGORN ports) | `find_genes` |
| [RNA editing](#rna-editing) | Where does the RNA differ from the DNA that encodes it? | 17 of 270 | 🟢 Live · `/mcp/rna-editing` | `call_rna_editing` |

🟢 served now, with its tools in the [tool reference](tools/README.md).

## Genetic code inference

**The question:** which amino acid does each codon decode as in *this* organism?

Every tool that translates a sequence, optimizes codons or predicts a variant's protein effect takes the
genetic code as given: the code you choose, or the standard code by default. For a mitochondrion, a
ciliate, *Mycoplasma*, a phage or a metagenome contig, that is a guess, and a wrong code gives a different
protein. This domain reads the code from the sequence itself, by aligning its proteins to conserved
protein families and seeing which amino acid each codon lines up with. It then hands that code to every
downstream tool.

**Method:** a faithful port of Codetta (Shulgina & Eddy, *eLife* 2021): the record is translated in all
six frames with stops masked, scanned against profile HMMs with a ported HMMER 3, and every confidently
aligned consensus column votes for what the codon underneath it means. The result names the nearest of the
27 published NCBI codes. Validated against Codetta itself on a published mitochondrion.

## Base modification

**The question:** at each position of a reference, what fraction of the reads that cover it carry a
modified base (5mC, 5hmC, 6mA, 4mC and others), on which strand, and how confident is each call?

This reads the modification tags that nanopore and PacBio basecallers write into BAM files (`MM`, `ML`,
`MN`), on both strands, and reports per-site frequencies. It complements Cadette's existing bisulfite primer
design and restriction-enzyme methylation sensitivity, which work before sequencing. This works on the
reads afterwards.

**Graded against:** the SAMtags specification and htslib's own modification tests, and minimod's
frequency output.

## Structure comparison

**The question:** do two protein structures share a fold, how much of it, and which residues correspond?

This gives the TM-score (normalized by each chain), the RMSD over the aligned core, the residue-by-residue
structural alignment, and the rotation and translation that superpose one chain on the other. It works
on structures you have or fetch (PDB, mmCIF, or a predicted model). It does not predict structures. Fold
search against public structure databases is served by `search_fold_databases`.

**Graded against:** the TM-align program. Pairwise and complex alignment, families, interfaces (CAPRI)
and fold search are served.

## Selection (dN/dS)

**The question:** is this coding sequence under purifying, neutral or positive selection?

This estimates the ratio of non-synonymous to synonymous substitution rates (ω = dN/dS, also
called Ka/Ks) between aligned protein-coding sequences, for one pair or every pair of a codon alignment.
On a phylogeny it also fits the codon site models and branch-site model A, with their likelihood-ratio
tests and the codons each one names, and it runs the McDonald-Kreitman test on sequences labelled by
species.

**Graded against:** PAML's codeml for the codon models.

## Repeats & mobile elements

**The question:** what repeated structure does this sequence carry, and where does a mobile element begin
and end?

This finds tandem arrays, inverted repeats and palindromes, and direct repeats flanking an insertion. It
also marks transposon ends: terminal inverted repeats and the target-site duplication they left behind.
Given sequencing reads, it counts those that show each annotated element present against those that show
it excised. Given a telomeric repeat unit, it says whether each end of a linear sequence is capped.
Genome-wide masking against large repeat libraries is out of scope for now.

**Graded against:** Tandem Repeats Finder 4.09.1, EMBOSS, GenomeTools (`repfind` and `tirvish`),
Jellyfish 2.3.1 and tidk 0.5.1.

## Splice junctions

**The question:** from RNA reads aligned to a locus, which introns are spliced out, how often, and joined
to what?

This counts junction reads, detects trans-splicing (an exon or spliced leader joined to another gene), and
measures exon inclusion and intron retention. It works per locus on reads that are already aligned.

## Ribosome profiling

**The question:** where are ribosomes on this transcript, in which frame, and does the pattern show a
frameshift, read-through or an unannotated ORF?

This builds a per-codon occupancy track from footprint reads, with P-site offsets and 3-nt periodicity.
It also covers the read-end analyses that small-RNA and tRNA-seq data share (cut sites, ping-pong pairs).

## Gene finding

**The question:** where are the protein-coding and tRNA genes on an unannotated prokaryotic or viral
contig, with what start codon, frame and confidence, and under which genetic code?

This is the step that turns a raw contig into something every other Cadette tool can work on (BLAST,
domains, codon usage, dN/dS). It pairs naturally with genetic code inference.

## RNA editing

**The question:** at which positions do RNA reads disagree with the DNA in a consistent, strand-specific
way that is not a SNP, a sequencing error or a mapping artefact, and what does each edit do to the
protein?

This calls C-to-U, U-to-G, A-to-I and insertion editing from RNA reads, compared against DNA from the
same sample where it is available.

## Opened since

These joined after the nine above and are live too.

| Domain | Question it answers | Endpoint | Tools |
|---|---|---|---|
| Curve fitting | What constant do these plate readings give, and how sure is it? | `/mcp/curve-fitting` | `fit_dose_response`, `fit_enzyme_kinetics`, `fit_growth_curves`, `fit_thermal_shift`, `quantify_standard_curve` |
| Deep mutational scanning | Which variants of this protein work, and which positions tolerate change? | `/mcp/deep-mutational-scanning` | `score_variant_scan`, `combine_scan_replicates`, `map_variant_scores`, `check_library_coverage` |
| Metabolomics | Which small molecules differ between these samples, and in which pathways? | `/mcp/metabolomics` | `find_metabolite_features`, `correct_metabolite_drift`, `compare_metabolite_groups`, `annotate_metabolite_masses`, `match_metabolite_spectrum`, `network_metabolite_spectra`, `score_metabolite_pathways` |
| Microscopy | How many cells, how big, how bright, and where is the stain? | `/mcp/microscopy` | `describe_microscopy_image`, `analyze_microscopy_image`, `analyze_microscopy_volume`, `compare_microscopy_images`, `track_microscopy_movie` |
| Protein families | Which of these proteins belong together, and which resemble mine? | `/mcp/protein-families` | `fetch_proteins`, `search_proteins`, `cluster_proteins` |
| Single cell | Which cell types does this count matrix hold, and what marks each? | `/mcp/single-cell` | `describe_single_cell_file`, `analyze_single_cells` |
