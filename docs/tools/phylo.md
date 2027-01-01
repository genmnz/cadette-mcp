# 🌳 Alignment & phylogenetics

_Pairwise and multiple alignment, dot plots, model selection, trees and tree comparison._

25 tools. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. How to call any of them: [protocol](../protocol.md). All sections: [index](README.md).

## Contents

| Tool | What it answers |
|---|---|
| [`align_pair`](#align_pair) | How do these two sequences line up on their own, end to end or over their best-matching stretch? |
| [`align_read`](#align_read) | How does one sequencing read align to the reference, as two gapped rows? |
| [`align_sequences`](#align_sequences) | How do these sequences line up column by column, by partial-order alignment (a pile of reads over one locus) or progressive alignment (a family of homologous genes)? |
| [`align_structure_family`](#align_structure_family) | Do these structures share one fold, which residues line up across all of them, where is their common core, and which member fits the family least? |
| [`align_structures`](#align_structures) | Do these two protein or nucleic-acid chains (or whole complexes) share a fold, how much of it, and which residues and chains correspond? |
| [`alignment_agreement`](#alignment_agreement) | How well do the reads in this window agree with the reference beneath them? |
| [`alignment_pca`](#alignment_pca) | How do the rows of this alignment group, on the principal axes of their pairwise similarity or on a PaSiMap embedding of their pairwise alignment scores? |
| [`alignment_redundancy`](#alignment_redundancy) | Which rows of this alignment are near-copies of a longer row, at what identity? |
| [`alignment_window`](#alignment_window) | Which reads, what depth and what pairing does this window of the BAM or SAM hold? |
| [`build_blast_hit_tree`](#build_blast_hit_tree) | How do this search's hits relate to each other and to the query? |
| [`build_tree`](#build_tree) | What phylogeny do these aligned sequences support, under a distance, parsimony, maximum-likelihood or Bayesian method, with branch support? |
| [`compare_trees`](#compare_trees) | How far apart are these trees over the same taxa, and what topology do they share? |
| [`discover_gene_tree_discordance`](#discover_gene_tree_discordance) | Which genes' own alignments reject the species tree (Shimodaira-Hasegawa test against its nearest-neighbour rearrangements)? |
| [`discover_tree_incongruence`](#discover_tree_incongruence) | Do some loci of a multi-locus alignment have a different history from the rest (incongruence length difference test)? |
| [`dot_plot`](#dot_plot) | Where does this sequence resemble itself or another, as a dot plot of repeats, inversions and shared regions? |
| [`dot_plot_grid`](#dot_plot_grid) | Which members of this sequence set share material with which, as an all-against-all grid of dot plots? |
| [`draw_alignment`](#draw_alignment) | What does this window of an alignment look like as a figure? |
| [`draw_tree`](#draw_tree) | What does this tree look like as a figure? |
| [`ebi_align`](#ebi_align) | What does the EMBL-EBI reference tool named return for these sequences? |
| [`export_tree`](#export_tree) | What does this tree look like in Newick, NEXUS, PhyloXML or NeXML? |
| [`lineage_tree`](#lineage_tree) | Within this clone, which sequence gave rise to which, and how many mutations lie on each branch? |
| [`select_substitution_model`](#select_substitution_model) | Which substitution model do these data prefer, by AIC, AICc or BIC with Akaike weights? |
| [`test_tree_topologies`](#test_tree_topologies) | Of these candidate trees, which does the alignment reject, by the AU test and its companions? |
| [`transform_tree`](#transform_tree) | What does this tree look like re-rooted, pruned, ladderized, or with weak branches collapsed? |
| [`tree_statistics`](#tree_statistics) | What shape does this tree have: tips, height, balance, the gamma statistic, lineages through time, and the patristic distances? |

---

### align_pair

**Align pair**: _How do these two sequences line up on their own, end to end or over their best-matching stretch?_

Align TWO sequences on their own, globally (Needleman-Wunsch, or Gotoh with an affine penalty) or locally (Smith-Waterman / Gotoh), through biotite's `align_optimal` with the MSA panel's own knobs: substitution matrix, linear or affine gaps, and for a global alignment whether end gaps are charged. Local returns only the best-scoring stretch, with where it lies in each input. The MSA canvas offers it on any row as "Align globally/locally with".

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The two sequences are homologous over the region aligned.
- Scores are the substitution matrix's; a gap costs `gap_penalty` per column, or `gap_open` + k × `gap_extend`.

**Does not:**
- One optimal alignment is returned; others with the same score may exist.
- A local alignment with no positively scoring pair is refused rather than returned empty.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] | **yes** |  |  | exactly two sequences: wire two upstream outputs here, or name two library documents. |
| `mode` | `"global"` · `"local"` |  | `"global"` |  | `global` aligns the two end to end; `local` finds the best-scoring stretch shared by both. Values: global (Global (Needleman-Wunsch / Gotoh)), local (Local (Smith-Waterman / Gotoh)). |
| `align_matrix` | `"auto"` · `"EDNAFULL"` · `"BLOSUM62"` |  | `"auto"` |  | the substitution matrix. `auto` reads the alphabet: EDNAFULL for nucleotides, BLOSUM62 for protein. Values: auto (Auto - from the alphabet), EDNAFULL (EDNAFULL - nucleotides (EMBOSS NUC.4.4)), BLOSUM62 (BLOSUM62 - amino acids). |
| `affine_gap` | boolean |  | `false` |  | `true` charges separate opening and extension penalties (Gotoh); `false` one flat penalty per gap column. |
| `gap_penalty` | number |  | `-10` |  | the flat penalty per gap column. Negative. Only when affine_gap is false. |
| `gap_open` | number |  | `-12` |  | affine only: the penalty for starting a gap. Negative. Only when affine_gap is true. |
| `gap_extend` | number |  | `-2` |  | affine only: the penalty for each column a gap is extended by. Negative. Only when affine_gap is true. |
| `terminal_penalty` | boolean |  | `true` |  | global only: `true` charges overhanging ends like an internal gap; `false` makes them free. Only when mode is global. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | string |  | the method, the score and where the aligned stretch lies in each input |
| `alignedSequences` | any[] |  | the two aligned rows, {name, aligned}, over the aligned stretch |
| `score` | number |  | the alignment score under the matrix and gap penalties |
| `spans` | any |  | 1-based first and last residue of each input inside the aligned stretch |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "align_pair",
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

### align_read

**Align read**: _How does one sequencing read align to the reference, as two gapped rows?_

Pairwise-align ONE sequencing read against a reference and hand on the two gapped rows, so the read can be graded. SpliceCraft's verification aligner: affine gaps, so one indel is one event, with the reference's unread ends free; the same call the Sequencing Verification panel makes, so a pipeline and the panel align a read identically. Leave `reference` unset to align against the record this step runs on.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- A read shorter than 95% of its reference is placed semi-globally with affine gaps (match 2, mismatch −1, open −2, extend −0.5); a longer one is aligned globally, then its gap clusters are re-aligned with gap opening costed.
- On a linear reference the read's unread ends cost one gap opening; on a circular one they are not special.

**Does not:**
- One read at a time; a read from elsewhere in the genome still aligns somewhere.

**Not read from this result:** An intermediate step: two gapped rows handed to verify_read, which grades them and carries the Verify panel's reading. The panel never shows an alignment ungraded.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `read` | string | **yes** |  |  | the read's bases · wire a trace reader's `sequence` output here, or paste them. |
| `reference` | string |  |  |  | what to align against. Unset, it is the record this step runs on (the open plasmid, or an upstream product wired into the subject). |
| `circular` | boolean |  |  |  | the reference is circular. Taken from the record when `reference` is unset; a pasted reference is linear unless this says otherwise. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `alignedRead` | string |  | the read with gaps inserted: wire into `verify_read.aligned_read` |
| `alignedReference` | string |  | the reference with gaps inserted: wire into `verify_read.aligned_ref` |
| `referenceLength` | number | bp | the reference's ungapped length in bp: wire into `verify_read.target_len` |
| `identity` | number | % | % identity over the columns where both rows have a base (gaps excluded) |
| `mismatches` | number |  | columns where the two rows carry different bases |
| `columns` | number |  | the alignment's width, gaps included |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "align_read",
  "arguments": {
    "read": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### align_sequences

**Align sequences**: _How do these sequences line up column by column, by partial-order alignment (a pile of reads over one locus) or progressive alignment (a family of homologous genes)?_

Multiple-sequence alignment over several sequences, under either of TWO engines that answer different questions and neither of which is a fallback for the other. `poa` (partial-order, poapy) aligns into a graph, keeps every path a read took and produces its own consensus row: what a pile of reads over one locus wants. `progressive` (biotite) computes Feng-Doolittle distances, clusters them into a guide tree and merges along it under "once a gap, always a gap": the classic MSA algorithm, what a FAMILY of homologous genes wants, and what a reader coming from Clustal or MUSCLE expects. Wire many upstream `record`/`sequence` outputs into `sequences`, or name library documents.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The sequences are homologous over the region aligned.
- Progressive: once a gap, always a gap; the guide tree follows Feng-Doolittle distances.

**Does not:**
- An alignment is one hypothesis of homology; the fit block flags rows held out of register.
- The guide tree carries no branch lengths and is not a phylogeny.

**Validated:** against the reference implementation by 7 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] |  |  |  | the sequences to align: wire several upstream outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | also align the node's subject (the open or wired record). |
| `entropy_counts_gaps` | boolean |  | `false` |  | count a gap as a symbol of its own when measuring per-column entropy, rather than skipping it. Off measures how variable the residues PRESENT in a column are; on measures the column including the absences, which is what an indel-aware reading wants. The two answers differ on any gappy column, which is why it is a parameter and not a default. |
| `sites_row` | string |  | `""` |  | whose residue numbers the `conservedResidues` positions are, by row name. Empty is the FIRST aligned row; a name the alignment does not hold is refused rather than numbered against another protein. Advanced. |
| `sites_marks` | `"invariant"` · `"strong"` · `"weak"` |  | `"invariant"` |  | how much agreement counts as conserved, on Easel's own ladder: `invariant` is `*` alone (every row the same residue), `strong` adds `:` (a strong Clustal group), `weak` adds `.`. Each rung contains the one before it. Values: invariant (Identical only (*)), strong (Identical and strongly similar (*:)), weak (Identical, strong and weak (*:.)). Advanced. |
| `engine` | `"poa"` · `"progressive"` |  | `"poa"` |  | which aligner builds the alignment. They answer DIFFERENT questions: `poa` keeps every path through a pile of reads and emits its own consensus row, `progressive` merges a family along a guide tree the way Clustal and MUSCLE do. Each engine reads only its own parameters below. Values: poa (Partial-order (poapy) - reads over one locus), progressive (Progressive (biotite) - a family, guide-tree merged). |
| `global_align` | boolean |  | `true` |  | global alignment rather than local. Poapy's own default is LOCAL; both this tool and the MSA inspector open on global, which is the choice a full-length comparison wants - switch it off for reads over part of a locus. Only when engine is poa. Advanced. |
| `match` | number |  | `1` |  | `poa` only: score for a pair of identical symbols. Only when engine is poa. Advanced. |
| `mismatch` | number |  | `-1` |  | `poa` only: score for a mismatching pair. Negative. Only when engine is poa. Advanced. |
| `gap` | number |  | `-2` |  | `poa` only: score for a gap column. Negative. Only when engine is poa. Advanced. |
| `align_matrix` | `"auto"` · `"EDNAFULL"` · `"BLOSUM62"` |  | `"auto"` |  | `progressive` only: the substitution matrix the ALIGNMENT itself is scored with - distinct from `score_matrix`, which only scores the quality report afterwards. `auto` reads the alphabet: EDNAFULL for nucleotides, BLOSUM62 for protein. Naming the wrong one is not an error the engine can raise - BLOSUM62 reads A, C, G and T as alanine, cysteine, glycine and threonine and returns a number. Values: auto (Auto - from the alignment's alphabet), EDNAFULL (EDNAFULL - nucleotides (EMBOSS NUC.4.4)), BLOSUM62 (BLOSUM62 - amino acids). Only when engine is progressive. |
| `guide_tree` | `"upgma"` · `"nj"` · `"bionj"` · `"wpgma"` |  | `"upgma"` |  | `progressive` only: which tree the merge follows. The Feng-Doolittle distances are the aligner's either way; this chooses only how they are clustered into an order. UPGMA is biotite's own and the one the port reproduces byte-for-byte; neighbour-joining and BIONJ do not assume a molecular clock, so on sequences evolving at different rates they group by relatedness where UPGMA groups by raw similarity - which is exactly the case where the guide tree changes the alignment. Values: upgma (UPGMA (biotite's own)), nj (Neighbour-joining). Only when engine is progressive. |
| `affine_gap` | boolean |  | `false` |  | `progressive` only: `false` charges one flat penalty per gap column; `true` charges separate opening and extension penalties, which is what keeps a real indel as ONE gap instead of many. Only when engine is progressive. |
| `gap_penalty` | number |  | `-10` |  | `progressive` only: the flat penalty per gap column. Negative. Only when affine_gap is false. |
| `gap_open` | number |  | `-12` |  | `progressive`, affine only: the penalty for STARTING a gap. Negative. Only when affine_gap is true. |
| `gap_extend` | number |  | `-2` |  | `progressive`, affine only: the penalty for each column a gap is extended by. Negative, and gentler than `gap_open` - an extension harsher than the opening makes the aligner prefer many short gaps to one long indel. Only when affine_gap is true. |
| `terminal_penalty` | boolean |  | `true` |  | `progressive` only: `true` charges overhanging ends like an internal gap - right for full-length homologues. `false` makes them free, which is right when a sequence covers only part of the region, e.g. a read against a gene. Only when engine is progressive. |
| `score_matrix` | `"PAM250"` · `"BLOSUM62"` · `"EDNAFULL"` |  |  |  | substitution matrix for the pyMSA sum-of-pairs and star scores in the quality report. Both engines. Left unset only the matrix-free scores are computed (entropy, % non-gaps, % totally conserved columns) - an honest absence rather than a score under a matrix that does not match the alphabet. Values: PAM250 (PAM250 - amino acids, greater evolutionary distance), BLOSUM62 (BLOSUM62 - amino acids), EDNAFULL (EDNAFULL - nucleotides). Advanced. |
| `circular` | boolean |  | `false` |  | treat every input as a circular molecule (plasmids, mitochondrial or chloroplast genomes, viroids): before aligning, MARS (Ayad & Pissis 2017) picks where each sequence should start so that the same molecule written from different origins lines up. Off aligns the sequences as written, which splits a shared region across both ends when the origins differ. |
| `circular_method` | `"hced"` · `"branch-and-bound"` |  | `"hced"` |  | circular only: how MARS estimates each pair's cyclic edit distance before refining it. `hced` compares q-gram blocks (fast, approximate; pairs whose two directions disagree by more than 5% of the mean length are recomputed exactly); `branch-and-bound` is Maes' exact cyclic edit distance, for sequences up to 20,000 long. Values: hced (hCED - q-gram estimate), branch-and-bound (Branch and bound - exact). Only when circular is true. |
| `circular_q` | number |  | `5` |  | circular, hCED only: q-gram length. At least 2, and smaller than the block length. Only when circular is true. Advanced. |
| `circular_block_length` | number |  | `0` |  | circular only: the length of each block the ends are refined over. 0 uses the square root of the first sequence's length, as MARS does. Only when circular is true. Advanced. |
| `circular_refine_blocks` | number |  | `1` |  | circular only: how many blocks of each end are aligned to refine a start (may be fractional). 0 skips the refinement; blocks x block length must stay within a third of every sequence. Only when circular is true. Advanced. |
| `circular_gap_open` | number |  | `-10` |  | circular only: gap opening penalty in MARS's pairwise end-block alignment. Negative. Only when circular is true. Advanced. |
| `circular_gap_extend` | number |  | `-1` |  | circular only: gap extension penalty in MARS's pairwise end-block alignment. Negative; equal to the opening penalty makes the gap model linear. Only when circular is true. Advanced. |
| `circular_profile_gap_open` | number |  | `-10` |  | circular only: gap opening penalty when MARS aligns profiles along its own guide tree to settle the starts. Negative. Only when circular is true. Advanced. |
| `circular_profile_gap_extend` | number |  | `-1` |  | circular only: gap extension penalty in that profile alignment. Negative. Only when circular is true. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rows` | any |  | aligned rows (name + gapped sequence) |
| `length` | number |  | alignment width in columns |
| `count` | number |  | number of aligned sequences (excluding the consensus row) |
| `consensus` | string |  | the per-column majority consensus (POA returns its own graph consensus row; the progressive engine has no graph, so the majority is the consensus for both) |
| `alignedSequences` | any[] |  | the aligned input rows only, excluding the generated consensus: wire this into build_tree |
| `conservation` | string |  | the Clustal-style conservation line, one character per column: `*` where every row carries the same residue and the column is ungapped |
| `conservedResidues` | any |  | the conserved columns as RESIDUE POSITIONS of one aligned protein (`sites_row`, the first row by default), 1-based in its own ungapped sequence: each site labelled with the residue, its position and what the mark means, carrying the column's identity as its value and the alignment column it came from. Wire this into place_sites_on_structure |
| `conservedResidueNote` | string |  | why `conservedResidues` is empty or short: a row name this alignment does not hold, or marked columns the chosen row gaps. Absent when every marked column got a position |
| `conservedResidueRow` | string |  | the row the `conservedResidues` positions are numbered in, named back so a reader never has to guess which protein they belong to |
| `columnEntropy` | any |  | per column, the Shannon entropy of its residues in BITS, the ceiling log2(distinct symbols present) it is read against, and how many rows were counted: positive, base 2, consensus row excluded. NOT `scores.entropy`, which is pyMSA's alignment-wide quality number in nats with upstream's inverted sign and gaps counted as a residue; this is the per-column reading a conservation question asks for |
| `engine` | string |  | which aligner produced this alignment: `poa` or `progressive` |
| `scores` | any |  | the pyMSA quality scores: summed entropy (nats, pyMSA's sign, negative), % non-gaps, % totally conserved columns, and the sum-of-pairs/star pair when a `score_matrix` was named |
| `guideTreeNewick` | string |  | `progressive` only: the guide tree the merge followed, in Newick, labelled with the row names. Branch lengths are deliberately omitted: a guide tree's heights are a clustering artifact, not divergence estimates |
| `figure` | string or null |  | the alignment's first 80 columns drawn as the MSA canvas opens on them: rows named, residues shaded by column identity, the conservation line under the block. draw_alignment draws any other window |
| `circularStarts` | any |  | circular only: per input, the 0-based position the aligned row starts at (`start`) and the input's length, so aligned residue k of a row is input position (start + k) mod length; with the method and block length MARS ran with. Null on a linear run |
| `fit` | any |  | per row: its closest row in this alignment, their identity here, and the same pair's identity aligned on its own with free end gaps (biotite align_optimal); the loss shows where the alignment holds a row out of register; `outliers` names the rows flagged. `{ ok: false, reason }` when the check could not run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "align_sequences",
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

### align_structure_family

**Align structure family**: _Do these structures share one fold, which residues line up across all of them, where is their common core, and which member fits the family least?_

Align three or more protein, RNA or DNA chains at once into one frame and one consensus alignment (US-align's multiple structure alignment, -mm 4): pick the representative chain, superpose every chain onto it, and report each chain's mean TM-score against the rest, the average pairwise TM-score, RMSD and identity, the consensus rows, every chain's rotation into the common frame, the columns every chain shares (the structural core) and how far apart each column's residues sit.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each chain is represented by its Cα atoms (C3′ for nucleotides) from ATOM records (first alternate location); modified residues written as HETATM are left out, as US-align leaves them.
- Every pair is first aligned by TM-align and scored by the mean chain length; the chain with the highest summed score is the representative every other chain is placed around.
- Nucleic-acid parameters apply when nucleotides are the majority across all chains together, upstream's rule.

**Does not:**
- A sequential alignment: circular permutants line up only in the part that keeps its order (US-align -mm 4 has no permutation mode).
- US-align refuses -mm with a given correspondence and with -u, so neither can be supplied.
- Column spread is computed here from the program's superposition (RMS distance from the column centroid); it is not a US-align output.
- A heuristic search: US-align's answer, not a proof that no better multiple alignment exists.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `structures` | string[] | **yes** |  |  | the structures, each as PDB or PDBx/mmCIF text; one chain is taken from each unless chains or all_chains say otherwise. |
| `labels` | string[] |  |  |  | a name per structure for the result (a file name or accession); structure 1, 2, … when empty. Advanced. |
| `chains` | string[] |  |  |  | per structure, the author chain ids to take, comma separated (the first chain when empty; _ for a blank id). Only when all_chains is false. |
| `all_chains` | boolean |  | `false` |  | take every chain of every structure (for example every globin of a haemoglobin tetramer). |
| `fast` | boolean |  | `false` |  | US-align -fast for every pair search: quicker, occasionally lower scores; switched on by itself when the chains other than the longest pass 750 residues. Advanced. |
| `average_length` | boolean |  | `false` |  | also report the average TM-score normalized by the average length of each pair (-a T). Advanced. |
| `scale_d0` | number |  |  | ≥ 0.1 | also report the average TM-score with d0 fixed at this distance in Å (-d). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `representative` | string or null |  | the chain every other chain is placed around (highest summed TM-score) |
| `members` | any |  | per chain: name, length, mean TM-score against the rest by its own length, mean identity, d0, and its consensus row |
| `tmScoreByShorter` | number or null |  | average pairwise TM-score, each pair normalized by its shorter chain |
| `tmScoreByMeanLength` | number or null |  | average pairwise TM-score normalized by the mean chain length (US-align's family score) |
| `rmsd` | number or null |  | average RMSD (Å) over each pair's aligned residues |
| `alignedLength` | number or null |  | average aligned residues per pair (integer, as US-align prints it) |
| `pairTmScores` | any |  | matrix of pair TM-scores: row chain against column chain, normalized by the row chain's length |
| `core` | any |  | consensus columns (0-based) where every chain has a residue: the shared structural core |
| `columns` | any |  | per consensus column: how many chains have a residue there and their RMS spread (Å) in the common frame |
| `superpositions` | any |  | per chain, translation t and rotation u into the common frame: X = t + u·x |
| `scoringParameters` | string or null |  | protein (Cα d0) or nucleic acid (US-align's C3′ d0), by upstream's majority rule |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, caveats earned by this run and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "align_structure_family",
  "arguments": {
    "structures": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### align_structures

**Align structures**: _Do these two protein or nucleic-acid chains (or whole complexes) share a fold, how much of it, and which residues and chains correspond?_

Align two protein, RNA or DNA structures by TM-align (in sequence order, in any order with US-align's non-sequential modes, or as rigid fragments joined by hinges with its flexible mode), or two whole complexes by MM-align (whole_complex: chains paired automatically, one complex TM-score; or superposed on residues paired by author number, by sequence, or by chain and number; or, with place_each_chain, every moving chain placed in the reference oligomer by its own superposition, US-align -mm 2) (US-align's nucleic-acid parameters when nucleotides are the majority of the pair): find which residues correspond without using the sequence, superpose the moving chain onto the reference, and report the TM-score normalized by each chain's length (for proteins with the authors' bands: under 0.17 random, over 0.5 about the same fold), the RMSD over the aligned core, sequence identity of the aligned pairs, the gapped alignment, the rotation and every aligned pair by author residue number.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Each chain is represented by its Cα atoms (C3′ for nucleotides) from ATOM records (first alternate location); modified residues written as HETATM, such as selenomethionine or a modified base, are left out, as TM-align leaves them, unless hetatm reads them (US-align -het).
- By default one chain of each structure is compared; with whole_complex every chain of both is aligned at once by MM-align, which pairs chains itself and scores the whole complex (unpaired chains still count in its length).
- With place_each_chain (US-align -mm 2) the chains are paired as MM-align pairs them, but each moving chain is then superposed on its partner alone: one TM-score and one rotation per chain, no complex score.
- Nucleic-acid parameters (d0 and base-pair secondary structure) apply when nucleotides are the majority of the two chains' residues together, upstream's rule; a protein chain against an RNA chain takes whichever is larger.

**Does not:**
- The TM-score bands quoted are for proteins; no band is stated for nucleic acids.
- Whole-complex alignment pairs each chain with at most one partner and never pairs protein with nucleic acid; it cannot take a chain choice, alignment_fasta, a normalization length or circular permutation (US-align refuses -mm with -i, -I and -u), though its residues can be paired by number or sequence (-TMscore 6/7).
- Circular permutation permutes the moving chain only, at one cut, and cannot be combined with a given correspondence (TM-align refuses -cp with -i or -I).
- A non-sequential alignment (superpose_by structure_any_order or structure_elements_in_order, US-align -mm 5 or 6) takes no correspondence, normalization length or circular permutation (US-align refuses -mm with -i, -I and -u); its alignment rows list the reference in order, each residue over the moving residue paired with it, then the moving chain's unpaired residues.
- Superposing by residue number or by sequence (US-align -TMscore 1 or 5; with whole_complex, 6 or 7 inside MM-align's chain mapping) runs no structural search, so it takes no alignment_fasta, -fast or circular permutation, and a single chain pair with fewer than three pairs is refused. Pairing by residue number and chain (-TMscore 2 by chain id, 3 by chain order) reads every chain of each file as one body, so it needs whole_complex and maps no chains.
- Placing each chain (place_each_chain, US-align -mm 2) needs a reference with at least as many chains as the moving file, and takes a structural search only (no superpose_by other than structure).
- A flexible alignment (superpose_by structure_with_hinges, US-align -mm 7) takes no correspondence, normalization length, circular permutation or whole_complex; it reports one superposition per rigid fragment, and the alignment's match line names each pair's fragment instead of marking distance.
- A heuristic search: TM-align's answer, not a proof that no better superposition exists.

**Validated:** against the reference implementation by 15 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `moving_structure` | string | **yes** |  |  | the structure to move, as PDB or PDBx/mmCIF text. |
| `reference_structure` | string | **yes** |  |  | the structure it is superposed onto, as PDB or PDBx/mmCIF text. Scores normalized by this chain's length are the ones to quote. |
| `whole_complex` | boolean |  | `false` |  | align every chain of both structures at once (MM-align, US-align -mm 1): pair the chains, superpose the complexes as rigid bodies and score them with one TM-score. |
| `place_each_chain` | boolean |  | `false` |  | place every moving chain in the reference oligomer on its own (MMdock, US-align -mm 2): chains are paired as MM-align pairs them, then each pair is superposed alone, giving one TM-score and one rotation per chain: where each subunit sits in the assembly, not one rigid-body fit. The reference needs at least as many chains. Only when whole_complex is true. |
| `moving_chain` | string |  |  |  | author chain id in the moving structure (the first chain when empty; _ for a blank id). Only when whole_complex is false. |
| `reference_chain` | string |  |  |  | author chain id in the reference structure (the first chain when empty; _ for a blank id). Only when whole_complex is false. |
| `superpose_by` | `"structure"` · `"structure_any_order"` · `"structure_elements_in_order"` · `"structure_with_hinges"` · `"residue_number"` · `"sequence"` · `"residue_number_and_chain"` · `"residue_number_and_chain_order"` |  | `"structure"` |  | how residues are paired before superposing: found from the structures by TM-align's search in sequence order (the default; MM-align's with whole_complex); found from the structures in any order (US-align -mm 5, fully non-sequential: rearranged or swapped segments), or in any order between helices and strands but in order inside each (-mm 6, semi-non-sequential); or in sequence as rigid fragments joined by hinges, each fragment with its own superposition (-mm 7, flexible: a protein whose domains moved); or given, as residues with the same author residue number (-TMscore 1, a model against its native; 6 inside each chain pair with whole_complex) or as a glocal sequence alignment (-TMscore 5; 7 with whole_complex), then superposed and scored without changing the pairs; or, with whole_complex, every chain read as one body and residues paired by author residue number within the chain of the same id (-TMscore 2) or at the same place in the file (-TMscore 3), with no chain mapping. Values: structure (Structure, in sequence), structure_elements_in_order (Structure, helices and strands kept in order), sequence (Sequence alignment), residue_number_and_chain (Residue number and chain id). |
| `fast` | boolean |  | `false` |  | TM-align -fast: fewer starting points and iterations; quicker, occasionally a lower TM-score. Only when superpose_by is structure or structure_any_order or structure_elements_in_order or structure_with_hinges. Advanced. |
| `hinges` | number |  | `9` | 0–9 | most hinges a flexible alignment may place (US-align -hinge, 0–9): the moving chain is fitted as up to this many plus one rigid fragments; 0 is a rigid alignment. Only when superpose_by is structure_with_hinges. Advanced. |
| `region_search` | boolean |  | `false` |  | US-align -afp: when the flexible alignment's TM-score is under region_pass, cut both chains into rigid regions from aligned fragment pairs (12-residue windows that superpose closely, chained with gap and twist penalties as in FATCAT), align each region pair flexibly on its own, and keep the stitched alignment if it scores higher. Only when superpose_by is structure_with_hinges. Advanced. |
| `region_pass` | number |  | `0.85` | 0–1 | US-align -TMpass: the flexible alignment stands without a region search when its higher TM-score (by either chain) reaches this. Only when region_search is true. Advanced. |
| `share_hinges` | boolean |  | `false` |  | on: the hinges allowance is shared out across the regions, the most strained region (largest internal-distance change) first (US-align -afp with -hinge given); off: each region may take two hinges and the allowance stays at US-align's default 9 (-hinge not given). Only when region_search is true. Advanced. |
| `average_length` | boolean |  | `false` |  | also report the TM-score normalized by the average of the two lengths (TM-align -a T). Advanced. |
| `normalize_length` | number |  |  | ≥ 1 | also report the TM-score normalized by this length, in residues (TM-align -u). Only when superpose_by is structure or residue_number or sequence. Advanced. |
| `scale_d0` | number |  |  | ≥ 0.1 | also report the TM-score with d0 fixed at this distance in Å, and mark pairs closer than it (TM-align -d). Advanced. |
| `circular_permutation` | boolean |  | `false` |  | allow the moving chain to align as a circular permutation, its C-terminal part before its N-terminal part (TM-align -cp); kept only when it beats the native order on aligned length and TM-score. Only when superpose_by is structure. Advanced. |
| `alignment_fasta` | string |  |  |  | a residue correspondence as two aligned FASTA records (moving first, then reference), as TM-align reads with -i or -I. Only when superpose_by is structure. Advanced. |
| `mirror` | boolean |  | `false` |  | align the moving structure's mirror image (US-align -mirror 1: z negated), the test of whether a D-protein matches the L form; read HETATM residues too, since D-amino acids are usually written as HETATM. Advanced. |
| `hetatm` | `"none"` · `"all"` · `"selenomethionine"` |  | `"none"` |  | which HETATM residues are read as part of a chain (US-align -het): none (the default, ATOM records only), every one with a Cα or C3′ atom (D-amino acids and modified residues), or selenomethionine alone. Values: selenomethionine (Selenomethionine only). Advanced. |
| `superposed_pdb` | boolean |  | `false` |  | also return the superposed pair (every chain of both complexes, with whole_complex) as one PDB file (the moving chain carried onto the reference, the B-factor column holding each aligned residue's distance in Å), the file the panel opens in the 3D viewer. Off by default: it is as large as both structures. |
| `alignment_mode` | `"seed"` · `"fixed"` |  | `"seed"` |  | how the given correspondence is used: as one more starting point for the search (-i), or scored exactly as given (-I). Values: seed (Start the search from it), fixed (Score it as given). Only when alignment_fasta is set. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `tmScoreByReference` | number or null |  | TM-score normalized by the reference chain's (or, with whole_complex, the reference complex's) length |
| `tmScoreByMoving` | number or null |  | TM-score normalized by the moving chain's (or complex's) length |
| `rmsd` | number or null |  | RMSD (Å) over the aligned pairs |
| `alignedLength` | number or null |  | aligned residue pairs |
| `alignment` | any |  | the gapped alignment: moving row, match line (':' closer than d0Out, '.' other pairs), reference row |
| `pairs` | any |  | every aligned pair: author residue number and residue of each chain, and their distance after superposition |
| `superposition` | any |  | translation t and rotation u that move the moving chain onto the reference: X = t + u·x (with hinges, the first fragment's; every fragment's is in fragments) |
| `scoringParameters` | string or null |  | which TM-score parameters scored the pair: protein (Cα d0) or nucleic acid (US-align's C3′ d0), by upstream's majority rule |
| `nonSequential` | string or null |  | with superpose_by structure_any_order or structure_elements_in_order: which non-sequential mode ran (full or semi); null for a sequential alignment |
| `fragments` | any |  | with superpose_by structure_with_hinges: each rigid fragment's translation t and rotation u (X = t + u·x) and how many aligned pairs it carries, in order; null otherwise |
| `regionSearch` | any |  | with region_search: the TM-score threshold, the flexible alignment's own higher TM-score, whether the region search ran and whether its stitched alignment won, the region boundaries of each chain (0-based residue positions) and the RMSD cut-off set that produced them; null otherwise |
| `correspondence` | any |  | with superpose_by residue_number, sequence or (whole_complex) residue_number_and_chain(_order): how residues were paired, how many pairs were given (one chain pair, or one body), and (by sequence, one chain pair) the score table the alignment used; null for a structural search |
| `circularPermutation` | any |  | when circular permutation was allowed: whether a permuted order won and, if so, the moving chain's residue (author number) the permuted chain starts at; null when not allowed |
| `chainPairs` | any |  | whole_complex only: each moving chain and the reference chain it was paired with, and the residue pairs it contributes; null for a single-chain run |
| `unassignedChains` | any |  | whole_complex only: chains of each complex left without a partner (they still count in that complex's length); null for a single-chain run |
| `placements` | any |  | place_each_chain only: per moving chain, the reference chain it was placed on, its TM-score by each chain's length, RMSD, aligned and identical pairs, its own translation t and rotation u (X = t + u·x) and its gapped alignment |
| `unplacedChains` | any |  | place_each_chain only: moving chains no reference chain could take, and reference chains the pairing search ran on in part (more than twice the longest moving chain) |
| `superposedPdb` | string or null |  | the superposed pair as one PDB file: the reference chain as deposited and the moving chain moved onto it, each aligned residue's distance (Å) in the B-factor column and 99.99 outside the alignment. Only with `superposed_pdb` |
| `explanation` | any |  | the derivation chain: conclusion, interpretation, caveats earned by this run and machinery, generated from this run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "align_structures",
  "arguments": {
    "moving_structure": "<string>",
    "reference_structure": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### alignment_agreement

**Alignment agreement**: _How well do the reads in this window agree with the reference beneath them?_

Read an alignment window and say how well its reads agree with the reference underneath them, the way the pileup's own bar does: the compared and differing base counts, plus the RefSeq gene models and known dbSNP variants over the same window. The reference is a FASTA in this project or a public UCSC assembly, exactly as the panel offers it. There is no threshold and no verdict: a rate in the tens of percent almost always means the reads were aligned to a different assembly than the one asked for, and when the file declares its own reference length the answer says so as a fact rather than as a judgement.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The reference is the FASTA or UCSC assembly named.

**Does not:**
- No threshold and no verdict; gene models and dbSNP need the network.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `alignment` | string |  |  |  | which BAM or SAM in this project, by name. Unset, it is the project's only alignment, and it refuses rather than guessing when there is more than one. |
| `reference` | string |  |  |  | what to compare against: a FASTA in this project by name, or a UCSC assembly id (`hg38`, `hg19`, `mm39`, the same list the panel's picker fetches). Unset is the panel's own default, No reference, and then only the window and its annotation are reported. |
| `locus` | string |  |  |  | the window, as a locus string (`chrM:3,300-3,460`). Unset, it is the whole of the alignment's first reference: the window the panel opens on. |
| `gene_track` | `"ncbiRefSeqSelect"` · `"ncbiRefSeqCurated"` · `"ncbiRefSeq"` · `"ncbiRefSeqPredicted"` |  | `"ncbiRefSeqSelect"` |  | which NCBI RefSeq set the gene models come from. Only meaningful against a UCSC assembly. The default is one curated transcript per protein-coding gene, which carries no mitochondrial genes at all: RefSeq Curated does. Values: ncbiRefSeqSelect (RefSeq Select and MANE), ncbiRefSeqCurated (RefSeq Curated), ncbiRefSeq (RefSeq All), ncbiRefSeqPredicted (RefSeq Predicted). |
| `variants` | boolean |  | `false` |  | also report the known dbSNP variants in the window. Off by default, as in the panel: it is a third layer over the reads and a dense window can hold thousands. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `conclusion` | string |  | the reading in one sentence, generated from this run: the panel's own words |
| `cautions` | any |  | what this run earned: a reference whose length disagrees with the one the file declares, no-call bases counted as neither, and the window the numbers describe |
| `rate` | number |  | differing aligned bases as a fraction of compared ones, 0 when nothing matched up |
| `compared` | number |  | aligned bases that had a reference base to compare against: the denominator |
| `mismatched` | number |  | of those, how many differ |
| `noCall` | number |  | aligned bases where one side is N: counted as neither, which is where this differs from an aligner's NM |
| `reads` | number |  | reads read for the window |
| `window` | string |  | the window actually measured, as a locus string |
| `genes` | any |  | the RefSeq models overlapping the window: symbol, accession, strand and bounds, as UCSC states them |
| `variants` | any |  | the dbSNP records in the window when asked for: rsID, alleles, class, highest reported frequency and ClinVar significance |
| `pathogenic` | number |  | how many of those ClinVar calls pathogenic |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "alignment_agreement",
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

### alignment_pca

**Alignment PCA**: _How do the rows of this alignment group, on the principal axes of their pairwise similarity or on a PaSiMap embedding of their pairwise alignment scores?_

Embed the rows of an alignment so rows that cluster sit together, by one of Jalview's two methods. `PCA` (principal component analysis): the pairwise similarity of every two rows under PID or a substitution matrix (BLOSUM62, PAM250 for protein; Jalview's DNA matrix for nucleotides), decomposed into eigenvectors, with Jalview's parameters (gap–gap and gap–residue columns counted, a gap never matching); needs 4 rows. `PaSiMap` (pairwise similarity mapping, Su et al. 2022): every pair of rows re-aligned (global, end gaps, gap open 100, extend 5) under a substitution matrix and scored, and the scores embedded in 8 dimensions by cc_analysis; needs 9 rows and a matrix, not PID. Reports each row's coordinate on the leading axes and the first three as a 3-D point. Wire `alignedSequences` from align_sequences.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- PCA: the rows are aligned; similarity is summed column by column under the chosen model.
- PaSiMap: the alignment's gaps are ignored; each pair is re-aligned and scored against its own composition and self-score (Jalview's AlignSeq.scoreAlignment).

**Does not:**
- PCA: the similarity matrix is not centred, so the first axis often tracks overall similarity rather than a split.
- PCA: an eigenvalue near zero makes its coordinates huge and meaningless; the eigenvalues are reported so they can be read.
- PaSiMap: a pair scoring at or below its shuffled expectation has no score, and every row needs 8 scored partners; the work grows with rows squared times length squared.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rows` | object[] | **yes** |  |  | the ALIGNED rows, each {name, aligned}. Wire `alignedSequences` from align_sequences. |
| `embedding` | `"PCA"` · `"PaSiMap"` |  | `"PCA"` |  | the method: PCA (principal components of the column-by-column similarity) or PaSiMap (cc_analysis of pairwise alignment scores, 8 dimensions). |
| `model` | `"PID"` · `"BLOSUM62"` · `"PAM250"` · `"DNA"` |  | `"PID"` |  | the similarity model: PID for any alphabet (PCA only), BLOSUM62 or PAM250 for protein, DNA for nucleotides. Values: PID (Percent identity). |
| `components` | number |  | `3` | 1–10 | how many leading axes to report per row (PaSiMap has 8). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | string |  | the method, the model, the leading eigenvalues and their share of the total |
| `coordinates` | any |  | each row's coordinates on the leading axes, {name, pc: [axis 1, axis 2, …]} |
| `points3d` | any |  | each row on the first three axes (PC1–3, or PaSiMap dimensions 1–3), {name, x, y, z}: what a rotatable 3-D view draws |
| `eigenvalues` | any |  | every eigenvalue, axis 1 first (PaSiMap: its 8, the 2nd onward corrected for missing scores) |
| `similarity` | array or null |  | the pairwise matrix the method embedded, rows in alignment order (PaSiMap: the rounded alignment scores, empty on the diagonal and where a pair has no score) |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "alignment_pca",
  "arguments": {
    "rows": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### alignment_redundancy

**Alignment redundancy**: _Which rows of this alignment are near-copies of a longer row, at what identity?_

Find the rows of an alignment that repeat another: each row's redundancy is its highest percent identity to a row at least as long (ungapped residues), and a row at or above the threshold is redundant, so filtering keeps the longest representative of each near-identical group. Jalview's definition: a gap matches anything and the pair is compared over the shorter row. Wire `alignedSequences` from align_sequences.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The rows are aligned; identity is read column by column.

**Does not:**
- A gap counts as matching anything, so two rows that differ only where one has gaps are 100% identical.
- Of a near-identical pair only the shorter row is charged, so a cluster keeps its longest member.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rows` | object[] | **yes** |  |  | the ALIGNED rows, each {name, aligned}. Wire `alignedSequences` from align_sequences. |
| `threshold` | number |  | `100` | 0–100 | percent identity at or above which a row is redundant. In %. |
| `from` | number |  | `1` | ≥ 1 | first column compared, 1-based inclusive. Advanced. |
| `to` | number |  | `0` | ≥ 0 | last column compared, 1-based inclusive; 0 means the last column. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | string |  | how many rows are redundant at the threshold, and which |
| `redundant` | any |  | the redundant rows, each {name, identity}, most redundant first |
| `kept` | any |  | the names of the rows that survive the filter, in alignment order |
| `rows` | any |  | every row's redundancy, {name, identity}, in alignment order |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "alignment_redundancy",
  "arguments": {
    "rows": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### alignment_window

**Alignment window**: _Which reads, what depth and what pairing does this window of the BAM or SAM hold?_

Read one window of a BAM or SAM in this project: its reads, the depth across it, and what the pairs say about the library; the same window, filters and record cap the pileup draws. Wire `reads` into an alignment or a screen the way the pane's own hand-offs do.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The filters and record cap given.

**Does not:**
- Capped at the record limit; reads beyond it are counted, not returned.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `alignment` | string |  |  |  | which BAM or SAM in this project, by name. Unset, it is the project's only alignment, and it refuses rather than guessing when there is more than one. |
| `locus` | string |  |  |  | the window, as a locus string (`ctgA:1-50,001`). Unset, it is the whole of the alignment's first reference: the window the panel opens on. |
| `min_mapq` | number |  | `0` | 0–255 | hide reads below this mapping quality, as the pane’s Filter reads operation does. The reads are still counted: `hidden` says how many this removed. |
| `hide_secondary` | boolean |  | `false` |  | drop secondary alignments (FLAG 0x100). |
| `hide_supplementary` | boolean |  | `false` |  | drop supplementary alignments (FLAG 0x800). |
| `hide_duplicates` | boolean |  | `false` |  | drop reads marked as PCR or optical duplicates (FLAG 0x400). |
| `min_site_percent` | number |  | `20` | 1–100 | how much of a position’s base quality must disagree with the reference for `sites` to list it, in percent (igv.js colors its coverage track from 20). |
| `min_site_reads` | number |  | `2` | 1–1000 | how many reads must carry the same change for `sites` to list it. |
| `max_reads` | number |  | `3000` | 1–20000 | the record cap. More reads than this overlap the window and the result is an even sample of them, with `sampled` saying so: the pane’s own cap is the default. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `reads` | any |  | the reads in the window after filters: name, reference, 1-based start and end, strand, MAPQ, CIGAR, TLEN and sequence; the shape an alignment or a screen takes |
| `read_count` | number |  | how many reads that is |
| `hidden` | number |  | reads in the window the filters removed: 0 with an active filter is a real answer |
| `sampled` | boolean |  | more reads overlap the window than the cap allows, so `reads` is an even sample rather than all of them |
| `window` | string |  | the window actually read, as a locus string |
| `depth_mean` | number |  | mean depth across the window’s coverage bins, over every read the filters keep, sampled or not |
| `depth_max` | number |  | the deepest bin |
| `coverage` | any |  | the depth profile as bins across the window, in order |
| `sites` | any |  | each position where the reads disagree with the reference: 1-based position, reference, change (a base, `del` or `ins`), length, reads carrying it and how many of those are forward, depth, fraction, and the count of A, C, G, T and N. Counts of what the reads show, not variant calls. The reference base comes from the reads’ MD tags; null on a window over 500,000 bp |
| `depthPlot` | object or null |  | the coverage track as the pileup draws it: each bin's lowest, mean and highest per-base depth over every read the filters keep, so a dropout narrower than a bin still shows in the minimum |
| `depthPlot.x` | number[] |  |  |
| `depthPlot.series` | object[] |  |  |
| `depthPlot.series[].name` | string |  |  |
| `depthPlot.series[].y` | (number or null)[] |  |  |
| `depthPlot.xLabel` | string |  |  |
| `depthPlot.yLabel` | string |  |  |
| `depthPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `depthPlot.title` | string |  |  |
| `depthPlot.rules` | object[] |  |  |
| `depthPlot.rules[].y` | number |  |  |
| `depthPlot.rules[].label` | string |  |  |
| `depthPlot.xScale` | `"linear"` · `"log"` |  |  |
| `depthPlot.xRules` | object[] |  |  |
| `depthPlot.xRules[].x` | number |  |  |
| `depthPlot.xRules[].label` | string |  |  |
| `depthPlot.xRules[].name` | string |  |  |
| `depthPlot.points` | object[] |  |  |
| `depthPlot.points[].name` | string |  |  |
| `depthPlot.points[].x` | number[] |  |  |
| `depthPlot.points[].y` | number[] |  |  |
| `depthPlot.points[].excluded` | boolean[] |  |  |
| `depthPlot.points[].flagged` | boolean[] |  |  |
| `depthPlot.points[].low` | (number or null)[] |  |  |
| `depthPlot.points[].high` | (number or null)[] |  |  |
| `depthPlot.points[].places` | string[] |  |  |
| `depthPlot.bands` | object[] |  |  |
| `depthPlot.bands[].name` | string |  |  |
| `depthPlot.bands[].low` | (number or null)[] |  |  |
| `depthPlot.bands[].high` | (number or null)[] |  |  |
| `insert_size` | any |  | the \|TLEN\| band this library’s own proper pairs define: `min`, `max` and whether it was MEASURED here or is the untuned fallback, which is what decides whether an insert is abnormal |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "alignment_window",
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

### build_blast_hit_tree

**Build BLAST hit tree**: _How do this search's hits relate to each other and to the query?_

Build a distance tree of a BLAST search's own hits, from the alignments the search already reported: the hits are projected onto the query as one anchored alignment, subjects covering too little of it are dropped by name, and the tree is built with the phylogenetics engine's methods and nucleotide models. Use it to see whether the subjects that matched fall into groups, without first exporting them and aligning them somewhere else. Emits Newick, so it wires straight into the tree viewer.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The HSPs are the alignment: hits are projected onto the query, never re-aligned.
- A subject covering less of the axis than the floor is dropped, and named.

**Does not:**
- Nucleotide programs only: every distance model in the engine is a nucleotide model.
- A projection onto one query is not a multiple alignment: for that, align the hits.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `hits` | object[] |  |  |  | the subjects to group · wire a BLAST node's `hits` output here. Each hit's own HSPs are the alignment the distances are measured over. |
| `program` | `"blastn"` · `"megablast"` · `"dc-megablast"` · `"blastp"` · `"blastx"` · `"tblastn"` · `"tblastx"` |  | `"blastn"` |  | the program that produced those hits, as the search reported it (`provenance.program`). Only the nucleotide programs can be grouped: every distance model in the phylogenetics engine is a nucleotide model, so blastp and the translated programs are refused with that reason rather than measured on protein. |
| `query_length` | number |  | `0` | ≥ 0 | the query's length in bases, as the search reported it (`provenance.queryLength`): the axis the hits are anchored to. |
| `min_column_share` | number |  | `0.5` | 0–1 | drop a subject that aligns to less than this share of the anchored axis. A hit covering a tenth of the query is a real hit and a misleading tip: its distance to everything else is mostly gaps. |
| `include_query` | boolean |  | `true` |  | put the query itself in the tree, reconstructed from the HSPs' own aligned query rows. It is the usual way to read one: the query is where you are standing. |
| `method` | `"nj"` · `"bionj"` · `"fastme-bal"` · `"fastme-ols"` · `"upgma"` · `"wpgma"` · `"parsimony"` · `"ml"` · `"bayesian"` |  | `"nj"` |  | the tree-building method. Values: nj (Neighbor-Joining), fastme-bal (FastME (balanced)), parsimony (Maximum Parsimony), ml (Maximum Likelihood), bayesian (Bayesian (MCMC)). |
| `model` | `"raw"` · `"N"` · `"TS"` · `"TV"` · `"JC69"` · `"K80"` · `"F81"` · `"K81"` · `"F84"` · `"T92"` · `"TN93"` · `"logdet"` · `"indel"` · `"indelblock"` |  | `"K80"` |  | the nucleotide substitution model the distances are measured under. |
| `bootstrap` | number |  | `0` | 0–1000 | bootstrap replicates for the branch supports. 0 builds the tree alone, which is what a first look wants. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `reading` | string |  | one paragraph, written from this run: what the tree holds, what it stands on and what was left out |
| `newick` | string |  | the tree, in Newick · wire it into the tree viewer |
| `tips` | number |  | how many subjects are in the tree, the query included where it was kept |
| `dropped` | any |  | the subjects left out for covering too little of the axis, each with how many columns it did cover: a finding, not a silence |
| `report` | any |  | the whole readout, including the method and model the tree stands on |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_blast_hit_tree",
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

### build_tree

**Build tree**: _What phylogeny do these aligned sequences support, under a distance, parsimony, maximum-likelihood or Bayesian method, with branch support?_

Build a phylogenetic tree from aligned nucleotide or protein sequences: distance methods (NJ, BIONJ, FastME, UPGMA/WPGMA), parsimony, maximum likelihood, or Bayesian MCMC under a strict clock and coalescent prior, with branch support from a bootstrap, aLRT or aBayes, or, for the Bayesian method, clade posterior probabilities. Wire it downstream of align_sequences.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- The alignment is correct; the substitution model and rate heterogeneity are as chosen.
- Bayesian runs assume a strict clock and the coalescent prior stated.

**Does not:**
- A tree is an estimate: support values say how well the data pin each clade, and a bootstrap is not a probability of truth.
- Heuristic topology search: a better tree may exist.

**Validated:** against the reference implementation by 9 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] |  |  |  | aligned sequences · wire align_sequences' rows here, or name library documents. |
| `include_subject` | boolean |  | `false` |  | also include the node's subject. |
| `method` | `"nj"` · `"bionj"` · `"fastme-bal"` · `"fastme-ols"` · `"upgma"` · `"wpgma"` · `"parsimony"` · `"ml"` · `"bayesian"` |  | `"nj"` |  | tree-building method; distance methods are fast, ML is the slowest and best-justified. Values: nj (Neighbor-Joining), fastme-bal (FastME (balanced)), parsimony (Maximum Parsimony), ml (Maximum Likelihood), bayesian (Bayesian (MCMC)). |
| `model` | `"raw"` · `"N"` · `"TS"` · `"TV"` · `"JC69"` · `"K80"` · `"F81"` · `"K81"` · `"F84"` · `"T92"` · `"TN93"` · `"logdet"` · `"indel"` · `"indelblock"` |  | `"K80"` |  | distance/substitution model (ape's names). K80 is the engine's default; very divergent sequences need raw or JC69. |
| `sequence_type` | `"auto"` · `"DNA"` · `"AA"` |  | `"auto"` |  | the alphabet: `auto` reads it (a clear share of amino-acid letters that are not IUPAC nucleotides makes it protein), or force `DNA` or `AA`. Protein trees take `protein_model` instead of `model` for distances and ML, and the Bayesian method is nucleotide-only. Values: DNA (Nucleotide), AA (Protein). |
| `protein_model` | `"JC69"` · `"WAG"` · `"JTT"` · `"LG"` · `"Dayhoff"` · `"cpREV"` · `"mtmam"` · `"mtArt"` · `"MtZoa"` · `"mtREV24"` · `"VT"` · `"RtREV"` · `"HIVw"` · `"HIVb"` · `"FLU"` · `"Blosum62"` · `"Dayhoff_DCMut"` · `"JTT_DCMut"` · `"Q.pfam"` · `"Q.LG"` · `"Q.bird"` · `"Q.mammal"` · `"Q.insect"` · `"Q.plant"` · `"Q.yeast"` |  | `"LG"` |  | empirical amino-acid substitution model for protein distances (phangorn's dist.ml) and protein ML: LG (Le & Gascuel 2008) is the usual default; WAG, JTT and the rest are named by their papers; JC69 is the equal-rates Poisson model. Used only when the sequences are protein. Only when sequence_type is not DNA. |
| `protein_frequencies` | `"model"` · `"empirical"` |  | `"model"` |  | equilibrium amino-acid frequencies: the model's own, or the alignment's (`empirical`, the +F of LG+F). Used only when the sequences are protein. Values: model (Model's own), empirical (From the alignment (+F)). Only when sequence_type is not DNA. Advanced. |
| `protein_mixture` | `"none"` · `"C10"` · `"C20"` · `"C30"` · `"C40"` · `"C50"` · `"C60"` |  | `"none"` |  | a CAT-Ck profile mixture for protein ML (Le, Gascuel & Lartillot 2008): the protein model's exchangeabilities under C10 … C60 site classes, each with its own residue profile, as IQ-TREE's LG+C20. Not with +F, which a mixture replaces. Memory grows with the class count, so a large alignment is refused up front naming the largest mixture that fits. Values: none (None (one matrix)), C10 (C10 (10 classes)), C20 (C20 (20 classes)), C30 (C30 (30 classes)), C40 (C40 (40 classes)), C50 (C50 (50 classes)), C60 (C60 (60 classes)). Only when sequence_type is not DNA. Advanced. |
| `protein_distance_gamma_categories` | number |  | `1` | 1–16 | discrete-Γ categories for protein DISTANCES (phangorn's dist.ml `k`); 1 is no rate correction, 4 is the usual choice. Without it a protein distance assumes every site evolves at the same rate, which shortens the long distances. Used only when the sequences are protein. Only when sequence_type is not DNA. Advanced. |
| `protein_distance_shape` | number |  | `1` | ≥ 0.02 | α of the discrete-Γ distribution over site rates for protein DISTANCES: lower means more rate variation between sites. Inert while `protein_distance_gamma_categories` is 1, because one category has no spread. Only when sequence_type is not DNA. Advanced. |
| `pairwise_deletion` | boolean |  | `false` |  | exclude a gapped site only from the pairs it is missing in, rather than from every pair. ape's default is off (complete deletion), which keeps distances mutually comparable but discards a column if ANY sequence has a gap there: turn this on for gappy alignments. |
| `gamma` | number |  | `0` | 0–10 | gamma shape for among-site rate variation in the DISTANCE correction; 0 disables. Not the ML +Γ, which is `ml_gamma_categories`. Advanced. |
| `support_method` | `"bootstrap"` · `"alrt"` · `"abayes"` · `"shalrt"` |  | `"bootstrap"` |  | which branch support to attach. `bootstrap` resamples alignment columns and rebuilds the tree per replicate (uses `bootstrap`/`bootstrap_seed`). The three branch tests re-infer nothing: they score each internal branch against its two nearest-neighbour rearrangements under the ML model, three likelihood evaluations per branch instead of N whole re-inferences. `alrt` is the parametric test of Anisimova & Gascuel (2006), read against a mixture-of-chi-squares null, and it saturates at 99.985%. `abayes` is the Bayesian support of Anisimova et al. (2011). `shalrt` is the Shimodaira-Hasegawa-corrected variant (PhyML `-b -4`): the same three fits, but the gap is read against a null built by RELL-resampling their per-site log-likelihoods `sh_replicates` times from `bootstrap_seed`; slower than the other two, does not saturate, and usually more conservative. All three use `ml_model`/`ml_gamma_categories`/`ml_shape`/`ml_invariant` for the model, whichever `method` built the tree. |
| `bootstrap` | number |  | `100` | 0–1000 | bootstrap replicates; 0 disables. Each replicate rebuilds the whole tree, so cost scales with it: 100 is the conventional minimum for a published tree and is the panel's default. Only when support_method is bootstrap. |
| `bootstrap_measure` | `"fbp"` · `"tbe"` |  | `"fbp"` |  | which bootstrap statistic to report. `fbp` is Felsenstein's proportion: the share of replicates that carry this exact branch: a yes/no question per replicate, so one taxon landing elsewhere makes the answer no, which is why a well-supported clade can read near zero on a large tree. `tbe` is the transfer bootstrap expectation (Lemoine et al. 2018, Nature 556:452-456): 1 minus the average number of taxa that would have to move to turn a replicate's nearest branch into this one, over the branch's depth. TBE reads higher than FBP on the same replicates and the two are NOT interchangeable, so say which one a number is. Both read the SAME replicates, so `tbe` costs no extra inference. Only when support_method is bootstrap. |
| `bootstrap_seed` | number |  | `1` | ≥ 0 | seed for whichever resampling this run does: the bootstrap's replicates, or SH-aLRT's. The same seed always reproduces the same support values. Only when support_method is bootstrap or shalrt. Advanced. |
| `sh_replicates` | number |  | `10000` | 1–1000000 | RELL replicates behind `shalrt` · resamples the three fits' per-site log-likelihoods, not the alignment, so a replicate costs microseconds rather than a whole re-inference. PhyML uses 10,000. Ignored unless `support_method` is `shalrt`. Only when support_method is shalrt. Advanced. |
| `parsimony_rearrangement` | `"nni"` · `"spr"` · `"tbr"` |  | `"nni"` |  | parsimony topology search: `nni` hill-climbs by nearest-neighbour interchange, `spr` adds prune-and-regraft when NNI stalls (phangorn's own default), `tbr` adds bisect-and-reconnect when SPR stalls. Nested, not alternatives: each runs the cheaper moves first, because every NNI move is an SPR move and every SPR move is a TBR move. `tbr` searches the largest neighbourhood this tool offers (1,950 distinct topologies against SPR's 814 on an 18-taxon tree) and rescores each candidate whole, where SPR scores incrementally, so it is markedly the slowest. Values: nni (Nearest-neighbour interchange), spr (Subtree prune-and-regraft), tbr (Tree bisection and reconnection). Only when method is parsimony. Advanced. |
| `fastme_nni` | boolean |  | `true` |  | FastME refinement by nearest-neighbour interchange (ape's `nni = TRUE`). Only when method is fastme-bal or fastme-ols. Advanced. |
| `fastme_spr` | boolean |  | `true` |  | FastME balanced refinement by subtree prune-and-regraft (ape's `spr = TRUE`). Only when method is fastme-bal. Advanced. |
| `ml_model` | `"JC69"` · `"F81"` · `"K80"` · `"HKY"` · `"TN93"` · `"GTR"` |  | `"GTR"` |  | ML substitution model. Only when method is ml, or when support_method is not bootstrap. Advanced. |
| `ml_gamma_categories` | number |  | `1` | 1–8 | discrete-Γ rate categories for the rate heterogeneity across sites; 1 disables it. Only when method is ml, or when support_method is not bootstrap. Advanced. |
| `ml_shape` | number |  | `1` | ≥ 0.02 | α of the discrete-Γ distribution over site rates: lower means more rate variation between sites. The starting value when the shape is estimated, and the fixed value when it is not. Inert while `ml_gamma_categories` is 1, because one category has no spread. Only when method is ml, or when support_method is not bootstrap. Advanced. |
| `ml_invariant` | number |  | `0` | 0–0.99 | proportion of sites that never change; 0 disables. The starting value when it is estimated. Only when method is ml, or when support_method is not bootstrap. Advanced. |
| `ml_optimise_topology` | boolean |  | `true` |  | let the ML search move the topology. With this off the result is the Neighbor-Joining topology with ML branch lengths, and the engine says so in a warning. Only when method is ml. Advanced. |
| `ml_rearrangement` | `"nni"` · `"spr"` · `"tbr"` |  | `"nni"` |  | topology search moves for the ML fit. `nni` moves one subtree past its neighbour and stops at the first topology no single move improves, which is a local optimum. `spr` runs that first and then sweeps prune-and-regraft, which reaches trees NNI cannot: at a quadratic number of rearrangements per sweep rather than a linear one. `tbr` runs both and then sweeps tree bisection and reconnection, which cuts a branch and rejoins the two halves by any pair of their branches: the largest neighbourhood here, measured at 1,950 distinct topologies against SPR's 814 on an 18-taxon tree, so roughly 2.4x an SPR sweep. Ignored unless `method` is `ml` and `ml_optimise_topology` is on. Values: spr (NNI, then SPR), tbr (NNI, then SPR, then TBR). Only when method is ml. Advanced. |
| `ml_optimise_rates` | boolean |  | `true` |  | fit the substitution rates rather than holding the model's own. Only when method is ml. Advanced. |
| `ml_optimise_base_frequencies` | boolean |  | `true` |  | fit base frequencies rather than holding them equal. Only when method is ml. Advanced. |
| `ml_optimise_shape` | boolean |  | `false` |  | fit the discrete-Γ shape rather than holding `ml_shape`. Costs a degree of freedom in AIC/BIC, and does nothing while `ml_gamma_categories` is 1. Only when method is ml. Advanced. |
| `ml_optimise_invariant` | boolean |  | `false` |  | fit the proportion of invariant sites rather than holding `ml_invariant`. Costs a degree of freedom in AIC/BIC. Only when method is ml. Advanced. |
| `bayesian_model` | `"JC69"` · `"F81"` · `"K80"` · `"HKY"` |  | `"JC69"` |  | substitution model for the Bayesian chain, its parameters held fixed for the run: base frequencies are the alignment's own for F81/HKY, and kappa is `bayesian_kappa` for K80/HKY. Only when method is bayesian. |
| `bayesian_kappa` | number |  | `2` | ≥ 0.01 | transition/transversion ratio for K80/HKY, held fixed. Only when method is bayesian. |
| `bayesian_iterations` | number |  | `20000` | ≥ 1000 | Metropolis-Hastings proposals. Each rescores the alignment, so time grows with iterations x taxa x site patterns. Only when method is bayesian. |
| `bayesian_burn_in` | number |  | `5000` | ≥ 0 | iterations discarded from the start. Only when method is bayesian. |
| `bayesian_sample_frequency` | number |  | `100` | ≥ 1 | keep one tree every this many iterations after burn-in. Only when method is bayesian. Advanced. |
| `bayesian_gamma_categories` | number |  | `1` | 1–16 | discrete-Gamma categories for among-site rate variation (+G, each category its bin mean); 1 is equal rates. Only when method is bayesian. |
| `bayesian_shape` | number |  | `1` | ≥ 0.01 | Gamma shape (alpha) for +G, held fixed for the run; smaller means more rate variation among sites. Only when method is bayesian. |
| `bayesian_sample_shape` | boolean |  | `false` |  | sample the Gamma shape under MrBayes' Exponential(1) prior instead of holding it at bayesian_shape (which becomes the start); needs bayesian_gamma_categories > 1. Only when method is bayesian. |
| `bayesian_sample_kappa` | boolean |  | `false` |  | sample kappa (K80/HKY) under MrBayes' Beta(1,1) prior on kappa/(1+kappa), starting from bayesian_kappa. Only when method is bayesian. |
| `bayesian_sample_frequencies` | boolean |  | `false` |  | sample the base frequencies (F81/HKY) under a flat Dirichlet, starting from the alignment's own. Only when method is bayesian. |
| `bayesian_clock` | `"strict"` · `"ucln"` · `"none"` |  | `"strict"` |  | clock model: strict (one rate on every branch), ucln, the uncorrelated lognormal relaxed clock (each branch its own rate, mean 1, log-scale sd sampled under Exponential(mean 1/3), as BEAST's UCRelaxedClockModel), or none: an unrooted tree with free branch lengths under an Exponential prior and no coalescent (MrBayes' unconstrained model). Only when method is bayesian. |
| `bayesian_clock_sd` | number |  | `0.1` | ≥ 0.001 | where the relaxed clock's sigma (log-scale sd of branch rates) starts; always sampled. Only when bayesian_clock is ucln. Advanced. |
| `bayesian_brlen_rate` | number |  | `10` | ≥ 0.01 | with no clock: rate of the Exponential prior on each branch length (MrBayes brlenspr=unconstrained:exp(rate)); 10 means a prior mean of 0.1 substitutions per site. Only when bayesian_clock is none. Advanced. |
| `bayesian_chains` | number |  | `1` | 1–8 | Metropolis-coupled chains per run (MrBayes nchains; its default is 4): the extra chains sample a flattened posterior and swap states with the cold one, so a run can cross valleys a single chain cannot. Each chain costs a full chain's time. Only when method is bayesian. |
| `bayesian_temp` | number |  | `0.1` | ≥ 0.001 | heating increment (MrBayes temp): chain j samples the posterior raised to 1/(1 + temp*j). Only when method is bayesian. Advanced. |
| `bayesian_runs` | number |  | `1` | 1–8 | independent runs (MrBayes nruns), seeded seed, seed+1, ...; 2 or more pools their samples and reports the average standard deviation of split frequencies and the PSRF. Only when method is bayesian. |
| `bayesian_min_part_freq` | number |  | `0.1` | 0–1 | a clade enters the split-frequency deviation only if some run sampled it at least this share of the time (MrBayes minpartfreq). Only when method is bayesian. Advanced. |
| `bayesian_seed` | number |  | `1` | ≥ 0 | seed of the chain; the same seed and settings reproduce the same samples. Only when method is bayesian. Advanced. |
| `bayesian_theta_prior_mean` | number |  | `0.036` | ≥ 0.0001 | mean of the Gamma prior on theta = 4N mu, in substitutions per site. Only when method is bayesian. Advanced. |
| `bayesian_theta_shape` | number |  | `2` | ≥ 0.1 | shape of the Gamma prior on theta. Only when method is bayesian. Advanced. |
| `bayesian_theta_start` | number |  | `0.02` | ≥ 0.0001 | starting theta of the chain (not a prior). Only when method is bayesian. Advanced. |
| `midpoint_root` | boolean |  | `false` |  | root the result at its midpoint: a drawing convention, not evidence about where the true root is. Advanced. |
| `ladderize` | boolean |  | `true` |  | order each node's children by clade size, so the drawing reads as a ladder. Changes the Newick's child order and nothing about the topology. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `newick` | string |  | the tree in Newick format |
| `tipCount` | number |  | number of tips (leaves) |
| `statistics` | any |  | tree statistics: tips, height, total length, diameter, the branch-length distribution, Colless/Sackin imbalance, cherries, treeness, the Pybus-Harvey gamma with its two-tailed P, and the ultrametricity readouts gamma depends on (`isUltrametric`, `rootToTipSpread`, `clockDeviationInBranches`) |
| `gamma` | number or null |  | the Pybus-Harvey gamma statistic: negative if branching clusters toward the root (an early burst), positive if toward the tips. A standard normal deviate under the constant-rate null: read it with `gammaP`, and only if `clockDeviationInBranches` is below 1 |
| `gammaP` | number or null |  | two-tailed P for `gamma` against the constant-rate (pure-birth) null |
| `clockDeviationInBranches` | number or null |  | how far from clock-like the tree is, in MEAN BRANCH LENGTHS. `gamma` and any lineages-through-time reading assume an ultrametric tree; below 1 the raggedness cannot reorder a branching event, above it the statistic is partly rate variation and is not a diversification result |
| `distanceMatrix` | any |  | the pairwise distance matrix the tree was built from |
| `distanceMap` | object or null |  | that distance matrix as a heatmap |
| `distanceMap.rows` | string[] |  |  |
| `distanceMap.cols` | string[] |  |  |
| `distanceMap.values` | ((number or null)[])[] |  |  |
| `distanceMap.label` | string |  |  |
| `distanceMap.title` | string |  |  |
| `transfer` | any |  | under `support_method: bootstrap` with `bootstrap_measure: tbe`: per branch, its clade (the smaller side), its depth, the mean transfer distance over the replicates and the support on 0..1. Absent under `fbp`, which puts its values on the tree and nowhere else |
| `branchSupport` | any |  | under `alrt`/`abayes`: the measure, the model, the tree's log-likelihood, and per branch its clade, the two alternative log-likelihoods, the statistic and the support (a fraction, not a percentage). Absent under `bootstrap` |
| `bayesian` | any |  | under `method: bayesian`: the chain (iterations, burn-in, samples, seed, acceptance per operator), the fixed model, the priors, mean / 95% HPD / ESS of log L, theta and root height, every clade's posterior probability (0..1), the commonest topologies and the highest-posterior state. Absent under every other method |
| `warnings` | any |  | what the method had to say about the data |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_tree",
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

### compare_trees

**Compare trees**: _How far apart are these trees over the same taxa, and what topology do they share?_

Compare trees over the same taxa: the Robinson-Foulds distance between two of them, and the consensus of any number. Two methods disagreeing is a result about the data, so the distance and the shared topology are reported together.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The trees cover the same taxon set.

**Does not:**
- Robinson-Foulds counts clade differences; it does not weigh them by branch length or support.
- Two methods disagreeing is a result about the data, so the distance and the consensus are reported together.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `trees` | string[] | **yes** |  |  | two or more trees in Newick (NEXUS, PhyloXML and NeXML pastes are sniffed too): wire `newick` outputs here. |
| `mode` | `"majority"` · `"strict"` |  | `"majority"` |  | how strict the consensus is: strict keeps only clades in EVERY tree; majority keeps those above the cutoff. Values: majority (Majority-rule). |
| `cutoff` | number |  | `0.5` | 0.5–1 | the fraction of trees a clade must appear in for a majority consensus. Only when mode is majority. |
| `sharedTaxaOnly` | boolean |  | `false` |  | prune every tree to the taxa they ALL share before comparing, instead of refusing a mismatch. The numbers then describe the pruned trees, and pruning can only remove or merge splits, so the distance is a lower bound on the disagreement between the trees as given. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `consensus` | string |  | the consensus tree, in Newick |
| `rf` | number |  | Robinson-Foulds distance between the first two trees (absent for one tree) |
| `normalized` | number |  | the same distance as a fraction of its maximum, 0 = identical topology, 1 = share nothing |
| `distances` | any |  | every distance the comparison computes, not just RF |
| `treeCount` | number |  | how many trees went into the consensus |
| `comparedTaxa` | number |  | how many taxa the distances were computed over: under `sharedTaxaOnly` this is the shared set, which is smaller than either tree |
| `prunedTaxa` | any |  | under `sharedTaxaOnly`: the labels dropped from each tree, so a comparison over a smaller set can never be read as one over the whole |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_trees",
  "arguments": {
    "trees": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### discover_gene_tree_discordance

**Discover gene tree discordance**: _Which genes' own alignments reject the species tree (Shimodaira-Hasegawa test against its nearest-neighbour rearrangements)?_

Find the genes whose own alignment rejects the species tree. Each named alignment file is one gene, its records the taxa, named as the species tree's tips. For every gene the species tree and each of its nearest-neighbour rearrangements (two per internal branch) is fitted by maximum likelihood under GTR + Γ (rates, base frequencies and shape fitted on the species tree, branch lengths refitted on each rearrangement), and the Shimodaira–Hasegawa test asks whether the species tree is significantly worse than the best of them; the false discovery rate is controlled across genes. A rejection says the gene fits another tree better: incomplete lineage sorting does that to a share of genes among closely spaced species, and so do hidden paralogy, alignment error and transfer, so it is a gene to read, never a call of any one of them. Also reports which genes' best tree is not the species tree, rejected or not, and which alternative trees they choose. Graded against phangorn's pml, optim.pml and SH.test on 122 great-ape genes. About a second of fitting per gene in a browser.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- GTR + Γ fits each gene well enough for likelihoods to compare trees.
- Tips are named as the species tree's tips.

**Does not:**
- A rejection says another tree fits better; incomplete lineage sorting, hidden paralogy, alignment error and transfer all do that, so it is a gene to read, never a call of one of them.
- Only nearest-neighbour rearrangements of the species tree are tested.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `alignments` | string[] | **yes** |  |  | the gene alignments: library file names, each an aligned multi-FASTA with one record per taxon, the record names being the species tree's tips. |
| `species_tree` | string | **yes** |  |  | the species tree in Newick, tips named as the alignments' records. Rooted or not; it is tested unrooted. |
| `alpha` | number |  | `0.05` | 0.0001–0.5 | false discovery rate at which a gene counts as rejecting the species tree. |
| `correction` | `"BH"` · `"BY"` |  | `"BH"` |  | Benjamini–Hochberg (independent or positively dependent tests) or Benjamini–Yekutieli (any dependence; less power). Values: BH (Benjamini–Hochberg), BY (Benjamini–Yekutieli). |
| `replicates` | number |  | `1000` | 100–100000 | RELL bootstrap replicates of the SH test. The smallest nonzero p is 1 / replicates; a p of 0 means no replicate reached the observed difference, which evidence reads as 1 / (replicates + 1). |
| `sh_form` | `"published"` · `"phangorn"` |  | `"published"` |  | how each replicate is measured: from its best tree, as Shimodaira and Hasegawa (1999) and Goldman et al. (2000) define the test, or from its worst, as phangorn's SH.test computes it. They agree when the replicates are symmetric. Values: published (Published (from the best tree)), phangorn (phangorn (from the worst tree)). Advanced. |
| `gamma_categories` | number |  | `4` | 1–8 | discrete Gamma rate categories; 1 fits no rate variation among sites. Advanced. |
| `seed` | number |  | `1` | ≥ 0 | seed for the bootstrap. Each gene draws from seed + its own index, so a gene's p does not depend on the rest of the corpus. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `rejected` | number |  | genes whose alignment rejects the species tree at the chosen false discovery rate |
| `discordant` | number |  | genes whose best tree is not the species tree, rejected or not |
| `genes` | any |  | every gene: sites, each candidate tree's log-likelihood and SH p, the species tree's p and q |
| `alternatives` | any |  | each alternative tree some gene prefers, with how many prefer it and how many of those reject the species tree |
| `sweep` | any |  | the full result |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "discover_gene_tree_discordance",
  "arguments": {
    "alignments": [],
    "species_tree": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### discover_tree_incongruence

**Discover tree incongruence**: _Do some loci of a multi-locus alignment have a different history from the rest (incongruence length difference test)?_

Ask whether some loci of a multi-locus alignment have a different history from the rest, by the incongruence length difference test (Farris et al. 1994). Each locus is one aligned FASTA file (or a set of wired alignment rows) over the same taxa, named alike in every file. D is the extra parsimony steps one shared tree costs over each locus's own tree; the null deals the same columns into parts of the same sizes at random. One global test over every locus, and one per locus against all the others combined, with the false discovery rate controlled across loci. A locus that recombined or was transferred costs steps when forced onto the others' tree, but so does a locus evolving at a different rate (Darlu & Lecointre 2002), so a call is a candidate for a tree comparison, never a recombination call. Lengths are NNI parsimony searches from each alignment's own neighbour-joining tree. Cost: a run is 1 + k + k·n + k·(1 + 2n) searches for k loci and n permutations, and a search grows fast with taxa: the default 99 permutations over seven Neisseria MLST loci took 23 s on 12 strains, 48 s on 16 and 122 s on 20, and one search of the 62-strain concatenation takes about 8 s, so 62 strains is hours. Each file is one locus; records wired with no file are grouped by the part of their name before ` · `.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- Every alignment covers the same taxa, named alike.
- Parsimony tree lengths from NNI searches stand for the best trees.

**Does not:**
- A locus evolving at a different rate also fails the test, so a call is a candidate for a tree comparison, never a recombination call.
- Cost grows fast with taxa: tens of strains are minutes, sixty are hours.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `loci` | string[] | **yes** |  |  | the loci: one aligned FASTA file per locus (its records are the taxa), or library document names. Every file must name the same taxa. |
| `permutations` | number |  | `99` | 9–999 | random deals of the columns per test. The smallest p is 1 / (permutations + 1), which bounds how small a corrected q can get. |
| `alpha` | number |  | `0.05` | 0.0001–0.5 | false discovery rate at which a locus is called. |
| `correction` | `"BH"` · `"BY"` |  | `"BH"` |  | Benjamini–Hochberg (independent or positively dependent tests) or Benjamini–Yekutieli (any dependence; less power). Values: BH (Benjamini–Hochberg), BY (Benjamini–Yekutieli). |
| `seed` | number |  | `1` | ≥ 0 | seed for the column deals. Each permutation draws from its own stream, so one can be re-run alone. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `loci` | any |  | per locus: its length, the rest's, D, the permutations' mean D, p, q and whether it is called |
| `called` | any |  | the loci called at q ≤ alpha |
| `global` | any |  | the test over every locus at once: D, its null, p |
| `nullModel` | string |  | the null and the search, stated with every run |
| `result` | any |  | the full result |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "discover_tree_incongruence",
  "arguments": {
    "loci": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### dot_plot

**Dot plot**: _Where does this sequence resemble itself or another, as a dot plot of repeats, inversions and shared regions?_

Self-similarity or pairwise comparison of the subject as a dot plot: repeats, inversions and shared regions. Three real engines: exact k-mer (FlexiDot/dottup), windowed identity (seqinr) and windowed substitution-matrix scoring (EMBOSS dotmatcher), which answer different questions.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The engine chosen matches the question: exact k-mers, windowed identity, or windowed matrix score.

**Does not:**
- The three engines answer different questions and their scores are not comparable.
- A dot plot shows similarity; it does not call homology.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `other` | string |  |  |  | the sequence to compare against: wire a record or name a library document; leave unset for self-vs-self. |
| `engine` | `"word"` · `"window"` · `"matrix"` |  | `"word"` |  | exact k-mer (blind to diverged repeats) · windowed identity · matrix-scored windows (the only one that grades a substitution). Values: word (Exact k-mer (dottup)), window (Windowed identity (seqinr)), matrix (Substitution matrix (dotmatcher)). |
| `word_size` | number |  |  | 3–200 | k for the k-mer engine, or the window length for the other two. In bp. |
| `reverse_complement` | boolean |  | `true` |  | also plot matches against the reverse complement (k-mer engine). Only when engine is word. |
| `best_path_only` | boolean |  | `false` |  | reduce forward segments to a non-overlapping best path (EMBOSS dotpath). Only when engine is word. Advanced. |
| `threshold` | number |  | `23` | 0–200 | score a window must reach (EMBOSS default 23). Only when engine is matrix. Advanced. |
| `nucleotide` | boolean |  | `true` |  | nucleotide rather than protein. Advanced. |
| `step` | number |  | `1` | 1–100 | residues between window starts (seqinr `wstep`). 1 compares every position. Only when engine is window. Advanced. |
| `min_matches` | number |  | `1` | 1–200 | positions inside the window that must agree for it to be marked (seqinr `nmatch`). At 1 almost every window qualifies; raise it toward the window length to demand real identity. Only when engine is window. |
| `shift` | number |  | `0` | 0–100 | phase offset applied to the second sequence's windows (seqinr `shift`). Only when engine is window. Advanced. |
| `max_cells` | number |  | `40000000` | ≥ 1000 | refuse rather than compute past this many window comparisons. A ceiling, not a target: raise it for a large pair. Only when engine is window. Advanced. |
| `matrix` | `"EDNAFULL"` · `"EBLOSUM62"` |  |  |  | which substitution matrix scores the windows. Unset picks EDNAFULL for nucleotide and EBLOSUM62 for protein, as EMBOSS dotmatcher does. Values: EDNAFULL (EDNAFULL (nucleotide)), EBLOSUM62 (EBLOSUM62 (protein)). Only when engine is matrix. Advanced. |
| `matrix_text` | string |  |  |  | a custom scoring matrix in EMBOSS/NCBI format, overriding `matrix`. Only when engine is matrix. Advanced. |
| `dedupe` | boolean |  | `false` |  | drop the duplicate runs dotmatcher's two passes leave on the shared diagonal. Off matches upstream; a caller that COUNTS runs wants it on. Only when engine is matrix. Advanced. |
| `null_replicates` | number |  |  | 2–500 | run the scored engine's permutation null this many times: each replicate re-plots a shuffled copy of the same sequences, and the spread of their run counts is what this plot's count is read against. Only the matrix engine has one. Left unset the experiment is not run: it costs one whole plot per replicate. Only when engine is matrix. Advanced. |
| `convert_wobbles` | boolean |  | `false` |  | expand IUPAC ambiguity codes so a wobble matches what it stands for (FlexiDot). Only when engine is word. Advanced. |
| `max_unknown_percent` | number |  | `0` | 0–100 | percentage of a k-mer allowed to be N (or X for protein) before it is skipped. In %. Only when engine is word. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `stats` | any |  | longest runs, run counts and per-sequence coverage |
| `longestForward` | number |  | residues on the longest uninterrupted forward run |
| `coverage` | number |  | fraction of the subject covered by at least one forward match (0–1) |
| `plot` | any |  | the full result · segments or points, plus axis lengths |
| `chanceEstimate` | any |  | the scored engine's permutation null, when `null_replicates` asked for it: the mean and spread of the run counts shuffled copies of these sequences draw, and the replicates behind them. Null for the two engines whose chance figure is closed-form (`chance`), and when the experiment was not run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "dot_plot",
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

### dot_plot_grid

**Dot plot grid**: _Which members of this sequence set share material with which, as an all-against-all grid of dot plots?_

All-against-all dot plot over a sequence SET: EMBOSS `polydot`. Every ordered pair is plotted with the exact k-mer engine and laid out as an N×N grid, so shared regions, repeats and inversions across a whole family are visible in one picture. Answers a different question from `dot_plot`, which compares exactly two: this one ranks which members share material and how much. Wire many upstream record/sequence outputs into `sequences`, or name library documents.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Exact k-mer matching, as EMBOSS polydot does it.

**Does not:**
- Ranks which pairs share material; it is not an alignment or a tree.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] | **yes** |  |  | the set to compare all against all: wire several upstream outputs here, or list library document names/ids. |
| `include_subject` | boolean |  | `true` |  | also include the node's subject (the open or wired record) as a member of the set. |
| `word_size` | number |  | `6` | 3–200 | k. EMBOSS polydot's default is 6, which is smaller than dottup's because a grid of short panels needs a shorter word to show anything. In bp. |
| `reverse_complement` | boolean |  | `true` |  | plot each pair against the reverse complement too. Not an EMBOSS capability: ours, so an inversion between two members is visible. |
| `best_path_only` | boolean |  | `false` |  | reduce each panel's forward runs to a non-overlapping best path (EMBOSS dotpath). Advanced. |
| `convert_wobbles` | boolean |  | `false` |  | expand IUPAC ambiguity codes so a wobble matches what it stands for. Advanced. |
| `max_unknown_percent` | number |  | `0` | 0–100 | percentage of a k-mer allowed to be N (or X for protein) before it is skipped. In %. Advanced. |
| `nucleotide` | boolean |  | `true` |  | nucleotide rather than protein. Advanced. |
| `gap` | number |  | `10` | 0–1000 | residues of blank space drawn between panels in the composite layout (EMBOSS default 10). Advanced. |
| `max_sequences` | number |  | `12` | 2–200 | refuse a set larger than this rather than starting N² comparisons. Advanced. |
| `max_residues` | number |  | `500000` | ≥ 1000 | refuse when the set's total residue count exceeds this. In bp. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `summary` | any |  | EMBOSS's per-sequence table · name, length, and the matches drawn in that sequence's whole column |
| `sequences` | any |  | the set as plotted, in grid order, with each member's length |
| `memberCount` | number |  | members in the set (the grid is this squared) |
| `sharingPairs` | number |  | off-diagonal panels carrying at least one shared word: how connected the set is, the leading diagonal excluded because a member always matches itself |
| `grid` | any |  | the full result: every panel's runs plus its offset in the composite coordinate space |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "dot_plot_grid",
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

### draw_alignment

**Draw alignment**: _What does this window of an alignment look like as a figure?_

Draw a block of an alignment as an SVG figure: the rows named, the residues shaded by how much of their column agrees with them, the column numbers over the block and Easel's Clustal conservation line under it. Wire `alignedSequences` from align_sequences. Name the window around whatever you are asking about (a variable site, a motif, a gap) because a 2,000-column alignment drawn at once shows nothing.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Draws a window, not the alignment; the identity it reports is the window's.

**No scientific claim:** Draws an alignment someone else computed; the shading and conservation line are read from it, not inferred.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rows` | object[] | **yes** |  |  | the ALIGNED rows, each {name, aligned}; every row must already be the same length. Wire `alignedSequences` from align_sequences. |
| `from` | number |  | `1` | ≥ 1 | first column drawn, 1-based and inclusive. Clamped into the alignment. |
| `columns` | number |  | `80` | 5–400 | how many columns to draw. Past about 200 the letters are narrower than the strokes that make them. |
| `scheme` | `"identity"` · `"nucleotide"` |  | `"identity"` |  | identity shades a residue by how much of its column agrees with it, which works for any alphabet; nucleotide paints QUEEN's own base colours and is IGNORED over protein rows, which the answer's `scheme` then says. Values: identity (Column identity), nucleotide (Base colours). |
| `cell_width` | number |  | `11` | 4–40 | width of one column's cell. In px. Advanced. |
| `row_height` | number |  | `15` | 6–48 | height of one row. In px. Advanced. |
| `name_chars` | number |  | `14` | 4–60 | how many characters of a row's name to print; a longer one is elided in the middle, keeping the tail where two rows of a family differ. Advanced. |
| `conservation` | boolean |  | `true` |  | print the conservation line under the block. |
| `ruler` | boolean |  | `true` |  | print the column numbers over the block. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `svg` | string or null |  | the alignment block as an SVG figure |
| `width` | number | px | figure width in px |
| `height` | number | px | figure height in px |
| `rows` | number |  | rows drawn |
| `firstColumn` | number |  | first column drawn, 1-based inclusive, AFTER clamping |
| `lastColumn` | number |  | last column drawn, 1-based inclusive |
| `columns` | number |  | columns in the WHOLE alignment, so the window can be read against it |
| `meanIdentity` | number |  | mean per-column identity over the window drawn, 0-1: the window's, not the alignment's |
| `conservedColumns` | number |  | columns in the window every row agrees on and none gaps: the `*` marks |
| `scheme` | string |  | the scheme ACTUALLY used, which is `identity` whenever `nucleotide` was asked for over protein rows |
| `alphabet` | string |  | the alphabet the conservation line was computed for: Easel marks the strong and weak groups for protein only |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "draw_alignment",
  "arguments": {
    "rows": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### draw_tree

**Draw tree**: _What does this tree look like as a figure?_

Draw a tree as an SVG figure: rectangular, slanted, circular or unrooted, as a phylogram or a cladogram, with tip names, branch support and a scale bar. The same layout the phylogeny panel draws with, so the figure and the panel place every node identically. Wire `newick` from build_tree or edit_tree.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Draws the tree given; it estimates nothing.

**No scientific claim:** Lays out a tree someone else inferred, with the same layout the panel uses.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `newick` | string | **yes** |  |  | the tree to draw: wire `newick` from build_tree, or paste one. |
| `layout` | `"rectangular"` · `"slanted"` · `"circular"` · `"unrooted"` |  | `"rectangular"` |  | drawing style; `unrooted` is the only honest one for a tree whose method inferred no root, because a rectangular drawing of it implies a root that was never inferred. |
| `width` | number |  | `640` | 200–4000 | figure width. In px. |
| `height` | number |  | `480` | 200–4000 | figure height. In px. |
| `branch_lengths` | boolean |  | `true` |  | phylogram: horizontal distance IS evolutionary distance. Off draws a cladogram, which shows the topology alone, and then no scale bar is drawn, because the drawing is not to scale. |
| `tip_labels` | boolean |  | `true` |  | print each tip's name, reserving the gutter they need. |
| `support` | boolean |  | `false` |  | print each internal branch's support value where it carries one. |
| `min_support` | number |  | `50` | 0–100 | below this, a support value is not printed. Only when support is true. Advanced. |
| `font_size` | number |  | `11` | 6–32 | tip-label size. In px. Advanced. |
| `unrooted_method` | `"equal-angle"` · `"equal-daylight"` |  | `"equal-angle"` |  | which unrooted algorithm places the nodes; equal daylight only rotates subtrees about their nodes, so it preserves every branch length. Only when layout is unrooted. Advanced. |
| `length_unit` | string |  | `"substitutions/site"` |  | what the branch lengths MEAN, for the scale bar's caption. A tree read from a file carries no unit, so say what it is rather than letting the bar claim substitutions/site. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `svg` | string or null |  | the figure as an SVG string |
| `width` | number | px | figure width in px |
| `height` | number | px | figure height in px |
| `tipCount` | number |  | tips drawn |
| `pixelsPerUnit` | number |  | px per unit of branch length in THIS drawing, or 0 when the drawing is not to scale and no bar was drawn |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "draw_tree",
  "arguments": {
    "newick": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### ebi_align

**EBI align**: _What does the EMBL-EBI reference tool named return for these sequences?_

Run a sequence through EMBL-EBI's Job Dispatcher: Clustal Omega, MUSCLE, MAFFT, Kalign, T-Coffee, EMBOSS needle/water/matcher/stretcher, LALIGN, phmmer, hmmscan, PSI-BLAST or Phobius. These are the reference implementations a methods section names, so a local alignment can be checked against the tool the field actually cites. The sequences LEAVE THE MACHINE.

<sub>read-only · calls a public database or service · open-world (reaches outside services) · long-running</sub>

**Does not:**
- Needs the network; the sequences leave the machine.

**No scientific claim:** Relays the remote service's own result unchanged; it computes no number of its own, so the service is the authority for what comes back.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `service` | `"clustalo"` · `"muscle"` · `"mafft"` · `"kalign"` · `"tcoffee"` · `"emboss_needle"` · `"emboss_water"` · `"emboss_matcher"` · `"emboss_stretcher"` · `"lalign"` · `"hmmer3_phmmer"` · `"hmmer3_hmmscan"` · `"psiblast"` · `"phobius"` · `"radar"` · `"pratt"` |  | `"clustalo"` |  | which EBI service to run. Values: clustalo (Clustal Omega — HMM-profile progressive MSA), muscle (MUSCLE — Iterative refinement MSA), mafft (MAFFT — FFT-based progressive/iterative MSA), kalign (Kalign — Wu-Manber approximate-string-matching MSA), tcoffee (T-Coffee — Consistency-based MSA), emboss_needle (EMBOSS needle — Needleman–Wunsch GLOBAL pairwise alignment: end-to-end, the whole of both sequences.), emboss_water (EMBOSS water — Smith–Waterman LOCAL pairwise alignment: the best-matching subregion, ignoring the rest.), emboss_matcher (EMBOSS matcher — Waterman–Eggert local pairwise alignment, like water, but it can report several alternative non-overlapping local alignments instead of only the single best one.), emboss_stretcher (EMBOSS stretcher — Myers–Miller GLOBAL pairwise alignment in linear space: the same answer needle gives, on sequence pairs too long for needle to hold in memory.), lalign (LALIGN — Huang & Miller), hmmer3_phmmer (HMMER phmmer — Profile HMM search of one protein against a protein database), hmmer3_hmmscan (HMMER hmmscan — Search ONE protein against a profile-HMM library), psiblast (PSI-BLAST — Position-Specific Iterated BLAST: it builds a profile from the hits of one round and searches again with it, which finds remote homologues plain blastp misses.), phobius (Phobius — Combined signal-peptide and transmembrane-topology prediction: the two are modeled together, so a signal peptide is not miscalled as a TM helix.), radar (RADAR — Rapid Automatic Detection and Alignment of Repeats: finds a protein’s INTERNAL repeats and aligns the copies against each other, without a library to match them to.), pratt (Pratt — Pattern discovery). |
| `sequences` | string[] |  |  |  | the sequences to align. Wire records or sequence outputs, or paste FASTA. Multiple-alignment services take all of them; a pairwise service takes exactly two. |
| `include_subject` | boolean |  | `true` |  | include the record this step is running on as the first sequence. |
| `stype` | `"dna"` · `"protein"` |  | `"dna"` |  | query alphabet, where the service takes one. Values: dna (nucleotide). |
| `parameters` | string |  |  |  | every other parameter the chosen service advertises, one `id=value` per line, using its own ids (matrix, gapopen, gapext, format, iterations…). Left empty each keeps the service's default. An id the service does not advertise is refused by name rather than dropped, and so is a value outside the list it publishes for this alphabet. |
| `email` | string |  |  |  | EBI requires a contact address on every submission (their abuse contact, not a login). Left empty, the one saved in any EMBL-EBI panel is used. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `alignment` | any |  | the aligned sequences (multiple-alignment services) |
| `rows` | any |  | the aligned rows as plain strings, ready to wire into build_tree or a scorer |
| `newick` | string |  | the service's own guide tree, ready for the Phylogenetics tool |
| `identity` | any |  | the percent-identity matrix the service computed |
| `pairwise` | any |  | the pairwise report (needle/water/matcher/stretcher) |
| `local` | any |  | LALIGN’s non-overlapping local alignments, each with its own score, E-value and spans |
| `profileHits` | any |  | the HMMER hits (phmmer, hmmscan) with their domains and inclusion thresholds |
| `topology` | any |  | the Phobius signal-peptide and transmembrane features, with their spans |
| `hits` | any |  | the PSI-BLAST hit table, in the same shape blast_search hands downstream |
| `repeats` | any |  | RADAR’s internal repeat families, each copy with its residue span and its two scores |
| `patterns` | any |  | Pratt’s discovered patterns in PROSITE notation, each with where it matched in every sequence |
| `jobId` | string |  | the dispatcher job id: what a methods section cites and what re-fetches this exact result |
| `raw` | string |  | the native text the service returned, for download |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "ebi_align",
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

### export_tree

**Export tree**: _What does this tree look like in Newick, NEXUS, PhyloXML or NeXML?_

Convert a tree between the four formats this workbench reads and writes (Newick, NEXUS, PhyloXML and NeXML) sniffing the input format rather than making the caller declare it. Newick loses annotations the richer formats carry, which is why the conversion is a step you choose rather than something done silently on export.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Newick loses annotations the richer formats carry, which is why the conversion is a step you choose.

**Not read from this result:** A format conversion: the same tree written in another format, with nothing inferred.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tree` | string | **yes** |  |  | the tree, in any of the four formats. |
| `format` | `"newick"` · `"nexus"` · `"phyloxml"` · `"nexml"` |  | `"newick"` |  | the format to write. |
| `name` | string |  | `"tree1"` |  | the tree's name inside the written file (NEXUS and NeXML carry one). Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `text` | string |  | the tree written in the requested format |
| `sourceFormat` | string |  | the format the input was sniffed as: check this when a conversion surprises you |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_tree",
  "arguments": {
    "tree": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### lineage_tree

**Lineage tree**: _Within this clone, which sequence gave rise to which, and how many mutations lie on each branch?_

Build one clone's lineage tree: its sequences placed in the germline's coordinate frame, identical reads collapsed, a maximum-parsimony tree searched over them and rooted at the germline, with every inferred ancestor's sequence reconstructed and every branch weighed in mutations. Validated against Alakazam 1.6.0 and PHYLIP dnapars: over 47 clones of a real repertoire the tree is never worse than dnapars's and explains two of them with fewer mutations.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The germline is the root: every other sequence in a clone descends from it by definition, which is what makes the branches directional.
- Maximum parsimony: the tree that explains the clone with the fewest mutations.

**Does not:**
- Several trees can explain a clone with the same number of mutations; one is returned and its score is what can be compared.
- Identical reads collapse to one node carrying the count, so the tree has fewer tips than the clone has reads.
- A tree is only as good as the clone: two lineages grouped into one clone make one tree of two families.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `rearrangements` | object[] | **yes** |  |  | the AIRR rows of ONE clone, carrying `sequence_alignment`, `germline_alignment` and `v_germline_start`. |
| `clone_id` | string |  |  |  | when the rows span several clones, which one to build the tree for. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `newick` | string |  | the tree in Newick, rooted at the germline |
| `edges` | any |  | each branch: parent, child, and the mutations between them |
| `nodes` | any |  | every node, observed rows and reconstructed ancestors alike, with the sequence it carries and how many reads it stands for |
| `mutations` | number |  | the total mutations the tree explains the clone with |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "lineage_tree",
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

### select_substitution_model

**Select substitution model**: _Which substitution model do these data prefer, by AIC, AICc or BIC with Akaike weights?_

Choose the substitution model for a maximum-likelihood phylogeny by fitting every candidate (model x rate-heterogeneity x invariant-sites) on ONE shared topology and ranking them by AIC, AICc or BIC with Akaike weights. Nucleotide and protein alignments both: a protein sweep ranks the empirical amino-acid matrices (LG, WAG, JTT, cpREV …), optionally each with the alignment's own residue frequencies (+F). Fitting on a shared topology is the point: a model test that also searched topologies would vary two things at once, and a log-likelihood measured on a different tree answers a different question. Wire the winning model into build_tree's `ml_model`, or `protein_model` for protein.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- Every candidate is fitted on ONE shared topology, so only the model varies.
- A protein matrix is empirical: its 190 exchangeabilities were estimated once and published, and are not refitted here; only the Γ shape, the invariant proportion and the branch lengths are.

**Does not:**
- A ranking among the candidates fitted, not a claim that the best one is adequate.
- A log-likelihood measured on a different topology answers a different question and is not comparable.
- +F is the alignment's own residue composition, counted as 19 free parameters; it is not a maximum-likelihood estimate of the frequencies.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] | **yes** |  |  | aligned sequences · wire align_sequences' rows here, or name library documents. |
| `include_subject` | boolean |  | `false` |  | also include the node's subject. |
| `sequence_type` | `"auto"` · `"DNA"` · `"AA"` |  | `"auto"` |  | the alphabet: `auto` reads it off the sequences (a clear share of amino-acid letters that are not IUPAC nucleotides makes it protein), or force `DNA` or `AA`. A protein sweep ranks `protein_models` instead of `models`. Values: DNA (Nucleotide), AA (Protein). |
| `protein_models` | (`"JC69"` · `"WAG"` · `"JTT"` · `"LG"` · `"Dayhoff"` · `"cpREV"` · `"mtmam"` · `"mtArt"` · `"MtZoa"` · `"mtREV24"` · `"VT"` · `"RtREV"` · `"HIVw"` · `"HIVb"` · `"FLU"` · `"Blosum62"` · `"Dayhoff_DCMut"` · `"JTT_DCMut"` · `"Q.pfam"` · `"Q.LG"` · `"Q.bird"` · `"Q.mammal"` · `"Q.insect"` · `"Q.plant"` · `"Q.yeast"`)[] |  | `["JC69", "WAG", "JTT", "LG", "Dayhoff", "cpREV", "mtmam", "mtArt", "MtZoa", "mtREV24", "VT", "RtREV", "HIVw", "HIVb", "FLU", "Blosum62", "Dayhoff_DCMut", "JTT_DCMut", "Q.pfam", "Q.LG", "Q.bird", "Q.mammal", "Q.insect", "Q.plant", "Q.yeast"]` |  | candidate amino-acid models, ranked the same way: each is an empirical matrix whose exchangeabilities are fixed, so only the Γ shape, +I and the branch lengths are fitted. Used only when the sequences are protein. Only when sequence_type is not DNA. |
| `include_empirical_frequencies` | boolean |  | `false` |  | protein only: also rank each model with the alignment's own residue frequencies (+F), doubling the candidate count. Those 19 frequencies are counted as free parameters, so +F has to earn its place in the ranking. Only when sequence_type is not DNA. Advanced. |
| `models` | (`"JC69"` · `"F81"` · `"K80"` · `"HKY"` · `"TN93"` · `"GTR"`)[] |  | `["JC69", "F81", "K80", "HKY", "TN93", "GTR"]` |  | candidate substitution models. Every one is fitted; the sweep costs one ML optimisation per candidate. |
| `gamma_categories` | number[] |  | `[1, 4]` |  | discrete-Γ category counts to try. `[1]` is no rate heterogeneity; `[1, 4]` is the usual sweep and is the panel's default. |
| `include_invariant` | boolean |  | `true` |  | also try each model with a proportion of invariant sites (+I), doubling the candidate count. |
| `criterion` | `"AIC"` · `"AICc"` · `"BIC"` |  | `"AIC"` |  | which information criterion ranks the table. Changing it re-ranks candidates that are already fitted: it does not re-fit them. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `best` | string |  | the winning model in the conventional shorthand (e.g. `GTR+G4+I`, `LG+F+G4`) |
| `weight` | number |  | the winner's Akaike weight: the share of the evidence it carries. A low weight means the data do not choose between the top models, which is a finding and not a failure |
| `fits` | any |  | every candidate with its log-likelihood, free parameters, AIC/AICc/BIC and Akaike weight |
| `candidates` | number |  | how many candidates were fitted |
| `startingTree` | string |  | the ONE topology every candidate was fitted on, in Newick: reported because it is a shared assumption of the whole table |
| `sequenceType` | string |  | the alphabet the sweep ranked: `DNA` or `AA`. Reported because `auto` decides it, and which family of models was ranked changes what the table means |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "select_substitution_model",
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

### test_tree_topologies

**Test tree topologies**: _Of these candidate trees, which does the alignment reject, by the AU test and its companions?_

Which of these trees does the alignment reject? Fits every candidate tree under ONE substitution model and runs the approximately unbiased (AU) test of Shimodaira (2002) on the per-site log-likelihoods, with the Kishino-Hasegawa, Shimodaira-Hasegawa and weighted KH/SH tests, the bootstrap probability and the posterior probability beside it (CONSEL's full table). Nucleotide or protein. A tree with AU < 0.05 is rejected: the data are significantly worse explained by it than by the best of the set. Use it to ask whether a published or hypothesised topology is compatible with your alignment.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- Every tree is fitted under the same substitution model; only its branch lengths are refitted.
- Sites are independent: the RELL bootstrap resamples alignment columns.
- The candidate set is fixed in advance; the AU test corrects for selecting the best tree of THAT set.

**Does not:**
- A p-value is about the trees supplied; a topology not in the set is not tested.
- RELL reuses each tree's fitted site likelihoods instead of refitting on every replicate.
- When a tree wins no replicate at any scale, its AU regression has nothing to fit and the p-value is reported as 0.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `sequences` | string[] | **yes** |  |  | aligned sequences · wire align_sequences' rows here, or name library documents. |
| `trees` | string[] | **yes** |  |  | two or more candidate trees in Newick, each carrying every taxon of the alignment: wire `newick` outputs here. |
| `tree_labels` | string[] |  |  |  | a name for each tree in the table, in the same order (default tree 1, tree 2, …). Advanced. |
| `sequence_type` | `"auto"` · `"DNA"` · `"AA"` |  | `"auto"` |  | the alphabet: `auto` reads it off the sequences, or force `DNA` or `AA`. Values: DNA (Nucleotide), AA (Protein). |
| `ml_model` | `"JC69"` · `"F81"` · `"K80"` · `"HKY"` · `"TN93"` · `"GTR"` |  | `"GTR"` |  | the nucleotide substitution model every tree is fitted under. Only when sequence_type is not AA. |
| `protein_model` | `"JC69"` · `"WAG"` · `"JTT"` · `"LG"` · `"Dayhoff"` · `"cpREV"` · `"mtmam"` · `"mtArt"` · `"MtZoa"` · `"mtREV24"` · `"VT"` · `"RtREV"` · `"HIVw"` · `"HIVb"` · `"FLU"` · `"Blosum62"` · `"Dayhoff_DCMut"` · `"JTT_DCMut"` · `"Q.pfam"` · `"Q.LG"` · `"Q.bird"` · `"Q.mammal"` · `"Q.insect"` · `"Q.plant"` · `"Q.yeast"` |  | `"LG"` |  | the amino-acid model every tree is fitted under, when the sequences are protein. Only when sequence_type is not DNA. |
| `protein_frequencies` | `"model"` · `"empirical"` |  | `"model"` |  | protein only: the model's published residue frequencies, or the alignment's own (+F). Values: empirical (Alignment (+F)). Only when sequence_type is not DNA. |
| `protein_mixture` | `"none"` · `"C10"` · `"C20"` · `"C30"` · `"C40"` · `"C50"` · `"C60"` |  | `"none"` |  | protein only: a CAT-Ck profile mixture (C10 … C60) on the protein model's exchangeabilities, as IQ-TREE's LG+C20; not with +F. Values: C10 (C10 (10 classes)), C20 (C20 (20 classes)), C30 (C30 (30 classes)), C40 (C40 (40 classes)), C50 (C50 (50 classes)), C60 (C60 (60 classes)). Only when sequence_type is not DNA. |
| `gamma_categories` | number |  | `1` | 1–16 | discrete-Γ rate categories; 1 is no rate heterogeneity. |
| `shape` | number |  | `1` | 0.01–100 | the Γ shape, held fixed across trees. |
| `invariant` | number |  | `0` | 0–0.99 | proportion of invariant sites, held fixed across trees. |
| `prune_to_alignment` | boolean |  | `true` |  | a tree carrying every aligned sequence plus taxa the alignment lacks (a published tree over a wider sample) is pruned to the alignment's taxa and tested, with a warning. Off refuses it. A tree missing a sequence is always refused. |
| `optimise_branch_lengths` | boolean |  | `true` |  | refit each tree's branch lengths under the model before testing. Off tests the trees with the branch lengths they carry, which understates every tree not already at its optimum. |
| `replicates` | number |  | `10000` | 100–100000 | RELL bootstrap replicates at EACH of the ten scales (CONSEL's default 10,000); the p-values' standard errors shrink with its square root. |
| `seed` | number |  | `1` | ≥ 0 | seed of the MT19937 generator behind the resampling; the same seed reproduces the same p-values. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | any |  | every tree in rank order with its log-likelihood, its deficit to the best tree, and the AU, NP, BP, PP, KH, SH, wKH and wSH p-values with their standard errors and the AU fit's diagnostics |
| `best` | string |  | the label of the tree with the highest log-likelihood |
| `rejected` | any |  | the labels of the trees with AU < 0.05 |
| `model` | string |  | the model every tree was fitted under, in the conventional shorthand |
| `sites` | number |  | alignment columns resampled |
| `warnings` | any |  | what the run could not do as asked, with the trees it concerns |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "test_tree_topologies",
  "arguments": {
    "sequences": [],
    "trees": [],
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### transform_tree

**Transform tree**: _What does this tree look like re-rooted, pruned, ladderized, or with weak branches collapsed?_

Edit a tree that is already built: re-root it (at its midpoint, on an outgroup, or remove the root), prune taxa away or down to a set, ladderize it, or collapse branches that are too weakly supported or too short to believe. Pruning the TREE keeps the branch lengths estimated from the full alignment, which is a different answer from rebuilding without those taxa.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The input tree's branch lengths were estimated from the full alignment, and pruning keeps them.

**Does not:**
- Pruning the tree is not rebuilding without those taxa; the two give different answers.
- Collapsing by support discards a topology the data weakly preferred.

**Not read from this result:** A re-rooted, pruned, ladderised or collapsed tree is an edit of the input, returned whole; there is no estimate to read.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `newick` | string | **yes** |  |  | the tree to edit: wire `newick` from build_tree, or paste one. |
| `operation` | `"reroot-midpoint"` · `"reroot-outgroup"` · `"unroot"` · `"prune-keep"` · `"prune-remove"` · `"ladderize"` · `"collapse"` |  | `"reroot-midpoint"` |  | what to do to the tree. Values: reroot-midpoint (Re-root at the midpoint), reroot-outgroup (Re-root on an outgroup), unroot (Remove the root (unroot)), prune-keep (Prune down to these taxa), prune-remove (Prune these taxa away), ladderize (Ladderize (presentation only)), collapse (Collapse weak or short branches). |
| `taxa` | string[] |  |  |  | tip labels · the outgroup for a re-root, or the taxa to keep/remove for a prune. Only when operation is reroot-outgroup or prune-keep or prune-remove. |
| `position` | number |  | `0` | 0–1 | where along the outgroup edge the root lands, 0 = at the outgroup, 1 = at its sister. Only when operation is reroot-outgroup. Advanced. |
| `min_support` | number |  | `0` | 0–100 | contract any branch whose support is below this (0 = do not). Only when operation is collapse. |
| `max_length` | number |  | `0` | 0–1 | collapse any branch shorter than this (0 = do not). Only when operation is collapse. |
| `ascending` | boolean |  | `true` |  | ladderize small clades first, rather than large. Only when operation is ladderize. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `newick` | string |  | the edited tree |
| `tipCount` | number |  | tips remaining · the number to check after a prune |
| `statistics` | any |  | statistics RE-DERIVED for the edited tree, because rerooting or pruning changes them and the previous numbers beside a changed tree would be wrong. Absent for `ladderize`, which only reorders tips and changes no statistic |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "transform_tree",
  "arguments": {
    "newick": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### tree_statistics

**Tree statistics**: _What shape does this tree have: tips, height, balance, the gamma statistic, lineages through time, and the patristic distances?_

Describe a tree without rebuilding it: its shape statistics (tips, height, balance, the gamma statistic), the lineages-through-time curve, and the patristic distance matrix; the path lengths through the tree, which is what to compare against the alignment distances that built it.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The branch lengths are in the units the tree was built in.

**Does not:**
- Describes the tree as given; a shape statistic on a poorly supported tree describes the estimate, not the clade's history.
- The gamma statistic assumes a complete, ultrametric tree.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `newick` | string | **yes** |  |  | the tree to describe: wire `newick` from build_tree, or paste one. |
| `sequences` | string[] |  |  |  | the ALIGNED sequences this tree was built from, for the parsimony fit: wire align_sequences' rows, or name library documents. Omit for the shape statistics alone; a tip the alignment does not carry is refused by name rather than scored against a gap. |
| `transition_matrix` | boolean |  | `true` |  | score transitions (A↔G, C↔T) more cheaply than transversions, using the transition/transversion cost matrix, instead of counting every change alike. Equal costs overstate how much evolution a topology requires, because transitions are chemically far more frequent. Only when sequences is set. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `statistics` | any |  | tips, height, balance and the gamma statistic (with the reason when gamma is undefined for this tree) |
| `ltt` | any |  | lineages-through-time: the points of the curve and the coalescence times behind it |
| `patristic` | any |  | labels and the matrix of path lengths between every pair of tips |
| `lttPlot` | object or null |  | the lineages-through-time curve as a plot |
| `lttPlot.x` | number[] |  |  |
| `lttPlot.series` | object[] |  |  |
| `lttPlot.series[].name` | string |  |  |
| `lttPlot.series[].y` | (number or null)[] |  |  |
| `lttPlot.xLabel` | string |  |  |
| `lttPlot.yLabel` | string |  |  |
| `lttPlot.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `lttPlot.title` | string |  |  |
| `lttPlot.rules` | object[] |  |  |
| `lttPlot.rules[].y` | number |  |  |
| `lttPlot.rules[].label` | string |  |  |
| `lttPlot.xScale` | `"linear"` · `"log"` |  |  |
| `lttPlot.xRules` | object[] |  |  |
| `lttPlot.xRules[].x` | number |  |  |
| `lttPlot.xRules[].label` | string |  |  |
| `lttPlot.xRules[].name` | string |  |  |
| `lttPlot.points` | object[] |  |  |
| `lttPlot.points[].name` | string |  |  |
| `lttPlot.points[].x` | number[] |  |  |
| `lttPlot.points[].y` | number[] |  |  |
| `lttPlot.points[].excluded` | boolean[] |  |  |
| `lttPlot.points[].flagged` | boolean[] |  |  |
| `lttPlot.points[].low` | (number or null)[] |  |  |
| `lttPlot.points[].high` | (number or null)[] |  |  |
| `lttPlot.points[].places` | string[] |  |  |
| `lttPlot.bands` | object[] |  |  |
| `lttPlot.bands[].name` | string |  |  |
| `lttPlot.bands[].low` | (number or null)[] |  |  |
| `lttPlot.bands[].high` | (number or null)[] |  |  |
| `patristicMap` | object or null |  | the patristic distances as a heatmap |
| `patristicMap.rows` | string[] |  |  |
| `patristicMap.cols` | string[] |  |  |
| `patristicMap.values` | ((number or null)[])[] |  |  |
| `patristicMap.label` | string |  |  |
| `patristicMap.title` | string |  |  |
| `tipCount` | number |  | number of tips |
| `parsimony` | any |  | how well this topology fits the alignment: the implied substitution count, the minimum and maximum a tree of these data could imply, and the consistency and retention indices derived from them. Null when no alignment was given |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "tree_statistics",
  "arguments": {
    "newick": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---
