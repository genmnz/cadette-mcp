# 🧬 Cloning & assembly

_Digests, ligations, Gibson, Golden Gate, Gateway-style recombination, part grammars and assembly planning._

49 tools. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. How to call any of them: [protocol](../protocol.md). All sections: [index](README.md).

## Contents

| Tool | What it answers |
|---|---|
| [`assemble_construct_dossier`](#assemble_construct_dossier) | What is the complete, evidenced record of this construct, and what is missing from it? |
| [`assemble_index_oligos`](#assemble_index_oligos) | What oligos does a synthesizer make for these indexes on these adapter arms or primer? |
| [`assemble_multiple_inserts`](#assemble_multiple_inserts) | Which construct does this backbone, opened at several sites, make with these inserts placed at once? |
| [`assemble_operon`](#assemble_operon) | What does an operon of these CDSs look like with a fresh RBS in front of each, designed against its real upstream context? |
| [`assemble_reads`](#assemble_reads) | What sequence do these reads come from, with no reference to map them to? |
| [`assemble_sanger_contig`](#assemble_sanger_contig) | What contig do these forward and reverse Sanger reads of one amplicon make, and where does each read disagree with it? |
| [`assemble_sanger_pool`](#assemble_sanger_pool) | Which of these Sanger reads come from the same molecule, which strand is each on, and what contig does each set make? |
| [`assembly_plan_simulate`](#assembly_plan_simulate) | What final construct does a multi-level assembly plan give, each level's products becoming the next level's parts? |
| [`build_assembly_report`](#build_assembly_report) | What does DnaCauldron's assembly report say about this assembly result? |
| [`build_oligo_order_pack`](#build_oligo_order_pack) | What exactly do I upload to order these oligos, and what in the design cannot be ordered as it stands? |
| [`check_design`](#check_design) | Should this construct, assembly or primer set go to the bench, and what exactly would I change so it can? |
| [`check_golden_gate_parts`](#check_golden_gate_parts) | Which of each part's Type-IIS sites are the flanking sites the assembly needs and which are internal sites that will mis-cut it? |
| [`check_methylation_block`](#check_methylation_block) | Does the host's methylation block these enzymes at each of their sites on this molecule? |
| [`classify_grammar_part`](#classify_grammar_part) | Which Golden Braid, MoClo or Yeast ToolKit grammar, position and level does this record represent? |
| [`design_combinatorial_library`](#design_combinatorial_library) | Which constructs does this set of part bins make, member by member, and which combinations did a design rule forbid? |
| [`design_fusion_site_primers`](#design_fusion_site_primers) | Which primers add a Type-IIS site, spacer and chosen overhang to a part on a Tm-matched annealing footprint? |
| [`design_gibson_primers`](#design_gibson_primers) | Which primers amplify each fragment with the 5' overhang that fuses it to its neighbour, Tm-matched within each pair? |
| [`design_ligation_independent_primers`](#design_ligation_independent_primers) | Which primers amplify each fragment with the arm that makes a junction this method's chemistry can close, and is that arm one its own authority stands behind? |
| [`design_multisite_primers`](#design_multisite_primers) | Which one-reaction QCLM primers make several mutations at once, with codons from an organism's usage table? |
| [`design_mutagenesis_primers`](#design_mutagenesis_primers) | Which primers introduce this point change in a CDS by SOE-PCR or QuikChange? |
| [`design_overhang_set`](#design_overhang_set) | Which overhang set of a given size ligates with high fidelity by measured data, keeping any junctions that cannot change? |
| [`design_saturation_primers`](#design_saturation_primers) | Which overlapping primer pairs, one per site, carry a degenerate codon at every site in one reaction? |
| [`design_split_sites`](#design_split_sites) | Where should one sequence be cut into Golden Gate fragments so that the overhangs the cuts create ligate efficiently and faithfully? |
| [`digest_fragments`](#digest_fragments) | Which fragments, with which ends, does a digest of this molecule produce? |
| [`digest_reaction_conditions`](#digest_reaction_conditions) | Which buffer, temperature, cofactors and heat inactivation does a digest with these enzymes need, by NEB's own data? |
| [`domesticate_part`](#domesticate_part) | Which silent codon changes remove a part's internal Type-IIS sites without changing its protein? |
| [`draw_gel`](#draw_gel) | Where does each lane's fragments run on an agarose gel against the marker ladder? |
| [`find_assemblies`](#find_assemblies) | Which published genome assemblies, and which replicons in each, does NCBI hold for this organism? |
| [`find_restriction_sites`](#find_restriction_sites) | Where do these enzymes cut this molecule, on which strand, and what end does each cut leave? |
| [`find_star_sites`](#find_star_sites) | Where else could these enzymes cut this molecule under star conditions, by REBASE's star-activity list and its one-base rule? |
| [`gibson_assemble`](#gibson_assemble) | What construct do these fragments make when they are joined by their terminal homology (Gibson, NEBuilder, In-Fusion)? |
| [`golden_gate_assemble`](#golden_gate_assemble) | What construct do these parts make in a Type-IIS (Golden Gate, MoClo) reaction? |
| [`ligate_fragments`](#ligate_fragments) | What products do these fragments make when their ends are ligated (after any per-fragment digest)? |
| [`ligation_independent_clone`](#ligation_independent_clone) | What does this set of fragments give under LIC, SLIC, In-Fusion, CPEC or USER, and is the homology arm one the method's own authority stands behind? |
| [`plan_colony_screen`](#plan_colony_screen) | Which PCR or digest, read on which gel, tells a correct clone from every wrong one this cloning can make? |
| [`plan_diagnostic_digest`](#plan_diagnostic_digest) | Which digest shows whether this clone is the right one, and what will I see if it is not? |
| [`plan_glycerol_stock`](#plan_glycerol_stock) | What do I grow, what do I mix it with, where does the vial go, and what does the log say it rests on? |
| [`plan_thermocycler_program`](#plan_thermocycler_program) | What cycling program does this amplicon need on this polymerase, by its manufacturer's protocol? |
| [`plan_transformation_selection`](#plan_transformation_selection) | Which plates do I pour, how much do I spread on them, and what do I plate beside them? |
| [`prepare_oligo_pool`](#prepare_oligo_pool) | What file do I upload to order these oligos as a Twist pool? |
| [`protein_digest`](#protein_digest) | Which peptides, masses and m/z values does a proteolytic digest of this protein give? |
| [`rank_strategies`](#rank_strategies) | Which assembly chemistries can build a construct from these parts, and what does each cost and risk? |
| [`read_gel_image`](#read_gel_image) | What sizes are the bands on this gel photograph, and do they match the digest planned? |
| [`recombine`](#recombine) | What products does a site-specific or homologous recombination between these molecules give (Gateway BP/LR, Cre/loxP, a serine integrase, homology arms, CRISPR knock-in)? |
| [`restriction_ligate`](#restriction_ligate) | What products survive a one-pot restriction-ligation, where re-formed sites are cut again? |
| [`run_gel_lane`](#run_gel_lane) | Which bands, and in which DNA form, does a ladder, plasmid, digest or PCR lane of this molecule give? |
| [`run_gel_plate`](#run_gel_plate) | Where does each band run on this agarose gel, lane by lane? |
| [`score_overhang_fidelity`](#score_overhang_fidelity) | What fraction of assemblies will ligate every junction correctly with this overhang set, by measured T4 ligase data? |
| [`scrub_restriction_sites`](#scrub_restriction_sites) | Which fewest silent codon changes remove the forbidden restriction sites from a CDS? |

---

### assemble_construct_dossier

**Assemble construct dossier**: _What is the complete, evidenced record of this construct, and what is missing from it?_

The whole record of one construct as a finished document a reviewer, a depositor or a co-author can read: what the molecule is and where its complete sequence is, how it was annotated, every recorded construction step, which parts of the sequence were empirically verified and over which bases, what else the project measured, and the terms of every outside record in it. Every statement names the file or the run it came from, and everything the project could not evidence is listed as a named gap with the one action that closes it, never filled in.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The project holds the evidence: the construction record, the file the sequence is in, the verification runs and the readings. Nothing is fetched.
- A run counts as verification when its own tool declares the sequencing bench task, and the bases it read are the coordinates that run marked on the record.

**Does not:**
- An unrecorded step, an unimported trace and an unrun verification are gaps, not failures: the document says so rather than assuming a whole-construct check.
- The measurement log lives in this browser and keeps the most recent runs per project, so a reading older than that cap is not in the dossier.
- It states what the project evidences; it does not judge whether the construct is correct.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | File id or name. The focused document when omitted, exactly as the panel. |
| `format` | `"markdown"` · `"text"` · `"json"` |  | `"markdown"` |  | How the written document comes back. All three are renderings of one compile, so they cannot state different things. Values: markdown (Markdown · headings, tables and evidence trails), text (Plain text · the same document as the PDF prints it), json (JSON · the compiled sections, statements, evidence and gaps). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `conclusion` | string |  | one generated sentence: how many evidenced statements, across which sections, and how many named gaps |
| `document` | string |  | the finished dossier in the requested format, ready to hand over |
| `gaps` | any |  | everything the project could not evidence: the section, what is missing, why it matters and the one action that closes it. Empty is the healthy case |
| `sections` | any |  | the compiled sections, each with the question it answers and its statements, every statement carrying the file, run, record or authority behind it |
| `statements` | number |  | how many statements the dossier makes, every one of them evidenced |
| `verified_bases` | number |  | bases of the construct read by at least one verification run, overlaps counted once; 0 when no run reported an extent |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_construct_dossier",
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

### assemble_index_oligos

**Assemble index oligos**: _What oligos does a synthesizer make for these indexes on these adapter arms or primer?_

Turn index sequences into the oligos a synthesiser makes: each index spliced between 5'/3' adapter arms, or onto a PCR primer in either orientation with an optional spacer. Audited for the problems that only exist once tag and oligo are concatenated and that no check of the index alone can see: a homopolymer run across the junction, a 5' tetramer recurring as its reverse complement, and an oligo over the synthesis length guideline.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Splices sequences as given; no thermodynamic check of the result.

**No scientific claim:** Concatenates supplied index sequences with adapter arms or a primer (optionally reverse-complemented); computes no quantity.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `barcodes` | string[] | **yes** |  |  | the index sequences to assemble. |
| `format` | `"adapter"` · `"primer"` |  | `"adapter"` |  | adapter arms around the index, or a tagged PCR primer. Values: adapter (5'/3' adapter arms), primer (Tagged PCR primer). |
| `adapter_5` | string |  | `"AATGATACGGCGACCACCGAGATCTACAC"` |  | 5' arm the index is spliced after: the Illumina P5, and the panel's own default. |
| `adapter_3` | string |  | `"ACACTCTTTCCCTACACGACGCTCTTCCGATCT"` |  | 3' arm the index is spliced before: the TruSeq read-1 primer, and the panel's own default. |
| `primer` | string |  | `""` |  | the PCR primer the tag is appended to: required when `format` is `primer`. |
| `spacer` | string |  | `""` |  | bases between the tag and the primer. Heterogeneity/phasing spacers are routine on a low-diversity library. Advanced. |
| `reverse_complement_tag` | boolean |  | `false` |  | use each tag as its reverse complement, in an adapter or on a primer, as the instrument requires for some read orientations. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `oligos` | any |  | each assembled oligo with its name, sequence and length |
| `count` | number |  | how many oligos were assembled |
| `warnings` | any |  | junction problems that only exist once tag and oligo are joined: a run across the junction, a self-complementary 5' tetramer, an oligo over the synthesis guideline |
| `longest` | number |  | the longest assembled oligo, in bases: the number a synthesis quote turns on |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_index_oligos",
  "arguments": {
    "barcodes": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assemble_multiple_inserts

**Assemble multiple inserts**: _Which construct does this backbone, opened at several sites, make with these inserts placed at once?_

Open ONE circular backbone at several places and place several inserts in a single step. A complete digest at n sites leaves n arcs and n gaps between them, and every gap has to be filled for the ring to close; the arcs and the inserts go to the same homology assembler the single-insert tool uses, and which insert lands in which gap is read off each construct the homology graph closes rather than guessed. It designs no homology arm: an insert arrives with the ends it has, and a set whose ends do not meet the arcs is the assembler's own refusal.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Each insert already carries terminal homology with the arcs on both sides of its gap.
- The digest is complete: every site of every named enzyme is cut.

**Does not:**
- Predicts the constructs, not their yield.
- One insert per gap; a gap taking two fragments is an ordinary multi-fragment assembly.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `backbone` | string |  |  |  | the circular vector to open. Leave unset to use the open record. |
| `enzymes` | string[] | **yes** |  |  | the enzymes that open the backbone, by name (1409 in the cloning catalogue). Their sites ARE the insertion points, so two single-cutters give two of them; a name the catalogue does not carry is refused by name rather than ignored. |
| `inserts` | (string or object)[] | **yes** |  |  | the fragments to place, one per insertion point: wire upstream `record` outputs here, or name library documents. |
| `min_homology_bp` | number |  | `20` | 10–200 | minimum terminal homology for two ends to join. In bp. |
| `max_homology_bp` | number |  | `100` | 15–500 | longest terminal homology considered; the bound is EXCLUSIVE, as upstream's own range is. In bp. |
| `max_constructs` | number |  | `40` | 1–500 | cap on how many distinct constructs are enumerated. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first construct, as a record |
| `placements` | any |  | every construct the ring closes on, each with the inserts in the order they sit around it |
| `arcs` | any |  | the backbone's arcs: their lengths and the enzyme that made each end (the insertion points, made readable) |
| `insertionPoints` | number |  | how many gaps the digest left, which is how many inserts the step takes |
| `cutCounts` | any |  | sites found per enzyme, so an enzyme that does not cut is named rather than silently absent |
| `reading` | string |  | what was planned, generated from the enumeration rather than the request |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_multiple_inserts",
  "arguments": {
    "enzymes": [],
    "inserts": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assemble_operon

**Assemble operon**: _What does an operon of these CDSs look like with a fresh RBS in front of each, designed against its real upstream context?_

Stack several CDSs into one contiguous operon, designing a fresh ribosome-binding site in front of each one AGAINST ITS REAL UPSTREAM CONTEXT: which is why the RBS for gene 2 is not the RBS design_rbs would give it in isolation. Returns the assembled sequence, its layout, and each gene's achieved strength.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Each gene's RBS is designed in the context the preceding gene leaves, which is why it differs from the same design in isolation.

**Does not:**
- Reports each gene's achieved relative strength, not expression levels or polar effects.
- Transcriptional terminators and internal promoters are not placed or avoided here.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cds` | string[] | **yes** |  |  | the coding sequences to stack, in order: wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `false` |  | put the node's subject first, as the first gene. |
| `target_strength` | number |  | `1` | ≥ 0.01 | relative initiation strength to aim for at every gene, on the model's own scale: 1 is as strong as its reference site. Overridden per gene by `target_strengths`. |
| `target_strengths` | number[] |  |  |  | per-gene target strengths, aligned to `cds`: the Operon panel gives every row its own, and a run through this door could not say the same thing. Shorter than `cds` falls back to `target_strength` for the rest. Advanced. |
| `promoter` | string |  |  |  | promoter sequence to place in front of the operon (optional). Advanced. |
| `terminator` | string |  |  |  | terminator sequence to place after the last gene (optional). Advanced. |
| `leader` | string |  |  |  | leader placed before the FIRST ribosome-binding site (defaults to the design leader). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the assembled operon as a record |
| `sequence` | string |  | the assembled operon sequence |
| `layout` | any |  | every element in order (promoter, each RBS, each CDS, terminator) with its start and end |
| `genes` | any |  | per gene: the RBS designed for it, its spacing, the strength achieved and whether it hit the target |
| `onTarget` | boolean |  | true when EVERY gene reached its target strength: the number to check before ordering |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_operon",
  "arguments": {
    "cds": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assemble_reads

**Assemble reads**: _What sequence do these reads come from, with no reference to map them to?_

Assemble reads into contigs and scaffolds with no reference. Short reads are cut into words (k-mers), contigs are grown where the next base stands out from sequencing errors, and the work is repeated with longer words that cross longer repeats, using read pairs filled in to single sequences for words longer than a read. Contigs are then joined by long reads, read pairs and mate pairs where both ends choose each other, and gaps are closed with a path the reads support, an overlap, or long-read bases corrected by the short reads; what cannot be read is written as N. Takes up to three libraries of short, paired, mate-pair or long reads as FASTQ, FASTA, SAM or plain lines, and optionally a related reference, or a finished mapping of the reads to one, that orders contigs without lending any bases. Reports each contig's depth, GC, circularity and variant sites, measures insert sizes, keeps strands apart for stranded RNA, and with read tracking says where every read lies. Returns the contigs as FASTA and as annotated GenBank, a table, a GFA graph, and with tracking an AMOS file and the unused reads.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The reads are from one sample, deep enough that most of the genome is read about ten times or more.
- Paired reads are in mate order: interleaved, `reads` and `mates` read for read, or matched by name in SAM.
- Paired reads face each other and mate pairs face apart, as Illumina kits give them.

**Does not:**
- A repeat longer than any read or pair that crosses it ends a contig.
- Long reads join and fill; the bases come from short reads wherever those exist. Long reads alone are assembled only when they are nearly free of errors.
- A join by a reference or a mapping to it alone assumes the sample has the same order.
- Two very similar copies of a repeat can be told apart only where reads tie the difference to its surroundings.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `reads` | string | **yes** |  |  | the reads: FASTQ, FASTA, SAM or one read per line. For a paired library without `mates`, each read is followed by its mate. |
| `mates` | string |  | `""` |  | for a paired library given as two files: the second read of each pair, in the same order as `reads`. |
| `library` | `"short"` · `"paired"` · `"mate_pairs"` · `"long"` |  | `"short"` |  | what the reads are: short single reads, pairs that face each other, mate pairs that face apart, or long reads. Values: short (Short reads), paired (Read pairs), long (Long reads). |
| `ins_length` | number |  | `0` | ≥ 0 | the insert size: from the outer end of one read to the outer end of its mate; 0 measures it on pairs that lie on one contig. In bp. Only when library is paired or mate_pairs. |
| `ins_length_sd` | number |  | `0` | ≥ 0 | the insert size's standard deviation, used with a given insert size; 0 takes a tenth of it. In bp. Only when library is paired or mate_pairs. Advanced. |
| `library2` | `"none"` · `"short"` · `"paired"` · `"mate_pairs"` · `"long"` |  | `"none"` |  | a second library assembled in the same run, such as mate pairs or long reads beside short ones. Values: short (Short reads), paired (Read pairs), long (Long reads). Advanced. |
| `reads2` | string |  | `""` |  | the second library's reads: FASTQ, FASTA, SAM or one read per line. Paired without `mates2`: each read is followed by its mate. Only when library2 is not none. Advanced. |
| `mates2` | string |  | `""` |  | for a paired second library given as two files: the second read of each pair, in the same order. Only when library2 is paired or mate_pairs. Advanced. |
| `ins_length2` | number |  | `0` | ≥ 0 | the insert size: from the outer end of one read to the outer end of its mate; 0 measures it on pairs that lie on one contig. In bp. Only when library2 is paired or mate_pairs. Advanced. |
| `ins_length2_sd` | number |  | `0` | ≥ 0 | the insert size's standard deviation, used with a given insert size; 0 takes a tenth of it. In bp. Only when library2 is paired or mate_pairs. Advanced. |
| `library3` | `"none"` · `"short"` · `"paired"` · `"mate_pairs"` · `"long"` |  | `"none"` |  | a third library assembled in the same run, such as mate pairs or long reads beside short ones. Values as in library2. Advanced. |
| `reads3` | string |  | `""` |  | the third library's reads: FASTQ, FASTA, SAM or one read per line. Paired without `mates3`: each read is followed by its mate. Only when library3 is not none. Advanced. |
| `mates3` | string |  | `""` |  | for a paired third library given as two files: the second read of each pair, in the same order. Only when library3 is paired or mate_pairs. Advanced. |
| `ins_length3` | number |  | `0` | ≥ 0 | the insert size: from the outer end of one read to the outer end of its mate; 0 measures it on pairs that lie on one contig. In bp. Only when library3 is paired or mate_pairs. Advanced. |
| `ins_length3_sd` | number |  | `0` | ≥ 0 | the insert size's standard deviation, used with a given insert size; 0 takes a tenth of it. In bp. Only when library3 is paired or mate_pairs. Advanced. |
| `reference` | string |  | `""` |  | a related sequence as FASTA that orders contigs the reads alone cannot; none of its bases are copied. Advanced. |
| `mapping` | string |  | `""` |  | a finished mapping of these reads as SAM: contigs are ordered by where their reads lie on its reference, which also works where the reference differs too much to be matched directly. No reference bases are copied, and reads that map equally well elsewhere (mapping quality 0) are left out. Advanced. |
| `min_contig_length` | number |  | `200` | ≥ 0 | the shortest contig reported. In bp. |
| `scaffolding` | boolean |  | `true` |  | join contigs with read pairs, long reads, and a reference or a mapping to it. |
| `find_variants` | boolean |  | `false` |  | keep looking for sites where the sample holds two versions, down to the shortest words, for mixed or diploid samples; slower. |
| `read_tracking` | boolean |  | `false` |  | report where every read lies, and which reads are in no contig. |
| `strand_specific` | boolean |  | `false` |  | the reads come from a stranded RNA library: contigs are written on the strand the reads run on and parted where it changes. |
| `coverage_cutoff_mode` | `"off"` · `"auto"` · `"value"` |  | `"off"` |  | off keeps contigs of any depth; auto drops those under half the single-copy depth; value drops those under coverage_cutoff. Values: auto (Under half the usual depth), value (Under a set depth). |
| `coverage_cutoff` | number |  | `0` | ≥ 0 | the depth a contig must reach to be reported. Only when coverage_cutoff_mode is value. |
| `max_coverage_on` | boolean |  | `false` |  | drop contigs above a depth, such as high-copy repeats or a plasmid. |
| `max_coverage` | number |  | `0` | ≥ 0 | the depth above which a contig is dropped. Only when max_coverage_on is true. |
| `coverage_mask` | number |  | `0` | ≥ 0 | with read tracking, bases under fewer placed reads than this are written in lower case; 0 marks none. Only when read_tracking is true. |
| `min_kmer` | number |  | `21` | 21–511 | the first word length, odd; shorter words tolerate thinner coverage. Advanced. |
| `max_kmer` | number |  | `0` | 0–511 | the longest word length, odd; 0 takes the longest the read length and depth allow. Advanced. |
| `kmer_steps` | number |  | `11` | 1–30 | how many word lengths are tried from the first to the longest. Advanced. |
| `min_kmer_count` | number |  | `0` | ≥ 0 | how often a word must be seen to count as real; 0 sets it from the size of the read set. Advanced. |
| `noise_fraction` | number |  | `0.1` | 0–0.49 | a next base seen in a smaller share of the reads than this, against the most common one, is taken for an error. Advanced. |
| `max_variant_length` | number |  | `150` | ≥ 0 | the longest stretch over which two versions of a site are still taken as one site; longer ones end the contig. In bp. Advanced. |
| `adapter_fraction` | number |  | `0.05` | 0–1 | a word found in more than this share of the reads is taken for adapter, and reads are clipped there; 1 clips nothing. Advanced. |
| `use_pairs` | boolean |  | `true` |  | fill read pairs in to single sequences, to use words longer than a read. Advanced. |
| `single_copy_depth` | number |  | `0` | ≥ 0 | the depth of sequence that occurs once; contigs well above it are repeats and are not joined. 0 takes the length-weighted median. Only when scaffolding is true. Advanced. |
| `min_pair_count` | number |  | `0` | ≥ 0 | how many read pairs must agree on a join; only pairs whose two reads both lie on sequence that occurs once are counted, and 0 takes 3. Only when scaffolding is true. Advanced. |
| `min_long_reads` | number |  | `2` | ≥ 1 | how many long reads must agree on a join. Only when scaffolding is true. Advanced. |
| `span_gaps` | boolean |  | `true` |  | join across a gap nothing can fill, writing N. Only when scaffolding is true. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `contigs` | string |  | the contigs and scaffolds as FASTA, longest first |
| `stats` | string |  | one tab-separated line per contig: length, depth, GC, circular, pieces joined, unknown bases, variant sites |
| `genbank` | string |  | the contigs as GenBank records, with variant sites, gaps and joins as features |
| `graph` | string |  | the contigs and the links still open between them, as GFA 1.2 |
| `summary` | any |  | contig count, total length, longest, N50, GC and gaps |
| `contigCount` | number |  | how many contigs were reported |
| `longestContig` | number | bp | the longest contig's length |
| `n50` | number | bp | half of the assembly lies in contigs at least this long |
| `genomeSize` | number | bp | the genome size estimated from word counts; 0 when they show no clear peak |
| `depth` | number |  | how often the genome was read on average, from word counts |
| `insertLengths` | any |  | each paired library's insert size and spread, and how many pairs it was measured on |
| `joins` | any |  | each join between contigs: its evidence, its support and how its gap was closed |
| `variants` | any |  | sites where the reads hold more than one version, by contig, with each version's share of the depth |
| `readPlaces` | string |  | with read tracking: each read's contig, position, strand and mismatches |
| `unusedReads` | string |  | with read tracking: the reads no contig holds, as FASTA |
| `afg` | string |  | with read tracking: the contigs with their reads tiled on them, as an AMOS file |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_reads",
  "arguments": {
    "reads": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assemble_sanger_contig

**Assemble sanger contig**: _What contig do these forward and reverse Sanger reads of one amplicon make, and where does each read disagree with it?_

Assemble one contig from two or more Sanger reads of the same amplicon whose direction you know, the way sangeranalyseR does: each read with qualities is quality-trimmed (modified Mott M1 or sliding-window M2), reverse reads are reverse-complemented, the reads are aligned with DECIPHER's AlignSeqs (with AdjustAlignment from five reads), and the consensus is DECIPHER's IUPAC majority call (no Phred weighting). Also reports each read's differences from the consensus, the JC69 distances and UPGMA tree between reads, and the columns where more than one read carries an ambiguity code. Reads come as FASTQ (trimmed on their qualities) or FASTA (used whole); a read's direction is read off its name. With accept_stop_codons false, a read whose trimmed sequence carries a stop codon in the chosen frame and genetic code is left out, as sangeranalyseR does for a coding amplicon. Given ref_amino_acid_seq, the protein the amplicon codes for, each read's frameshifts are corrected against it first (DECIPHER CorrectFrameshifts: a base removed where the read has an extra one, an N added where it lacks one) and the reads are aligned by translation (DECIPHER AlignTranslation) instead of base by base, as sangeranalyseR does with refAminoAcidSeq. For reads whose strand is unknown, or from more than one amplicon, use assemble_sanger_pool.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Every read is of the same amplicon, and its name says whether it is forward or reverse.
- Qualities, when given, are Phred+33 and belong to the bases they sit under.

**Does not:**
- Frameshift correction trusts the reference: a read further than 0.6 from it is left uncorrected, and a real indel in the amplicon is corrected away like a basecalling error.
- The consensus is a majority of letters; it does not weigh qualities.
- Reads are not oriented by sequence: a mislabelled read aligns badly rather than being flipped.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `reads` | string | **yes** |  |  | the reads, as FASTQ (each read is quality-trimmed first) or FASTA (each read is used whole). The direction comes from each name's suffix. |
| `forward_suffix` | string |  | `"_[0-9]*_F$"` |  | a regular expression a forward read's name ends with (file extensions are ignored). |
| `reverse_suffix` | string |  | `"_[0-9]*_R$"` |  | a regular expression a reverse read's name ends with; these reads are reverse-complemented. |
| `trimming_method` | `"M1"` · `"M2"` |  | `"M1"` |  | M1 is the modified Mott trim (a running sum of cutoff minus each base's error probability); M2 is a sliding window whose mean quality must exceed a cutoff from each end. |
| `m1_cutoff` | number |  | `0.0001` | 0–1 | M1: the error probability a base may carry and still count for the read (0.0001 is Phred 40). |
| `m2_cutoff_quality` | number |  | `20` | 0–60 | M2: the mean Phred quality a window must exceed, a whole number from 0 to 60. |
| `m2_window` | number |  | `10` | 0–40 | M2: the window's length in bases, a whole number from 0 to 40. |
| `min_fraction_call` | number |  | `0.5` | 0.01–1 | the share of a column the consensus letter must carry; below it the column is called '-'. |
| `max_fraction_lost` | number |  | `0.5` | 0–0.99 | the share of a column the consensus may leave out; a higher value lets an ambiguity code stand for fewer bases. |
| `accept_stop_codons` | boolean |  | `true` |  | keep reads whose trimmed sequence has a stop codon; false leaves them out of the contig, which then needs two or more reads without one. |
| `reading_frame` | number |  | `1` | 1–3 | the frame the stop-codon check reads codons in, counted from the trimmed read's first base (1, 2 or 3). |
| `ref_amino_acid_seq` | string |  | `""` |  | the protein this amplicon codes for, as amino-acid letters; given, frameshifts are corrected against it and the reads aligned by translation. Empty aligns the bases directly. |
| `genetic_code` | number |  | `1` | 1–33 | the NCBI genetic-code table id whose stop codons the check counts, and the reads are translated in against a reference (1 is standard, 5 invertebrate mitochondrial). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `consensus` | string |  | the contig, gaps removed |
| `alignment` | any |  | the aligned reads by name, forward reads first, and the gapped consensus |
| `differences` | any |  | per read: letters that differ from the consensus, and letters set against a consensus gap |
| `distance` | any |  | JC69 distances between the kept reads, terminal gaps and gap columns left out; null where two reads do not overlap |
| `tree` | any |  | the UPGMA tree of the reads over those distances |
| `coincidentAmbiguities` | any |  | alignment columns where more than one read carries an ambiguity code |
| `stopCodons` | any |  | per read, the stop codons the check counted, or null when stop codons were accepted and no reference was given |
| `frameshifts` | any |  | with a reference: per read, the bases frameshift correction removed and the Ns it added, and the read's distance to the reference; null without one |
| `trims` | any |  | per read given: its direction, whether it was kept, and for a FASTQ read the kept segment and its quality before and after |
| `length` | number | bp | the contig's length in bp |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_sanger_contig",
  "arguments": {
    "reads": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assemble_sanger_pool

**Assemble sanger pool**: _Which of these Sanger reads come from the same molecule, which strand is each on, and what contig does each set make?_

Assemble Sanger reads when you do not know which strand each is on, or which of them belong together: a plate named by well position, several amplicons in one folder, or a primer walk along a long insert. Reads are quality-trimmed, every pair is put to the rule tracy's de novo assembly uses (align the two on both strands, then accept them if they overlap well enough), reads joined by accepted pairs make one contig, and each contig is aligned and called as `tracy assemble` does. Names are never read for direction. Returns every contig, the strand of each read in it, the reads that belong with none and the closest read to each, and every pair compared. Reads come as FASTQ (trimmed on their qualities) or FASTA (used whole); export_trace writes a trace as FASTQ.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Reads that overlap at the match fraction or above are of one molecule.
- Qualities, when given, are Phred+33 and belong to the bases they sit under.

**Does not:**
- Two alleles, or the same gene from close relatives, match above the default fraction and land in one contig; raise match_fraction to part them.
- One read that spans two molecules joins them.
- Strands are relative: a contig runs the way its first read does.
- The consensus is a majority of letters; it does not weigh qualities.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `reads` | string | **yes** |  |  | the reads, as FASTQ (each read is quality-trimmed first) or FASTA (each read is used whole), on whichever strand they were sequenced. |
| `match_fraction` | number |  | `0.9` | 0.5–0.99 | the share of the bases two reads overlap by that must agree for them to be joined, gaps not counted (tracy's --fracmatch, whose own default is 0.5). Higher parts close relatives; lower tolerates noisier reads. |
| `trimming_method` | `"M1"` · `"M2"` |  | `"M1"` |  | M1 is the modified Mott trim (a running sum of cutoff minus each base's error probability); M2 is a sliding window whose mean quality must exceed a cutoff from each end. |
| `m1_cutoff` | number |  | `0.0001` | 0–1 | M1: the error probability a base may carry and still count for the read (0.0001 is Phred 40). |
| `m2_cutoff_quality` | number |  | `20` | 0–60 | M2: the mean Phred quality a window must exceed, a whole number from 0 to 60. |
| `m2_window` | number |  | `10` | 0–40 | M2: the window's length in bases, a whole number from 0 to 40. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `contigs` | any |  | per contig: its sequence, length, reads with the strand of each, aligned rows, gapped consensus and each read's differences from it |
| `fasta` | string |  | the contigs as FASTA, named contig_1, contig_2 and so on in the same order |
| `unplaced` | any |  | reads in no contig, each with the reason |
| `links` | any |  | every pair compared: same strand or not, bases of overlap, match fraction, and whether it was joined |
| `contigCount` | number |  | how many contigs the reads make |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assemble_sanger_pool",
  "arguments": {
    "reads": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### assembly_plan_simulate

**Assembly plan simulate**: _What final construct does a multi-level assembly plan give, each level's products becoming the next level's parts?_

Run a MULTI-LEVEL assembly plan (DnaCauldron `AssemblyPlan`): several assemblies arranged into dependency levels, where each level's products become parts for the next. Emits the FINAL construct as a record. The plan is DnaCauldron's own spreadsheet shape: one row per construct, `construct_name, part, part, …`.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Each level's assembly follows its chemistry's own simulation.

**Does not:**
- Errors compound across levels; a level with no product stops the plan, and it says where.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `parts` | (string or object)[] |  |  |  | the physical parts: wire upstream `record` outputs here, or list library document names/ids. A part is addressed by this NAME in the plan rows. |
| `plan` | string | **yes** |  |  | the plan, in DnaCauldron's spreadsheet shape: one line per construct, `name,partA,partB`. A construct name may itself be used as a part in a later line: that is what makes the plan multi-level. |
| `method` | `"type2s"` · `"gibson"` · `"biobrick"` · `"basic"` · `"lcr"` · `"annealing"` |  | `"biobrick"` |  | the assembly chemistry every step uses (upstream passes one class per spreadsheet). Values: type2s (Golden Gate (Type-IIS)), gibson (Gibson / homologous), biobrick (BioBrick standard), basic (BASIC (linker-based)), lcr (Ligase cycling reaction), annealing (Oligo pair annealing). |
| `include_subject` | boolean |  | `true` |  | also offer the node's subject as a part. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the final construct (deepest level), as a record |
| `constructs` | any |  | every construct produced, in build order |
| `levels` | any |  | the derived build order: which steps happen at which level |
| `leafParts` | any |  | the physical parts a bench user must actually have |
| `built` | number |  | steps that produced a construct |
| `failed` | number |  | steps that errored |
| `cancelled` | number |  | steps never attempted because a dependency failed |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "assembly_plan_simulate",
  "arguments": {
    "plan": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### build_assembly_report

**Build assembly report**: _What does DnaCauldron's assembly report say about this assembly result?_

Build DnaCauldron's assembly report from an assembly result: the per-construct summary table, the constructs and errors spreadsheets as pandas-compatible CSV, and the Outcome / Number of assemblies stats. Wire `golden_gate_assemble` or `gibson_assemble`'s `products`, `errors` and `warnings` outputs into it.

<sub>read-only · runs locally on the engine</sub>

**Not read from this result:** DnaCauldron's spreadsheets and summary table, which the outputs carry; the assembly itself is read by golden_gate_assemble or gibson_assemble, and a report over their result adds no second verdict.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `products` | object[] |  |  |  | the enumerated constructs · wire an assembly node's `products` output. Each needs `id`, `sequence` and `fragmentNames`, which is what both assembly nodes emit. |
| `errors` | object[] |  |  |  | structured assembly errors · wire the assembly node's `errors` output. These become the errors spreadsheet, which is the most useful thing in a report about a run that did not work. |
| `warnings` | object[] |  |  |  | structured assembly warnings · wire the assembly node's `warnings` output. |
| `assembly_name` | string |  | `"assembly"` |  | the name for this assembly: the `assembly_name` column of the summary table and the first field of every errors row. |
| `enzyme` | string |  | `""` |  | the Type-IIS enzyme, for a method that has one: it becomes the report's `enzymes` column, mirroring DnaCauldron's `Type2sRestrictionAssembly.get_extra_construct_data()`. Leave it empty for Gibson, which has no enzyme: an empty column would imply one exists. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summaryCsv` | string |  | the constructs spreadsheet, pandas-compatible CRLF CSV: upstream's `constructs.csv` |
| `errorsCsv` | string |  | the errors spreadsheet: upstream's `errors.csv`, or an empty string when the run had none. Faithful to upstream's own 4-header / 3-field mismatch |
| `warningsCsv` | string |  | the warnings spreadsheet, or an empty string when the run had none |
| `constructCount` | number |  | how many constructs the summary table describes |
| `partsUsed` | any |  | every part name that appears in at least one construct |
| `stats` | any |  | the Outcome / Number of assemblies table, as `compute_stats` produces it |
| `summaryText` | string |  | the report as plain text, for a run record or a note |
| `report` | any |  | the whole report object, including the summary dataframe and the plots decision |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_assembly_report",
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

### build_oligo_order_pack

**Build oligo order pack**: _What exactly do I upload to order these oligos, and what in the design cannot be ordered as it stands?_

Turn a finished design into an ORDER-READY pack: the vendor's own order table with the synthesis scale and the purification resolved PER OLIGO from what the vendor publishes, a manifest saying what is being ordered and why each oligo is in it, and the list of everything that cannot be ordered as designed with the specific change that clears it. The scale is the smallest the vendor offers that covers the oligo's length AND the purification it needs - IDT publishes no 25 nmol scale above 60 bases, and a fluorophore cannot be PAGE-purified, which is why a flat list with one default scale is a well-formed file and not an order. Every number and verdict names the rule and the page it was read from; where no vendor publishes a bound (GC and homopolymer runs on a single-stranded oligo: none does), the row says the bound is YOURS. It WRITES FILES and sends nothing: no account, no key, no network call, and no price.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Scales, purifications, length ranges and plate minimums are the vendor's own published specifications, each carrying the page and the date it was read.
- A hairpin is judged by whether its Tm reaches the temperature the oligo is used at, which is IDT's own rule; a self-dimer is judged against IDT's -9 kcal/mol rung. The two are different quantities and are not interchangeable.
- GC and homopolymer bounds are the caller's: no page read publishes either for a single-stranded oligo.

**Does not:**
- No price, no turnaround and no account: the pack is a file to carry to the supplier.
- Rules on nothing about the sequence's content - screening is the provider's.
- IDT products only. Twist sells oligos as POOLS, which `prepare_oligo_pool` writes; GenScript's pages answer 403 to this container, so no profile for it is shipped.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `oligos` | string[] | **yes** |  |  | the oligos to order, 5'->3'. Wire them from a design run, or list them. |
| `names` | string[] | **yes** |  |  | a name per oligo, in the same order. The vendor addresses an oligo by its name, so an unnamed one is left out rather than numbered. |
| `purposes` | string[] |  |  |  | what each oligo is FOR, in the design's own words, in the same order. It goes in the MANIFEST and never in the upload, which has no column for it. Nothing is generated for an oligo you leave blank: a sentence invented about a design is fabricated prose. |
| `modifications` | (`"none"` · `"fluorophore"` · `"amino"` · `"digoxigenin"` · `"iLinker"` · `"thiol"` · `"other"`)[] |  |  |  | a modification CLASS per oligo, in the same order, or blank for unmodified. The class is what the purification rules are stated in terms of - it is not a catalogue of dyes. |
| `product` | `"idt-dna"` · `"idt-ultramer"` |  | `"idt-dna"` |  | the vendor product. Custom DNA Oligos stops at 100 bases; longer goes to Ultramer, and the pack says so per oligo rather than refusing it flatly. Values: idt-dna (IDT Custom DNA Oligos), idt-ultramer (IDT Ultramer DNA Oligos). |
| `format` | `"tube"` · `"plate96"` · `"plate384"` |  | `"tube"` |  | how it is delivered, which decides both which scales are offered and the minimum EACH PLATE has to meet: IDT takes at least 24 oligos on a 96-well plate and 96 on a 384-well plate, and tubes carry no minimum. A plate holds one scale and one purification, so a set that needs two is laid out as two plates. Values: tube (Tubes), plate96 (96-well plate), plate384 (384-well plate). |
| `fill` | `"rows"` · `"columns"` · `"explicit"` |  | `"rows"` |  | plate loading direction, which decides the FILE'S COLUMNS as well as the well order. Values: rows (Rows (A1, A2, A3 …)), columns (Columns (A1, B1, C1 …)), explicit (Explicitly entered). Only when format is not tube. |
| `plate_name` | string |  | `"Plate 1"` |  | the plate's name, which becomes the worksheet's name. Several plates get ' (2)', ' (3)' appended. Only when format is not tube. |
| `scale` | string |  |  |  | pin the scale for every oligo instead of letting the vendor's own rules choose the smallest that fits. An oligo the pinned scale does not cover is left OUT with the scale that would cover it named - which is the point of pinning it. Advanced. |
| `purification` | string |  |  |  | pin the purification for every oligo. Unset, an unmodified oligo is desalted and a modified one goes to the option the vendor names for that modification class. Advanced. |
| `annealing_c` | number |  | `60` | 20–95 | the temperature the oligos are used at, which is what a HAIRPIN is compared against: IDT publishes no hairpin free-energy cutoff at all, only 'lower than your reaction conditions'. Moving this moves which hairpins are flagged. In °C. |
| `gc_min` | number |  | `0.2` | 0–1 | GC fraction below which an oligo is noted. YOURS, not the vendor's: no page read publishes a GC window for a single-stranded oligo, and the row generated from this says so. Advanced. |
| `gc_max` | number |  | `0.8` | 0–1 | GC fraction above which an oligo is noted. Yours, as `gc_min` is. Advanced. |
| `homopolymer_max` | number |  | `8` | 3–30 | longest single-base run an oligo may carry before it is noted. Yours: no vendor read here publishes a homopolymer limit for a single-stranded oligo. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `files` | any |  | every file to upload, each with its name and text: one for tubes, one per PLATE for a plate order |
| `table` | string |  | the FIRST upload file as text, in the vendor's own columns and nothing else: Name,Sequence,Scale,Purification for tubes, or the plate shape the fill direction makes legal. A purpose or a flag written into this is a file the vendor rejects. Several plates means several files: read `files` for all of them |
| `manifest` | string |  | the human-readable pack: what is ordered, the rule that chose each scale and purification, what cannot be ordered and the change that clears it. Markdown, generated from the run |
| `blocked` | any |  | everything that cannot be ordered as designed, each with what it measures, the rule, who states it, the page it was read on and the specific remedy. Branch a workflow on this rather than parsing the manifest |
| `advisories` | any |  | ordered anyway, with something to know: a structure the vendor warns about, a purification its own table calls incompatible, or a bound YOU set |
| `lines` | any |  | every orderable oligo with its resolved scale, purification, well, GC, hairpin Tm, self-dimer free energy and the sentences that say why those two columns hold what they hold |
| `totals` | any |  | oligos per scale and purification - what the order actually costs you in distinct line items |
| `placeable` | boolean |  | whether the table can be uploaded as it stands. False for an empty table or a plate under the vendor's minimum, which is a file that uploads and an order that does not stand |
| `reading` | string |  | what the pack is, generated from the resolved order rather than from the request |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_oligo_order_pack",
  "arguments": {
    "oligos": [],
    "names": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### check_design

**Check design**: _Should this construct, assembly or primer set go to the bench, and what exactly would I change so it can?_

Run every pre-bench check a planned build can be checked by, and answer GO, GO WITH EDITS or NO-GO with the specific edit that clears each failure. Give it a construct, the parts of a Type-IIS assembly, the junction overhangs, the oligos, and the enzymes whose sites must stay absent or that the verification digest will use; it runs the forbidden-site scan, the Type-IIS part pre-flight, the measured junction-fidelity screen, primer3's structure limits, primer3's pair-Tm limit, the binding search, REBASE's methylation records and, when you name a vendor product, whether that vendor publishes it can make what you would order, and where a validated fixer exists it runs that too and re-runs the check on the result. What comes back is a verdict, one finding per failure with its positions, the corrected construct, parts, oligos and overhangs, and the report as Markdown and TSV. It replaces nothing: each underlying question still has its own tool, and this is the one that answers whether to order the DNA.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- A check applies when the design carries what it reads; a check with nothing to read is reported as not run, never as a pass.
- A silent fix is silent at the protein level only, inside the reading frame you name.
- A primer's annealing footprint is the longest 3'-anchored exact match on the construct; anything 5' of it is a tail and is kept verbatim.

**Does not:**
- It invents no threshold and no score: every number is the component's own, and the verdict is a rule over the findings.
- It measures no success rate and predicts no outcome. GO means nothing it could check blocks the build, not that the build will work.
- The binding search is 3'-anchored, so a primer sitting in a repeat cannot be fixed by re-cutting it; that finding names a re-design instead.
- The report is returned as text, not as a stored artifact: no door in this engine speaks an artifact reference yet.
- A synthesis vendor publishes what it SUPPORTS, not what it refuses, so a piece outside a published GC, homopolymer or repeat limit is reported as outside that envelope rather than as a rejection; only a length outside the product's range blocks, because the product cannot be ordered at that length.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `include_subject` | boolean |  | `true` |  | treat the open record as the planned construct. |
| `construct` | string |  |  |  | the planned construct, when it is not the open record: a library document name, or a wired upstream `record`. |
| `cds_start` | number |  |  | ≥ 1 | 1-based first base of the reading frame a silent fix may edit within. Without a frame the forbidden-site finding is still raised, but its fix is held back. |
| `cds_end` | number |  |  | ≥ 1 | 1-based last base of that reading frame. |
| `cds_strand` | `"forward"` · `"reverse"` |  | `"forward"` |  | which strand that frame is read on. |
| `forbidden_enzymes` | string[] |  |  |  | enzymes whose recognition sites must be ABSENT from the construct: the cloning sites you are keeping free. Each site found is a blocking finding. |
| `digest_enzymes` | string[] |  |  |  | enzymes the verification or cloning digest will use. Each is checked against REBASE's methylation records on this molecule. Left unset it fills from your active enzyme collection. |
| `parts` | (string or object)[] |  |  |  | the parts of a planned Type-IIS assembly: library document names, or wired upstream `record` outputs. |
| `type_iis_enzyme` | string |  | `"BsaI"` |  | the Type-IIS enzyme those parts are built for. |
| `overhangs` | string[] |  |  |  | the junction overhangs the assembly is designed around: wire `golden_gate_assemble`'s `overhangs` straight in. |
| `ligation_dataset` | string |  |  |  | the measured T4 ligase dataset to grade the junctions against; unset picks the one for this overhang length. Advanced. |
| `min_set_fidelity` | number |  | `0.9` | 0–1 | lowest whole-set ligation fidelity that passes, as a fraction. |
| `primers` | string[] |  |  |  | the oligos, one per line as `name:SEQUENCE` or `name:forward:SEQUENCE`. A `forward`/`reverse` role is what makes a pair, and only a pair has a Tm spread. |
| `footprint_window_nt` | number |  | `8` | 1–20 | furthest the 5' end of a primer's footprint may be re-cut, in nt. Advanced. |
| `min_footprint_nt` | number |  | `16` | 10–30 | shortest annealing footprint a re-cut may propose, in nt. Advanced. |
| `max_footprint_nt` | number |  | `36` | 18–60 | longest annealing footprint a re-cut may propose, in nt. Advanced. |
| `tm_tolerance_c` | number |  | `5` | 0.5–15 | how far a re-cut footprint's Tm may sit from the oligo you wrote, in °C. Advanced. |
| `vendor_profile` | `"idt-gblocks"` · `"idt-eblocks"` · `"twist-clonal"` · `"twist-fragments"` |  |  |  | the synthesis vendor PRODUCT the ordered pieces are measured against: the parts of a Type-IIS build, or the construct when there are none, each as the corrected design would be ordered. Unset leaves that check not run: a manufacturability limit is one vendor's own published number, and two vendors can honestly disagree about one sequence. Values: idt-gblocks (IDT gBlocks Gene Fragments), idt-eblocks (IDT eBlocks Gene Fragments), twist-clonal (Twist Bioscience Clonal Genes), twist-fragments (Twist Bioscience Gene Fragments). |
| `apply` | boolean |  | `true` |  | apply the fixes that can be applied, returning the corrected design. Off reports the same findings and changes nothing. |
| `table` | string |  |  |  | the codon-usage table a silent fix chooses its replacement codon from, BY NAME as the Codon Usage panel lists it. Unset uses the active table; the bundled CUTG160 tables resolve as `<species> · CUTG160`. |
| `table_tsv` | string |  |  |  | ONLY for a table you are pasting yourself, measured elsewhere: prefer `table`. Do NOT write one out from memory, because codon frequencies are measured data. TSV: codon<TAB>count. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `verdict` | string |  | go · go-with-edits · no-go |
| `summary` | string |  | the verdict as a sentence, counted from this run |
| `blocking` | number |  | findings that block the build |
| `warnings` | number |  | findings worth knowing that do not block it |
| `fixesApplied` | number |  | edits this run applied to the corrected design |
| `findings` | any |  | one entry per failure: the check, its severity, its subject, the 1-based positions and every fix with whether it was applied |
| `checks` | any |  | one row per check considered, including the ones that had nothing to run on and why |
| `sources` | any |  | every authority a check that ran stood on: release, retrieval date and the terms it asks for |
| `sequence` | string |  | the corrected construct, when an edit changed it |
| `primers` | any |  | the oligos to order in place of the ones that failed |
| `parts` | any |  | the domesticated parts |
| `overhangs` | any |  | the junction set after any replacement |
| `report_markdown` | string |  | the whole report as a Markdown file: verdict, every flagged position, the edit for each, what was checked and what was not |
| `report_tsv` | string |  | one row per fix, for a spreadsheet or a LIMS |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_design",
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

### check_golden_gate_parts

**Check Golden Gate parts**: _Which of each part's Type-IIS sites are the flanking sites the assembly needs and which are internal sites that will mis-cut it?_

Check parts BEFORE a Type-IIS assembly: how many recognition sites each carries, which of them are the two deliberate flanking sites and which are internal sites that will mis-cut the part. This is what answers “why will this assembly not work”: an internal site has to be domesticated (silently recoded) before the reaction can be trusted.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The recognition site is the enzyme's canonical one, on either strand.

**Does not:**
- Finds the sites to domesticate; it does not recode them.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `parts` | (string or object)[] |  |  |  | the parts to check: wire upstream `record` outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | also check the node's subject. |
| `enzyme` | string |  | `"BsaI"` |  | the Type-IIS enzyme the assembly will use. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `parts` | any |  | one row per part: site count, internal-site count, whether it is assembly-ready, and the problem when it is not |
| `ready` | boolean |  | true when every part carries exactly its two flanking sites |
| `needsDomestication` | any |  | the parts carrying internal sites, each with every offending site's position and strand |
| `internalSiteCount` | number |  | internal sites across all parts: the number that must reach zero |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_golden_gate_parts",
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

### check_methylation_block

**Check methylation block**: _Does the host's methylation block these enzymes at each of their sites on this molecule?_

Whether the host's own methylation blocks the given enzymes ON THIS PLASMID, from REBASE's methylation-sensitivity tables localised onto your sites. The other term of the same reaction question `find_star_sites` answers. It is deliberately per-SITE and not per-enzyme: REBASE says Dam blocks ClaI, and pBR322's single ClaI site carries no overlapping GATC, so the enzyme-level warning does not apply there. An enzyme REBASE has never examined comes back `examined: false`, which is UNTESTED and never a clearance.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Sensitivity is REBASE's per-methylase table, localised by whether the methylase's motif overlaps the site's marked base.
- The host carries the methylases named.

**Does not:**
- Says whether a site is blocked, not how much activity survives a partial block.

**Validated:** against the reference implementation by 2 golden suites.

**Reads bundled data:** methylation-sensitivity

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzymes to check · resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows). Left unset, the run uses your active enzyme collection. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `enzymes` | any |  | per enzyme: its REBASE recognition site, how many sites this molecule carries, whether REBASE has examined it, and one verdict row per methylase localised onto those sites |
| `blocked` | number |  | how many of the enzymes are blocked or impaired at at least one site HERE: branch on this rather than on the presence of a verdict, because a `cut` verdict is also a verdict |
| `blockedEnzymes` | any |  | the names of those enzymes, for a message that says which one to swap |
| `unexamined` | number |  | how many of the enzymes REBASE has NOT tested against any methylase |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "check_methylation_block",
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

### classify_grammar_part

**Classify grammar part**: _Which Golden Braid, MoClo or Yeast ToolKit grammar, position and level does this record represent?_

Which Golden Braid / MoClo / Yeast ToolKit grammar, position and level the open plasmid represents (or null). Reads the record's own annotations, which is what lets an assembled transcription unit be recognised by its backbone half, and what lets a Level-0 module whose own backbone carries an extra site for the release enzyme be told from that backbone. Configured entry vectors are a Parts Bin concept and are NOT available here, so a TU sitting in a named acceptor is reported by its overhangs rather than by that acceptor's name.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The record's annotations and Type-IIS sites follow one of the three published grammars.

**Does not:**
- A part outside the three grammars is null, not a guess.

**Not read from this result:** The classification record itself: grammar, position, level and release enzyme, or null. The Parts Bin shows it as a row and the assembly's reading is on golden_gate_assemble.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

_No arguments beyond the shared `_subject` and `_files`._

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `grammar` | string |  | grammar name, or empty when unclassified |
| `position` | string |  | position name within the grammar; empty when no grammar matched |
| `level` | number |  | assembly level; 0 when no grammar matched |
| `releaseEnzyme` | string |  | enzyme that releases the part; empty when no grammar matched |
| `spans` | any |  | for a COMPOSITE position, the slots it occupies end to end (YTK Type 234 spans 2, 3 and 4); empty otherwise |
| `isVector` | boolean |  | true when a part at this position is also the acceptor backbone for its level (YTK Type 8, 8a, 678) |
| `releaseCuts` | number |  | how many times the release enzyme cut. 2 for a clean excise; 3 for a GoldenBraid Level-0 module, whose pUPD backbone carries its own site, so the backbone is released in two pieces and the insert is identified by carrying no backbone marker |
| `assemblyEnzyme` | string |  | the Type-IIS enzyme this grammar assembles with, from the grammar's own declaration: wire it into `golden_gate_assemble.enzyme`. Empty when no grammar matched |
| `classification` | any |  | the full classification (null when no grammar matches) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "classify_grammar_part",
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

### design_combinatorial_library

**Design combinatorial library**: _Which constructs does this set of part bins make, member by member, and which combinations did a design rule forbid?_

Design a combinatorial library in one step: SLOTS, each offering a bin of interchangeable parts, plus the CONSTANTS every member carries. The member set is the Cartesian product of the bins (one part per slot) pruned by design rules, and each surviving member is assembled by the SAME end-homology (Gibson/NEBuilder/In-Fusion) or plain-concatenation engine the single-construct tools use, so a member's construct is identical to assembling its parts on their own. It builds no second assembler; combinatorial Golden Gate lives in the grammar-assembly panel. Every pruned member is kept in the answer with the rule that removed it.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Within a bin the parts are interchangeable: each occupies the same slot in the assembly order.
- For the end-homology chemistry, every adjacent pair already shares terminal homology, as the single-construct Gibson tool requires.

**Does not:**
- Predicts the constructs, not their yields or relative abundance.
- Combinatorial Golden Gate is served by the grammar-assembly panel, not here.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `bins` | object[] | **yes** |  |  | the variable slots: each {slot, parts} names a slot and the interchangeable parts (record names/ids, or wired `record` outputs) that may fill it. The member set is the Cartesian product across bins. |
| `constants` | (string or object)[] |  |  |  | parts every member carries, assembled before the slot choices: the backbone and any fixed linker. |
| `chemistry` | `"gibson"` · `"concat"` |  | `"gibson"` |  | `gibson` is terminal-homology assembly (Gibson/NEBuilder/In-Fusion/homology, one engine); `concat` is a deterministic head-to-tail join with no homology or digest. Values: gibson (End homology (Gibson)), concat (Concatenation). |
| `rules` | object[] |  |  |  | j5/Eugene design rules that prune combinations: {kind:'notWith',a,b} (never together), {kind:'with',a,b} (if a then b), {kind:'notMoreThan',part,count} (at most count copies, constants included). Advanced. |
| `topology` | `"circular"` · `"linear"` · `"both"` |  | `"circular"` |  | Gibson only: which products to enumerate per member. Advanced. |
| `min_homology_bp` | number |  | `20` | 10–200 | Gibson only: shortest terminal homology that counts as a join. In bp. Advanced. |
| `max_members` | number |  | `200` | 1–2000 | cap on Cartesian members enumerated, before pruning. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first member's construct, as a record |
| `members` | any |  | every built member: its slot→part lineage, the parts assembled, the construct(s) and any flaws |
| `pruned` | any |  | every combination removed before assembly, each with the rule that removed it: never dropped silently |
| `cartesian` | number |  | Cartesian product size, before pruning (the product of the bin sizes) |
| `built` | number |  | members that closed at least one construct |
| `reading` | string |  | what was enumerated, built and pruned, read off the run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_combinatorial_library",
  "arguments": {
    "bins": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### design_fusion_site_primers

**Design fusion site primers**: _Which primers add a Type-IIS site, spacer and chosen overhang to a part on a Tm-matched annealing footprint?_

Design the PCR primers that ADD Type-IIS fusion sites to a part: enzyme site, spacer and the four-base overhang you chose, on a Tm-matched annealing footprint. This is how a sequence that is not yet a Golden Gate part becomes one, and it is the other half of check_golden_gate_parts: that says which parts are unusable, this makes one usable.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Annealing Tm is pydna's primer design model.

**Does not:**
- No upstream designs tailed primers: the test feeds the products to the graded Golden Gate assembler and checks it rebuilds the templates.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the template to amplify · wire a record, name a library document, or leave unset to use the open record. |
| `enzyme` | string |  | `"BsaI"` |  | the Type-IIS enzyme the assembly will use. |
| `left_overhang` | string | **yes** |  |  | the top-strand overhang to leave at the START of the released part: its length must match the enzyme's own overhang. |
| `right_overhang` | string | **yes** |  |  | the top-strand overhang to leave at the END of the released part. |
| `target_tm` | number |  | `60` | 45–72 | target annealing temperature for the template-binding footprint. In °C. |
| `buffer_bases` | string |  | `"AAAAAA"` |  | 5' buffer bases outside the recognition site, so the enzyme has somewhere to sit (NEB recommends 6 nt). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `forward` | string |  | the forward primer, 5'→3': buffer, recognition site, spacer, your overhang, then the annealing footprint |
| `reverse` | string |  | the reverse primer, same construction on the other end |
| `forwardTm` | number | °C | melting temperature of the forward primer's ANNEALING footprint: the tail does not bind the template on the first cycle |
| `reverseTm` | number | °C | the same for the reverse primer; the pair is matched, so a gap between these two is the thing to notice |
| `product` | string |  | what the pair amplifies, tails included |
| `releasedPart` | string |  | what the enzyme cuts OUT of that product: the part that actually enters the assembly, carrying your two overhangs |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_fusion_site_primers",
  "arguments": {
    "left_overhang": "<string>",
    "right_overhang": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### design_gibson_primers

**Design Gibson primers**: _Which primers amplify each fragment with the 5' overhang that fuses it to its neighbour, Tm-matched within each pair?_

Design the PCR primers that CREATE the terminal homology a Gibson/NEBuilder/In-Fusion assembly needs: a Tm-matched pair per fragment, each carrying the 5' overhang that fuses it to its neighbour in the order given (pydna assembly_fragments). This is the step that turns a planned assembly into oligos you can order.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The fragments are joined in the order given.
- Melting temperatures are the stated nearest-neighbour model's at the stated conditions.

**Does not:**
- Does not screen the primers for dimers, hairpins or off-target priming; check them separately.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the fragments to join, IN ASSEMBLY ORDER: wire upstream `record` outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | put the node's subject first, as the backbone. |
| `target_tm` | number |  | `58` | 40–72 | target annealing Tm for each primer's 3' footprint. In °C. |
| `overlap` | number |  | `30` | 15–80 | homology shared between two adjacent fragments. pydna splits it across the junction, so each primer's 5' tail is about half this. In bp. |
| `circular` | boolean |  | `true` |  | close the ring: the last fragment also overlaps the first. |
| `min_footprint` | number |  | `13` | 8–40 | shortest annealing footprint the designer may settle for (pydna's `limit`). In nt. Advanced. |
| `synthesis_scale` | string |  | `"auto"` |  | catalogue product to price the oligos at (an `oligo-list-prices` record id); `auto` prices each at the cheapest product whose published length range covers it. Advanced. |
| `conditions` | object |  |  |  | salt, magnesium, dNTP and oligo concentrations plus the salt-correction method the target Tm is measured in. Left unset it is filled from your reaction-conditions settings, and falls back to pydna's Taq defaults when there are none. Advanced. |
| `conditions.Na` | number |  |  | ≥ 0 | Na⁺ [mM]. In mM. |
| `conditions.K` | number |  |  | ≥ 0 | K⁺ [mM]. In mM. |
| `conditions.Tris` | number |  |  | ≥ 0 | Tris buffer [mM]. In mM. |
| `conditions.Mg` | number |  |  | ≥ 0 | Mg²⁺ [mM]. In mM. |
| `conditions.dNTPs` | number |  |  | ≥ 0 | total dNTPs [mM]. In mM. |
| `conditions.dnac1` | number |  |  | ≥ 0 | primer / higher-concentration strand [nM]. In nM. |
| `conditions.dnac2` | number |  |  | ≥ 0 | template / other strand [nM]. In nM. |
| `conditions.saltcorr` | number |  |  | 0–7 | Biopython salt-correction method 0–7 (0 = none). It moves the answer more than any other knob here: on a 24-mer at the Taq buffer the eight span 79.302 °C (method 0) to 66.009 °C (method 2). |
| `conditions.selfcomp` | boolean |  |  |  | both strands are one self-complementary oligo (the concentration term becomes dnac1 rather than dnac1 − dnac2/2). |
| `conditions.method` | `"santaLucia"` · `"dbd"` |  |  |  | which validated nearest-neighbour model and default buffer: santaLucia (pydna `tm_default`, Taq) or dbd (pydna `tm_dbd`, Phusion / Pfu-Sso7d). Values: santaLucia (SantaLucia (pydna tm_default, Taq)), dbd (DNA-binding domain (pydna tm_dbd, Phusion)). |
| `conditions.nnTable` | string |  |  |  | override the method's nearest-neighbour table; the buffer convention is unchanged. |
| `conditions.additives` | object |  |  |  | DMSO and formamide, applied AFTER the nearest-neighbour Tm. |
| `conditions.additives.DMSO` | number |  |  | 0–100 | DMSO [% v/v]. In %. |
| `conditions.additives.fmd` | number |  |  | ≥ 0 | formamide: percent when `fmdmethod` is 1, molar when it is 2. |
| `conditions.additives.dmsoMethod` | `"ahs01"` · `"mus81"` · `"cul76"` · `"esc80"` |  |  |  | which published DMSO depression sets the coefficient. Values: ahs01 (Ahsen et al. (2001) (0.75 °C per %)), mus81 (Musielski et al. (1981) (0.6 °C per %)), cul76 (Cullen and Bick (1976) (0.5 °C per %)), esc80 (Escara and Hutton (1980) (0.675 °C per %)). |
| `conditions.additives.DMSOfactor` | number |  |  | ≥ 0 | °C of Tm lost per % DMSO, as an explicit override. Supplying it WINS over `dmsoMethod`, and detaches the number from its citation. |
| `conditions.additives.fmdfactor` | number |  |  | ≥ 0 | °C lost per % formamide (method 1). Papers report 0.6 to 0.72. |
| `conditions.additives.fmdmethod` | `1` · `2` |  |  |  | 1 = linear % formamide (McConaughy 1969) · 2 = GC-dependent, molar (Blake & Delcourt 1996). Values: 1 (Linear %, McConaughy 1969), 2 (GC-dependent molar, Blake & Delcourt 1996). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `primers` | any |  | per fragment: the tailed amplicon its primers make, that amplicon's length, and both primers with tail, footprint, length and footprint Tm |
| `amplicons` | any |  | the PCR products these primers make, as sequence RECORDS carrying each fragment's features at their shifted positions. THIS is what assembles: wire it into `gibson_assemble.fragments`, not the untailed fragments |
| `cost` | any |  | what the oligo set costs at a vendor's published list price: per oligo the product, per-base rate and price, plus the set total, the oligos no listed product covers, and the date the prices were read. One supplier's list price, not a quote |
| `costTotal` | number |  | list-price total for the oligos that could be priced (see `cost.unpriced` for any that could not) |
| `primerCount` | number |  | oligos to order (two per fragment) |
| `overlap` | number | bp | homology designed between neighbours (bp) |
| `circular` | boolean |  | whether the ring was closed |
| `conditions` | any |  | the buffer the target Tm was measured in (salt, magnesium, dNTPs, oligo concentration and the salt-correction method) or a note saying pydna's defaults were used |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_gibson_primers",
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

### design_ligation_independent_primers

**Design ligation independent primers**: _Which primers amplify each fragment with the arm that makes a junction this method's chemistry can close, and is that arm one its own authority stands behind?_

Design the PCR primers a ligation-independent reaction needs (LIC, SLIC, In-Fusion, CPEC or USER): a Tm-matched pair per amplified fragment, in the order given. The first four carry the homology arm their own method's authority states (pydna assembly_fragments); USER instead carries a complementary deoxyuridine tail PAIR at each junction, 6–10 nt, found rather than chosen so each dU lands on a dT (Bitinaite et al. 2007; pydna user_assembly_design). This is the step `ligation_independent_clone` assumes has already happened: that tool predicts the reaction, this one produces the oligos to order.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The fragments are joined in the order given, the first being the backbone.
- Each method's arm is its own authority's number, stated per primer (Novagen TB163, EMBL PEPcore, Takara, the CPEC protocol sheet).
- Melting temperatures are the stated nearest-neighbour model's at the stated conditions.

**Does not:**
- USER designs CONSECUTIVE junctions only, as its own designer does: there is no wrap from the last fragment back to the first, because a circular USER construct closes on the vector's own fixed 3' extensions (Bitinaite et al. use pNEB206A's 8 nt), which this does not design.
- USER's extension is found, not chosen, so `arm_nt` does not apply to it: the dU has to land on a dT and the two tails at a junction have to be each other's reverse complement. Each junction's extension is reported in `extensions`.
- A USER chain whose junction has no A-to-T pair inside 6–10 nt is refused by name rather than designed around: the upstream search then tails one primer twice, giving two uracils and a nicked molecule that cannot anneal.
- Does not screen the primers for dimers, hairpins or off-target priming; check them separately.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the fragments to join, IN ASSEMBLY ORDER, the first being the backbone: wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `true` |  | put the node's subject first, as the backbone. |
| `method` | `"lic"` · `"slic"` · `"in-fusion"` · `"cpec"` · `"user"` |  | `"in-fusion"` |  | the cloning method, which decides what the tail is: LIC's arm is the Ek/LIC vectors' fixed overhang, SLIC's and CPEC's are ranges, In-Fusion widens its own for more than one insert, and USER's is a complementary dU pair whose length the search finds. |
| `arm_nt` | number |  |  | 4–80 | the homology arm on ONE primer, which is the unit every one of these authorities states. Left unset, the method's own recommended arm. Does not apply to USER, which finds its extension instead. In nt. |
| `backbone` | `"amplified"` · `"linearized"` |  | `"amplified"` |  | whether the first fragment is amplified with the others (pydna splits each junction across the two neighbouring primers, so the junction is twice the arm) or supplied already cut (the whole arm goes on its neighbour's primer, and the junction is the arm). |
| `eklic` | boolean |  | `false` |  | LIC only: use the Ek/LIC vectors' own fixed extensions (Novagen TB163) instead of designing an arm. One insert only, and the vector is supplied cut. |
| `eklic_tag` | boolean |  | `true` |  | Ek/LIC only: keep the C-terminal tag, or close the insert with the in-frame stop TB163 gives for a construct that omits it. Only when eklic is true. Advanced. |
| `target_tm` | number |  | `58` | 40–72 | target annealing Tm for each primer's 3' footprint. In °C. |
| `circular` | boolean |  | `true` |  | close the ring: the last fragment also overlaps the first. USER does not wrap on its own, so a USER ring needs a vector named below. |
| `user_vector` | `"none"` · `"pNEB206A"` |  | `"none"` |  | USER only: join the two outer ends to a vector that already carries fixed 3' extensions, which is how a USER construct closes a ring. pNEB206A is the vector the method's own paper uses. Values: none (None (linear chain)). Only when method is user. |
| `user_vector_end` | `"left"` · `"right"` |  | `"left"` |  | USER with a vector: which of its two DIFFERENT extensions the first fragment's forward primer matches, which is what sets the insert's orientation in the vector. Values: left (Left (GGAGACAU)), right (Right (GGGAAAGU)). Only when user_vector is pNEB206A. Advanced. |
| `min_footprint` | number |  | `13` | 8–40 | shortest annealing footprint the designer may settle for (pydna's `limit`). In nt. Advanced. |
| `conditions` | object |  |  |  | salt, magnesium, dNTP and oligo concentrations plus the salt-correction method the target Tm is measured in. Left unset it is filled from your reaction-conditions settings, and falls back to pydna's Taq defaults when there are none. Advanced. |
| `conditions.Na` | number |  |  | ≥ 0 | Na⁺ [mM]. In mM. |
| `conditions.K` | number |  |  | ≥ 0 | K⁺ [mM]. In mM. |
| `conditions.Tris` | number |  |  | ≥ 0 | Tris buffer [mM]. In mM. |
| `conditions.Mg` | number |  |  | ≥ 0 | Mg²⁺ [mM]. In mM. |
| `conditions.dNTPs` | number |  |  | ≥ 0 | total dNTPs [mM]. In mM. |
| `conditions.dnac1` | number |  |  | ≥ 0 | primer / higher-concentration strand [nM]. In nM. |
| `conditions.dnac2` | number |  |  | ≥ 0 | template / other strand [nM]. In nM. |
| `conditions.saltcorr` | number |  |  | 0–7 | Biopython salt-correction method 0–7 (0 = none). It moves the answer more than any other knob here: on a 24-mer at the Taq buffer the eight span 79.302 °C (method 0) to 66.009 °C (method 2). |
| `conditions.selfcomp` | boolean |  |  |  | both strands are one self-complementary oligo (the concentration term becomes dnac1 rather than dnac1 − dnac2/2). |
| `conditions.method` | `"santaLucia"` · `"dbd"` |  |  |  | which validated nearest-neighbour model and default buffer: santaLucia (pydna `tm_default`, Taq) or dbd (pydna `tm_dbd`, Phusion / Pfu-Sso7d). Values: santaLucia (SantaLucia (pydna tm_default, Taq)), dbd (DNA-binding domain (pydna tm_dbd, Phusion)). |
| `conditions.nnTable` | string |  |  |  | override the method's nearest-neighbour table; the buffer convention is unchanged. |
| `conditions.additives` | object |  |  |  | DMSO and formamide, applied AFTER the nearest-neighbour Tm. |
| `conditions.additives.DMSO` | number |  |  | 0–100 | DMSO [% v/v]. In %. |
| `conditions.additives.fmd` | number |  |  | ≥ 0 | formamide: percent when `fmdmethod` is 1, molar when it is 2. |
| `conditions.additives.dmsoMethod` | `"ahs01"` · `"mus81"` · `"cul76"` · `"esc80"` |  |  |  | which published DMSO depression sets the coefficient. Values: ahs01 (Ahsen et al. (2001) (0.75 °C per %)), mus81 (Musielski et al. (1981) (0.6 °C per %)), cul76 (Cullen and Bick (1976) (0.5 °C per %)), esc80 (Escara and Hutton (1980) (0.675 °C per %)). |
| `conditions.additives.DMSOfactor` | number |  |  | ≥ 0 | °C of Tm lost per % DMSO, as an explicit override. Supplying it WINS over `dmsoMethod`, and detaches the number from its citation. |
| `conditions.additives.fmdfactor` | number |  |  | ≥ 0 | °C lost per % formamide (method 1). Papers report 0.6 to 0.72. |
| `conditions.additives.fmdmethod` | `1` · `2` |  |  |  | 1 = linear % formamide (McConaughy 1969) · 2 = GC-dependent, molar (Blake & Delcourt 1996). Values: 1 (Linear %, McConaughy 1969), 2 (GC-dependent molar, Blake & Delcourt 1996). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `primers` | any |  | per amplified fragment: the tailed amplicon its primers make, that amplicon's length, and both primers with tail, footprint, length and footprint Tm |
| `reactants` | any |  | the molecules that actually react, as sequence RECORDS: the amplicons where primers were designed, and any fragment supplied cut as itself. THIS is what to wire into `ligation_independent_clone.fragments`, not the untailed fragments |
| `junctionBp` | number | bp | the homology the design creates at each junction: the number `ligation_independent_clone.arm_nt` needs for the reaction to be predicted as designed |
| `armNt` | number | nt | the arm on one primer |
| `armVerdict` | string |  | whether that arm is one the method's authority stands behind, in its own words |
| `extensions` | any |  | USER only: per junction, the two fragments it joins, the single-stranded 3' extension each side gets (which is also where the dU sits), both tails, and whether that length is one the authority stands behind |
| `vectorEnds` | any |  | USER with a vector: the two FIXED extensions that close the ring, which tail went on which outer primer, and where they come from. Not designed, because the vector was manufactured with them. Null when no vector is named, since a linear chain has no fixed ends to close on |
| `primerCount` | number |  | oligos to order (two per amplified fragment) |
| `summary` | string |  | what was designed, naming the method and its chemistry |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_ligation_independent_primers",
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

### design_multisite_primers

**Design multisite primers**: _Which one-reaction QCLM primers make several mutations at once, with codons from an organism's usage table?_

Design QCLM (quick-change lightning multi-site) oligos: one primer per mutated site, all annealing in one reaction, with the codons drawn from an organism's usage table. A design/write.

<sub>returns new records · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- The codon usage table is the organism's.

**Does not:**
- Designs the oligos; the yield of all-sites-mutated clones is not predicted.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cds` | string | **yes** |  |  | the CDS nucleotide sequence, in frame from the start codon. |
| `mutations` | string | **yes** |  |  | the substitutions, comma- or space-separated, as [WT][pos][MUT]: e.g. "E42L, E42W, K107M". Several entries at one position are ONE site delivering several aminos. |
| `seed` | number |  | `24301` | ≥ 0 | seed for the codon draw. The same seed and the same request give the same oligos; change it to re-roll. |
| `organism` | `"e-coli"` · `"yeast"` |  | `"e-coli"` |  | codon-usage table the synonymous choice is drawn from. |
| `five_end_flank` | string |  |  |  | explicit 5' context. Left empty, 60 bp is read off the open record either side of the CDS. Advanced. |
| `three_end_flank` | string |  |  |  | explicit 3' context, the partner of `five_end_flank`. Advanced. |
| `min_temperature` | number |  | `75` | 40–95 | lowest Tm threshold the growth scan sweeps. In °C. |
| `max_temperature` | number |  | `90` | 40–95 | highest Tm threshold swept. In °C. |
| `temp_range_size` | number |  | `5` | 0–20 | width of the acceptable Tm window around the reaction temperature. In °C. Advanced. |
| `temp_threshold_step` | number |  | `1` | 1–10 | step between Tm thresholds tried. In °C. Advanced. |
| `min_primer_size` | number |  | `23` | 10–120 | shortest oligo. In nt. Advanced. |
| `max_primer_size` | number |  | `60` | 10–120 | longest oligo. In nt. Advanced. |
| `min_three_end_size` | number |  | `10` | 0–90 | bases between the last mutated codon and the 3' terminus, minimum. In nt. Advanced. |
| `max_three_end_size` | number |  | `40` | 0–90 | longest 3' tail. In nt. Advanced. |
| `min_five_end_size` | number |  | `10` | 0–90 | bases between the 5' terminus and the first mutated codon, minimum. In nt. Advanced. |
| `max_five_end_size` | number |  | `40` | 0–90 | longest 5' lead. In nt. Advanced. |
| `min_gc_content` | number |  | `40` | 0–100 | lowest oligo GC accepted. In %. Advanced. |
| `max_gc_content` | number |  | `60` | 0–100 | highest GC accepted. In %. Advanced. |
| `use_degeneracy_codon` | boolean |  | `true` |  | collapse a site's codons into one IUPAC-degenerate codon (upstream's default). Off, each amino gets its own oligo. |
| `codon_usage_frequency_threshold` | number |  | `0.1` | 0–1 | discard synonymous codons rarer than this fraction in the chosen organism. |
| `na` | number |  | `0` | 0–1000 | sodium concentration the salt correction is computed for. In mM. Only when gc_value_set is not QuickChange or Chester_1993. Advanced. |
| `k` | number |  | `50` | 0–1000 | potassium concentration. In mM. Advanced. |
| `tris` | number |  | `20` | 0–1000 | Tris concentration. In mM. Only when gc_value_set is not QuickChange or Chester_1993. Advanced. |
| `mg` | number |  | `2` | 0–200 | magnesium concentration — the term the Owczarzy corrections are most sensitive to. In mM. Advanced. |
| `dntp` | number |  | `0.2` | 0–100 | total dNTP concentration, which chelates magnesium and so lowers the effective Mg²⁺. In mM. Advanced. |
| `precision` | number |  | `1` | 0–1 | decimal places the reported Tm is rounded to. In dp. Advanced. |
| `gc_value_set` | `"QuickChange"` · `"Chester_1993"` · `"Schildkraut_1965"` · `"Primer3"` · `"Ahsen_2001"` |  | `"QuickChange"` |  | which published GC-formula parameter set the melting temperature is computed under. Values: QuickChange (QuikChange (the kit manufacturer’s own formula)), Chester_1993 (Marmur-Doty (Chester & Marshak 1993)), Schildkraut_1965 (Schildkraut & Lifson 1965 (Marmur-Doty + log[Na⁺])), Primer3 (Primer3Plus product Tm (Biopython’s default set)), Ahsen_2001 (von Ahsen 2001 (accuracy against ease of use)). Advanced. |
| `non_overlapping_primers` | boolean |  | `false` |  | forbid oligos from overlapping each other. Upstream ranks only the LAST split's solutions with this on (a reproduced bug, see the port header). Advanced. |
| `use_primer3` | boolean |  | `true` |  | apply primer3 hairpin / homodimer / heterodimer penalties. Advanced. |
| `temp_weight` | number |  | `16` | 0–256 | score weight on Tm deviation. Advanced. |
| `primer_size_weight` | number |  | `4` | 0–256 | score weight on oligo length deviation. Advanced. |
| `three_end_size_weight` | number |  | `8` | 0–256 | score weight on 3'-tail length deviation. Advanced. |
| `five_end_size_weight` | number |  | `1` | 0–256 | score weight on 5'-lead length deviation. Advanced. |
| `gc_content_weight` | number |  | `0` | 0–256 | score weight on GC overflow. Advanced. |
| `mutation_coverage_weight` | number |  | `160` | 0–512 | score weight on how many of the requested aminos the design actually delivers: upstream's dominant term. Advanced. |
| `hairpin_temperature_weight` | number |  | `32` | 0–256 | score weight on hairpin Tm. Advanced. |
| `primer_dimer_temperature_weight` | number |  | `32` | 0–256 | score weight on dimer Tm. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `oligos` | any |  | one oligo per site, with its span, Tm, GC and the degenerate codons it installs |
| `mutationCoverage` | number |  | fraction of the requested amino acids the design actually delivers, 0–1 |
| `reactionTemperature` | number | °C | the ONE annealing temperature the winning solution is built for |
| `failureCount` | number |  | constraint breaches in the winning solution (0 = every oligo inside its limits) |
| `seed` | number |  | the seed this design was drawn with: change it to re-roll, keep it to reproduce |
| `fullSequence` | string |  | the construct the oligo coordinates are on: flank + CDS + flank |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_multisite_primers",
  "arguments": {
    "cds": "<string>",
    "mutations": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### design_mutagenesis_primers

**Design mutagenesis primers**: _Which primers introduce this point change in a CDS by SOE-PCR or QuikChange?_

Design site-directed mutagenesis (SOE-PCR/QuikChange) primers for a point change on a CDS: the ranked inner mutagenic pairs, the constant outer pair, and the single spanning primer that replaces an outer when the site sits too near a CDS end. A design/write.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The CDS is in frame and the change is the codon substitution named.

**Does not:**
- Ranks inner pairs by SpliceCraft's score; it does not screen them for dimers.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cds` | string | **yes** |  |  | the CDS nucleotide sequence, in frame from the start codon. |
| `mutation` | string | **yes** |  |  | the change as [WT][pos][MUT], e.g. "W140F" (1-based residue). |
| `tm_model` | `"santalucia"` · `"wallace"` · `"gc:Chester_1993"` · `"gc:QuickChange"` · `"gc:Schildkraut_1965"` · `"gc:Wetmur_Melting_1991"` · `"gc:Wetmur_RNA_1991"` · `"gc:Wetmur_DNA_RNA_1991"` · `"gc:Primer3"` · `"gc:Ahsen_2001"` |  | `"santalucia"` |  | Tm scale the candidates are scored and ranked on. The 55-75 °C window is calibrated for SantaLucia NN; `wallace` is upstream's primer3-free fallback, kept for golden parity. Values: santalucia (SantaLucia nearest-neighbor (Biopython Tm_NN defaults)), wallace (Wallace rule (4 °C per G·C, 2 °C per A·T)), gc:Chester_1993 (GC formula: Marmur-Doty (Chester & Marshak 1993)), gc:QuickChange (GC formula: QuikChange (the kit manufacturer’s own formula)), gc:Schildkraut_1965 (GC formula: Schildkraut & Lifson 1965 (Marmur-Doty + log[Na⁺])), gc:Wetmur_Melting_1991 (GC formula: Wetmur 1991, DNA (MELTING 4.3 approximate mode)), gc:Wetmur_RNA_1991 (GC formula: Wetmur 1991, RNA), gc:Wetmur_DNA_RNA_1991 (GC formula: Wetmur 1991, RNA/DNA hybrid), gc:Primer3 (GC formula: Primer3Plus product Tm (Biopython’s default set)), gc:Ahsen_2001 (GC formula: von Ahsen 2001 (accuracy against ease of use)). |
| `codon_usage_tsv` | string |  |  |  | codon-usage table the mutant codon is drawn from, as a Kazusa-style TSV. Left empty it is the built-in E. coli K12 table, which is what the panel's codon picker opens on. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `mutCodon` | string |  | the mutant codon installed |
| `wtCodon` | string |  | the wild-type codon replaced |
| `ntPosition` | number |  | 1-based nt position of the changed codon's first base, counting from the start of the CDS (the engine returns `ntStart + 1`). This said 0-based until 2026-09-02 and it never was: a coordinate convention stated wrongly is worse than one left unstated, because a downstream node acts on it |
| `ntChanges` | number |  | number of nucleotides changed |
| `candidates` | any |  | the candidate inner primer pairs (with Tm) |
| `outer` | any |  | the constant outer primer pair (BsaI-tailed), each with its annealing Tm and GC |
| `edgeCase` | any |  | set only when the site sits too close to a CDS end for an inner pair: the single spanning primer to use and which outer it replaces. Null otherwise |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_mutagenesis_primers",
  "arguments": {
    "cds": "<string>",
    "mutation": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### design_overhang_set

**Design overhang set**: _Which overhang set of a given size ligates with high fidelity by measured data, keeping any junctions that cannot change?_

Design a high-fidelity Golden Gate overhang set of a given size against measured ligation data, optionally pinning junctions you cannot change (a fixed vector's own overhangs). The counterpart to score_overhang_fidelity: that grades a set you already have, this proposes one. The search is greedy-plus-steepest-ascent over the same golden-validated objective: real measured data, a heuristic path, no claim of finding the optimum.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Fidelity is the measured T4 ligase data the scorer uses.

**Does not:**
- A greedy-plus-steepest-ascent search: no claim of finding the optimum.
- The golden grades the fidelity objective, not the search path.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `size` | number |  | `6` | 2–30 | how many junctions the assembly needs (parts + 1 for a circular construct, counted as junctions). |
| `fixed` | string[] |  |  |  | junctions you cannot change, such as a destination vector's own overhangs. They are never considered for replacement and are counted inside `size`. |
| `enzyme` | string |  |  |  | the Type-IIS enzyme the reaction uses, which picks that enzyme's own measured matrix when one exists. Only when dataset is not given. |
| `dataset` | `"BsaI-HFv2"` · `"BsmBI-v2"` · `"Esp3I"` · `"BbsI-HF"` · `"SapI"` · `"T4-01h-25C"` · `"T4-01h-37C"` · `"T4-18h-25C"` · `"T4-18h-37C"` |  |  |  | design against this measured matrix instead of the one the enzyme implies. Values: BsaI-HFv2 (BsaI-HFv2, Golden Gate cycling (4 nt)), BsmBI-v2 (BsmBI-v2, Golden Gate cycling (4 nt)), Esp3I (Esp3I, Golden Gate cycling (4 nt)), BbsI-HF (BbsI-HF, Golden Gate cycling (4 nt)), SapI (SapI, Golden Gate cycling (3 nt)), T4-01h-25C (T4 DNA ligase, 1 h at 25 C (4 nt)), T4-01h-37C (T4 DNA ligase, 1 h at 37 C (4 nt)), T4-18h-25C (T4 DNA ligase, 18 h at 25 C (4 nt)), T4-18h-37C (T4 DNA ligase, 18 h at 37 C (4 nt)). |
| `start_from` | string[] |  |  |  | the set you already have, as a second starting point. Given one of the same size, the answer is never WORSE than it: the greedy build alone can land in its own basin and lose points against a real set. Wire `golden_gate_assemble.overhangs` here. |
| `candidate_pool` | number |  | `96` | 8–256 | how many of the strongest-annealing overhangs the search considers. Higher is a better set and a slower run. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `overhangs` | any |  | the designed set, pinned junctions first. Wire it into score_overhang_fidelity to see the full per-junction breakdown |
| `fidelity` | number |  | the designed set's fidelity, 0-1, on the same measured matrix |
| `percent` | number | % | the same number as a percentage |
| `dataset` | string |  | the measured matrix designed against |
| `fixed` | any |  | the junctions that were pinned and never replaced |
| `from` | string |  | which starting point won: `greedy` for the built set, `yours` for `start_from` improved in place |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_overhang_set",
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

### design_saturation_primers

**Design saturation primers**: _Which overlapping primer pairs, one per site, carry a degenerate codon at every site in one reaction?_

Design site-saturation mutagenesis (SSM) primers: one overlapping forward/reverse pair per site, each carrying a degenerate codon, sharing ONE reaction-level overlap and 3' temperature so every site amplifies in the same tube (both of Mutation Maker's solvers: fast approximation by default, exhaustive search on request). Every Tm is Biopython's `Tm_NN` over the Allawi & SantaLucia 1997 nearest-neighbour table (`DNA_NN3`, upstream's own), under the salt correction and buffer below. A design/write.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Tm is Biopython's Tm_NN over the Allawi and SantaLucia 1997 table at the stated conditions.

**Does not:**
- The fast solver approximates; only the exhaustive one searches every option.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `cds` | string | **yes** |  |  | the CDS nucleotide sequence, in frame from the start codon (length must be a multiple of 3). |
| `sites` | string | **yes** |  |  | the saturation sites, comma- or space-separated, as [WT][pos]X: e.g. "V2X, K107X". 1-based residue positions. |
| `degenerate_codon` | string |  | `"NNK"` |  | the degenerate codon installed at every site (NNK is the common 32-codon choice). |
| `solver` | `"fast"` · `"exhaustive"` |  | `"fast"` |  | which of Mutation Maker's two solvers designs the pairs. `fast` grows one candidate per site per temperature combination (upstream's own default, milliseconds). `exhaustive` enumerates every primer of every allowed length at every allowed start and scores every geometrically valid pair: hundreds of thousands per site, seconds rather than milliseconds, and it reports what it searched. Values: fast (Fast approximation), exhaustive (Exhaustive search). |
| `forward_primer` | string |  |  |  | 5' flanking primer, 5'→3'. Left empty, it is read off the open plasmid 56 bp either side of the CDS (22 nt, and only when it occurs there exactly once). |
| `reverse_primer` | string |  |  |  | 3' flanking primer, 5'→3' on its own strand. Left empty, it is read off the open plasmid 56 bp either side of the CDS (22 nt, and only when it occurs there exactly once). |
| `five_end_flank` | string |  |  |  | explicit 5' flanking sequence: only for a free-standing gene with no plasmid open, and then the 3' flank is required too. Advanced. |
| `three_end_flank` | string |  |  |  | explicit 3' flanking sequence, the partner of `five_end_flank`. Advanced. |
| `min_overlap_temperature` | number |  | `57` | 30–95 | lowest overlap Tm the reaction may settle on. In °C. |
| `max_overlap_temperature` | number |  | `85` | 30–95 | highest overlap Tm allowed. In °C. |
| `min_three_end_temperature` | number |  | `57` | 30–95 | lowest 3'-end Tm (used when `exclude_flanking_primers` is on; otherwise the window comes from the flanking pair). In °C. Only when exclude_flanking_primers is true. |
| `max_three_end_temperature` | number |  | `85` | 30–95 | highest 3'-end Tm allowed. In °C. |
| `three_end_temp_range` | number |  | `5` | 0–20 | width of the 3'-end Tm window scanned around each candidate temperature. In °C. Advanced. |
| `overlap_temp_range` | number |  | `5` | 0–20 | width of the overlap Tm window. In °C. Advanced. |
| `three_end_temp_range_step` | number |  | `2` | 1–10 | step between 3'-end temperatures tried. In °C. Advanced. |
| `overlap_temp_range_step` | number |  | `3` | 1–10 | step between overlap temperatures tried. In °C. Advanced. |
| `separate_forward_reverse_temperatures` | boolean |  | `true` |  | optimise the forward and reverse 3' temperatures independently. Advanced. |
| `exclude_flanking_primers` | boolean |  | `false` |  | take the 3' Tm window from the explicit min/max above instead of from the flanking pair's own Tm. Advanced. |
| `min_primer_size` | number |  | `33` | 10–120 | shortest whole primer. In nt. Advanced. |
| `max_primer_size` | number |  | `60` | 10–120 | longest whole primer. In nt. Advanced. |
| `min_overlap_size` | number |  | `33` | 6–120 | shortest shared overlap. In nt. Advanced. |
| `max_overlap_size` | number |  | `60` | 6–120 | longest overlap. Upstream's scan stops two short of this (a reproduced quirk, see the port header). In nt. Advanced. |
| `min_three_end_size` | number |  | `15` | 3–90 | shortest 3' arm beyond the mutated codon. In nt. Advanced. |
| `min_five_end_size` | number |  | `3` | 0–90 | shortest 5' arm before the mutated codon. In nt. Advanced. |
| `max_three_end_size` | number |  | `42` | 3–120 | longest 3' arm beyond the mutated codon. Bounds the search area and discards candidates whose 3' arm overruns it. In nt. Only when solver is exhaustive. Advanced. |
| `max_five_end_size` | number |  | `60` | 0–120 | longest 5' arm before the mutated codon. In nt. Only when solver is exhaustive. Advanced. |
| `min_gc_content` | number |  | `40` | 0–100 | lowest primer GC accepted before a primer is flagged out of range. In %. Advanced. |
| `max_gc_content` | number |  | `60` | 0–100 | highest GC accepted. In %. Advanced. |
| `three_end_temp_weight` | number |  | `16` | 0–128 | score weight on 3'-end Tm deviation. Advanced. |
| `three_end_size_weight` | number |  | `8` | 0–128 | score weight on 3'-end length deviation. Advanced. |
| `overlap_temp_weight` | number |  | `1` | 0–128 | score weight on overlap Tm deviation. Advanced. |
| `gc_content_weight` | number |  | `0` | 0–128 | score weight on GC overflow. Upstream's default is 0, and its GC term counts G twice and never counts C (a reproduced bug, see the port header): raising this weight makes that quirk observable. Advanced. |
| `hairpin_temperature_weight` | number |  | `32` | 0–128 | score weight on hairpin Tm. Only when compute_hairpin_homodimer is true. Advanced. |
| `primer_dimer_temperature_weight` | number |  | `32` | 0–128 | score weight on homo/heterodimer Tm. Only when compute_hairpin_homodimer is true. Advanced. |
| `compute_hairpin_homodimer` | boolean |  | `false` |  | add the hairpin/homodimer/heterodimer penalty to the score (roughly doubles the run; off upstream). Advanced. |
| `salt_correction` | `"No"` · `"Schildkraut_1965"` · `"Wetmur_1991"` · `"SantaLucia_1996"` · `"SantaLucia_1998"` · `"SantaLucia_DeltaS_1998"` · `"Owczarzy_2004"` · `"Owczarzy_2008"` |  | `"Owczarzy_2004"` |  | salt-correction method, in Biopython's `saltcorr` order. Values: No (None), Schildkraut_1965 (Schildkraut & Lifson 1965 (16.6 · log[Na⁺])), Wetmur_1991 (Wetmur 1991 (16.6 · log[Na⁺/(1 + 0.7 · Na⁺)])), SantaLucia_1996 (SantaLucia 1996 (12.5 · log[Na⁺])), SantaLucia_1998 (SantaLucia 1998 (11.7 · log[Na⁺])), SantaLucia_DeltaS_1998 (SantaLucia 1998, entropy (corrects ΔS, not Tm)), Owczarzy_2004 (Owczarzy 2004 (GC-dependent, corrects 1/Tm)), Owczarzy_2008 (Owczarzy 2008 (Mg²⁺ decision tree, dNTP-corrected)). Advanced. |
| `na` | number |  | `50` | 0–1000 | sodium concentration the salt correction is computed for. In mM. Advanced. |
| `k` | number |  | `50` | 0–1000 | potassium concentration. In mM. Advanced. |
| `tris` | number |  | `20` | 0–1000 | Tris concentration. In mM. Advanced. |
| `mg` | number |  | `2` | 0–200 | magnesium concentration — the term the Owczarzy corrections are most sensitive to. In mM. Advanced. |
| `dntp` | number |  | `0.2` | 0–100 | total dNTP concentration, which chelates magnesium and so lowers the effective Mg²⁺. In mM. Advanced. |
| `dnac1` | number |  | `500` | 0–100000 | the higher-concentration strand (the primer, in a large excess). In nM. Advanced. |
| `dnac2` | number |  | `25` | 0–100000 | the lower-concentration strand (the template). In nM. Advanced. |
| `precision` | number |  | `0` | 0–1 | decimal places the reported Tm is rounded to. In dp. Advanced. |
| `oligo_prefix` | string |  | `"ssm"` |  | prefix for the designed oligo names. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `pairs` | any |  | one designed forward/reverse pair per site, with its overlap, temperatures, GC and in-range flags |
| `siteCount` | number |  | sites requested |
| `foundCount` | number |  | sites the solver found a pair for (< siteCount means the parameters were too tight for some) |
| `overlapTemperature` | number | °C | the ONE overlap Tm the whole reaction settled on |
| `forwardTemperature` | number | °C | reaction-level forward 3'-end Tm |
| `reverseTemperature` | number | °C | reaction-level reverse 3'-end Tm |
| `fullSequence` | string |  | the construct the design spans, flanking primer to flanking primer |
| `search` | any |  | what the solver actually searched: candidates enumerated and kept, pairs scored, temperature combinations tried. Null for the fast solver, which enumerates nothing |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_saturation_primers",
  "arguments": {
    "cds": "<string>",
    "sites": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### design_split_sites

**Design split sites**: _Where should one sequence be cut into Golden Gate fragments so that the overhangs the cuts create ligate efficiently and faithfully?_

Decide where to CUT one sequence into Golden Gate fragments, optimising the split positions and the overhangs they create together. Where design_overhang_set proposes junctions for parts you already have, this fragments a sequence you are about to order: it searches every legal arrangement of fragments in your length window and ranks them by the measured ligation efficiency and fidelity of the overhangs each arrangement produces. Ported from OOGGA (Mukundan & Madhusudhan 2025) and scored against the same Potapov 2018 T4 ligase data the fidelity tools use.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Fragment lengths must fall in the stated window.
- Ligation efficiency and fidelity are the measured Potapov 2018 T4 ligase data.

**Does not:**
- Ranks arrangements by the overhangs only; synthesis difficulty of each fragment is not scored.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the sequence to fragment, in one piece. Leave it empty to fragment the open record. |
| `min_length` | number |  | `300` | ≥ 8 | shortest allowed fragment, in bases: usually what your synthesis vendor will accept. |
| `max_length` | number |  | `600` | ≥ 8 | longest allowed fragment, in bases: the vendor's upper limit, or the length you can sequence in one read. |
| `traces` | number |  | `5` | 1–25 | how many ranked alternatives to return. The best arrangement is rarely the only acceptable one, and the runner-up often avoids a site you care about. |
| `fragments` | number |  |  | 2–40 | pin the number of fragments instead of letting the search choose. Leave empty to take whatever the length window allows. |
| `efficiency_weight` | number |  | `1` | 0–10 | exponent on the running ligation EFFICIENCY: raise it to favour junctions that ligate readily. Efficiency and fidelity are different failure modes: a junction can ligate eagerly and promiscuously. Advanced. |
| `fidelity_weight` | number |  | `1` | 0–10 | exponent on the running FIDELITY: raise it to favour junctions that ligate to the right partner rather than a mismatched one. Advanced. |
| `max_overhang_identity` | number |  | `2` | 0–3 | most positions two overhangs in the set may share before they are treated as confusable. Lower is stricter and rules out more arrangements. Advanced. |
| `alien_overhangs` | string[] |  |  |  | junctions already committed elsewhere in the assembly (a fixed vector's own ends), which this set must not collide with. Advanced. |
| `exclude_from` | number |  |  | ≥ 0 | start of a span no cut may fall in: a feature you need kept intact. Use with exclude_to. Advanced. |
| `exclude_to` | number |  |  | ≥ 0 | end of that span, exclusive. Only when exclude_from is set. Advanced. |
| `dataset` | `"BsaI-HFv2"` · `"BsmBI-v2"` · `"Esp3I"` · `"BbsI-HF"` · `"SapI"` · `"T4-01h-25C"` · `"T4-01h-37C"` · `"T4-18h-25C"` · `"T4-18h-37C"` |  | `"T4-18h-37C"` |  | the measured ligation matrix to score against. OOGGA's own published choice is the T4 18 h 37 C set. Values: BsaI-HFv2 (BsaI-HFv2, Golden Gate cycling (4 nt)), BsmBI-v2 (BsmBI-v2, Golden Gate cycling (4 nt)), Esp3I (Esp3I, Golden Gate cycling (4 nt)), BbsI-HF (BbsI-HF, Golden Gate cycling (4 nt)), SapI (SapI, Golden Gate cycling (3 nt)), T4-01h-25C (T4 DNA ligase, 1 h at 25 C (4 nt)), T4-01h-37C (T4 DNA ligase, 1 h at 37 C (4 nt)), T4-18h-25C (T4 DNA ligase, 18 h at 25 C (4 nt)), T4-18h-37C (T4 DNA ligase, 18 h at 37 C (4 nt)). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `breaks` | any |  | the winning arrangement's cut positions, in reading order |
| `fragments` | any |  | the fragments to order: sequence, span, length and the overhang at each end. Consecutive fragments overlap by exactly the four-base junction |
| `overhangs` | any |  | the junctions the winning arrangement creates: wire this straight into score_overhang_fidelity to grade the set it chose |
| `score` | number |  | the objective for the winning arrangement: net efficiency^w x net fidelity^w |
| `net_efficiency` | number |  | net ligation efficiency across every junction, 0-1 |
| `net_fidelity` | number |  | net fidelity across every junction, 0-1 |
| `fragment_count` | number |  | how many fragments the winning arrangement needs |
| `alternatives` | any |  | the other ranked arrangements, each with its own breaks, score and junctions: the best is rarely the only acceptable one |
| `candidates` | number |  | how many arrangements were feasible at all under these constraints |
| `dataset` | string |  | the measured matrix actually scored against |
| `report` | any |  | the whole result, every arrangement in full |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "design_split_sites",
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

### digest_fragments

**Digest fragments**: _Which fragments, with which ends, does a digest of this molecule produce?_

Run a restriction digest of the subject with the given enzymes, into real fragments (sequence + both overhangs). Emits the selected fragment as a NEW record, so a downstream gel/map/ORF runs on that fragment: the digest→assembly hand-off.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Each enzyme's site and cut offsets are REBASE's; every site is cut.

**Does not:**
- Complete digestion is assumed: partials are not modelled.
- Fragment ends are as the enzymes leave them; no end treatment is applied.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzymes to digest with · resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows). Left unset, the run uses your active enzyme collection. |
| `fragment_index` | number |  | `0` | 0–99 | which fragment to emit as the downstream record (0-based, in cut order). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the selected fragment as a linear record |
| `fragments` | any |  | every fragment (sequence + left/right overhang + enzyme) |
| `lengths` | any |  | fragment lengths in cut order |
| `count` | number |  | number of fragments |
| `parentSpan` | any |  | where the emitted fragment sat on the parent, [start, end). A start above the end spans the origin |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "digest_fragments",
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

### digest_reaction_conditions

**Digest reaction conditions**: _Which buffer, temperature, cofactors and heat inactivation does a digest with these enzymes need, by NEB's own data?_

The reaction a digest needs, from NEB's own data: the NEBuffer that serves every enzyme together (scored on the WORST enzyme's percent activity, a star-activity buffer disqualified at any percent), the incubation temperature(s), any cofactor that must be added (SAM or ATP), and each product's heat-inactivation step, or the products NEB cannot heat-inactivate. One call is one tube: enzymes that need different temperatures or have no common buffer come back with `singleTube: false`. Needs no open record.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- NEB's published percent activities and flags hold for the products named.
- One tube: the buffer is scored on the worst enzyme's activity.

**Does not:**
- NEB products only; another supplier's enzyme of the same name may differ.
- Enzymes needing different temperatures are reported as such, not reconciled.

**Not read from this result:** The buffer, temperature, cofactor and inactivation rows the Reaction conditions block prints; the cautions a reaction earns are part of the digest's own reading, on digest_fragments.

**Validated:** against the reference implementation by 2 golden suites.

**Reads bundled data:** nebcutter-enzymes.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzymes or NEB product names in one tube (EcoRI, BamHI-HF). A name NEB does not sell is returned under `unknown`, never dropped. Left unset, the run uses your active enzyme collection. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `buffer` | string or null |  | the recommended NEBuffer, or null when every buffer is starred or at 0% for one of the enzymes |
| `singleTube` | boolean |  | true when one buffer AND one temperature serve every enzyme |
| `temperaturesC` | any |  | incubation temperatures required, ascending; more than one means more than one step |
| `cofactors` | any |  | cofactors the reaction requires (SAM, ATP), from REBASE |
| `heatInactivation` | any |  | whether the tube can be heat-killed, each product's NEB step (temperature, minutes), and the products that need a column or gel cleanup instead |
| `buffers` | any |  | every NEBuffer scored, best first: worst percent, star-active enzymes, usable, per-enzyme activity |
| `unknown` | any |  | names NEB does not sell, so no conditions exist for them |
| `alternatives` | any |  | every NEB product that carries the same enzyme as one you asked for, with its buffer and temperature: BamHI also ships as BamHI-HF, and a high-fidelity version is a different product with different conditions, not a synonym. Empty when each name is NEB's only product for that enzyme |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "digest_reaction_conditions",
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

### domesticate_part

**Domesticate part**: _Which silent codon changes remove a part's internal Type-IIS sites without changing its protein?_

Silently recode the internal Type-IIS sites inside a part's coding sequence so the part can be used in a Golden Gate assembly: same protein, no recognition site. Only occurrences the given CDS covers can be fixed this way; any outside it are reported untouched rather than skipped quietly, because a site in a promoter needs a different answer.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The CDS given is in frame and translated by the chosen code.
- The outermost sites are the deliberate flanks; that is a part-design convention, not a measurement.

**Does not:**
- Sites outside the CDS are reported, not fixed.
- The recoding is graded against SpliceCraft; the site classification and splice-back have no upstream and are checked by contract in the test.

**Not read from this result:** The silent substitutions that clear the internal sites, with the site survey beside them; the Domestication dialog shows the counts and the edits, and the assembly's reading is on golden_gate_assemble.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequence` | string |  |  |  | the part to domesticate · wire a record, name a library document, or leave unset to use the open record. |
| `enzyme` | string |  | `"BsaI"` |  | the Type-IIS enzyme whose sites must go. |
| `cds_start` | number | **yes** |  | ≥ 0 | 0-based start of the coding sequence within the part. |
| `cds_end` | number | **yes** |  | ≥ 1 | 0-based end of the coding sequence (exclusive). |
| `cds_strand` | `1` · `-1` |  | `1` |  | 1 for the top strand, -1 for the bottom. Values: 1 (Top strand), -1 (Bottom strand). |
| `table` | string |  |  |  | the codon-usage table to guide the synonymous choice, BY NAME, as the Codon Usage panel lists it. This is the way to pass a table: it resolves against the tables loaded in this project, so the numbers come from one someone built or fetched. Leave unset and the active table is used The bundled CUTG160 tables resolve too, as `<species> · CUTG160`, which is the route when no project is open, as over the API. |
| `table_tsv` | string |  |  |  | ONLY for a table you are pasting yourself, measured elsewhere: prefer `table`, which names one this project already has. Do NOT write a table out from memory: codon frequencies are measured data, and a typed one is indistinguishable from a real one in the result. TSV: codon<TAB>count. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `sequence` | string |  | the part with every reachable internal site recoded |
| `fixedCount` | number |  | how many internal occurrences were actually fixed |
| `fixes` | any |  | one line per synonymous swap, as the engine logs it |
| `outsideCds` | any |  | internal sites the CDS does NOT cover: left untouched, and yours to solve another way |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "domesticate_part",
  "arguments": {
    "cds_start": "<number>",
    "cds_end": "<number>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### draw_gel

**Draw gel**: _Where does each lane's fragments run on an agarose gel against the marker ladder?_

Run an agarose gel and photograph it: every lane's fragments migrated by the validated pydna model, drawn as a gel-doc image with the marker ladder's bp marks and each lane's name. The same plate the gel panels draw, so the figure and the rail put every fragment in the same place. Wire `fragments` from a digest or `lengths` from an assembly into `lanes`. A fragment the calibrating curve cannot place is COUNTED in `offScale`, never drawn at the well.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Migration follows pydna's ladder-calibrated interpolation.

**Does not:**
- A fragment the calibrating curve cannot place is counted, not drawn.
- Band brightness is not modelled.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `lanes` | object[] | **yes** |  |  | the lanes, each {name, lengths: [bp, …]}. The marker lane is added for you: `ladder` chooses it. |
| `ladder` | `"generuler_1kb_plus"` · `"hi_lo"` · `"generuler_1kb"` · `"generuler_100bp"` · `"generuler_100bp_plus"` · `"thermo_1kb_plus"` · `"neb_1kb"` · `"neb_100bp"` · `"lambda_hindiii"` · `"penn_state"` |  | `"generuler_1kb_plus"` |  | the MW marker in the reference lane, which is also the curve every lane's migration is read off unless `agarose_percent` is set. Values: generuler_1kb_plus (GeneRuler 1 kb Plus (75–20,000)), hi_lo (Hi-Lo DNA Marker (50–10,000)), generuler_1kb (GeneRuler 1 kb (250–10,000)), generuler_100bp (GeneRuler 100 bp (100–3,000)), generuler_100bp_plus (GeneRuler 100 bp Plus (100–3,000)), thermo_1kb_plus (Thermo 1 Kb Plus (100–15,000)), neb_1kb (NEB 1 kb (500–10,000)), neb_100bp (NEB 100 bp (100–1,517)), lambda_hindiii (Lambda DNA / HindIII (125–23,130)), penn_state (PennState (500–10,000)). |
| `agarose_percent` | number |  |  | 0.3–4 | the gel's agarose (% w/v). Set it and migration comes from a concentration law instead of the ladder's own spline, so the gel responds to the percentage the way a real one does; leave it unset for the ladder-calibrated placement. In %. |
| `mobility_model` | `"helling-goodman-boyer"` · `"rill-van-winkle"` |  | `"helling-goodman-boyer"` |  | which published mobility law the agarose % is applied through. Ignored unless `agarose_percent` is set. Only when agarose_percent is set. Advanced. |
| `dna_form` | `"linear"` · `"supercoiled"` · `"nicked"` · `"relaxed"` |  | `"linear"` |  | topology of the sample DNA: supercoiled and nicked circles do not migrate where a linear fragment of the same length does. Only the Helling-Goodman-Boyer law uses it. Only when agarose_percent is set. Advanced. |
| `stain` | `"etbr"` · `"sybr-safe"` · `"sybr-gold"` · `"gelred"` |  | `"etbr"` |  | the dye the plate was stained with; its published emission maximum is the colour the bands are drawn in. Values: etbr (Ethidium bromide). |
| `exposure` | `"plate"` · `"lane"` |  | `"plate"` |  | Whole plate: brightness against the brightest band on the plate (a lightly loaded lane, the ladder included, can draw almost black); Per lane: brightness against each lane's own brightest band (brightness can no longer be compared between lanes). Values: plate (Whole plate), lane (Per lane). |
| `lane_width` | number |  | `46` | 20–160 | how wide each lane is drawn. In px. Advanced. |
| `labels` | boolean |  | `true` |  | print the ladder's readable bp marks, each lane's number above its well and a legend naming it. Off gives the bare plate, for a figure that captions itself. |
| `caption` | boolean |  | `true` |  | the line under the plate naming the curve that positioned the bands and what their brightness is relative to. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `svg` | string or null |  | the gel as an SVG figure, carrying the photographed plate and its labels |
| `width` | number | px | figure width in px |
| `height` | number | px | figure height in px |
| `laneCount` | number |  | sample lanes drawn, the marker lane excluded |
| `bandCount` | number |  | bands with a position on this plate: what the picture shows |
| `offScale` | number |  | fragments the curve could not place, so they are NOT on the picture: check this before reading a lane as complete |
| `ladder` | string |  | the marker in the reference lane |
| `calibratedBy` | string |  | the (bp, Rf) curve that positioned every lane |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "draw_gel",
  "arguments": {
    "lanes": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_assemblies

**Find assemblies**: _Which published genome assemblies, and which replicons in each, does NCBI hold for this organism?_

Resolve an organism to its published genome assemblies and the chromosomes, plasmids and organelles each one is made of, with every accession and length NCBI reports. This is how a pipeline starts from a SPECIES rather than from an accession somebody looked up by hand: hand the replicon accession it returns to fetch_record, with a region, to pull a window of that chromosome. Assemblies come back reference-first, so the default pick is the canonical genome.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Does not:**
- Needs the network.

**No scientific claim:** Relays the remote service's own result unchanged; it computes no number of its own, so the service is the authority for what comes back.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `organism` | string | **yes** |  |  | a scientific name, a common name, or a taxonomy id (NCBI Datasets accepts all three). "Escherichia coli", "human", "559292" are all valid. |
| `assembly` | string |  |  |  | an assembly accession to take the replicons of, instead of this organism's top one. Use it to pin a pipeline to one genome build rather than to whatever is reference today. |
| `replicons` | boolean |  | `true` |  | list the chosen assembly's assembled molecules too. Off costs one request and answers 'which assemblies exist'; on costs two and answers 'which chromosome do I fetch'. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `assembly` | string |  | the chosen assembly accession: the one asked for, else this organism’s reference-first top hit |
| `accession` | string |  | the largest replicon's nucleotide accession: for most genomes the main chromosome, and what a fetch_record node's $accession wants |
| `length` | number |  | that replicon’s length in bases, so a region can be chosen against a real span |
| `organism` | string |  | the assembly record's own organism name, canonical rather than the words that were typed |
| `assemblies` | any |  | every current assembly NCBI publishes for the organism: accession, RefSeq or GenBank, assembly level, organism, tax id, release date and total length |
| `replicons` | any |  | the chosen assembly's assembled molecules (accession, name, length and molecule type), or empty when replicons were not asked for |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_assemblies",
  "arguments": {
    "organism": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### find_restriction_sites

**Find restriction sites**: _Where do these enzymes cut this molecule, on which strand, and what end does each cut leave?_

Cut positions of the given enzymes on the open plasmid (top/bottom cut, overhang, kind).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each enzyme's recognition site and cut offsets are REBASE's, as the bundled table holds them.
- The molecule's topology is as the record states, so a site across the origin of a circular one is found.

**Does not:**
- Cut positions only: methylation blocks and star activity are check_methylation_block's and find_star_sites' questions.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzyme names to scan for: resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows), e.g. EcoRI, BsaI. Left unset, the run uses your active enzyme collection. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `sites` | any |  | cut sites on the subject |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_restriction_sites",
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

### find_star_sites

**Find star sites**: _Where else could these enzymes cut this molecule under star conditions, by REBASE's star-activity list and its one-base rule?_

Where the given enzymes could ALSO cut the open plasmid under non-standard conditions, from REBASE's own star-activity list and its one-base rule. Not cut sites: these need low ionic strength, high pH, Mn²⁺ for Mg²⁺, glycerol, DMSO or some detergents, and are what turns an over-digested reaction into a band pattern that reads as the wrong clone.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Star activity follows REBASE's rule: a site differing from the recognition site at one base.

**Does not:**
- These are possible sites, not cuts: they need non-standard conditions, and the list says nothing about their rate.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** staract.608

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `enzymes` | string[] | **yes** |  |  | enzymes to check · resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows). Left unset, the run uses your active enzyme collection. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `enzymes` | any |  | per enzyme: whether REBASE examined it, and its possible star sites here |
| `sites` | number |  | total possible star sites across the enzymes REBASE has examined |
| `unexamined` | number |  | how many of the enzymes REBASE has NOT tested for star activity |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "find_star_sites",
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

### gibson_assemble

**Gibson assemble**: _What construct do these fragments make when they are joined by their terminal homology (Gibson, NEBuilder, In-Fusion)?_

Assemble fragments by terminal homology (Gibson / NEBuilder / In-Fusion, DnaCauldron). Emits the first product as a NEW record for downstream nodes.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Adjacent fragments share terminal homology of at least the stated length.

**Does not:**
- Predicts the products, not their yield; only the first is emitted as a record.
- Does not model exonuclease chew-back, secondary structure or mispriming.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the fragments to assemble: wire upstream `record` outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject as a fragment. |
| `min_homology_bp` | number |  | `20` | 10–200 | minimum terminal homology for two ends to join. In bp. |
| `max_homology_bp` | number |  | `100` | 15–500 | longest terminal homology considered. The bound is EXCLUSIVE, as upstream's own `range(min, max)` is: a maximum of 40 rejects a 40 bp arm. In bp. |
| `min_tm` | number |  | `0` | 0–200 | optional floor on the junction's GATE value (DnaCauldron's naive A/T = 2, G/C = 4 sum, not a nearest-neighbour temperature). 0 = no constraint. In °C. Advanced. |
| `max_tm` | number |  | `0` | 0–200 | optional ceiling on the same gate scale. 0 = no constraint. In °C. Advanced. |
| `topology` | `"circular"` · `"linear"` · `"both"` |  | `"circular"` |  | product topology to enumerate. |
| `preserve_backbone_origin` | boolean |  | `false` |  | for circular products, rotate the origin to the start of the backbone fragment and name the product after it. Advanced. |
| `expect_no_unused_parts` | boolean |  | `true` |  | treat a fragment left out of every construct as an error rather than a warning (upstream's own default). |
| `max_constructs` | number |  | `40` | 1–500 | cap on how many distinct constructs are enumerated, so an ambiguous fragment set cannot run away. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first assembled product, as a record |
| `products` | any |  | every enumerated product |
| `productCount` | number |  | number of products (>1 = ambiguous assembly) |
| `warnings` | any |  | assembly warnings |
| `errors` | any |  | assembly errors: the structured flaws DnaCauldron's errors spreadsheet is built from |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "gibson_assemble",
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

### golden_gate_assemble

**Golden Gate assemble**: _What construct do these parts make in a Type-IIS (Golden Gate, MoClo) reaction?_

Assemble parts with a Type-IIS enzyme (Golden Gate / MoClo, DnaCauldron). Emits the first construct as a NEW record for downstream nodes.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The enzyme cuts every recognition site it meets, and matching overhangs ligate.

**Does not:**
- Predicts the products, not their yield or ligation fidelity (score_overhang_fidelity grades that); only the first is emitted.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `parts` | (string or object)[] |  |  |  | the parts to assemble: wire upstream `record` outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject as a part. |
| `enzyme` | string |  |  |  | Type-IIS enzyme, or leave unset to let DnaCauldron pick one. |
| `connectors` | (string or object)[] |  |  |  | candidate bridging LINKERS, a library distinct from `parts`. The engine reaches for one as a FALLBACK, where the parts alone do not close a construct, and names the ones it added in `warnings`; a candidate it does not need is silently unused. |
| `expected_constructs` | number |  |  | 1–200 | expect exactly this many constructs and fail when the count differs. Leave unset to enumerate every valid one. |
| `expect_no_unused_parts` | boolean |  | `true` |  | treat a part the assembly did not consume as an error, which is DnaCauldron's own default. |
| `max_constructs` | number |  | `40` | 1–200 | cap on enumerated constructs. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first assembled construct, as a record |
| `products` | any |  | every enumerated construct |
| `productCount` | number |  | number of constructs |
| `enzyme` | string |  | the Type-IIS enzyme actually used |
| `warnings` | any |  | assembly warnings |
| `errors` | any |  | assembly errors: the structured flaws DnaCauldron's errors spreadsheet is built from |
| `overhangs` | any |  | the first construct’s junction overhangs, in assembly order: wire this into score_overhang_fidelity |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "golden_gate_assemble",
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

### ligate_fragments

**Ligate fragments**: _What products do these fragments make when their ends are ligated (after any per-fragment digest)?_

Ligate fragments by their overhangs (pydna ligation_assembly): sticky, optionally blunt. Each input may be digested by its own enzymes first, which is the digest → ligate hand-off. Emits the first product as a NEW record.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Compatible overhangs anneal and ligate; blunt ends join only when allowed.
- Ends are as the digest or end treatments left them.

**Does not:**
- All possible products are enumerated, not their relative yield.
- Digest-then-ligate is a different reaction from one-pot restriction-ligation (restriction_ligate).

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the fragments to ligate · wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject as a fragment. |
| `enzymes` | string[] |  |  |  | digest every input with these enzymes before ligating. Left unset, the run uses your active enzyme collection. |
| `fragment_indices` | number[] |  |  |  | which band to take from each input's digest, positionally (0 = first fragment). Leave empty to use every fragment: which frequently yields no product, exactly as at the bench. |
| `vector_ng` | number |  | `50` | ≥ 0 | mass of the VECTOR in the reaction, ng: the quantity the insert masses in `setup` are computed against. Advanced. |
| `molar_ratio` | number |  | `3` | ≥ 0 | target insert:vector MOLAR ratio for the `setup` masses (3 = three insert molecules per vector). NEB's starting point for a sticky-end ligation is 3:1. Advanced. |
| `vector_index` | number |  | `0` | ≥ 0 | which input is the vector, positionally (0 = the first), for the `setup` masses. Every other input is weighed against it as an insert. Advanced. |
| `blunt` | boolean |  | `false` |  | allow blunt-end joins as well as sticky. |
| `allow_partial_overlap` | boolean |  | `false` |  | allow partially overlapping sticky ends. Advanced. |
| `circular_only` | boolean |  | `true` |  | report only circular products. |
| `end_origins` | (`"restriction"` · `"synthetic-oligo"` · `"pcr"` · `"pcr-phosphorylated"` · `"unspecified"`)[] |  |  |  | what MADE each input's ends, positionally: this fixes the 5'-phosphate before any treatment. Leave empty for `unspecified`, which is treated as phosphorylated and reproduces a run with no end chemistry at all. Advanced. |
| `end_treatments` | (`"none"` · `"phosphatase"` · `"kinase"`)[] |  |  |  | the phosphatase or kinase applied to each input AFTER it was made, positionally. Dephosphorylating the vector is what stops it self-ligating; a junction with no 5'-phosphate on either strand forms no bond and the product is dropped. Advanced. |
| `fill_in` | boolean[] |  |  |  | positional booleans: fill that input's 5' overhangs with Klenow after its digest, so its cut ends join blunt (needs `blunt`). Each join then reports the bases the fill-in added. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first ligation product, as a record |
| `products` | any |  | every product |
| `productCount` | number |  | number of products (>1 = ambiguous ligation) |
| `junctions` | any |  | the junctions formed, with the overhang each was made by |
| `layout` | any |  | where each piece and join sits ON the product: the spans the map draws |
| `nickedJunctions` | any |  | indices of junctions left NICKED by a missing 5'-phosphate on one strand: the product still transforms and is repaired in vivo. Empty when every junction sealed |
| `setup` | any |  | how much of each molecule to pipette: the vector at `vector_ng`, and every other input at the mass that gives `molar_ratio` over the bp each one contributes (a picked band, or the whole molecule). Null with a single input, where no ratio exists |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "ligate_fragments",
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

### ligation_independent_clone

**Ligation independent clone**: _What does this set of fragments give under LIC, SLIC, In-Fusion, CPEC or USER, and is the homology arm one the method's own authority stands behind?_

Join fragments without a ligase by one of the five named methods: LIC, SLIC, In-Fusion, CPEC or USER (pydna). Each method's chemistry decides which end survives, and its own authority states the arm it needs.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The fragments already carry the method's tails: this predicts the reaction, it does not design the primers.
- LIC's chew-back is T4 with dATP alone and USER's is a single dU per tail, as those methods define them.

**Does not:**
- Predicts the products, not their yield, and models no mispriming or secondary structure.
- USER needs a molecule whose uracils are in the primer tails: a uracil in the middle leaves a nicked molecule, which is refused by name rather than assembled.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the fragments to join · wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject as a fragment. |
| `method` | `"lic"` · `"slic"` · `"in-fusion"` · `"cpec"` · `"user"` |  | `"in-fusion"` |  | the cloning method, which decides the chemistry: LIC and SLIC and In-Fusion chew 3' ends, CPEC removes nothing, USER excises a uracil. |
| `arm_nt` | number |  |  | 4–80 | homology per junction. Left unset, the method's own recommended arm is used (In-Fusion widens its own for more than one insert). In nt. |
| `circular_only` | boolean |  | `false` |  | report only circular products. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first product, as a record |
| `products` | any |  | every product |
| `productCount` | number |  | number of products (>1 = ambiguous) |
| `arm` | number | nt | the homology arm the run used |
| `armVerdict` | string |  | whether that arm is one the method's authority stands behind, in its own words |
| `summary` | string |  | what the reaction gave, naming the method and its chemistry |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "ligation_independent_clone",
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

### plan_colony_screen

**Plan colony screen**: _Which PCR or digest, read on which gel, tells a correct clone from every wrong one this cloning can make?_

Design the screen that tells a correct colony from a wrong one before anyone sequences. From the finished construct’s map and the cloning method, works out what else can be growing on the plate (empty vector, reversed insert, two inserts, uncut parent, insert donor), then designs a colony PCR with one primer in the backbone and one in the insert, or a diagnostic digest where that tells more apart. Returns the primers or enzymes, the band sizes for the correct clone and for each wrong one, the reaction, the cycling or incubation, the controls and the gel lane by lane, as Markdown and CSV with a source on every row. Refuses, with the change that clears it, when no primer pair or enzyme separates the outcomes or the bands are too close to read.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The construct is the finished, circular map. The empty vector is that map with the insert lifted out, closed on itself.
- Whether an insert can go in backwards or twice is read from its two ends: ends that do not join each other hold it one way and once.
- Plasmid from an ordinary cloning strain carries Dam and Dcm methylation, so enzymes blocked at a site on these molecules are not offered.

**Does not:**
- Band sizes show what is joined to what. A point mutation or a small deletion looks correct, so a kept colony still needs sequencing.
- Primers are checked against the plasmids in the screen, not against the host genome. The untransformed control covers that.
- The PCR mix and program are NEB’s for OneTaq Quick-Load 2X. Another polymerase needs its own temperatures.
- Three or more inserts, and rearranged plasmids, are not modelled.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `construct` | string |  |  |  | the finished construct’s circular map: a project document, a wired record or its bases. Left out, the open map. |
| `method` | `"restriction"` · `"ta_topo"` · `"blunt"` · `"golden_gate"` · `"homology"` |  | `"restriction"` |  | how the insert went in, which decides what can have gone wrong. Values: restriction (Restriction and ligation), ta_topo (TA or TOPO cloning), blunt (Blunt-end ligation), homology (Gibson, In-Fusion or other homology assembly). |
| `cloning_enzymes` | string[] |  |  |  | the one or two enzymes the insert went in with. Their sites on the map place the insert and decide whether it can turn round. Only when method is restriction. |
| `insert_start` | number |  |  | ≥ 1 | first base of the insert, 1-based. Needed when no cloning enzyme places it. |
| `insert_end` | number |  |  | ≥ 1 | last base of the insert, 1-based. Below the start when the insert crosses the origin. |
| `parent` | string |  |  |  | the plasmid the backbone came from, as it was before cutting. With it, uncut carry-over is screened for and the vector control has its real bands. |
| `donor` | string |  |  |  | the plasmid the insert was cut or amplified from, when it could have been carried over. |
| `assay` | `"auto"` · `"pcr"` · `"digest"` |  | `"auto"` |  | which test to plan. `auto` takes the colony PCR when it catches every wrong clone, and a digest where that catches more. Values: auto (Whichever tells more apart), pcr (Colony PCR), digest (Diagnostic digest). |
| `colonies` | number |  | `8` | 1–96 | how many colonies the reaction mix and the gel are laid out for. Addgene suggests 3 to 10; 8 is our pick. |
| `ladder` | `"generuler_1kb_plus"` · `"hi_lo"` · `"generuler_1kb"` · `"generuler_100bp"` · `"generuler_100bp_plus"` · `"thermo_1kb_plus"` · `"neb_1kb"` · `"neb_100bp"` · `"lambda_hindiii"` · `"penn_state"` |  |  |  | the size marker on your shelf. Left out, the one with marks closest round the bands. Values: generuler_1kb_plus (GeneRuler 1 kb Plus (75–20,000)), hi_lo (Hi-Lo DNA Marker (50–10,000)), generuler_1kb (GeneRuler 1 kb (250–10,000)), generuler_100bp (GeneRuler 100 bp (100–3,000)), generuler_100bp_plus (GeneRuler 100 bp Plus (100–3,000)), thermo_1kb_plus (Thermo 1 Kb Plus (100–15,000)), neb_1kb (NEB 1 kb (500–10,000)), neb_100bp (NEB 100 bp (100–1,517)), lambda_hindiii (Lambda DNA / HindIII (125–23,130)), penn_state (PennState (500–10,000)). |
| `enzymes_on_hand` | string[] |  |  |  | the enzymes in your freezer. Left out, every enzyme NEB sells is tried. |
| `methylated_host` | boolean |  | `true` |  | the cloning strain methylates its DNA, as DH5α and TOP10 do. Off for a dam- dcm- strain. Advanced. |
| `outcomes` | (`"empty"` · `"reverse"` · `"multiple"` · `"parent"` · `"donor"`)[] |  |  |  | left out, every one the method can make. Advanced. |
| `agarose_percent` | number |  |  | 0.8–3 | the gel to read on. Left out, the everyday percentage that resolves the bands best. In %. Advanced. |
| `min_band_gap_percent` | number |  | `10` | 1–50 | how far apart two bands must be, as a share of the larger one, where QIAGEN’s table of resolvable differences says nothing. Our own number. In %. Advanced. |
| `min_band_bp` | number |  | `200` | 20–2000 | digest bands below this are listed and never used for a call, because a short fragment stains faintly. Our own number. In bp. Advanced. |
| `min_product_bp` | number |  | `200` | 80–5000 | shortest PCR product to design. Our own number. In bp. Advanced. |
| `max_product_bp` | number |  | `1000` | 100–5000 | longest PCR product to design. Our own number: under 1 kb keeps the extension under a minute. In bp. Advanced. |
| `tm_min` | number |  | `57` | 40–80 | lowest primer melting temperature. primer3web’s default. In °C. Advanced. |
| `tm_max` | number |  | `62` | 40–80 | highest primer melting temperature. primer3web’s default. In °C. Advanced. |
| `gc_min` | number |  | `40` | 0–100 | lowest primer GC content. NEB’s figure for OneTaq. In %. Advanced. |
| `gc_max` | number |  | `60` | 0–100 | highest primer GC content. NEB’s figure for OneTaq. In %. Advanced. |
| `name` | string |  |  |  | the name on the files and primers. Left out, the map’s own. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `headline` | string |  | what to run and what a correct clone shows, or what stops the screen |
| `verdict` | string |  | `ready`, or `refused` when a wrong clone would pass. Gate on this |
| `bands` | any |  | for each assay, every clone type with its band sizes in bp, whether it can be told from a correct one, and by which band |
| `primers` | any |  | the screening primers: name, sequence, 0-based inclusive map position, strand, Tm and GC. Empty for a digest |
| `enzymes` | any |  | the enzymes of the diagnostic digest. Empty for a PCR |
| `conditions` | any |  | the reaction and the cycling or incubation, one row each with its source |
| `lanes` | any |  | the gel, lane by lane: ladder, colonies and controls, and the bands each should show |
| `flags` | any |  | what blocks the screen or what to know before running it, each with its measurement, the change that clears it and the source |
| `gel` | string |  | the predicted gel: the correct clone beside every wrong one. The first assay’s when there are two |
| `plan_markdown` | string |  | the whole plan as a bench page, a source on every row |
| `bands_table` | string |  | band sizes per clone type as CSV |
| `run_table` | string |  | reaction, program, lanes and settings as CSV |
| `primer_table` | string |  | the primers as CSV. Empty for a digest |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_colony_screen",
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

### plan_diagnostic_digest

**Plan diagnostic digest**: _Which digest shows whether this clone is the right one, and what will I see if it is not?_

Plan the restriction digest that tells a construct apart from what it might be instead: the empty vector, the insert in the wrong orientation, or any other record. Picks one enzyme or a pair whose bands really separate every case on a stated gel percentage, predicts every fragment for every candidate, and prints the digest reaction (units, buffer, temperature, time, volumes and a master mix), the ladder, the amount to load and what each lane should show. Buffers, activities, star activity, reaction volumes, gel windows and ladder sizes are the suppliers' own figures, each with its document, the date it was read and its terms; numbers this tool chose are listed apart. Refuses, naming the fix, when no digest can tell the cases apart, when the bands are too close to read, when a molecule would be left uncut, when two enzymes share no buffer or temperature, when the only shared buffer risks star activity, when the host's methylation blocks a site, and when the DNA is too dilute for the tube. Can also check a digest you already have in mind. Exports Markdown and CSV.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each candidate is the sequence given, fully digested: a partial digest adds bands this plan does not draw.
- A reversed or missing insert worked out from the construct keeps the rest of the plasmid base for base; a real empty vector may still carry its cloning site, so name its record when there is one.
- Band mass is the fragment's share of the plasmid, and band resolution is judged on length alone.

**Does not:**
- A digest checks size and orientation, never sequence: a point mutation outside a site is invisible to it.
- Only NEB products are planned, because the buffer and star-activity figures are NEB's. Products whose cut position the digest engine does not carry are left out and refused by name.
- No supplier publishes the smallest percent difference an ordinary agarose gel resolves, so the 10% used here is this tool's own, on top of the published base-pair floors.
- Supplier figures are a stored copy read on the dates shown, not a live read.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** digest-guides.json, reaction-setups.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `construct` | string |  |  |  | the plasmid you hope you have: a record name, or its bases. Unset takes the open record. |
| `insert` | string |  |  |  | the insert, as a feature name on the construct or a 1-based range such as 679..1398. The plan works out the reversed insert and the empty plasmid from it. |
| `reversed_insert` | boolean |  | `true` |  | tell the construct apart from the same insert the wrong way round. Only when insert is set. |
| `without_insert` | boolean |  | `true` |  | tell the construct apart from the plasmid with the insert removed. Not used when an empty vector is named, because the real one is better. Only when insert is set. |
| `empty_vector` | string |  |  |  | the vector without an insert: a record name, or its bases. |
| `other_records` | (string or object)[] |  |  |  | any other records the clone could be mistaken for, by name. Advanced. |
| `pasted_circular` | boolean |  | `true` |  | treat bases given directly as a circular plasmid; a record keeps its own form. Advanced. |
| `enzymes` | string[] |  |  |  | choose only from these. Unset searches every NEB enzyme the plan can cut with. |
| `digest` | string[] |  |  |  | check exactly these enzymes together instead of choosing. |
| `max_enzymes` | number |  | `2` | 1–2 | 1 for single digests only, 2 to allow a pair. |
| `host` | `"k12"` · `"dam-dcm-"` |  | `"k12"` |  | the strain the plasmid was grown in, which decides whether Dam and Dcm methylation blocks a site. Values: k12 (Ordinary E. coli (dam+ dcm+)), dam-dcm- (dam- dcm- strain). |
| `agarose_percent` | `"auto"` · `"0.7"` · `"1"` · `"1.2"` · `"1.5"` · `"2"` |  | `"auto"` |  | the gel percentage; auto takes the one that shows the difference best. Values: auto (Choose for me), 0.7 (0.7% · 800–12,000 bp), 1 (1% · 500–10,000 bp), 1.2 (1.2% · 400–7,000 bp), 1.5 (1.5% · 200–3,000 bp), 2 (2% · 100–2,000 bp). |
| `ladder` | `"generuler_1kb_plus"` · `"generuler_1kb"` |  | `"generuler_1kb_plus"` |  | the size ladder to run beside the digests; a band outside it is not relied on. Values: generuler_1kb_plus (GeneRuler 1 kb Plus DNA Ladder), generuler_1kb (GeneRuler 1 kb DNA Ladder). |
| `min_gap_percent` | number |  | `10` | 2–50 | two bands closer than this percent of the larger one count as one band [%]. This tool's own figure: no supplier publishes one. In %. Advanced. |
| `min_band_ng` | number |  | `5` | 1–50 | a band with less DNA than this is not relied on [ng]. This tool's own figure. In ng. Advanced. |
| `clones` | number |  | `4` | 1–96 | how many clones to digest. |
| `references` | number |  | `1` | 0–8 | tubes of a plasmid you already know, digested beside the clones. |
| `dna_ng_ul` | number |  | `100` | 1–5000 | the miniprep's concentration [ng/µl]. In ng/µl. |
| `reaction_ul` | `"10"` · `"25"` · `"50"` |  | `"25"` |  | one of the digest volumes NEB publishes amounts for [µl]. Values: 10 (10 µl), 25 (25 µl), 50 (50 µl). |
| `enzyme_u_ul` | number |  |  | 0.5–200 | units per µl on the enzyme tube [U/µl]; unset takes 10, from NEB's "10 units, generally 1 µl". In U/µl. Advanced. |
| `overage_percent` | number |  | `10` | 0–50 | extra master mix for pipetting loss [%]. In %. Advanced. |
| `title` | string |  |  |  | the heading on the printed plan; unset names it after the construct. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `ready` | boolean |  | true when the plan can be run as printed |
| `enzymes` | any |  | the enzymes to cut with, as NEB product names |
| `patterns` | any |  | per candidate, every fragment, the bands that can be seen, the ng in each and what each tells apart |
| `setup` | any |  | the digest reaction: volumes per tube, the master mix, the uncut control, incubation and how to stop it |
| `alternates` | any |  | other digests that also work, best first |
| `refusals` | any |  | what cannot be done as asked, each with the change that clears it |
| `plan` | string |  | the plan as Markdown, with every source and its terms |
| `plan_csv` | string |  | one row per number on the plan |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_diagnostic_digest",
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

### plan_glycerol_stock

**Plan glycerol stock**: _What do I grow, what do I mix it with, where does the vial go, and what does the log say it rests on?_

Turn a verified construct and its host strain into the glycerol stock and strain archive record you take to the freezer: the culture to grow and under which antibiotic at which published working concentration, the growth stage to harvest, the glycerol recipe with the culture and glycerol volumes that make its stated final percentage, how the vials are frozen and the temperature they live at with the shelf life published for it, printable tube and box labels carrying one stable strain ID, the position each vial takes in the freezer box, and the strain-log row recording construct, markers, host, genotype, date, who made it and the verification evidence the archive rests on. Every percentage, concentration, temperature, rate and shelf life is read from a published document (Addgene, Invitrogen, ATCC, Thermo Fisher, NEB, and two peer-reviewed studies) and each row names it; where those documents disagree about the glycerol percentage the plan prints the one its own recipe publishes and says that they disagree, and a figure the tool chose itself says so and claims no authority. Cases that cannot work are refused with the specific fix: a construct with no verification evidence behind it, an antibiotic the construct carries no marker for, a strain nobody published conditions for, a duplicate strain ID, an unstable clone NEB says to archive as DNA rather than as cells, more vials than the culture can fill, and a box with no room. Returns the plan as Markdown, the strain-log row as CSV and the label sheet as CSV.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The construct's markers are the ones named: this plan reads marker names, not a sequence, so a marker nobody listed is a marker nobody selects for.
- The vial inherits whatever the colony carried: the plan can say what was verified, never that the cells in the tube are that clone.
- A published glycerol percentage applies to the strains its document was written for; the measured optimum is strain-dependent and the plan prints the measurement rather than generalising it.

**Does not:**
- Nothing here measures the stock: the viability and retention figures quoted are other people's measurements on other people's strains.
- It plans the archive; it does not test the vial. ATCC's own practice is to thaw one vial and check viability and sterility, and nothing here replaces that.
- Every figure is an offline cache read on the date the row states: a reissued protocol is not seen until the cache is refreshed.
- Only E. coli plasmid stocks are covered. Nothing here plans yeast, mammalian or spore stocks, lyophilisation, or a strain whose supplier publishes no conditions.
- The ID shape, the vial count, the box format and the leftover culture volume are this tool's own choices and are labelled as such on the page.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** stock-protocols.json, selection-protocols.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `title` | string |  |  |  | what the record is called at the top of the page; unset names it after the construct and the host. |
| `construct` | string |  |  |  | the construct's name, which goes on every label and into the strain ID. |
| `markers` | string |  |  |  | the resistance markers the construct carries, as a plasmid map spells them, separated by commas (`AmpR, KanR`). The stock culture is grown under a drug one of these covers; an antibiotic none of them covers is refused. |
| `unstable` | boolean |  | `false` |  | the insert carries repeats, long terminal repeats or anything else that recombines in a growing culture. NEB's guidance is to archive such a clone as purified DNA rather than as cells, so the plan refuses the cell stock and says what to do instead. |
| `evidence` | string |  |  |  | how this construct was settled: a verification certificate, a set of reads, a diagnostic digest. With nothing here the plan refuses, because a log row whose evidence column is empty makes a vial nobody can trust later. |
| `evidence_date` | string |  |  |  | the date the verification was produced [YYYY-MM-DD]. |
| `evidence_detail` | string |  |  |  | what the verification showed, in the words of the run that produced it. |
| `evidence_reference` | string |  |  |  | the run, file or accession the evidence can be found by. |
| `strain` | `"neb-5-alpha"` · `"neb-10-beta"` · `"neb-stable"` · `"neb-turbo"` · `"top10"` · `"mach1-t1r"` · `"omnimax-2-t1r"` · `"stbl3"` · `"bl21-de3"` · `"dam-dcm"` |  | `"neb-5-alpha"` |  | the host strain the stock is made from: its published genotype goes on the log row. A strain no cached document covers is refused rather than archived on assumptions. Values: neb-5-alpha (NEB · NEB 5-alpha), neb-10-beta (NEB · NEB 10-beta), neb-stable (NEB · NEB Stable), neb-turbo (NEB · NEB Turbo), top10 (Invitrogen · One Shot TOP10), mach1-t1r (Invitrogen · Mach1-T1R), omnimax-2-t1r (Invitrogen · OmniMAX 2-T1R), stbl3 (Invitrogen · Stbl3), bl21-de3 (NEB · BL21(DE3)), dam-dcm (NEB · dam⁻/dcm⁻). |
| `antibiotic` | `"auto"` · `"ampicillin"` · `"carbenicillin"` · `"kanamycin"` · `"chloramphenicol"` · `"tetracycline"` · `"spectinomycin"` · `"streptomycin"` · `"zeocin"` · `"erythromycin"` |  | `"auto"` |  | the antibiotic the stock culture is grown under; unset takes the first drug the construct's own markers cover. Values: auto (From the markers). |
| `culture_ml` | number |  | `2` | 0.5–1000 | the overnight culture [ml]; too little for the vials asked for is refused with the volume that would do. In ml. |
| `headroom_ml` | number |  | `0.5` | 0–50 | culture left over after the vials are filled [ml], so the last one is pipetted off liquid rather than scraped off the bottom. A culture too small for the vials asked for is refused by this margin. In ml. Advanced. |
| `growth_temperature` | number |  | `37` | 20–45 | the temperature the culture is grown at [°C]; 30 or below picks up NEB's stability guidance for hard-to-keep clones. In °C. |
| `recipe` | `"addgene-25"` · `"invitrogen-16"` · `"atcc-10"` · `"koenig-cell-bank"` |  | `"addgene-25"` |  | which published protocol to follow; each states its own final glycerol percentage, freezing step and storage temperature. Values: addgene-25 (Addgene, 25 % glycerol), invitrogen-16 (Invitrogen, 87 % glycerol into culture (15.7 % final)), atcc-10 (ATCC, 20 % glycerol 1:1 (10 % final)), koenig-cell-bank (Koenig 2003, master cell bank (10-15 % glycerol)). |
| `aliquots` | number |  | `3` | 1–24 | how many vials to make; three is this tool's own choice, so that one can be opened and the others kept closed. |
| `aliquot_ml` | number |  | `1` | 0.1–2 | the volume in each vial [ml], culture and glycerol together. In ml. |
| `strain_id` | string |  |  |  | the ID every label and the log row carry; unset derives one from the host, the construct and the date, and says the shape is ours. |
| `existing_ids` | string |  |  |  | the strain IDs the collection already holds, separated by commas. An ID that collides is refused, because two vials answering to one ID cannot be read back. Advanced. |
| `made_by` | string |  |  |  | who made the stock, as it should appear on the label and the log row. |
| `date` | string |  |  |  | the date the stock was made [YYYY-MM-DD]; unset uses today. |
| `box` | string |  |  |  | the box the vials go into; unset names it after the host strain. |
| `box_rows` | number |  | `9` | 1–16 | rows in the box, lettered from A. Advanced. |
| `box_cols` | number |  | `9` | 1–16 | columns in the box, numbered from 1. Advanced. |
| `occupied` | string |  |  |  | positions in the box that already hold a vial, separated by commas (`A1, A2, B7`). The plan fills around them and refuses a box with no room. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `vials` | any |  | one row per vial: its position in the box, its volume and the label lines to print on it |
| `log_row` | any |  | the strain log row: construct, markers, host and genotype, selection, date, who made it, glycerol, vials, location, storage and the verification evidence it rests on |
| `box_map` | any |  | the freezer box: its size, what was already taken, the positions this entry takes and what is free after it |
| `refusals` | any |  | what cannot be archived as asked, each with the change that clears it |
| `checks` | any |  | every check the plan ran before the vials go in, with the document or the rule behind it |
| `plan` | string |  | the record as Markdown: the page to print and work from, with every source and its terms |
| `log_csv` | string |  | the strain log row as a CSV the collection's sheet can take: a header and this entry |
| `labels_csv` | string |  | the label sheet: one row per vial plus the box label, each line of the label its own column |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_glycerol_stock",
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

### plan_thermocycler_program

**Plan thermocycler program**: _What cycling program does this amplicon need on this polymerase, by its manufacturer's protocol?_

Plan the cycling programme for an amplicon on a NAMED enzyme, and check the reaction against that manufacturer's own published limits. The extension rate and the denaturation step come from the product's datasheet and protocol manual; the annealing temperature is yours (from design_primers or pcr_amplify), and anything the manufacturer does not publish comes from the pydna-faithful Taq or Phusion/Q5 preset: the result says which numbers came from where. The check reports the product as a percentage of the vendor's stated maximum, the extension time its rate implies, the substitutions expected per molecule and the fraction of molecules that should be error-free, each finding quoting the specification line it rests on.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The manufacturer's published protocol for the enzyme named, as cached.

**Does not:**
- Scheduling from the protocol; it does not predict yield.

**Not read from this result:** The answer is the program and the vendor findings, each quoting the specification line it rests on, which the outputs carry; the PCR panel shows them as its Reaction check list and writes no conclusion over them.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `amplicon_bp` | number | **yes** |  | ≥ 1 | product length [bp] · pcr_amplify and design_primers both emit it. |
| `gc_percent` | number | **yes** |  | 0–100 | product GC [%], which decides whether the vendor's GC window is cleared. In %. |
| `anneal_c` | number | **yes** |  | 30–80 | annealing temperature [°C] for the pair: the Ta the Tm model gave you, not a guess this tool makes. In °C. |
| `polymerase` | `"taq"` · `"dbd"` |  | `"taq"` |  | which annealing convention and which preset supplies whatever the datasheet does not. Values: dbd (Phusion / Q5 (DNA-binding domain)). |
| `enzyme` | `"generic"` · `"takara-taq"` · `"takara-ex-taq"` · `"takara-la-taq"` · `"takara-ex-premier"` · `"primestar-gxl"` · `"primestar-hs"` · `"primestar-max"` · `"primestar-longseq"` · `"cloneamp-hifi"` · `"speedstar-hs"` · `"terra-direct"` · `"titanium-taq"` · `"advantage-hd"` · `"qiagen-taq"` · `"qiagen-hotstartaq"` |  | `"generic"` |  | the cataloged product to plan on, or `generic` for the preset alone. Its datasheet supplies the extension rate and, where its manual states one, the denaturation step. Values: generic (Generic preset (no datasheet)), takara-taq (Takara Bio · TaKaRa Taq / EmeraldAmp GT), takara-ex-taq (Takara Bio · TaKaRa Ex Taq / EmeraldAmp MAX), takara-la-taq (Takara Bio · TaKaRa LA Taq), takara-ex-premier (Takara Bio · TaKaRa Ex Premier), primestar-gxl (Takara Bio · PrimeSTAR GXL DNA Polymerase), primestar-hs (Takara Bio · PrimeSTAR HS DNA Polymerase), primestar-max (Takara Bio · PrimeSTAR Max DNA Polymerase Ver.2), primestar-longseq (Takara Bio · PrimeSTAR LongSeq DNA Polymerase), cloneamp-hifi (Takara Bio · CloneAmp HiFi PCR Premix), speedstar-hs (Takara Bio · SpeedSTAR HS DNA Polymerase), terra-direct (Takara Bio · Terra PCR Direct Polymerase Mix), titanium-taq (Takara Bio · Titanium Taq DNA Polymerase), advantage-hd (Takara Bio · Advantage HD Polymerase Mix), qiagen-taq (QIAGEN · Taq DNA Polymerase), qiagen-hotstartaq (QIAGEN · HotStarTaq DNA Polymerase). |
| `cycles` | number |  | `30` | 1–99 | cycles in the main block. |
| `steps` | `"auto"` · `"3"` · `"2"` |  | `"auto"` |  | 3-step keeps a separate annealing stage; 2-step merges it into the extension, which is what a high-Tm pair allows. `auto` lets the builder decide from the primer Tms. Advanced. |
| `touchdown` | boolean |  | `false` |  | start with a touchdown block: the annealing temperature starts high and drops each cycle to the Ta, so early cycles favor the specific product (Korbie & Mattick 2008). |
| `touchdown_delta_c` | number |  | `1` |  | how far the annealing temperature drops per touchdown cycle. In °C. Only when touchdown is true. |
| `touchdown_cycles` | number |  | `10` |  | touchdown cycles before the main block (they add to `totalCycles`). Only when touchdown is true. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `program` | string |  | the planned programme as a thermocycler would take it, stage by stage |
| `denatureC` | number | °C | per-cycle denaturation temperature [°C] actually planned |
| `denatureSec` | number |  | per-cycle denaturation time [s] actually planned |
| `extensionSec` | number |  | extension time [s] this amplicon needs at the enzyme's published rate |
| `totalCycles` | number |  | cycles including any touchdown block |
| `fromDatasheet` | any |  | which of the planned numbers came from the product (the rest are the preset’s): the same list the panel turns into its sentence |
| `findings` | any |  | the reaction check: each finding with its severity, its sentence and the vendor line it quotes. Empty for a reaction inside every published limit, and absent entirely for `generic`, which has no limits to check. |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_thermocycler_program",
  "arguments": {
    "amplicon_bp": "<number>",
    "gc_percent": "<number>",
    "anneal_c": "<number>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### plan_transformation_selection

**Plan transformation selection**: _Which plates do I pour, how much do I spread on them, and what do I plate beside them?_

Turn a construct, a host strain and a transformation method into the plate-ready plan: which antibiotic at which working concentration for that strain and that plasmid's copy number, how much of the recovery to spread over how many plates to land on countable colonies, the recovery time and temperature the protocol and the marker between them require, the controls to plate with what each one rules out, and the colonies to expect with the efficiency assumption stated. Concentrations, stocks, protocol steps, strain genotypes and transformation efficiencies are read from the suppliers' own published documents (NEB, Addgene, Invitrogen, QIAGEN, IDT) and every row names the document it came from; a number the tool chose itself says so and claims no authority. Cases that cannot work are refused with the specific fix: an antibiotic the construct carries no marker for, two antibiotics one marker already covers, a bacteriostatic and a bactericidal drug asked to share one plate, a strain whose chromosome is already resistant, blue/white screening in a strain with no lacZΔM15, and a low- or single-copy construct plated at the high-copy end of the range. Returns the plan as Markdown and as a CSV of every row that carries a number.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The construct's markers are the ones named: this plan reads marker names, not a sequence, so a marker nobody listed is a marker nobody selects for.
- Transformation efficiency scales linearly with the amount of DNA and with the fraction of the recovery plated, which is the suppliers' own definition of cfu/µg.
- A supplier's published efficiency was measured on supercoiled control plasmid; the plan takes the LOW end of the published range and applies the published penalties on top of it.

**Does not:**
- It plans the plate; it does not predict whether the build itself worked.
- The colony count is an order-of-magnitude estimate with its assumption printed beside it, never a prediction.
- Every supplier figure is an offline cache read on the date the row states: a reformulated product or a reissued protocol is not seen until the cache is refreshed.
- Only the antibiotics, strains, methods and origins in the cached set can be planned. A strain whose supplier publishes no efficiency gets no colony estimate rather than an invented one.
- Nothing here covers eukaryotic selection (G418, hygromycin, puromycin in mammalian cells) or electroporation field settings.

**Validated:** against the reference implementation by 1 golden suite.

**Reads bundled data:** selection-protocols.json

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `title` | string |  |  |  | what the plan is called at the top of the page; unset names it after the construct and the strain. |
| `construct` | string |  |  |  | the construct's name, as it should appear on the page. |
| `markers` | string |  | `"AmpR"` |  | the resistance markers the construct carries, as a plasmid map spells them, separated by commas (`AmpR, KanR`). This is what every selection is checked against: an antibiotic with no marker here is refused. |
| `origin` | `"unknown"` · `"pUC"` · `"pBR322"` · `"pET"` · `"ColE1"` · `"p15A"` · `"pSC101"` · `"R6K"` · `"CloDF13"` · `"BAC"` |  | `"pUC"` |  | the origin of replication, which sets the copy number and so the concentration. `unknown` makes the plan assume a high-copy cloning vector and say that it did. Values: unknown (Not known), pUC (pUC (pMB1 derivative) · ~500–700 copies), pBR322 (pBR322 (pMB1) · ~15–20 copies), pET (pET / pGEX (pBR322 ori) · ~15–20 copies), ColE1 (ColE1 · ~15–20 copies), p15A (pACYC (p15A) · ~10 copies), pSC101 (pSC101 · ~5 copies), R6K (pR6K (needs the pir gene) · ~15–20 copies), CloDF13 (pCDF (CloDF13) · ~20–40 copies), BAC (BAC / F factor · 1 copies). |
| `copy_class` | `"auto"` · `"single"` · `"low"` · `"medium"` · `"high"` |  | `"auto"` |  | override the copy number the origin implies. Values: auto (From the origin), single (Single copy), low (Low copy), medium (Medium copy), high (High copy). Advanced. |
| `length_kb` | number |  |  | 0.1–300 | the construct's length [kb]; over 10 kb the plan says to use electrocompetent cells. In kb. |
| `strain` | `"neb-5-alpha"` · `"neb-10-beta"` · `"neb-stable"` · `"neb-turbo"` · `"top10"` · `"mach1-t1r"` · `"omnimax-2-t1r"` · `"stbl3"` · `"bl21-de3"` · `"dam-dcm"` |  | `"neb-5-alpha"` |  | the host strain: its published genotype decides blue/white and whether its chromosome is already resistant, and its published efficiency drives the colony estimate. Values: neb-5-alpha (NEB · NEB 5-alpha), neb-10-beta (NEB · NEB 10-beta), neb-stable (NEB · NEB Stable), neb-turbo (NEB · NEB Turbo), top10 (Invitrogen · One Shot TOP10), mach1-t1r (Invitrogen · Mach1-T1R), omnimax-2-t1r (Invitrogen · OmniMAX 2-T1R), stbl3 (Invitrogen · Stbl3), bl21-de3 (NEB · BL21(DE3)), dam-dcm (NEB · dam⁻/dcm⁻). |
| `method` | `"neb-high-efficiency"` · `"thermo-one-shot"` · `"thermo-rapid-amp"` · `"addgene-chemical"` · `"electroporation"` |  | `"neb-high-efficiency"` |  | the transformation protocol, whose own published times, temperatures and volumes the plan prints. Values: neb-high-efficiency (Chemical, high efficiency (NEB C2987H)), thermo-one-shot (Chemical, One Shot (Invitrogen)), thermo-rapid-amp (Chemical, rapid: ampicillin only (Invitrogen)), addgene-chemical (Chemical, general (Addgene)), electroporation (Electroporation (Invitrogen ElectroComp)). |
| `antibiotics` | string |  |  |  | the antibiotics to put in the plates, separated by commas. Leave it empty and the plan refuses, because a plate with no drug selects nothing. |
| `blue_white` | boolean |  | `false` |  | screen blue/white as well, which is refused where the strain carries no lacZΔM15 to complement. |
| `dna_ng` | number |  | `1` | 0.001–1000 | DNA into the transformation [ng]. In ng. |
| `dna_kind` | `"plasmid"` · `"ligation"` · `"assembly"` |  | `"ligation"` |  | what the DNA is: a ligation or an assembly transforms about 10-fold worse than an intact plasmid, and it owes the religation controls an intact plasmid does not. Values: plasmid (Intact plasmid), assembly (Assembly reaction). |
| `plate_volume` | number |  |  | 1–500 | force the volume spread on the primary plate [µl]; unset lets the plan pick the volume and the dilution that land inside the countable window. In µl. |
| `recovery_volume` | number |  |  | 50–2000 | the recovery volume [µl]; unset takes the protocol's own. In µl. Advanced. |
| `recovery_minutes` | number |  |  | 0–240 | the outgrowth [min]; shorter than the protocol's own is priced into the colony estimate at the supplier's published 2-fold per 15 minutes. In min. Advanced. |
| `efficiency` | number |  |  | 1000–100000000000 | override the strain's published transformation efficiency [cfu/µg] with one you measured. In cfu/µg. Advanced. |
| `ampicillin_ug_ml` | number |  |  | 0–1000 | Ampicillin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 100–200 µg/ml is the published range. In µg/ml. Advanced. |
| `carbenicillin_ug_ml` | number |  |  | 0–1000 | Carbenicillin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 100 µg/ml is the published range. In µg/ml. Advanced. |
| `kanamycin_ug_ml` | number |  |  | 0–1000 | Kanamycin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 50–100 µg/ml is the published range. In µg/ml. Advanced. |
| `chloramphenicol_ug_ml` | number |  |  | 0–1000 | Chloramphenicol in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 5–25 µg/ml is the published range. In µg/ml. Advanced. |
| `tetracycline_ug_ml` | number |  |  | 0–1000 | Tetracycline in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 10 µg/ml is the published range. In µg/ml. Advanced. |
| `spectinomycin_ug_ml` | number |  |  | 0–1000 | Spectinomycin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 7.5–50 µg/ml is the published range. In µg/ml. Advanced. |
| `streptomycin_ug_ml` | number |  |  | 0–1000 | Streptomycin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 25–100 µg/ml is the published range. In µg/ml. Advanced. |
| `zeocin_ug_ml` | number |  |  | 0–1000 | Zeocin (bleomycin family) in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 5–100 µg/ml is the published range. In µg/ml. Advanced. |
| `erythromycin_ug_ml` | number |  |  | 0–1000 | Erythromycin in the plate [µg/ml]. Unset takes the plan's own pick for this copy number; 50–100 µg/ml is the published range. In µg/ml. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `plates` | any |  | one row per plate to pour: the antibiotic, its working concentration, the marker it selects for, who chose the number and the stock volume per litre of agar |
| `plating` | any |  | what to spread, at what dilution, over how many plates, and the colonies to expect with the assumption behind them |
| `controls` | any |  | the controls to plate, each with what it rules out and what to expect from it |
| `refusals` | any |  | what cannot be plated as asked, each with the change that clears it |
| `checks` | any |  | every check the plan ran, with the document or the rule behind it |
| `plan` | string |  | the plan as Markdown: the page to print and work from, with every source and its terms |
| `plan_csv` | string |  | one row per number on the plan, for a worksheet or a plate log |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_transformation_selection",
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

### prepare_oligo_pool

**Prepare oligo pool**: _What file do I upload to order these oligos as a Twist pool?_

Write a set of oligos as the pool submission file Twist takes: one sequence per line, or FASTA. A pool is not a plate and not a tube order, and its rules differ from both: 20 to 350 nt, A, T, C, G and N only (N is how Twist varies a pool, not a tolerated degeneracy), and at least two sequences. Anything outside those is named and left out rather than written into a file the portal refuses. GenScript's equivalent is NOT offered: its pages answer 403 to this container, so its template could not be read at the source and a guessed one is worse than none.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Twist's published pool limits: 20 to 350 nt, A/T/C/G/N, at least two sequences.
- The file is carried to the portal by the user; nothing here contacts a vendor.

**Does not:**
- The plain one-per-line shape carries no names; FASTA is the shape that keeps them.
- Twist publishes what it supports, not what it refuses: an oligo left out may still be quotable by asking.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `oligos` | string[] | **yes** |  |  | the oligos to pool, 5'→3'. Wire them from a design run, or list them. |
| `names` | string[] |  |  |  | a name per oligo, in the same order. Optional, and it only reaches the FILE under `shape: fasta`: the plain shape Twist's form describes is sequences alone. |
| `vendor` | `"twist"` · `"genscript"` |  | `"twist"` |  | whose pool this is, because the two publish different limits: Twist takes 20 to 350 nt over A/T/C/G/N and sets a floor of two sequences; GenScript takes 20 to 170 nt and publishes the IUPAC degenerate codes, with no floor stated. |
| `shape` | `"lines"` · `"fasta"` |  | `"lines"` |  | which file to write. `lines` is the shape Twist's form describes and carries sequences only; `fasta` keeps each oligo's name on its `>` line. GenScript's own template is behind their order portal, so these are the two shapes offered there too. Values: lines (One sequence per line (.txt)), fasta (FASTA (.fasta)). |
| `pool_name` | string |  | `"pool"` |  | the pool's name. Twist's form asks that the sequence file be labelled to match the pool it belongs to, and under `fasta` it also names an unnamed oligo (`<pool>_3`). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `file` | string |  | the submission file's text, in the chosen shape |
| `written` | number |  | how many oligos the file HOLDS, which is what the pool costs and not what was wired in |
| `refused` | any |  | every oligo left out, with Twist's own reason: a base it does not publish, or a length outside 20 to 350 nt |
| `tooFewOligos` | boolean |  | true when the file holds fewer than the two sequences Twist's product sheet sets as a pool's floor: the portal will not take it, and a one-oligo pool is a tube order |
| `reading` | string |  | what the submission is, generated from the file that was written |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "prepare_oligo_pool",
  "arguments": {
    "oligos": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### protein_digest

**Protein digest**: _Which peptides, masses and m/z values does a proteolytic digest of this protein give?_

In-silico proteolytic digest of a protein (ExPASy PeptideCutter / PeptideMass): peptides with coordinates, average and monoisotopic masses, m/z per charge state, and the MS mass-window filter. 49 proteases and chemicals (or an enzyme of your own written in RPG rule grammar) one or several at a time; a multi-enzyme digest runs concurrently (all at once, products re-digested until nothing changes) or sequentially (one result per enzyme).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The protease's cleavage rules are PeptideCutter's or the RPG grammar given.
- Complete digestion with the missed cleavages allowed.

**Does not:**
- In-silico: digestion efficiency, modifications and detectability are not predicted.
- The MS window filters what an instrument would see, it does not predict intensity.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `protein` | string | **yes** |  |  | the protein sequence (unambiguous one-letter codes); wire it from translate_sequence. |
| `enzyme` | `"arg-c"` · `"asp-n"` · `"asp-n-sg"` · `"bnps-skatole"` · `"bromelain"` · `"caspase-1"` · `"caspase-10"` · `"caspase-2"` · `"caspase-3"` · `"caspase-4"` · `"caspase-5"` · `"caspase-6"` · `"caspase-7"` · `"caspase-8"` · `"caspase-9"` · `"chymotrypsin-high"` · `"chymotrypsin-low"` · `"clostripain"` · `"cnbr"` · `"elastase"` · `"enterokinase"` · `"factor-xa"` · `"ficin"` · `"formic-acid"` · `"glu-c"` · `"glutamyl-endopeptidase"` · `"granzyme-b"` · `"hydroxylamine"` · `"iodosobenzoic-acid"` · `"lysc"` · `"lysn"` · `"lysarginase"` · `"neutrophil-elastase"` · `"ntcb"` · `"papain"` · `"pepsin-ph2.0"` · `"pepsin-ph1.3"` · `"proalanase"` · `"proline-endopeptidase"` · `"proteinase-k"` · `"staph-peptidase-i"` · `"tev"` · `"thermolysin"` · `"thrombin"` · `"thrombin-sg"` · `"trypsin"` · `"trypsin-low"` · `"trypsin-simple"` · `"alp"` · `"custom"` |  | `"trypsin"` |  | protease or chemical (single-enzyme digest), or 'custom' to use `customCleave`. Values: arg-c (Arg-C proteinase), asp-n (Asp-N endopeptidase), asp-n-sg (Asp-N, sequencing grade (D and C)), chymotrypsin-high (Chymotrypsin (high specificity)), chymotrypsin-low (Chymotrypsin (low specificity)), clostripain (Clostripain (Arg-C)), glu-c (Glu-C (D and E)), ntcb (NTCB (2-nitro-5-thiocyanobenzoic acid)), pepsin-ph2.0 (Pepsin (pH > 2)), staph-peptidase-i (Staphylococcal peptidase I), tev (TEV protease (Tobacco Etch Virus)), thrombin-sg (Thrombin (sequencing grade)), trypsin-low (Trypsin (low specificity)), trypsin-simple (Trypsin (simple K/R)), alp (α-lytic protease (aLP)), custom (Custom cleavage rule). |
| `enzymes` | (`"arg-c"` · `"asp-n"` · `"asp-n-sg"` · `"bnps-skatole"` · `"bromelain"` · `"caspase-1"` · `"caspase-10"` · `"caspase-2"` · `"caspase-3"` · `"caspase-4"` · `"caspase-5"` · `"caspase-6"` · `"caspase-7"` · `"caspase-8"` · `"caspase-9"` · `"chymotrypsin-high"` · `"chymotrypsin-low"` · `"clostripain"` · `"cnbr"` · `"elastase"` · `"enterokinase"` · `"factor-xa"` · `"ficin"` · `"formic-acid"` · `"glu-c"` · `"glutamyl-endopeptidase"` · `"granzyme-b"` · `"hydroxylamine"` · `"iodosobenzoic-acid"` · `"lysc"` · `"lysn"` · `"lysarginase"` · `"neutrophil-elastase"` · `"ntcb"` · `"papain"` · `"pepsin-ph2.0"` · `"pepsin-ph1.3"` · `"proalanase"` · `"proline-endopeptidase"` · `"proteinase-k"` · `"staph-peptidase-i"` · `"tev"` · `"thermolysin"` · `"thrombin"` · `"thrombin-sg"` · `"trypsin"` · `"trypsin-low"` · `"trypsin-simple"` · `"alp"` · `"custom"`)[] |  |  |  | two or more proteases for a multi-enzyme digest; overrides `enzyme`. Order matters in concurrent mode. 'custom' takes its place in the order like any other. |
| `customCleave` | string[] |  |  |  | cleaving rules for the 'custom' enzyme, in RPG grammar: the comma is the cut, so '(,A)' cleaves before A and '(K or R,)' after K or R. Empty parentheses mean any residue. |
| `customExceptions` | string[] |  |  |  | exceptions for the 'custom' enzyme; each must repeat the rule it blocks, e.g. '(K or R,)(P)' = not when P follows. |
| `customRegex` | string |  |  |  | the 'custom' enzyme as a regular expression instead of RPG grammar (pyteomics' `rule=`): it matches at P1 and the cut falls after the match, e.g. '[KR]' cleaves after K or R. Single-enzyme only, and mutually exclusive with `customCleave`. Advanced. |
| `mode` | `"concurrent"` · `"sequential"` |  | `"concurrent"` |  | multi-enzyme only. 'concurrent' = all at once, re-digesting products until nothing changes (can cut where no single enzyme cuts the intact chain); 'sequential' = one result per enzyme, each on the intact protein. |
| `missedCleavages` | number |  | `0` |  | single enzyme: allow up to this many internal sites per peptide (pyteomics). Multi-enzyme: append runs of up to this many merged adjacent peptides (RPG). |
| `keilExceptions` | boolean |  | `true` |  | apply Keil's exception rules (sites trypsin does NOT cut despite matching). Only defined for trypsin. PeptideCutter and Bioconductor cleaver apply these by default, which is why this does too; pyteomics does not, so turn it off to cross-check against pyteomics. |
| `semi` | boolean |  | `false` |  | also emit semi-enzymatic peptides (one ragged terminus). |
| `minLength` | number |  | `1` |  | drop peptides shorter than this (residues). |
| `maxLength` | number |  | `200` |  | drop peptides longer than this (residues). |
| `massMin` | number |  |  |  | keep only peptides at or above this monoisotopic mass [Da]; omit for no lower bound. |
| `massMax` | number |  |  |  | keep only peptides at or below this monoisotopic mass [Da]; omit for no upper bound. |
| `charges` | number[] |  | `[1, 2, 3]` |  | charge states to report m/z for, e.g. [1,2,3] · [M+zH]z+ from the monoisotopic mass. |
| `cysteine` | `"none"` · `"iodoacetamide"` · `"iodoacetic-acid"` · `"vinylpyridine"` · `"acrylamide"` |  | `"none"` |  | cysteine alkylation applied before the digest, as ExPASy PeptideMass offers it. Mass deltas are Unimod's. |
| `metOxidation` | `"off"` · `"all"` · `"both"` |  | `"off"` |  | methionine oxidation. 'all' oxidises every Met (masses move, peptide list unchanged); 'both' lists each Met peptide TWICE, unmodified and oxidised, as PeptideMass does. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `peptides` | any |  | peptides with start/end, sequence, missed cleavages, masses and m/z (all results pooled in multi-enzyme mode) |
| `results` | any |  | multi-enzyme only: one entry per digestion (per enzyme in sequential mode, one for the whole set in concurrent), each with its own peptides, sites and coverage |
| `count` | number |  | peptides returned after any mass filter |
| `totalPeptides` | number |  | peptides the digest produced BEFORE the mass filter |
| `sites` | any |  | cleavage-site positions (0-based residue index the next peptide starts at) |
| `coverage` | number |  | fraction of the protein covered by the peptides returned |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "protein_digest",
  "arguments": {
    "protein": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### rank_strategies

**Rank strategies**: _Which assembly chemistries can build a construct from these parts, and what does each cost and risk?_

Compare EVERY assembly chemistry this engine has against one set of parts, and say what each one costs and risks. It runs them all, keeps the ones that really produce a construct, and reports the rest with the refusal the chemistry itself gave, so 'Golden Gate is the only way to build this, and its overhangs ligate correctly 99.8% of the time' is one step rather than six runs and a spreadsheet. There is deliberately no single 'best' score: combining the criteria needs weights nobody has settled, and the one criterion every published ranking leads with (cost) has no price this app can honestly cache. So the comparison is the answer, and the sort is by whichever criterion you name.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each chemistry's own simulation is the arbiter of whether it builds the construct.

**Does not:**
- No single best score: combining criteria needs weights nobody has settled, so the comparison is the answer.
- Cost is not ranked: there is no price this app can honestly cache.
- No upstream ranks strategies; the golden grades each chemistry's products and the ligation-fidelity scores, not the ordering.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `parts` | string[] |  |  |  | the parts to assemble, in order: order is meaningful for Type-IIS. Wire records in, or name project documents. |
| `order_by` | `"steps"` · `"junctions"` · `"primers"` · `"overhangFidelity"` · `"weakestJunctionTm"` · `"framesBroken"` · `"diagnosticCutters"` · `"cost"` |  | `"junctions"` |  | which criterion to order the feasible strategies by. Every criterion is reported for every strategy whichever one you pick. Values: steps (Steps (lower is better)), junctions (Junctions (lower is better)), primers (Primers (lower is better)), overhangFidelity (Overhang fidelity (higher is better)), weakestJunctionTm (Weakest junction Tm (higher is better)), framesBroken (Frames broken (lower is better)), diagnosticCutters (Diagnostic cutters (higher is better)), cost (Cost (lower is better)). |
| `enzyme` | string |  | `"auto"` |  | Type-IIS enzyme for the chemistries that use one. `auto` is DnaCauldron's own default: it picks the enzyme from the sites the parts carry. |
| `digest_enzymes` | string[] |  |  |  | the enzymes a verification digest may use. Left unset the run uses your active enzyme collection; with neither, the diagnostic-digest criterion is reported as unavailable rather than guessed, because a digest is only meaningful against enzymes you have. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `best` | string or null |  | the chemistry at the top of the order you asked for: a position in that order, not a verdict. Null when no chemistry built these parts |
| `feasible` | number |  | how many chemistries produced a construct from these parts |
| `ranked` | any |  | every feasible strategy in order, each with every criterion and the reason for any it could not score |
| `refused` | any |  | the chemistries that produced nothing, each with the refusal it gave. Never dropped: 'this cannot be built that way, and here is why' is half the answer |
| `notScored` | any |  | criteria NO strategy could score, with the reason, so an empty column says why it is empty |
| `criteria` | any |  | the criteria themselves: what each one means and which direction is better |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "rank_strategies",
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

### read_gel_image

**Read gel image**: _What sizes are the bands on this gel photograph, and do they match the digest planned?_

Measure a PHOTOGRAPH of an agarose gel: find the lanes, find the bands in each, size them against a ladder lane, and say how the sizes compare with the digest that was planned. This is the reverse of `run_gel_plate`, which draws a gel from fragment lengths; this one reads lengths back off a picture taken in the lab. It returns every band with its position, its integrated density as a percentage of its lane, the size the ladder puts on it and the uncertainty of that size measured by leaving each ladder rung out in turn, plus the lane-by-lane verdict against the expected fragments wired in. The background is ImageJ's rolling ball and the lane profile is ImageJ's column average, validated against ImageJ's own code.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The lanes run straight down (or across) the picture, and the ladder lane named carries the rungs named.

**Does not:**
- Sizes are read off the ladder in the same picture, so they are no better than that ladder resolves: the leave-one-out error is returned with them.
- A smear, a partial digest and a doublet inside one band are reported as what the densitometry sees, not interpreted.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | which picture to read: its name (`digest-gel.tif`) or its project file id. A PNG, TIFF or JPEG, recognized by its own first bytes rather than its extension. Left empty, the project's only image is used. |
| `polarity` | `"bright"` · `"dark"` |  | `"bright"` |  | how the DNA appears in this picture: BRIGHT on a dark gel is a fluorescence image off a transilluminator or gel doc; DARK on a light background is a scanned stain or an inverted print. Read the wrong way round, the engine finds the gaps between the bands. Values: bright (Bright bands on a dark gel), dark (Dark bands on a light background). |
| `channel` | `"luma"` · `"red"` · `"green"` · `"blue"` |  | `"luma"` |  | which color channel carries the signal. A gel shot through a red filter has its DNA in red alone, and mixing the three then adds two channels of noise to one of signal. Values: luma (All channels (luma)), red (Red channel), green (Green channel), blue (Blue channel). |
| `background_radius` | number |  | `50` | 0–400 | the rolling ball's radius, in pixels: the illumination gradient and the stain haze under the bands are removed by rolling a ball of this size under the image (Sternberg 1983, as ImageJ implements it). It should be larger than the widest band and smaller than the shading it removes. 0 leaves the background in, which is right only for a picture a gel doc has already flattened. In px. |
| `pre_smooth` | boolean |  | `true` |  | run ImageJ's 3x3 mean filter before rolling the ball, so a single hot pixel cannot lift the background under a band. ImageJ's own default, and the background is still subtracted from the UNSMOOTHED picture. Only when background_radius is set. Advanced. |
| `lane_threshold` | number |  | `0.05` | 0.01–0.9 | how far above the GAPS a column has to sit to be inside a lane, as a fraction of the range between the dimmest and the brightest column. Each column is scored by its mean signal down the run, on a picture flattened for this purpose whether or not the background is being removed from the numbers (measured on a real nine-lane gel photograph, the lamp's glow left in puts the gaps at 29% of the brightest lane and no threshold separates them). Advanced. |
| `min_lane_width` | number |  | `4` | 1–200 | a bright run of columns narrower than this is a speck, not a lane. In px. Advanced. |
| `expected_lanes` | number |  | `0` | 0–60 | how many lanes were loaded, when you know, and it is used both ways: too many candidates and the widest are kept, too few and the widest run is split at its deepest interior column until the count is reached, because two lanes loaded side by side with no gap photograph as one. Every split is reported. 0 leaves the count to the picture. Advanced. |
| `skip_px` | number |  | `0` | 0–2000 | where the RUN starts, in pixels from the top of the picture: everything above it is the wells. A loading well is brighter than any band, so left in it is counted as the first band of every lane and the ladder pairs off by one. In px. |
| `min_prominence` | number |  | `0.1` | 0.01–0.8 | how far a maximum has to stand above the valleys on both sides of it, as a fraction of the lane's own brightest band, to be a band. A ladder loaded with equal mass per rung has its smallest rungs at a twelfth of the brightest, so a ladder lane usually needs this lower than a sample lane. |
| `ladder_prominence` | number |  |  | 0.01–0.8 | the same floor for the LADDER lane alone. A ladder is loaded with roughly equal mass per rung, so its smallest rungs carry a fraction of a sample's main band: measured on a real gel photograph, one floor of 12% over the whole picture gives the samples their 2 to 4 real bands and the ladder 11 of its 14 rungs, while 5% gives the ladder 12 rungs and one sample lane 35 bands of grain. LEAVE UNSET to use the same floor everywhere. Advanced. |
| `min_separation` | number |  | `3` | 1–100 | two maxima closer than this down the lane are one band with a noisy top. In px. Advanced. |
| `max_bands` | number |  | `0` | 0–100 | keep only the most prominent N bands per lane. 0 keeps every band that clears the floor. Advanced. |
| `ladder_lane` | number |  | `1` | 0–60 | which lane is the ladder, counted from 1 at the left edge. Without one the bands are measured and positioned but NOT sized: there is nothing in the picture to size them against. |
| `ladder` | `"none"` · `"custom"` · `"generuler_1kb_plus"` · `"hi_lo"` · `"generuler_1kb"` · `"generuler_100bp"` · `"generuler_100bp_plus"` · `"thermo_1kb_plus"` · `"neb_1kb"` · `"neb_100bp"` · `"lambda_hindiii"` · `"penn_state"` |  | `"generuler_1kb_plus"` |  | which ladder was loaded in that lane: its rungs are what every size rests on. Values: none (No ladder, positions only), custom (Rungs typed in below), generuler_1kb_plus (GeneRuler 1 kb Plus (75–20,000)), hi_lo (Hi-Lo DNA Marker (50–10,000)), generuler_1kb (GeneRuler 1 kb (250–10,000)), generuler_100bp (GeneRuler 100 bp (100–3,000)), generuler_100bp_plus (GeneRuler 100 bp Plus (100–3,000)), thermo_1kb_plus (Thermo 1 Kb Plus (100–15,000)), neb_1kb (NEB 1 kb (500–10,000)), neb_100bp (NEB 100 bp (100–1,517)), lambda_hindiii (Lambda DNA / HindIII (125–23,130)), penn_state (PennState (500–10,000)). |
| `ladder_sizes` | number[] |  | `[]` |  | the rung sizes in bp for a ladder this build does not carry, largest first. Only read when `ladder` is `custom`. Only when ladder is custom. |
| `sizing_method` | `"local-southern"` · `"global-southern"` · `"least-squares-2"` · `"least-squares-3"` · `"cubic-spline"` |  | `"cubic-spline"` |  | which curve maps position to length. The gel default is Cubic spline: measured on this engine's own plate, leaving each rung out in turn, it is 140 bp of error against 263 for the three-point least-squares fit, 294 for the global reciprocal fit and 693 for local Southern, which has no second anchor below the smallest rung and extrapolates there. Values: least-squares-2 (Least squares (2nd order)), least-squares-3 (Least squares (3rd order)). Advanced. |
| `expected` | any[][] |  | `[]` |  | what each SAMPLE lane was supposed to hold, in bp, lane by lane in edge order: exactly what `digest_dna` emits, so a planned digest wires straight in. The ladder lane is skipped when they are matched up. Every expected fragment is then reported as matched, missing or unexplained. |
| `tolerance_percent` | number |  | `10` | 1–50 | how far a measured size may sit from an expected fragment and still be called that fragment. A gel sizes to a few percent at best, so this is a percentage and not a number of bases. In %. |
| `lane_labels` | string[] |  | `[]` |  | a name per lane, in edge order. Unnamed lanes become `Lane 1`, `Lane 2`, and so on; every verdict and flag names the lane it is about. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `lanes` | any |  | every lane with every band in it: pixel position, prominence, integrated density, percent of the lane, and the size the ladder puts on it |
| `sizes` | any |  | just the sizes in bp of the sample lanes, lane by lane: the list a downstream gate or a second gel reads |
| `bandCount` | number |  | how many bands were measured across every lane |
| `ladder` | any |  | the ladder the sizes rest on: its rungs, the curve fitted to them, and this gel's own sizing error in bp measured by leaving each rung out and sizing it from the others. A difference smaller than that is not one this gel resolves. Null when no ladder was named |
| `verdicts` | any |  | per lane, which expected fragments were found at what difference, which are missing, and which bands nothing expected. Empty when nothing was expected |
| `flags` | any |  | what this reading earned, each naming its subject and its reason: a band outside the ladder's span, a coarse ladder, a lane count that disagrees with the loading |
| `explanation` | any |  | the derivation chain in three levels (what the gel says, how to read it, and the machinery that produced it), generated from this run |
| `report` | string or null |  | the whole reading as markdown: lanes, bands, sizes, ladder accuracy and verdicts |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_gel_image",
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

### recombine

**Recombine**: _What products does a site-specific or homologous recombination between these molecules give (Gateway BP/LR, Cre/loxP, a serine integrase, homology arms, CRISPR knock-in)?_

Recombination between molecules · Gateway BP/LR (att sites), Cre/loxP, a serine integrase whose two half-sites you supply, plain homologous recombination through shared arms, or a CRISPR knock-in that keeps only products whose repair region contains every guide's cut. Emits the first product as a NEW record for downstream nodes.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The att, lox or integrase half-sites are the canonical ones (or the ones supplied), recognised exactly.
- Homologous recombination needs the stated length of identical shared sequence.

**Does not:**
- Predicts which products are possible, not their yield or which dominates.
- Emits only the first product as a new record; the rest are listed.

**Validated:** against the reference implementation by 5 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the molecules to react · wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject as a reactant. |
| `system` | `"gateway-BP"` · `"gateway-LR"` · `"cre-lox"` · `"recombinase"` · `"homologous"` · `"crispr-knock-in"` |  | `"gateway-LR"` |  | recombination system. Values: gateway-BP (Gateway BP (attB × attP → entry)), gateway-LR (Gateway LR (attL × attR → expression)), cre-lox (Cre / loxP), recombinase (Serine integrase (your two half-sites)), homologous (Homologous recombination (shared arms)), crispr-knock-in (CRISPR knock-in (guide-gated HR)). |
| `greedy` | boolean |  | `false` |  | permissive att core matching. Only when system is gateway-BP or gateway-LR. Advanced. |
| `multi_site_only` | boolean |  | `true` |  | keep only products where BOTH sites recombined (drops single-site intermediates). Only when system is gateway-BP or gateway-LR. |
| `circular_only` | boolean |  | `false` |  | report only circular products. |
| `site1` | string |  |  |  | the recombinase's first half-site (e.g. attP). Case is meaningful: the lower-case middle is the overlap the enzyme crosses over in. Only when system is recombinase. |
| `site2` | string |  |  |  | the recombinase's second half-site (e.g. attB), same convention. Only when system is recombinase. |
| `homology_bp` | number |  | `40` | 10–500 | shortest homology arm that counts as a shared end. In bp. Only when system is homologous or crispr-knock-in. |
| `guides` | string[] |  |  |  | protospacers whose cut must fall inside the repaired region: a product cut elsewhere by any of them is discarded and counted. Only when system is crispr-knock-in. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first product, as a record |
| `products` | any |  | every product |
| `productCount` | number |  | number of products |
| `sites` | any |  | per-input report of the recombination sites found |
| `discarded` | number |  | CRISPR knock-in only: products dropped because a guide also cuts OUTSIDE the repair. A non-zero count is a finding about the guide, not a warning to swallow |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "recombine",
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

### restriction_ligate

**Restriction ligate**: _What products survive a one-pot restriction-ligation, where re-formed sites are cut again?_

Cut and ligate in ONE POT (pydna restriction_ligation_assembly): every input is digested by the same enzymes inside the reaction and the pieces are joined as they appear, so a junction that re-forms a recognition site can be cut again. This is the reaction Golden Gate is a special case of, and it is a different chemistry from ligate_fragments, which digests first and then ligates whatever the digest left. Reports how many sites of the FIRST enzyme each product still carries: a finished construct has none.

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- Every input is digested by the same enzymes throughout the reaction.

**Does not:**
- Enumerates products, not yields; a finished construct is one with no sites of the first enzyme left.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `fragments` | (string or object)[] |  |  |  | the molecules to put in the pot: wire upstream `record` outputs here, or name library documents. |
| `include_subject` | boolean |  | `true` |  | also put the node's subject in the pot. |
| `enzymes` | string[] |  |  |  | the enzymes in the pot: used for every input. Left unset, the run uses your active enzyme collection. |
| `blunt` | boolean |  | `true` |  | allow blunt-end joins as well as sticky. |
| `vector_ng` | number |  | `50` | ≥ 0 | mass of the VECTOR in the reaction, ng: the quantity the insert masses in `setup` are computed against. Advanced. |
| `molar_ratio` | number |  | `3` | ≥ 0 | target insert:vector MOLAR ratio for the `setup` masses (3 = three insert molecules per vector). NEB's starting point for a sticky-end ligation is 3:1. Advanced. |
| `vector_index` | number |  | `0` | ≥ 0 | which input is the vector, positionally (0 = the first), for the `setup` masses. Every other input is weighed against it as an insert. Advanced. |
| `circular_only` | boolean |  | `true` |  | report only circular products. |
| `sort_by_recognition_sites` | boolean |  | `true` |  | sort products by how many sites of the FIRST enzyme they still carry, fewest first: this floats the finished construct to the top. |
| `end_origins` | (`"restriction"` · `"synthetic-oligo"` · `"pcr"` · `"pcr-phosphorylated"` · `"unspecified"`)[] |  |  |  | what MADE each input's ends, positionally. In a one-pot reaction almost every end is cut INSIDE the tube and is therefore freshly 5'-phosphorylated, so this changes the answer only for an input's own original terminus: reachable only when it arrives already sticky, which today means an annealed oligo adapter. Advanced. |
| `end_treatments` | (`"none"` · `"phosphatase"` · `"kinase"`)[] |  |  |  | the phosphatase or kinase applied to each input, positionally. Same reach as `end_origins`: an original sticky terminus only. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `record` | object or null |  | the first product, as a record: with the sort on, the one carrying the fewest remaining sites |
| `products` | any |  | every product |
| `productCount` | number |  | number of products (>1 = the pieces go together more than one way) |
| `recognitionSites` | number |  | sites of the FIRST enzyme still in the first product. 0 = finished: the reaction cannot re-cut it |
| `junctions` | any |  | the junctions formed, with the overhang each was made by: wire into score_overhang_fidelity |
| `nickedJunctions` | any |  | indices of junctions left NICKED by a missing 5'-phosphate on one strand: the product still transforms and is repaired in vivo |
| `partiallyDigested` | any |  | inputs whose products were DROPPED because they would have needed a partial digest: a product that needs the enzyme to skip a site it must have cut is not a bench outcome |
| `layout` | any |  | where each piece and join sits ON the product: the spans the map draws |
| `setup` | any |  | how much of each molecule to pipette: the vector at `vector_ng`, and every other input at the mass that gives `molar_ratio`. Every input goes in whole here, so each one's own length is what it contributes. Null with a single input, where no ratio exists |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "restriction_ligate",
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

### run_gel_lane

**Run gel lane**: _Which bands, and in which DNA form, does a ladder, plasmid, digest or PCR lane of this molecule give?_

Resolve a gel lane (ladder / plasmid / digest / pcr) into [bp, form] bands for the open plasmid.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Uncut plasmid runs as its supercoiled, linear and open-circular forms; migration follows SpliceCraft's agarose model.

**Does not:**
- Band positions, not intensities or smearing.

**Not read from this result:** One lane's bands as [bp, form] pairs. A gel's reading is over a whole plate and is carried by draw_gel, which runs one; a single lane has no plate to read.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `source` | `"ladder"` · `"plasmid"` · `"digest"` · `"pcr"` | **yes** |  |  | what this lane holds. Values: ladder (DNA ladder), plasmid (Uncut plasmid), digest (Restriction digest), pcr (PCR product). |
| `detail` | string |  |  |  | for a ladder: its name; for a digest: comma-separated enzymes. Unused for plasmid/pcr lanes. Only when source is ladder or digest. |
| `product_bp` | number |  |  | ≥ 1 | for a pcr lane: the product length, e.g. the length of the record `pcr_amplify` emits. Required for a pcr lane. In bp. Only when source is pcr. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `bands` | any |  | [bp, form] gel bands |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "run_gel_lane",
  "arguments": {
    "source": "ladder",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### run_gel_plate

**Run gel plate**: _Where does each band run on this agarose gel, lane by lane?_

Run a multi-lane virtual agarose gel and return its READING, not just its bands: how many lanes carrying how many bands over what range, positioned by which ladder, plus only the cautions this plate earned, a lane running off the top or bottom of the reference ladder entirely (no mark to interpolate against, so the position is the calibration curve extrapolated), a band inside the ladder but outside the resolving window of the agarose percentage cast, two fragments co-migrating as one drawn band, a DNA form the chosen law cannot move, an empty lane, and a refused calibration. Wire one `run_gel_lane` per lane into `lanes`. The migration model is `@ports/gel`, the same one the Virtual Gel Bench panel draws.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The mobility model, agarose percentage, DNA form and ladder given.

**Does not:**
- A model of migration, not a photograph.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `lanes` | any[][] | **yes** |  |  | the lanes, in edge order: each a `[bp, form]` band list, which is exactly what `run_gel_lane` emits. A bare list of fragment lengths is also accepted and runs at the plate `form`. Several wires land here. |
| `lane_names` | string[] |  | `[]` |  | a name per lane, in the same order. Unnamed lanes become `Lane 1`, `Lane 2`, …: the reading names the lane every caution is about, so a plate of unnamed lanes still says which one is off scale. |
| `ladder` | `"generuler_1kb_plus"` · `"hi_lo"` · `"generuler_1kb"` · `"generuler_100bp"` · `"generuler_100bp_plus"` · `"thermo_1kb_plus"` · `"neb_1kb"` · `"neb_100bp"` · `"lambda_hindiii"` · `"penn_state"` |  | `"generuler_1kb_plus"` |  | the reference ladder drawn beside the samples, and what "off the scale" is measured against. Values: generuler_1kb_plus (GeneRuler 1 kb Plus (75–20,000)), hi_lo (Hi-Lo DNA Marker (50–10,000)), generuler_1kb (GeneRuler 1 kb (250–10,000)), generuler_100bp (GeneRuler 100 bp (100–3,000)), generuler_100bp_plus (GeneRuler 100 bp Plus (100–3,000)), thermo_1kb_plus (Thermo 1 Kb Plus (100–15,000)), neb_1kb (NEB 1 kb (500–10,000)), neb_100bp (NEB 100 bp (100–1,517)), lambda_hindiii (Lambda DNA / HindIII (125–23,130)), penn_state (PennState (500–10,000)). |
| `agarose_percent` | number |  |  | 0.3–3 | the casting percentage, which activates a concentration law and a resolving window. LEAVE UNSET for the bench's own default: ladder-calibrated migration, interpolated on the ladder's measured curve with no concentration term. In %. |
| `mobility_model` | `"helling-goodman-boyer"` · `"rill-van-winkle"` |  | `"helling-goodman-boyer"` |  | which empirical agarose-% mobility law: helling-goodman-boyer (Helling–Goodman–Boyer (default)) · rill-van-winkle (Rill/Van Winkle). Values: helling-goodman-boyer (Helling–Goodman–Boyer (default)). Only when agarose_percent is set. Advanced. |
| `form` | `"linear"` · `"supercoiled"` · `"nicked"` · `"relaxed"` |  | `"linear"` |  | the DNA topology a lane runs at when its bands do not carry one. Only moves a band under a concentration law: ladder-calibrated migration reads every band off the ladder's own curve, and the reading says so rather than leaving the setting silently inert. Advanced. |
| `calibration` | string[] |  | `[]` |  | your own measured ladder as `bp:Rf` pairs (`10000:0.12`, `3000:0.41`, …), read off a real gel photo: the plate is then positioned on THIS curve instead of the built-in ladder's. Needs at least two points, each Rf between 0 and 1, and Rf must fall as length rises. A table that does not is refused by name rather than fitted. Empty uses the built-in ladder's own curve. Advanced. |
| `render_mode` | `"bands"` · `"raster"` · `"both"` |  | `"bands"` |  | how the plate would be drawn. Echoed into the derivation chain because a raster merges what bands separate, so the reading is about a different picture. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `conclusion` | string |  | the one-sentence reading, generated from this run: lanes, bands, the size range they span, and the ladder that positioned them |
| `cautions` | any |  | only the cautions this plate earned, each carrying the measurement that produced it and naming the lane it is about. Empty when every band is measurable |
| `derivation` | any |  | the machinery, one row per fact: what placed the lanes, the ladder that calibrated them and whether its curve is its own or borrowed, the resolving window, each lane`s DNA form, and how the plate is drawn |
| `analysis` | any |  | what the positions are WORTH, in headed notes generated from this run: how many bands the calibration can actually place and what the others are instead (a curve extended past its last mark, or a flattened region where two lengths land at one height), and whether this range needs more than one cast |
| `counts` | any |  | the accounting the reading rests on: sample lanes, marker lanes, bands, and how many of those bands fall off the ladder or outside the resolving window |
| `bands` | any |  | every placed band: lane, length in bp, Rf and migration on the shared coordinate system, and whether this gel can measure it |
| `unmeasurable` | any |  | per lane, the two failures kept apart because different actions fix them: `offScale` (outside the reference ladder entirely (read it off the table) and `outOfWindow` (inside the ladder, outside this percentage`s resolving range) cast a different gel) |
| `calibratedBy` | string |  | the ladder whose measured curve positioned every lane, which is NOT always the ladder drawn: 2 of the 10 built-ins carry (bp, Rf) points, and a gel showing one of the other 8 is positioned on the default curve |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "run_gel_plate",
  "arguments": {
    "lanes": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### score_overhang_fidelity

**Score overhang fidelity**: _What fraction of assemblies will ligate every junction correctly with this overhang set, by measured T4 ligase data?_

Score a Golden Gate junction (fusion-site) set against MEASURED T4 DNA ligase end-joining data. It is the number NEB's Ligase Fidelity Viewer reports: the expected fraction of assemblies in which EVERY junction ligated correctly. This is the quantitative counterpart to check_golden_gate_parts: that says whether the parts will be cut, this says whether the pieces will go back together in the right order. Wire golden_gate_assemble's `overhangs` output straight into it.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The measured ligation frequencies (Potapov 2018) hold for the conditions the dataset was measured under.

**Does not:**
- A dataset's temperature and buffer are its own; other conditions are not modelled.
- Scores the junctions only, not the cutting of the parts.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `overhangs` | string[] | **yes** |  |  | the junction overhangs, one per junction, top strand (e.g. AATG, GCTT). Wire `golden_gate_assemble.overhangs` here, or list them. |
| `enzyme` | string |  |  |  | the Type-IIS enzyme the reaction uses, which picks that enzyme's own measured matrix when one exists. Only when dataset is not given. |
| `dataset` | `"BsaI-HFv2"` · `"BsmBI-v2"` · `"Esp3I"` · `"BbsI-HF"` · `"SapI"` · `"T4-01h-25C"` · `"T4-01h-37C"` · `"T4-18h-25C"` · `"T4-18h-37C"` |  |  |  | score against this measured matrix instead of the one the enzyme implies. Values: BsaI-HFv2 (BsaI-HFv2, Golden Gate cycling (4 nt)), BsmBI-v2 (BsmBI-v2, Golden Gate cycling (4 nt)), Esp3I (Esp3I, Golden Gate cycling (4 nt)), BbsI-HF (BbsI-HF, Golden Gate cycling (4 nt)), SapI (SapI, Golden Gate cycling (3 nt)), T4-01h-25C (T4 DNA ligase, 1 h at 25 C (4 nt)), T4-01h-37C (T4 DNA ligase, 1 h at 37 C (4 nt)), T4-18h-25C (T4 DNA ligase, 18 h at 25 C (4 nt)), T4-18h-37C (T4 DNA ligase, 18 h at 37 C (4 nt)). |
| `remedies` | boolean |  | `true` |  | also compute what to CHANGE: the drop-the-worst repair, and replacement candidates for each flagged junction. Off makes the run cheaper on a large set. |
| `replacements_per_junction` | number |  | `10` | 1–20 | how many replacement candidates to rank per flagged junction. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `fidelity` | number |  | expected fraction of fully-correct assemblies, 0-1 |
| `percent` | number | % | the same number as a percentage, which is how every incumbent reports it |
| `dataset` | string |  | the measured matrix actually scored against |
| `junctions` | any |  | per junction: overhang, correct/total measured events, its own fidelity, Watson-Crick strength, and its strongest mismatch partners |
| `worst` | any |  | the weakest junctions, worst first: what to change to raise the score |
| `flags` | any |  | weak, self-misannealing and cross-misannealing junction indices, plus the structural verdict |
| `meaningful` | boolean |  | false when a STRUCTURAL error makes the fidelity number misleading rather than merely bad: do not present `fidelity` on its own when this is false |
| `repair` | any |  | the drop-the-worst repair: which junctions to remove, what is left, and the fidelity that leaves. Null when `remedies` is off |
| `replacements` | any |  | per FLAGGED junction, the best overhangs to swap in, each with the whole set’s fidelity after the swap. Empty when `remedies` is off |
| `atMeasurementCeiling` | boolean |  | true when NO mismatch ligation was measured between any two junctions, so the score is exactly 100%: the floor the source experiment can resolve, not a guarantee |
| `crossAnnealing` | number |  | tatapov's `cross_annealing`: the share of this set's measured ligation events that join one junction to ANOTHER rather than to its own partner (0-1). `fidelity` says how often every junction is right; this says how much of the mis-ligation is between the junctions you chose, which is what changing an overhang can fix |
| `annealStrength` | any |  | every junction's Watson-Crick strength as a fraction of the STRONGEST overhang in this dataset (tatapov's relative self-annealings), beside its raw count: a 0.08 junction anneals poorly at all, which a per-junction fidelity ratio cannot show. Palindromic overhangs carry null, because their Watson-Crick cell is the self-ligation diagonal |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "score_overhang_fidelity",
  "arguments": {
    "overhangs": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### scrub_restriction_sites

**Scrub restriction sites**: _Which fewest silent codon changes remove the forbidden restriction sites from a CDS?_

Propose the minimal SILENT synonymous edits that remove forbidden restriction sites from a CDS (a design/write).

<sub>returns new records · runs locally on the engine</sub>

**Assumes:**
- The CDS is in frame and the codon choices come from the chosen organism's table.

**Does not:**
- Silent at the protein level only: mRNA structure and codon context are not scored.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `dna` | string | **yes** |  |  | the CDS nucleotide sequence (in frame). |
| `protein` | string | **yes** |  |  | the CDS translation (for silence checking). |
| `table` | string |  |  |  | the codon-usage table to guide synonym choice, BY NAME, as the Codon Usage panel lists it. This is the way to pass a table: it resolves against the tables loaded in this project, so the numbers come from one someone built or fetched. Leave unset and the active table is used The bundled CUTG160 tables resolve too, as `<species> · CUTG160`, which is the route when no project is open, as over the API. |
| `table_tsv` | string |  |  |  | ONLY for a table you are pasting yourself, measured elsewhere: prefer `table`, which names one this project already has. Do NOT write a table out from memory: codon frequencies are measured data, and a typed one is indistinguishable from a real one in the result. TSV: codon<TAB>count. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `dna` | string |  | the scrubbed CDS (silent edits applied) |
| `fixes` | any |  | one entry per synonymous swap made |
| `fixCount` | number |  | number of codons changed |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "scrub_restriction_sites",
  "arguments": {
    "dna": "<string>",
    "protein": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---
