<div align="center">

<img src="assets/logo.png" alt="Cadette" width="112" height="112" />

# Cadette by Project Melad

### The research and discovery engine your AI assistant computes with

**<!-- COUNT:START -->481<!-- COUNT:END --> tools, <!-- VALIDATED:START -->427<!-- VALIDATED:END --> of them validated against their field's reference software · <!-- DOMAINS:START -->74<!-- DOMAINS:END --> scientific domains · one URL · free · private by design**

**Discover** what is unusual · **Design** the experiment · **Simulate** the bench · **Analyze** the data · **Verify** the result

[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.genmnz%2Fcadette-0b7285)](https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.genmnz/cadette)
[![Release](https://img.shields.io/github/v/release/genmnz/cadette-mcp?label=release&color=0b7285)](CHANGELOG.md)
[![Stars](https://img.shields.io/github/stars/genmnz/cadette-mcp?color=f08c00)](https://github.com/genmnz/cadette-mcp/stargazers)
![Transport](https://img.shields.io/badge/transport-Streamable%20HTTP-2b8a3e)
![Auth](https://img.shields.io/badge/account-none-495057)
![Price](https://img.shields.io/badge/price-free-e8590c)
![Privacy](https://img.shields.io/badge/arguments%20%26%20results-never%20logged-5f3dc4)
[![Docs](https://img.shields.io/badge/docs-cadette.by--pm.workers.dev-1971c2)](https://cadette.by-pm.workers.dev/docs/api/mcp)

[Quickstart](docs/quickstart.md) · [What do you want to do?](docs/task-index.md) · [Connect](#-connect-in-thirty-seconds) · [Discovery first](#-discovery-first) · [Proofreading built in](#-built-in-intelligence-that-proofreads-the-ai) · [Free & private](#-free-and-private) · [What to ask](#-what-you-can-ask) · [Every domain](#-every-domain-every-tool) · [FAQ](#-faq)

<img src="assets/promo/02-run-the-gel.png" alt="Cadette's editor: five PCR products drawn on a plasmid map and on a virtual gel" width="100%" />

<table>
<tr>
<td width="50%"><img src="assets/promo/03-protein-families.png" alt="500 proteins clustered by family in a colored network" /></td>
<td width="50%"><img src="assets/promo/04-dna-origami.png" alt="A DNA origami beach ball, its scaffold and staples" /></td>
</tr>
<tr>
<td><img src="assets/promo/05-drug-molecule.png" alt="Ampicillin with its beta-lactam ring highlighted" /></td>
<td><img src="assets/promo/06-read-the-trace.png" alt="Base editing measured from a Sanger trace" /></td>
</tr>
</table>

<sub>From Cadette's own editor, free in the browser at <a href="https://cadette.by-pm.workers.dev">cadette.by-pm.workers.dev</a>. The same engine answers your assistant.</sub>

</div>

---

> **Your assistant is brilliant at reasoning and unreliable at science it has to compute.**
> Ask it for a melting temperature, a Gibson overlap, a ΔΔCq, a phylogeny or a peptide mass, and it
> answers from memory: fluently, confidently, and sometimes wrong. A wrong primer costs a week.
> A wrong conclusion costs a paper.

**Cadette is a research tool for the life sciences, built discovery first.** Most scientific software
answers the question you asked. Cadette also helps you find the next question: it flags what is unusual
in your data, turns it into a pre-registered hypothesis, tests it with the false discovery rate
controlled, and tells you which experiment would teach you the most. Every number comes from an engine
validated against the reference implementation of its field, served over the
[Model Context Protocol](https://modelcontextprotocol.io), so Claude, ChatGPT, Cursor, VS Code or any
MCP client *computes* the answer instead of guessing it.

<table>
<tr>
<td width="33%" valign="top">

#### 🔬 Discovery first
Not only "run this tool": Cadette looks for the surprising signal, registers it as a hypothesis, tests
it by falsification across a corpus, and ranks the next experiment by what it would teach.

</td>
<td width="33%" valign="top">

#### 🧠 Proofreading built in
Every answer arrives as an expert-designed synthesis block: the conclusion, what would undermine it,
and how it was derived. Your assistant checks its story against the engine's before it tells you.

</td>
<td width="33%" valign="top">

#### 🔒 Free and private
No account, no key, no price. What you send is used to compute that answer and is not kept. Tool
arguments and results are never logged. No ads, no data sales, no training on your work.

</td>
</tr>
</table>

## ⚡ Connect in thirty seconds

| Setting | Value |
|---|---|
| **Server URL** | `https://cadette.by-pm.workers.dev/mcp` |
| **Transport** | Streamable HTTP |
| **Authentication** | None |
| **Cost** | Free |

**Claude** (claude.ai, Desktop): [**➕ Add Cadette as a connector**](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Cadette&connectorUrl=https%3A%2F%2Fcadette.by-pm.workers.dev%2Fmcp). The dialog opens prefilled.

**Claude Code**:

```bash
claude mcp add --transport http cadette https://cadette.by-pm.workers.dev/mcp
```

A **Claude plugin** (the server plus a skill that teaches Claude how to call it) installs in two
commands, until the directory listing is live:

```bash
claude plugin marketplace add https://raw.githubusercontent.com/genmnz/cadette-mcp/main/docs/marketplace.json
claude plugin install cadette@cadette-by-pm
```


**Cursor**, in `~/.cursor/mcp.json`:

```json
{ "mcpServers": { "cadette": { "url": "https://cadette.by-pm.workers.dev/mcp" } } }
```

**VS Code**, in `.vscode/mcp.json`:

```json
{ "servers": { "cadette": { "type": "http", "url": "https://cadette.by-pm.workers.dev/mcp" } } }
```

**Any other MCP client:** add a remote server with the URL above. Field-by-field help for every
connector dialog is at [cadette.by-pm.workers.dev/docs/api/mcp](https://cadette.by-pm.workers.dev/docs/api/mcp).

**Light on context:** the full endpoint's `tools/list` is <!-- LISTBYTES:START -->2.9 MB<!-- LISTBYTES:END -->
of JSON, which a client holds for the whole session. `https://cadette.by-pm.workers.dev/mcp/discover` lists a
handful of tools (`find_tools` searches the catalogue, `call_tool` runs a match) in place of all of them. Every domain below has its
own endpoint too, `https://cadette.by-pm.workers.dev/mcp/<domain>`, for example `/mcp/qpcr`, `/mcp/crispr` or
`/mcp/novelty-discovery`, and the broad sections have theirs, for example `/mcp/cloning`
([all endpoints](docs/protocol.md#smaller-listings-mcpdiscover-and-sections)).

## 🔬 Discovery first

Cadette's discovery tools start from a corpus (genomes, maps, expression tables, published assays) and
ask what in it is unusual, then test that claim properly instead of reporting the first striking number.

| Step | What Cadette does | Tools |
|---|---|---|
| **Notice** | Restriction sites a genome avoids or favours beyond a stated null · genes whose codon usage their own genome does not explain · loci and genes whose history rejects the species tree · cryptic promoters, splice sites and synthesis-breaking repeats more frequent than chance · published assay oligos drifting away from the genomes circulating now · annotations a predictor contradicts | `discover_site_avoidance` · `discover_codon_outliers` · `discover_tree_incongruence` · `discover_gene_tree_discordance` · `discover_flag_rates` · `check_assay_decay` · `discover_annotation_contradictions` · `audit_cds_annotations` |
| **Register** | Each observation becomes a hypothesis with its test fixed before the data are looked at again | `describe_discovery_corpus` · `run_discovery_programme` |
| **Test** | Sequential falsification against public expression, GWAS and gene-level evidence, with the false discovery rate controlled across every hypothesis in the programme | `run_discovery_programme` · `discover_target_validation` · `validate_gene_trait` · `discover_reference_stability` · `discover_reference_concordance` |
| **Decide** | Which experiment would teach the most about which hypothesis, and how much of it is worth running · whether a target is worth pursuing, on whose evidence | `rank_next_tests` · `compile_target_dossier` · `rank_tradeoffs` |
| **Check the literature** | Whether a paper already reported the finding, and what a search really returned once duplicates and exclusion rules are applied | `confirm_literature_hit` · `screen_literature` · `search_literature` · `extract_paper_facts` |

Long programmes run as research runs you can check on, resume or cancel (`research_run_status`,
`resume_research_run`, `cancel_research_run`, `list_research_runs`).

## 🧠 Built-in intelligence that proofreads the AI

A language model is good at telling a story and bad at noticing when its numbers do not support it.
Cadette is built to close that gap from the engine's side.

**An answer that makes a scientific claim arrives as a synthesis block.** The same block, written by
the same function, that Cadette's experts designed for the workbench panels: **the conclusion**, then
**what would undermine it**, then **how it was derived**, with the inputs and settings behind every
number. A tool that only transforms what you gave it — a reverse complement, a translation, a GC
fraction — returns the value alone, because there is nothing to undermine. A real answer, from
`codon_usage_analysis` run on the wild-type GFP CDS (NCBI M62653, bases 26–742) against a yeast
codon table:

```text
239 codons score CAI 0.755 against pydna's curated sce. None is rare by sce's curated low-usage list.

What would undermine this:
- Nothing was selected, so the whole record was scored as one reading frame from its first base.
  On anything but a bare CDS that frame is nobody's gene: select the CDS or name it in `feature`.

How it was derived:
CAI is the geometric mean of each codon's relative adaptiveness (its usage over its most-used
synonym's) in the reference. ENC and RCBS are properties of the region alone and need no reference,
so they compare across organisms where CAI does not.
- region: whole record (717 bp) · 239 codons · 38.5% GC
- reference: pydna's curated sce
- adaptation: CAI 0.755 · rare codons: 0 of 239
- ENC (Wright 1990): 47.28 · RCBS, geometric mean: 0.208
```

The caveat is the point: it names the one thing that would make the number meaningless, so the
assistant passes it on instead of a confident CAI.

**Every tool declares its contract.** The question it answers, its assumptions, its limits, what it
was validated against, whether it uses the network, and whether it involves randomness, all in the
tool's metadata, so an assistant can tell what a result does and does not claim.

**Its inputs and outputs are typed.** A tree, an alignment, a variant set and a guide set are different
things here, and `validate_workflow` refuses a chain that feeds one where another belongs, naming both ends,
before anything runs. `plan_next_tools` says which tools can take the result you have
([how](docs/protocol.md#typed-wiring-what-may-feed-what)).

**Its answers can be re-run.** Each one carries a receipt, and `export_run_record` turns a session into a
notebook that runs every call again and says which reproduced
([how](docs/protocol.md#receipts-and-a-record-a-colleague-can-re-run)).

**It refuses rather than guesses.** An unknown enzyme, a sample that does not exist, a file holding
several records when one was expected: Cadette says so by name, with the fix, instead of returning an
empty result that reads as an answer.

**Checks are tools, too.** `check_invariants` proves a redesigned gene still encodes the same protein
with its forbidden sites gone; `verify_construct` and `verify_read` compare what came back from
sequencing to what was designed; `check_value` and `check_rows` put pass/fail gates inside a
workflow; `miqe_checklist` audits a qPCR run against MIQE.

## 🔒 Free and private

| | |
|---|---|
| **Price** | Free. No account, no API key, no sign-up. |
| **Your inputs** | A sequence, file or parameters you send is used to compute that answer and is not kept afterwards. The server holds no project between calls. |
| **Logs** | Tool arguments and results are never logged. To count usage, each request records the tool name, the client, the host-reported country, the status and the duration, with a one-way identifier that changes every month in place of your IP address. |
| **Third parties** | Some tools query public scientific databases and services (such as NCBI, EMBL-EBI, UniProt and UCSC). They receive only what the request needs (the identifier, the query, or the sequence for a remote search such as BLAST), and only when you call one. |
| **Never** | No ads, no selling data, no training models on what you send. |

The full policy is at [cadette.by-pm.workers.dev/privacy](https://cadette.by-pm.workers.dev/privacy).

## 🔁 How it works

```mermaid
sequenceDiagram
    participant You
    participant Assistant as Your AI assistant
    participant Cadette
    participant DB as Public databases (such as NCBI, EMBL-EBI, UniProt, UCSC)
    You->>Assistant: Clone GFP into pET-28a with NdeI and XhoI
    Assistant->>Cadette: fetch the vector record
    Cadette->>DB: query by accession
    DB-->>Cadette: GenBank record
    Assistant->>Cadette: design primers, simulate PCR and digest
    Cadette-->>Assistant: primers, Tm values, product map + conclusion, caveats and method
    Assistant-->>You: a plan you can check, number by number
```

The assistant decides *what* to do; every number comes from Cadette. Results are structured data that
match a declared schema, and anything visual (a plasmid map, a gel, a trace, a tree, a plot) comes
back as a PNG drawn by the engine, and opens as an interactive view in clients that support MCP Apps.
Workflow tools chain steps into a reproducible pipeline that runs in one call. The wire-level details are
in [docs/protocol.md](docs/protocol.md).

## 💬 What you can ask

| Field | Try asking |
|---|---|
| **Discovery** | *"Which restriction sites does this phage genome avoid more than its composition predicts?"* · *"Which of these genes have codon usage their own genome does not explain?"* · *"Do the primers of this published assay still match the genomes circulating now?"* |
| **Target research** | *"Is this gene worth pursuing as a drug target, and on whose evidence?"* · *"Does public expression and GWAS evidence support this gene's involvement in this trait?"* |
| **Genome biology** | *"Which genetic code does this mitochondrial genome use?"* · *"Is this gene family under positive selection?"* |
| **Cloning** | *"Put GFP into pET-28a between NdeI and XhoI. Design the primers, check both enzymes cut the vector once, and show me the final map."* |
| **Assembly** | *"Plan a four-part Gibson assembly of these fragments and give me the overlaps and their Tm."* · *"Will these Golden Gate overhangs ligate faithfully?"* |
| **Sequencing** | *"Here are three Sanger reads of my clone. Is the insert correct, base for base?"* |
| **Genome editing** | *"Design guides against exon 2 of this gene and rank them by predicted efficiency and off-target risk."* · *"Quantify the indels in this edited trace against the control."* |
| **qPCR & dPCR** | *"Fit these amplification curves and give me ΔΔCq against GAPDH, with uncertainty."* |
| **Genomics** | *"Read this VCF and give me allele frequencies and Fst per population."* · *"Run gene-set enrichment on my differentially expressed genes."* |
| **Proteins** | *"Which proteins do these peptide-spectrum matches support?"* · *"Number this antibody, type the chain, and list its sequence liabilities."* · *"Do these two structures share a fold?"* |
| **Cells** | *"Gate these FCS files, cluster with FlowSOM, and test differential abundance between conditions."* |
| **Single cell** | *"Cluster this count matrix, name the cell types and give me the marker genes of each."* |
| **Metabolomics** | *"Which ions differ between these groups, what could they be, and which pathways changed?"* |
| **Imaging** | *"Count the nuclei in this image and tell me how much of the stain is in the nucleus."* · *"Do the bands on this gel photo match the digest I planned?"* |
| **Assays** | *"Fit these dose-response curves and give me each IC50 with its confidence interval."* |
| **Protein engineering** | *"Score this deep mutational scan and show me which positions tolerate change."* |
| **Chemistry** | *"Cluster these compounds, show me the scaffolds, and flag activity cliffs."* |
| **Evolution** | *"Align these sequences, pick the best substitution model, build a maximum-likelihood tree with support, and draw it."* |

> **A thirty-second honesty test.** Ask for EcoRI sites on the circular sequence `AATTCTTAGGATCCG`.
> The only site spans the point where the circle closes, so an answer that treats the sequence as a
> straight line finds nothing. Cadette finds it. Ask for an enzyme that does not exist, and Cadette says so
> by name instead of returning an empty list that reads as "no sites".

## 👩‍🔬 Built for

| You are | Cadette gives your assistant |
|---|---|
| **A research lead or PI** | Hypotheses tested with the false discovery rate controlled, target dossiers, and the next experiment ranked by what it would teach |
| **A wet-lab biologist** | Primers, digests, assemblies and verification you can order from with confidence |
| **A synthetic biologist** | Golden Gate and MoClo grammars, overhang fidelity, RBS and operon design, genetic circuits, DNA origami |
| **A core facility** | Trace QC, construct verification, barcode pools, flow cytometry, and qPCR and ddPCR analysis that explains itself |
| **A computational biologist** | Alignment, phylogenetics, selection, variants, copy number, expression, splicing and ribosome profiling in one call |
| **A proteomics, structure or antibody scientist** | Peptide and protein inference, isotope envelopes, fold comparison, antibody numbering, humanisation and liabilities |
| **A medicinal chemist** | Conformers, tautomers, scaffolds, R-groups, matched pairs, chemical space and library screening |
| **A builder of AI scientists** | A tested, schema-typed scientific tool layer with declared contracts, that your agent can call instead of writing scripts |

## 🧰 Every domain, every tool

Regenerated from the live server every day, so it lists exactly what the server serves. Each domain
has one line on the work it does in a normal day; each tool, the question it answers, linked to its full
reference entry (every argument with its type, default, range and allowed values, every output field
with its unit, and what the tool assumes and deliberately does not do).

`tools/list` on the full endpoint returns <!-- TOTAL:START -->493<!-- TOTAL:END --> tools. The
<!-- COUNT:START -->481<!-- COUNT:END --> in the line under the title is that number without the
workspace tools — the record, library and workflow plumbing — because those answer no scientific
question. Which figure answers which question:
[the protocol guide](docs/protocol.md#how-many-tools-and-which-number-answers-which-question).

<!-- TOOLS:START -->
### Every domain at a glance

| | Domain | Tools | In a day's work |
|---|---|---|---|
| 🔬 Discovery & research | [**Novelty discovery**](#novelty-discovery)<br><sub>`/mcp/novelty-discovery`</sub> | 22 | Turn a hunch into a pre-registered test: flag what is unusual (restriction sites a genome avoids, codon-usage outliers, discordant gene trees, assay oligos drifting away from circulating genomes, annotations a predictor contradicts), run falsification programmes with the false discovery rate controlled, rank the next experiment by what it would teach, test a motif against shuffled sequence, and check whether a paper already reported the finding. |
|  | [**Experimental design**](#experimental-design)<br><sub>`/mcp/experimental-design`</sub> | 6 | Before the experiment: how many samples a t-test, ANOVA, proportion or RNA-seq design needs for the power you want, the effect size a pilot supports, and which candidates are best across competing objectives. |
|  | [**Public data & literature**](#bio-connectors)<br><sub>`/mcp/bio-connectors`</sub> | 20 | Pull the evidence in: search and fetch records from NCBI, EMBL-EBI, UCSC and UniProt; look up genes, variants, proteins, compounds, trials, ontologies, expression and published single-cell files; search and screen the literature; extract the accessions and values a paper reports, verbatim. |
|  | [**BLAST & EMBL-EBI services**](#ebi-remote-services)<br><sub>`/mcp/ebi-remote-services`</sub> | 6 | BLAST your sequences or run EMBL-EBI aligners, then turn the hits into a tree or a similarity network; search and cluster your own protein set with no remote service. |
|  | [**Planning & decision support**](#planning) | 4 | Decide what to do next: whether a target is worth pursuing and on whose evidence, which of several is further along, which assembly chemistry to use and at what cost and risk, a complete knockout or knock-in package, and the variants an expression trial needs. |
| 🌳 Evolution & genome biology | [**Phylogenetics**](#phylogenetics)<br><sub>`/mcp/phylogenetics`</sub> | 8 | Build a tree the way a paper does: choose the substitution model, infer maximum-likelihood, Bayesian, distance or parsimony trees with support, test which candidate topologies the data reject, then compare, reroot, annotate and export them. |
|  | [**Selection (dN/dS)**](#selection-dnds)<br><sub>`/mcp/selection-dnds`</sub> | 5 | Measure selection on coding sequences: pairwise dN/dS, codon site and branch-site models that name the codons under positive selection, the McDonald-Kreitman test within and between species, and πN/πS inside a pooled sample. |
|  | [**Repeats & mobile elements**](#repeats-mobile-elements)<br><sub>`/mcp/repeats-mobile-elements`</sub> | 1 | Find what a sequence repeats and where a mobile element ends: tandem arrays, inverted repeats and palindromes, direct repeats, transposon ends with their target-site duplication, whether reads show the element present or excised, and telomeric ends. |
|  | [**Genetic code inference**](#genetic-code)<br><sub>`/mcp/genetic-code`</sub> | 1 | Read which genetic code a genome really uses off its own sequence (mitochondria, ciliates, Mycoplasma, metagenomes) before translating, optimising or calling variant effects with the wrong one. |
|  | [**Gene finding**](#gene-finding)<br><sub>`/mcp/gene-finding`</sub> | 1 | Annotate a raw prokaryotic or viral contig: protein-coding, tRNA, tmRNA and other non-coding RNA genes, ready for every other tool. |
|  | [**Population genetics**](#population-genetics)<br><sub>`/mcp/population-genetics`</sub> | 14 | From a VCF and a population map: per-site statistics, linkage disequilibrium, Fst, nucleotide diversity, genotype PCA and ancestry proportions. From long reads: which alleles share a chromosome copy (diploid or polyploid), and which haplotype each read came from. |
| 🧬 Cloning & construct design | [**Plasmid map**](#plasmid-editor)<br><sub>`/mcp/plasmid-editor`</sub> | 1 | See how often each enzyme cuts the map you are editing, to pick single and double cutters at a glance. |
|  | [**Digests & gels**](#digest-gel)<br><sub>`/mcp/digest-gel`</sub> | 10 | Plan the diagnostic digest: sites (with star activity and methylation blocking), NEB buffer and temperature, the fragments, and a virtual gel lane or a whole plate before you pour one. Afterwards, size the bands on the gel photograph and see which predicted fragment each one is. |
|  | [**Ligation**](#ligation)<br><sub>`/mcp/ligation`</sub> | 2 | Simulate a ligation or a one-pot restriction–ligation and see which products the ends allow. |
|  | [**Gibson & LIC**](#gibson)<br><sub>`/mcp/gibson`</sub> | 6 | Plan Gibson, multi-insert and ligation-independent cloning: primers with Tm-matched overlaps, the assembled product, and combinatorial libraries member by member. |
|  | [**Golden Gate & MoClo**](#golden-gate)<br><sub>`/mcp/golden-gate`</sub> | 8 | Golden Gate end to end: domesticate internal sites, add fusion-site primers, choose high-fidelity overhang sets or split points, check the parts, simulate the assembly and report it. |
|  | [**Recombination**](#recombination)<br><sub>`/mcp/recombination`</sub> | 1 | Gateway BP/LR, Cre/loxP, integrases and homology arms: the product before the reaction is set up. |
|  | [**Assembly plans**](#assembly-plan)<br><sub>`/mcp/assembly-plan`</sub> | 1 | Simulate a multi-level assembly plan, each level's products becoming the next level's parts. |
|  | [**Annotation**](#auto-annotate)<br><sub>`/mcp/auto-annotate`</sub> | 4 | Find the known parts a sequence carries (origins, markers, tags, lox and att sites), the iGEM part that matches it exactly, its insertion sequences, and the motifs a set of sequences shares. |
|  | [**Feature files**](#file-format-compatibility)<br><sub>`/mcp/file-format-compatibility`</sub> | 1 | Lay a GTF's features onto a record and see which ones do not fit. |
|  | [**Construct provenance**](#provenance)<br><sub>`/mcp/provenance`</sub> | 5 | Recover what a construct was built from, compare two builds step by step, and write the build as a numbered bench protocol. |
|  | [**Submission & export**](#interoperability)<br><sub>`/mcp/interoperability`</sub> | 5 | Get a record out the door: NCBI GenBank and ENA submission sets, an Addgene deposit sheet, a publication-ready map. |
| 🔥 Primers, PCR & qPCR | [**Primer design**](#primer-designer)<br><sub>`/mcp/primer-designer`</sub> | 15 | Primers for every kind of PCR (standard, sequencing, bisulfite, degenerate and CODEHOP, LAMP), checked for structure, SNPs under the 3' end and specificity, screened as a set against several templates, and laid out as a plate order or an oligo-pool file. |
|  | [**PCR simulation**](#pcr)<br><sub>`/mcp/pcr`</sub> | 5 | Run the PCR on paper: product, RT-PCR, fusion and multiplex PCR, and the thermocycler program to run it. |
|  | [**Melting temperature**](#tm-conditions)<br><sub>`/mcp/tm-conditions`</sub> | 2 | An oligo's Tm in your buffer, step by step, and a molecule's full melt profile with its HRM peaks. |
|  | [**qPCR & digital PCR**](#qpcr)<br><sub>`/mcp/qpcr`</sub> | 21 | From assay design to the figure: TaqMan and Scorpion checks, the standard to order and its dilutions, Cq calling, ΔΔCq with propagated uncertainty, several reference genes across several plates, detection and quantification limits, melt curves, RDML and EDS runs, ddPCR droplet gating and a MIQE checklist. |
|  | [**Fragment analysis**](#fragment-analysis)<br><sub>`/mcp/fragment-analysis`</sub> | 1 | Size each peak of a capillary fragment run against its own size standard. |
| ✂️ Genome editing & mutagenesis | [**CRISPR**](#crispr)<br><sub>`/mcp/crispr`</sub> | 15 | Design and score guides (DeepHF, DeepSpCas9, Rule Set 3), survey off-targets, fold the guide, plan pooled libraries, analyse screens, quantify edits from traces with TIDE-style decomposition, and find which phages a genome's own CRISPR spacers target. |
|  | [**Mutagenesis**](#mutagenesis)<br><sub>`/mcp/mutagenesis`</sub> | 6 | Primers for point, multi-site, indel, codon-tiling and saturation mutagenesis, and the predicted effect of the change. |
|  | [**Deep mutational scanning**](#deep-mutational-scanning)<br><sub>`/mcp/deep-mutational-scanning`</sub> | 4 | Score every variant of a mutational scan from its counts, combine the replicates with honest errors, map which positions tolerate change, and check that the library you screened is the one you designed. |
| 🎛️ Expression & synthetic biology | [**Sequence optimisation**](#optimize)<br><sub>`/mcp/optimize`</sub> | 9 | Make a gene synthesizable and expressible: optimise under constraints, scrub restriction sites and cryptic splice sites, check every invariant still holds, and plan the gene-fragment order. |
|  | [**Codon usage**](#codon-usage)<br><sub>`/mcp/codon-usage`</sub> | 6 | Score CAI and rare codons against a host, match a gene to a genome's tRNA pool (tAI), compare codon usage, and fetch or build a codon table from your own CDSs. |
|  | [**Back-translation**](#back-translate)<br><sub>`/mcp/back-translate`</sub> | 1 | Turn a protein into DNA for a chosen host. |
|  | [**RBS & operons**](#rbs-operon)<br><sub>`/mcp/rbs-operon`</sub> | 4 | Score the RBS in front of a start codon, design a 5'UTR for a target strength, lay out an operon, and find G-quadruplexes in a promoter or UTR. |
|  | [**Genetic circuits**](#circuits)<br><sub>`/mcp/circuits`</sub> | 2 | Compile a logic function (named gate, truth table or Verilog) into characterised repressor gates with predicted dynamics, and fit a gate's response from your own measurements. |
|  | [**DNA origami & nanotech**](#dna-origami)<br><sub>`/mcp/dna-origami`</sub> | 7 | Route scaffolds and staples for rectangles and wireframes, export to oxDNA and simulate, and model strand equilibria and strand-displacement networks. |
|  | [**Barcodes & indexes**](#barcode-design)<br><sub>`/mcp/barcode-design`</sub> | 9 | Design index sets with guaranteed error correction, check color balance, hopping risk and whether the demultiplexer will accept your mismatch setting, demultiplex reads, and export the order sheet or SampleSheet. |
|  | [**In-situ probes**](#ish-probes)<br><sub>`/mcp/ish-probes`</sub> | 5 | Probe sets for FISH, HCR v3.0, padlock, MERFISH and Xenium panels, screened for off-target binding. |
| 📈 Sequencing, reads & verification | [**Sanger traces**](#chromatogram)<br><sub>`/mcp/chromatogram`</sub> | 15 | Read the chromatogram: trim, re-call bases and mixed bases, build a contig or consensus, find indels, and measure base editing. |
|  | [**Clone verification**](#splicecraft)<br><sub>`/mcp/splicecraft`</sub> | 9 | Verify a clone against its design read by read, tell a bad clone from a bad run, and classify the parts of a Golden Gate grammar. |
|  | [**Alignment**](#msa-and-sanger-compare)<br><sub>`/mcp/msa-and-sanger-compare`</sub> | 9 | Pairwise and multiple alignment, reads against a reference, redundancy and PCA of an alignment, profile HMMs built and searched, and whether an RNA alignment's covariation supports its structure. |
|  | [**Read mapping**](#read-mapping)<br><sub>`/mcp/read-mapping`</sub> | 3 | Trim reads, map them to a reference, or assemble them with no reference. |
|  | [**BAM & SAM**](#alignment-bam)<br><sub>`/mcp/alignment-bam`</sub> | 2 | Open a window of a BAM or SAM: reads, depth, pairing, and how well they agree with the reference. |
|  | [**Contamination screen**](#contamination-screen)<br><sub>`/mcp/contamination-screen`</sub> | 2 | Screen for vector, adapter and primer contamination against UniVec, and mask what a search should not seed on. |
|  | [**Methylation & base modification**](#base-modification)<br><sub>`/mcp/base-modification`</sub> | 6 | Methylation from every kind of read: nanopore and PacBio MM/ML tags by strand and haplotype, bisulfite and EM-seq with read-position bias checks, PacBio kinetics (m6A, m4C, 5mC), per-molecule patterns, and the motifs a genome's methyltransferases mark. |
|  | [**Dot plots**](#dotplot)<br><sub>`/mcp/dotplot`</sub> | 2 | Compare two sequences, or many, at a glance for repeats, inversions and rearrangements. |
|  | [**Sequence properties**](#sequence-properties)<br><sub>`/mcp/sequence-properties`</sub> | 1 | Molecular weight under the record's own topology, GC and AT, and the per-symbol census. |
|  | [**cgMLST typing**](#cgmlst)<br><sub>`/mcp/cgmlst`</sub> | 5 | Type a strain for outbreak work: find or fetch a published scheme, or build one from your own genomes, call each strain's core-genome alleles, and count the loci that separate one strain from another. |
| 🧫 Genomics & transcriptomics | [**Variants**](#vcf)<br><sub>`/mcp/vcf`</sub> | 5 | Read a VCF, summarise it, predict each variant's consequence, sort which calls still need Sanger confirmation, and apply a call to the sequence. |
|  | [**Copy number**](#cytogenomics-array)<br><sub>`/mcp/cytogenomics-array`</sub> | 11 | Segment copy number, call gains and losses, LOH, mosaicism and somatic changes, split alleles, and annotate and browse the regions. |
|  | [**RNA-seq & enrichment**](#rnaseq-de)<br><sub>`/mcp/rnaseq-de`</sub> | 6 | Differential expression, then over-representation, GSEA and CAMERA on gene sets you can resolve by name, and the reference genes to use when you validate by qPCR. |
|  | [**Splice junctions**](#splice-junctions)<br><sub>`/mcp/splice-junctions`</sub> | 2 | Which introns RNA reads splice out, which compete, and which clusters change between groups. |
|  | [**RNA editing**](#rna-editing)<br><sub>`/mcp/rna-editing`</sub> | 1 | Positions where the RNA reads differently from the genome, and what each change does to the protein. |
|  | [**Ribosome profiling**](#ribosome-profiling)<br><sub>`/mcp/ribosome-profiling`</sub> | 4 | P-site offsets, 3-nt periodicity, the ORFs a transcript actually translates, frameshifts, stop-codon read-through and short ORFs, regular read-end patterns, and the ping-pong signature of small RNAs. |
|  | [**Single cell**](#single-cell)<br><sub>`/mcp/single-cell`</sub> | 2 | From a count matrix (your own, or a published study found in CELLxGENE or GEO) to quality filters, clusters, a UMAP, the genes that mark each cluster and a suggested cell type. |
| 🧩 Proteins, structures & proteomics | [**Protein properties**](#protein-analysis)<br><sub>`/mcp/protein-analysis`</sub> | 6 | Mass, pI, charge and hydropathy profiles, signal peptides, transmembrane topology and disorder. |
|  | [**Domains & motifs**](#protein-domains)<br><sub>`/mcp/protein-domains`</sub> | 9 | Domains by CDD, SMART, Pfam-style HMMs and DELTA-BLAST, short linear motifs, membrane profile and annotated residue sites. |
|  | [**Protein families**](#protein-families)<br><sub>`/mcp/protein-families`</sub> | 3 | Fetch a protein set, search it for homologues of your query, and cluster it into families at an identity and coverage you choose, with a representative for each. |
|  | [**Protease digest**](#protease-digest)<br><sub>`/mcp/protease-digest`</sub> | 1 | Which peptides an enzyme (trypsin and dozens more) leaves, with masses and coverage. |
|  | [**Proteomics**](#proteomics)<br><sub>`/mcp/proteomics`</sub> | 13 | Peptide and fragment masses, isotope envelopes, a database search of a whole run with trusted matches at a stated false discovery rate, TMT-style reporter quantification, protein inference (including Bayesian), and peptides placed back on the gene they came from. |
|  | [**Metabolomics**](#metabolomics)<br><sub>`/mcp/metabolomics`</sub> | 7 | Untargeted LC-MS from raw runs to meaning: detect and align the ions, remove instrument drift, test which differ between groups, name candidates by accurate mass and MS/MS spectrum, link related molecules, and see which pathways changed. |
|  | [**Antibodies**](#antibody)<br><sub>`/mcp/antibody`</sub> | 9 | Number and type a chain, find CDR canonical classes and liabilities, humanise or graft CDRs, compare antibodies and read position frequencies. |
|  | [**Structure comparison**](#structure-comparison)<br><sub>`/mcp/structure-comparison`</sub> | 5 | Do two chains or complexes share a fold (TM-score), what core a whole family shares, whether a model complex docks like the native one (CAPRI), which known structures share a chain's fold, and where chosen residues sit in it. |
|  | [**Structure files & complexes**](#structures) | 2 | Read a PDB or mmCIF file, and see which antibody residues touch which antigen residues, how close, and how. |
| ⚗️ Chemistry | [**Cheminformatics**](#cheminformatics)<br><sub>`/mcp/cheminformatics`</sub> | 18 | Assess, compare and cluster molecules; tautomers, protonation states and conformers; scaffolds, R-groups, matched pairs and activity cliffs; reactions with atom maps; library search and chemical-space maps. |
| 🧪 Cells & the bench | [**Flow & mass cytometry**](#flow-cytometry)<br><sub>`/mcp/flow-cytometry`</sub> | 32 | From FCS to answer: QC, compensation and spectral unmixing (autofluorescence included), auto-gating, FlowSOM and SPADE clustering, batch normalisation, CyTOF bead normalisation and debarcoding, cell cycle, proliferation and differential abundance. |
|  | [**Bench calculations**](#bench)<br><sub>`/mcp/bench`</sub> | 6 | Dilutions, serial dilutions, mass to moles and copies, master mixes, and buffers with their pH at your temperature. |
|  | [**Curve fitting**](#curve-fitting)<br><sub>`/mcp/curve-fitting`</sub> | 5 | Turn plate-reader numbers into the constant you report, with its confidence interval: IC50 and EC50, Vmax, Km and the inhibition mechanism, growth rate and lag, ELISA concentrations off a standard curve that passes or fails, and a protein's melting shift with a ligand. |
|  | [**Microscopy**](#microscopy)<br><sub>`/mcp/microscopy`</sub> | 5 | Measure the image instead of describing it: count nuclei and cells, size and brightness of each, nucleus-to-cytoplasm ratio, spots and stain overlap, image against image, in 3-D stacks, and cell tracks, speeds and divisions in a movie. |
| 🧰 Everyday work, pipelines & figures | [**Everyday sequence work**](#sequence-basics) | 8 | The small things asked fifty times a day: translate, reverse-complement, GC, ORFs, RNA folding, bacterial promoters and terminators, FASTQ QC. |
|  | [**Pipelines & checks**](#pipelines) | 8 | Chain tools into one reproducible call, and put the checks inside it: a value against a threshold, every row against a rule, filters, summaries and branches. Then export the session as a notebook a colleague can re-run. |
|  | [**Figures**](#figures) | 3 | An alignment, a gel or a tree drawn by the engine, ready for a slide. |
|  | [**Getting data in**](#data-in) | 1 | Bring records into a call: the bundled samples, the files you sent, and what each holds. |
| ➕ More | [**Clone picks**](#clone-picks)<br><sub>`/mcp/clone-picks`</sub> | 1 |  |
|  | [**Design check**](#design-check)<br><sub>`/mcp/design-check`</sub> | 1 |  |
|  | [**Genome comparison**](#genome-comparison)<br><sub>`/mcp/genome-comparison`</sub> | 1 |  |
|  | [**Immune repertoire**](#immune-repertoire)<br><sub>`/mcp/immune-repertoire`</sub> | 5 |  |
|  | [**Strain archive**](#strain-archive)<br><sub>`/mcp/strain-archive`</sub> | 1 |  |
|  | [**Transformation**](#transformation)<br><sub>`/mcp/transformation`</sub> | 1 |  |
|  | [**Variant shortlist**](#variant-shortlist)<br><sub>`/mcp/variant-shortlist`</sub> | 1 |  |

### Every tool, and the question it answers

#### 🔬 Discovery & research

<a id="novelty-discovery"></a>
<details>
<summary><b>Novelty discovery</b> · 22 tools · `https://cadette.by-pm.workers.dev/mcp/novelty-discovery`</summary>

_Turn a hunch into a pre-registered test: flag what is unusual (restriction sites a genome avoids, codon-usage outliers, discordant gene trees, assay oligos drifting away from circulating genomes, annotations a predictor contradicts), run falsification programmes with the false discovery rate controlled, rank the next experiment by what it would teach, test a motif against shuffled sequence, and check whether a paper already reported the finding._

| Tool | Use it to answer |
|---|---|
| **Audit CDS annotations** <br><sub>[`audit_cds_annotations`](docs/tools/design.md#audit_cds_annotations)</sub> | Does every annotated CDS of a map translate cleanly from its own bases and genetic code? |
| **Cancel research run** <br><sub>[`cancel_research_run`](docs/tools/data.md#cancel_research_run)</sub> | Which pending hypotheses of a research run should never run? |
| **Check assay decay** <br><sub>[`check_assay_decay`](docs/tools/analyze.md#check_assay_decay)</sub> | How often do a published assay's oligos mismatch the genomes circulating now, and where in each oligo do the mismatches sit? |
| **Confirm literature hit** <br><sub>[`confirm_literature_hit`](docs/tools/data.md#confirm_literature_hit)</sub> | Has a paper someone read already reported this supported hypothesis? |
| **Describe discovery corpus** <br><sub>[`describe_discovery_corpus`](docs/tools/discovery.md#describe_discovery_corpus)</sub> | What does a discovery corpus hold, before any test is run on it? |
| **Discover annotation contradictions** <br><sub>[`discover_annotation_contradictions`](docs/tools/design.md#discover_annotation_contradictions)</sub> | Which signal peptides or transmembrane segments in reviewed human UniProt does a sequence predictor contradict? |
| **Discover codon outliers** <br><sub>[`discover_codon_outliers`](docs/tools/design.md#discover_codon_outliers)</sub> | Which genes of a genome use synonymous codons in a way the genome's own average does not explain? |
| **Discover defect rates** <br><sub>[`discover_defect_rates`](docs/tools/discovery.md#discover_defect_rates)</sub> | How often does a published plasmid map carry each auditable defect, and is any of them as common as the design errors a published survey measured? |
| **Discover flag rates** <br><sub>[`discover_flag_rates`](docs/tools/discovery.md#discover_flag_rates)</sub> | How often does a corpus of maps carry a cryptic promoter, splice site or synthesis-breaking repeat more extreme than chance? |
| **Discover gene tree discordance** <br><sub>[`discover_gene_tree_discordance`](docs/tools/phylo.md#discover_gene_tree_discordance)</sub> | Which genes' own alignments reject the species tree (Shimodaira-Hasegawa test against its nearest-neighbour rearrangements)? |
| **Discover reference stability** <br><sub>[`discover_reference_stability`](docs/tools/discovery.md#discover_reference_stability)</sub> | Are candidate reference genes more or less variable across human tissues than genes of the same abundance? |
| **Discover site avoidance** <br><sub>[`discover_site_avoidance`](docs/tools/discovery.md#discover_site_avoidance)</sub> | Which exact restriction sites does each sequence carry far less, or far more, often than a stated null predicts? |
| **Discover target validation** <br><sub>[`discover_target_validation`](docs/tools/discovery.md#discover_target_validation)</sub> | Does the evidence in a set of gene-level tables support a hypothesis that one gene drives a phenotype, by sequential falsification? |
| **Discover tree incongruence** <br><sub>[`discover_tree_incongruence`](docs/tools/phylo.md#discover_tree_incongruence)</sub> | Do some loci of a multi-locus alignment have a different history from the rest (incongruence length difference test)? |
| **List research runs** <br><sub>[`list_research_runs`](docs/tools/data.md#list_research_runs)</sub> | Which research runs are there, and what state is each in? |
| **Rank next tests** <br><sub>[`rank_next_tests`](docs/tools/design.md#rank_next_tests)</sub> | Which candidate experiment would teach the most about the hypothesis it is registered against, and how much of it is worth running? |
| **Research run status** <br><sub>[`research_run_status`](docs/tools/data.md#research_run_status)</sub> | What state is a research run in, and what would resuming it do? |
| **Resume research run** <br><sub>[`resume_research_run`](docs/tools/data.md#resume_research_run)</sub> | What verdicts does a research run reach once its failed, deferred and never-attempted hypotheses have run? |
| **Run discovery programme** <br><sub>[`run_discovery_programme`](docs/tools/discovery.md#run_discovery_programme)</sub> | Which pre-registered hypotheses does a program of falsification tests support, with the false discovery rate controlled across all of them? |
| **Test against shuffles** <br><sub>[`test_against_shuffles`](docs/tools/analyze.md#test_against_shuffles)</sub> | Is this motif, fold, reading frame or repeat more, or less, than this sequence's own composition gives by chance? |
| **Test stratified counts** <br><sub>[`test_stratified_counts`](docs/tools/analyze.md#test_stratified_counts)</sub> | Do these two factors go together within groups, and not only because the groups differ in both? |
| **Validate gene trait** <br><sub>[`validate_gene_trait`](docs/tools/discovery.md#validate_gene_trait)</sub> | Does public expression and GWAS evidence support a hypothesis that a gene is involved in a trait, by sequential falsification? |

</details>

<a id="experimental-design"></a>
<details>
<summary><b>Experimental design</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/experimental-design`</summary>

_Before the experiment: how many samples a t-test, ANOVA, proportion or RNA-seq design needs for the power you want, the effect size a pilot supports, and which candidates are best across competing objectives._

| Tool | Use it to answer |
|---|---|
| **Calculate power** <br><sub>[`calculate_power`](docs/tools/design.md#calculate_power)</sub> | How many replicates does a planned test need to detect an effect, or what power, detectable effect or significance level does a fixed design give? |
| **Calculate rnaseq power** <br><sub>[`calculate_rnaseq_power`](docs/tools/design.md#calculate_rnaseq_power)</sub> | How many biological replicates, or how much sequencing depth, does an RNA-seq comparison need to detect a fold change in one gene? |
| **Estimate effect size** <br><sub>[`estimate_effect_size`](docs/tools/design.md#estimate_effect_size)</sub> | How large is the effect in pilot data, standardized, with a confidence interval, ready to size the full experiment? |
| **Plan rnaseq experiment** <br><sub>[`plan_rnaseq_experiment`](docs/tools/pipelines.md#plan_rnaseq_experiment)</sub> | For an RNA-seq experiment testing thousands of genes at a target false discovery rate, how many biological replicates per group are needed, and what power does a given number give? |
| **Rank tradeoffs** <br><sub>[`rank_tradeoffs`](docs/tools/design.md#rank_tradeoffs)</sub> | Which candidates in a table does no other candidate beat on every objective at once, how deep does each of the rest sit, and which candidate beats it? |
| **Simulate rnaseq power** <br><sub>[`simulate_rnaseq_power`](docs/tools/design.md#simulate_rnaseq_power)</sub> | For a two-group RNA-seq experiment analyzed with edgeR, what power and false discovery rate does each number of replicates actually achieve, for genes at each expression level, and how would more sequencing depth chan… |

</details>

<a id="bio-connectors"></a>
<details>
<summary><b>Public data & literature</b> · 20 tools · `https://cadette.by-pm.workers.dev/mcp/bio-connectors`</summary>

_Pull the evidence in: search and fetch records from NCBI, EMBL-EBI, UCSC and UniProt; look up genes, variants, proteins, compounds, trials, ontologies, expression and published single-cell files; search and screen the literature; extract the accessions and values a paper reports, verbatim._

| Tool | Use it to answer |
|---|---|
| **Extract paper facts** <br><sub>[`extract_paper_facts`](docs/tools/data.md#extract_paper_facts)</sub> | Which entities, accessions and reported values does this paper carry, verbatim? |
| **Fetch article** <br><sub>[`fetch_article`](docs/tools/data.md#fetch_article)</sub> | Give me this paper's open-access full text. |
| **Fetch ClinVar VCF** <br><sub>[`fetch_clinvar_vcf`](docs/tools/data.md#fetch_clinvar_vcf)</sub> | Which ClinVar records does this release VCF hold in this region? |
| **Fetch record** <br><sub>[`fetch_record`](docs/tools/data.md#fetch_record)</sub> | Give me this accession's record from the archive named. |
| **Find accessions** <br><sub>[`find_accessions`](docs/tools/data.md#find_accessions)</sub> | Which archive records does this text name? |
| **Find assemblies** <br><sub>[`find_assemblies`](docs/tools/cloning.md#find_assemblies)</sub> | Which published genome assemblies, and which replicons in each, does NCBI hold for this organism? |
| **Find single cell data** <br><sub>[`find_single_cell_data`](docs/tools/data.md#find_single_cell_data)</sub> | Which published single-cell files are there for this tissue, disease or study? |
| **List databases** <br><sub>[`list_databases`](docs/tools/data.md#list_databases)</sub> | Which authoritative databases are available, and what does each cover? |
| **Lookup clinical** <br><sub>[`lookup_clinical`](docs/tools/data.md#lookup_clinical)</sub> | What does the authority named return for this clinical or translational question? |
| **Lookup compound** <br><sub>[`lookup_compound`](docs/tools/chem.md#lookup_compound)</sub> | What does the authority named return for this compound or drug? |
| **Lookup gene** <br><sub>[`lookup_gene`](docs/tools/data.md#lookup_gene)</sub> | What does the authority named return for this gene or genomic region? |
| **Lookup omics** <br><sub>[`lookup_omics`](docs/tools/data.md#lookup_omics)</sub> | What does the authority named return for this omics or regulation record? |
| **Lookup ontology** <br><sub>[`lookup_ontology`](docs/tools/data.md#lookup_ontology)</sub> | What does the authority named return for this ontology term, pathway or cell type? |
| **Lookup protein** <br><sub>[`lookup_protein`](docs/tools/protein.md#lookup_protein)</sub> | What does the authority named return for this protein? |
| **Lookup variant** <br><sub>[`lookup_variant`](docs/tools/variants.md#lookup_variant)</sub> | What does the authority named return for this variant? |
| **Query database** <br><sub>[`query_database`](docs/tools/data.md#query_database)</sub> | What does this authoritative database return for this query? |
| **Screen literature** <br><sub>[`screen_literature`](docs/tools/crispr.md#screen_literature)</sub> | What did this search find, how many were duplicates, which records do the stated rules remove and why, and what is left for a reviewer to screen? |
| **Search literature** <br><sub>[`search_literature`](docs/tools/data.md#search_literature)</sub> | What does the authority named return for this literature search? |
| **Search literature works** <br><sub>[`search_literature_works`](docs/tools/data.md#search_literature_works)</sub> | Which distinct papers do these literature providers return for this query? |
| **Search records** <br><sub>[`search_records`](docs/tools/data.md#search_records)</sub> | Which archive records match this text? |

</details>

<a id="ebi-remote-services"></a>
<details>
<summary><b>BLAST & EMBL-EBI services</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/ebi-remote-services`</summary>

_BLAST your sequences or run EMBL-EBI aligners, then turn the hits into a tree or a similarity network; search and cluster your own protein set with no remote service._

| Tool | Use it to answer |
|---|---|
| **BLAST project sequences** <br><sub>[`blast_project_sequences`](docs/tools/analyze.md#blast_project_sequences)</sub> | Which of this project's own records carry this span, with what E-values? |
| **BLAST search** <br><sub>[`blast_search`](docs/tools/analyze.md#blast_search)</sub> | Which public sequences resemble this one, with what E-values? |
| **Build BLAST hit network** <br><sub>[`build_blast_hit_network`](docs/tools/analyze.md#build_blast_hit_network)</sub> | At this identity cut-off, how many groups do these hits fall into? |
| **Build BLAST hit tree** <br><sub>[`build_blast_hit_tree`](docs/tools/phylo.md#build_blast_hit_tree)</sub> | How do this search's hits relate to each other and to the query? |
| **Collect EBI job** <br><sub>[`collect_ebi_job`](docs/tools/analyze.md#collect_ebi_job)</sub> | What did this EMBL-EBI job find, or is it still running? |
| **EBI align** <br><sub>[`ebi_align`](docs/tools/phylo.md#ebi_align)</sub> | What does the EMBL-EBI reference tool named return for these sequences? |

</details>

<a id="planning"></a>
<details>
<summary><b>Planning & decision support</b> · 4 tools</summary>

_Decide what to do next: whether a target is worth pursuing and on whose evidence, which of several is further along, which assembly chemistry to use and at what cost and risk, a complete knockout or knock-in package, and the variants an expression trial needs._

| Tool | Use it to answer |
|---|---|
| **Compile target dossier** <br><sub>[`compile_target_dossier`](docs/tools/analyze.md#compile_target_dossier)</sub> | Is this gene worth pursuing as a drug target, and on whose evidence? |
| **Compare targets** <br><sub>[`compare_targets`](docs/tools/analyze.md#compare_targets)</sub> | Of these genes, which is further along as a drug target, and on whose evidence? |
| **Rank strategies** <br><sub>[`rank_strategies`](docs/tools/cloning.md#rank_strategies)</sub> | Which assembly chemistries can build a construct from these parts, and what does each cost and risk? |
| **Design knockout package** <br><sub>[`design_knockout_package`](docs/tools/design.md#design_knockout_package)</sub> | What does a complete knockout or knock-in build need: guides, an off-target census, a repair template with arms, screening primers outside the arms, the protocol, and what to buy? |

</details>

#### 🌳 Evolution & genome biology

<a id="phylogenetics"></a>
<details>
<summary><b>Phylogenetics</b> · 8 tools · `https://cadette.by-pm.workers.dev/mcp/phylogenetics`</summary>

_Build a tree the way a paper does: choose the substitution model, infer maximum-likelihood, Bayesian, distance or parsimony trees with support, test which candidate topologies the data reject, then compare, reroot, annotate and export them._

| Tool | Use it to answer |
|---|---|
| **Build tree** <br><sub>[`build_tree`](docs/tools/phylo.md#build_tree)</sub> | What phylogeny do these aligned sequences support, under a distance, parsimony, maximum-likelihood or Bayesian method, with branch support? |
| **Compare trees** <br><sub>[`compare_trees`](docs/tools/phylo.md#compare_trees)</sub> | How far apart are these trees over the same taxa, and what topology do they share? |
| **Export tree** <br><sub>[`export_tree`](docs/tools/phylo.md#export_tree)</sub> | What does this tree look like in Newick, NEXUS, PhyloXML or NeXML? |
| **Select substitution model** <br><sub>[`select_substitution_model`](docs/tools/phylo.md#select_substitution_model)</sub> | Which substitution model do these data prefer, by AIC, AICc or BIC with Akaike weights? |
| **Test tree topologies** <br><sub>[`test_tree_topologies`](docs/tools/phylo.md#test_tree_topologies)</sub> | Of these candidate trees, which does the alignment reject, by the AU test and its companions? |
| **Transform tree** <br><sub>[`transform_tree`](docs/tools/phylo.md#transform_tree)</sub> | What does this tree look like re-rooted, pruned, ladderized, or with weak branches collapsed? |
| **Tree statistics** <br><sub>[`tree_statistics`](docs/tools/phylo.md#tree_statistics)</sub> | What shape does this tree have: tips, height, balance, the gamma statistic, lineages through time, and the patristic distances? |
| **Tree taxon annotations** <br><sub>[`tree_taxon_annotations`](docs/tools/design.md#tree_taxon_annotations)</sub> | What does this NeXML file say about each of its taxa? |

</details>

<a id="selection-dnds"></a>
<details>
<summary><b>Selection (dN/dS)</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/selection-dnds`</summary>

_Measure selection on coding sequences: pairwise dN/dS, codon site and branch-site models that name the codons under positive selection, the McDonald-Kreitman test within and between species, and πN/πS inside a pooled sample._

| Tool | Use it to answer |
|---|---|
| **Codon pattern null** <br><sub>[`codon_pattern_null`](docs/tools/design.md#codon_pattern_null)</sub> | Is this arrangement of codons beyond chance, given the protein it spells and the codons it spells it with? |
| **Codon site models** <br><sub>[`codon_site_models`](docs/tools/design.md#codon_site_models)</sub> | Does any site, or any site on one lineage, show more amino-acid-changing change than silent change, and which codons are they? |
| **Estimate dN dS** <br><sub>[`estimate_dn_ds`](docs/tools/analyze.md#estimate_dn_ds)</sub> | How fast have these coding sequences changed at amino-acid-altering sites relative to silent ones, pair by pair? |
| **Estimate pool pin pis** <br><sub>[`estimate_pool_pin_pis`](docs/tools/analyze.md#estimate_pool_pin_pis)</sub> | Is each gene's within-sample diversity skewed toward amino-acid changes (πN/πS > 1) or away from them (purifying selection)? |
| **McDonald Kreitman test** <br><sub>[`mcdonald_kreitman_test`](docs/tools/analyze.md#mcdonald_kreitman_test)</sub> | Is the ratio of amino-acid-changing to silent change the same within a species as between species, or has selection moved it? |

</details>

<a id="repeats-mobile-elements"></a>
<details>
<summary><b>Repeats & mobile elements</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/repeats-mobile-elements`</summary>

_Find what a sequence repeats and where a mobile element ends: tandem arrays, inverted repeats and palindromes, direct repeats, transposon ends with their target-site duplication, whether reads show the element present or excised, and telomeric ends._

| Tool | Use it to answer |
|---|---|
| **Find repeats** <br><sub>[`find_repeats`](docs/tools/analyze.md#find_repeats)</sub> | Where does this sequence repeat itself: which stems can fold back, which stretches are palindromic across a loop, which are tandem arrays of a period, which stretches occur again elsewhere in the same orientation, whe… |

</details>

<a id="genetic-code"></a>
<details>
<summary><b>Genetic code inference</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/genetic-code`</summary>

_Read which genetic code a genome really uses off its own sequence (mitochondria, ciliates, Mycoplasma, metagenomes) before translating, optimising or calling variant effects with the wrong one._

| Tool | Use it to answer |
|---|---|
| **Infer genetic code** <br><sub>[`infer_genetic_code`](docs/tools/analyze.md#infer_genetic_code)</sub> | What does each of the 64 codons mean in this genome, which of them depart from the standard code, and which published translation table is it nearest? |

</details>

<a id="gene-finding"></a>
<details>
<summary><b>Gene finding</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/gene-finding`</summary>

_Annotate a raw prokaryotic or viral contig: protein-coding, tRNA, tmRNA and other non-coding RNA genes, ready for every other tool._

| Tool | Use it to answer |
|---|---|
| **Find genes** <br><sub>[`find_genes`](docs/tools/analyze.md#find_genes)</sub> | Where are the protein-coding, tRNA, tmRNA and other non-coding RNA genes on this unannotated prokaryotic sequence? |

</details>

<a id="population-genetics"></a>
<details>
<summary><b>Population genetics</b> · 14 tools · `https://cadette.by-pm.workers.dev/mcp/population-genetics`</summary>

_From a VCF and a population map: per-site statistics, linkage disequilibrium, Fst, nucleotide diversity, genotype PCA and ancestry proportions. From long reads: which alleles share a chromosome copy (diploid or polyploid), and which haplotype each read came from._

| Tool | Use it to answer |
|---|---|
| **Compare phasings** <br><sub>[`compare_phasings`](docs/tools/sequencing.md#compare_phasings)</sub> | How far apart are two phasings of one sample, and where do they disagree? |
| **Genotype from reads** <br><sub>[`genotype_from_reads`](docs/tools/sequencing.md#genotype_from_reads)</sub> | What genotype do the reads support at each variant, how sure is that, and where does it disagree with the calls I have? |
| **Genotype PCA** <br><sub>[`genotype_pca`](docs/tools/analyze.md#genotype_pca)</sub> | What population structure do these genotypes show in their principal components, and how many components stand above noise? |
| **Haplotag reads** <br><sub>[`haplotag_reads`](docs/tools/sequencing.md#haplotag_reads)</sub> | Which haplotype did each read come from? |
| **Linkage disequilibrium** <br><sub>[`linkage_disequilibrium`](docs/tools/analyze.md#linkage_disequilibrium)</sub> | How much linkage disequilibrium is there between each pair of biallelic sites, and which sites survive pruning? |
| **Phase from tagged reads** <br><sub>[`phase_from_tagged_reads`](docs/tools/sequencing.md#phase_from_tagged_reads)</sub> | Which haplotype carries each allele of the variants the first phasing left unphased? |
| **Phase haplotypes** <br><sub>[`phase_haplotypes`](docs/tools/sequencing.md#phase_haplotypes)</sub> | Which alleles of each heterozygous variant sit on the same chromosome copy, and over which stretches can that be said? |
| **Phase polyploid haplotypes** <br><sub>[`phase_polyploid_haplotypes`](docs/tools/sequencing.md#phase_polyploid_haplotypes)</sub> | Which alleles sit together on each chromosome copy of a triploid, tetraploid or higher sample, and where does that become uncertain? |
| **Population ancestry** <br><sub>[`population_ancestry`](docs/tools/variants.md#population_ancestry)</sub> | What mixture of K ancestral populations does each sample look like, and which K does cross-entropy prefer? |
| **Population diversity** <br><sub>[`population_diversity`](docs/tools/variants.md#population_diversity)</sub> | How diverse is each population along this region, does its site-frequency spectrum depart from neutral equilibrium (Tajima's D), and how divergent are the populations from each other? |
| **Population Fst** <br><sub>[`population_fst`](docs/tools/variants.md#population_fst)</sub> | How differentiated are these populations, per site and averaged, with a jackknife standard error? |
| **Population site stats** <br><sub>[`population_site_stats`](docs/tools/variants.md#population_site_stats)</sub> | What are this call set's per-site and per-sample genotype statistics, including heterozygosity, F and the exact Hardy-Weinberg test? |
| **Remove phasing** <br><sub>[`remove_phasing`](docs/tools/sequencing.md#remove_phasing)</sub> | What are these calls with no phase in them? |
| **Split reads by haplotype** <br><sub>[`split_reads_by_haplotype`](docs/tools/sequencing.md#split_reads_by_haplotype)</sub> | Which reads belong to each haplotype, as separate files? |

</details>

#### 🧬 Cloning & construct design

<a id="plasmid-editor"></a>
<details>
<summary><b>Plasmid map</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/plasmid-editor`</summary>

_See how often each enzyme cuts the map you are editing, to pick single and double cutters at a glance._

| Tool | Use it to answer |
|---|---|
| **Enzyme cut counts** <br><sub>[`enzyme_cut_counts`](docs/tools/analyze.md#enzyme_cut_counts)</sub> | How many times does each enzyme cut this molecule? |

</details>

<a id="digest-gel"></a>
<details>
<summary><b>Digests & gels</b> · 10 tools · `https://cadette.by-pm.workers.dev/mcp/digest-gel`</summary>

_Plan the diagnostic digest: sites (with star activity and methylation blocking), NEB buffer and temperature, the fragments, and a virtual gel lane or a whole plate before you pour one. Afterwards, size the bands on the gel photograph and see which predicted fragment each one is._

| Tool | Use it to answer |
|---|---|
| **Account measured bands** <br><sub>[`account_measured_bands`](docs/tools/analyze.md#account_measured_bands)</sub> | Which predicted fragment does each measured band account for, and what is missing? |
| **Check methylation block** <br><sub>[`check_methylation_block`](docs/tools/cloning.md#check_methylation_block)</sub> | Does the host's methylation block these enzymes at each of their sites on this molecule? |
| **Digest fragments** <br><sub>[`digest_fragments`](docs/tools/cloning.md#digest_fragments)</sub> | Which fragments, with which ends, does a digest of this molecule produce? |
| **Digest reaction conditions** <br><sub>[`digest_reaction_conditions`](docs/tools/cloning.md#digest_reaction_conditions)</sub> | Which buffer, temperature, cofactors and heat inactivation does a digest with these enzymes need, by NEB's own data? |
| **Find restriction sites** <br><sub>[`find_restriction_sites`](docs/tools/cloning.md#find_restriction_sites)</sub> | Where do these enzymes cut this molecule, on which strand, and what end does each cut leave? |
| **Find star sites** <br><sub>[`find_star_sites`](docs/tools/cloning.md#find_star_sites)</sub> | Where else could these enzymes cut this molecule under star conditions, by REBASE's star-activity list and its one-base rule? |
| **Plan diagnostic digest** <br><sub>[`plan_diagnostic_digest`](docs/tools/cloning.md#plan_diagnostic_digest)</sub> | Which digest shows whether this clone is the right one, and what will I see if it is not? |
| **Read gel image** <br><sub>[`read_gel_image`](docs/tools/cloning.md#read_gel_image)</sub> | What sizes are the bands on this gel photograph, and do they match the digest planned? |
| **Run gel lane** <br><sub>[`run_gel_lane`](docs/tools/cloning.md#run_gel_lane)</sub> | Which bands, and in which DNA form, does a ladder, plasmid, digest or PCR lane of this molecule give? |
| **Run gel plate** <br><sub>[`run_gel_plate`](docs/tools/cloning.md#run_gel_plate)</sub> | Where does each band run on this agarose gel, lane by lane? |

</details>

<a id="ligation"></a>
<details>
<summary><b>Ligation</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/ligation`</summary>

_Simulate a ligation or a one-pot restriction–ligation and see which products the ends allow._

| Tool | Use it to answer |
|---|---|
| **Ligate fragments** <br><sub>[`ligate_fragments`](docs/tools/cloning.md#ligate_fragments)</sub> | What products do these fragments make when their ends are ligated (after any per-fragment digest)? |
| **Restriction ligate** <br><sub>[`restriction_ligate`](docs/tools/cloning.md#restriction_ligate)</sub> | What products survive a one-pot restriction-ligation, where re-formed sites are cut again? |

</details>

<a id="gibson"></a>
<details>
<summary><b>Gibson & LIC</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/gibson`</summary>

_Plan Gibson, multi-insert and ligation-independent cloning: primers with Tm-matched overlaps, the assembled product, and combinatorial libraries member by member._

| Tool | Use it to answer |
|---|---|
| **Assemble multiple inserts** <br><sub>[`assemble_multiple_inserts`](docs/tools/cloning.md#assemble_multiple_inserts)</sub> | Which construct does this backbone, opened at several sites, make with these inserts placed at once? |
| **Design combinatorial library** <br><sub>[`design_combinatorial_library`](docs/tools/cloning.md#design_combinatorial_library)</sub> | Which constructs does this set of part bins make, member by member, and which combinations did a design rule forbid? |
| **Design Gibson primers** <br><sub>[`design_gibson_primers`](docs/tools/cloning.md#design_gibson_primers)</sub> | Which primers amplify each fragment with the 5' overhang that fuses it to its neighbour, Tm-matched within each pair? |
| **Design ligation independent primers** <br><sub>[`design_ligation_independent_primers`](docs/tools/cloning.md#design_ligation_independent_primers)</sub> | Which primers amplify each fragment with the arm that makes a junction this method's chemistry can close, and is that arm one its own authority stands behind? |
| **Gibson assemble** <br><sub>[`gibson_assemble`](docs/tools/cloning.md#gibson_assemble)</sub> | What construct do these fragments make when they are joined by their terminal homology (Gibson, NEBuilder, In-Fusion)? |
| **Ligation independent clone** <br><sub>[`ligation_independent_clone`](docs/tools/cloning.md#ligation_independent_clone)</sub> | What does this set of fragments give under LIC, SLIC, In-Fusion, CPEC or USER, and is the homology arm one the method's own authority stands behind? |

</details>

<a id="golden-gate"></a>
<details>
<summary><b>Golden Gate & MoClo</b> · 8 tools · `https://cadette.by-pm.workers.dev/mcp/golden-gate`</summary>

_Golden Gate end to end: domesticate internal sites, add fusion-site primers, choose high-fidelity overhang sets or split points, check the parts, simulate the assembly and report it._

| Tool | Use it to answer |
|---|---|
| **Build assembly report** <br><sub>[`build_assembly_report`](docs/tools/cloning.md#build_assembly_report)</sub> | What does DnaCauldron's assembly report say about this assembly result? |
| **Check Golden Gate parts** <br><sub>[`check_golden_gate_parts`](docs/tools/cloning.md#check_golden_gate_parts)</sub> | Which of each part's Type-IIS sites are the flanking sites the assembly needs and which are internal sites that will mis-cut it? |
| **Design fusion site primers** <br><sub>[`design_fusion_site_primers`](docs/tools/cloning.md#design_fusion_site_primers)</sub> | Which primers add a Type-IIS site, spacer and chosen overhang to a part on a Tm-matched annealing footprint? |
| **Design overhang set** <br><sub>[`design_overhang_set`](docs/tools/cloning.md#design_overhang_set)</sub> | Which overhang set of a given size ligates with high fidelity by measured data, keeping any junctions that cannot change? |
| **Design split sites** <br><sub>[`design_split_sites`](docs/tools/cloning.md#design_split_sites)</sub> | Where should one sequence be cut into Golden Gate fragments so that the overhangs the cuts create ligate efficiently and faithfully? |
| **Domesticate part** <br><sub>[`domesticate_part`](docs/tools/cloning.md#domesticate_part)</sub> | Which silent codon changes remove a part's internal Type-IIS sites without changing its protein? |
| **Golden Gate assemble** <br><sub>[`golden_gate_assemble`](docs/tools/cloning.md#golden_gate_assemble)</sub> | What construct do these parts make in a Type-IIS (Golden Gate, MoClo) reaction? |
| **Score overhang fidelity** <br><sub>[`score_overhang_fidelity`](docs/tools/cloning.md#score_overhang_fidelity)</sub> | What fraction of assemblies will ligate every junction correctly with this overhang set, by measured T4 ligase data? |

</details>

<a id="recombination"></a>
<details>
<summary><b>Recombination</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/recombination`</summary>

_Gateway BP/LR, Cre/loxP, integrases and homology arms: the product before the reaction is set up._

| Tool | Use it to answer |
|---|---|
| **Recombine** <br><sub>[`recombine`](docs/tools/cloning.md#recombine)</sub> | What products does a site-specific or homologous recombination between these molecules give (Gateway BP/LR, Cre/loxP, a serine integrase, homology arms, CRISPR knock-in)? |

</details>

<a id="assembly-plan"></a>
<details>
<summary><b>Assembly plans</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/assembly-plan`</summary>

_Simulate a multi-level assembly plan, each level's products becoming the next level's parts._

| Tool | Use it to answer |
|---|---|
| **Assembly plan simulate** <br><sub>[`assembly_plan_simulate`](docs/tools/cloning.md#assembly_plan_simulate)</sub> | What final construct does a multi-level assembly plan give, each level's products becoming the next level's parts? |

</details>

<a id="auto-annotate"></a>
<details>
<summary><b>Annotation</b> · 4 tools · `https://cadette.by-pm.workers.dev/mcp/auto-annotate`</summary>

_Find the known parts a sequence carries (origins, markers, tags, lox and att sites), the iGEM part that matches it exactly, its insertion sequences, and the motifs a set of sequences shares._

| Tool | Use it to answer |
|---|---|
| **Auto annotate** <br><sub>[`auto_annotate`](docs/tools/design.md#auto_annotate)</sub> | Which known parts (vector elements, origins, markers, tags, lox and att sites) does this sequence carry, and where? |
| **Discover motifs** <br><sub>[`discover_motifs`](docs/tools/protein.md#discover_motifs)</sub> | Which ungapped motifs do these sequences share more than chance allows, where are their sites, and which known transcription factors do they look like? |
| **Find insertion sequences** <br><sub>[`find_insertion_sequences`](docs/tools/analyze.md#find_insertion_sequences)</sub> | Which insertion sequences does this record carry, of which families, where exactly do they start and end, and which are whole enough to move? |
| **Match part by sequence** <br><sub>[`match_part_by_sequence`](docs/tools/analyze.md#match_part_by_sequence)</sub> | Which published iGEM part carries exactly these bases? |

</details>

<a id="file-format-compatibility"></a>
<details>
<summary><b>Feature files</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/file-format-compatibility`</summary>

_Lay a GTF's features onto a record and see which ones do not fit._

| Tool | Use it to answer |
|---|---|
| **Apply feature file** <br><sub>[`apply_feature_file`](docs/tools/data.md#apply_feature_file)</sub> | Which features from this GTF land on the record, and which do not fit? |

</details>

<a id="provenance"></a>
<details>
<summary><b>Construct provenance</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/provenance`</summary>

_Recover what a construct was built from, compare two builds step by step, and write the build as a numbered bench protocol._

| Tool | Use it to answer |
|---|---|
| **Assemble construct dossier** <br><sub>[`assemble_construct_dossier`](docs/tools/cloning.md#assemble_construct_dossier)</sub> | What is the complete, evidenced record of this construct, and what is missing from it? |
| **Compare constructions** <br><sub>[`compare_constructions`](docs/tools/pipelines.md#compare_constructions)</sub> | Were these two constructs built the same way, step by step? |
| **Export construction record** <br><sub>[`export_construction_record`](docs/tools/pipelines.md#export_construction_record)</sub> | Write this construct's recorded build as the document named. |
| **Get construction history** <br><sub>[`get_construction_history`](docs/tools/pipelines.md#get_construction_history)</sub> | What was this construct built from, by which recorded operations? |
| **History protocol** <br><sub>[`history_protocol`](docs/tools/data.md#history_protocol)</sub> | What numbered bench protocol does a construct's build history describe? |

</details>

<a id="interoperability"></a>
<details>
<summary><b>Submission & export</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/interoperability`</summary>

_Get a record out the door: NCBI GenBank and ENA submission sets, an Addgene deposit sheet, a publication-ready map._

| Tool | Use it to answer |
|---|---|
| **Build addgene deposit** <br><sub>[`build_addgene_deposit`](docs/tools/pipelines.md#build_addgene_deposit)</sub> | Fill Addgene's deposit spreadsheet from this record. |
| **Build deposit pack** <br><sub>[`build_deposit_pack`](docs/tools/pipelines.md#build_deposit_pack)</sub> | What does Addgene need to accept this construct, and what is still missing? |
| **Build ENA submission** <br><sub>[`build_ena_submission`](docs/tools/design.md#build_ena_submission)</sub> | What flat file and manifest does ENA's Webin-CLI take for this record, and what would its validator refuse? |
| **Build GenBank submission** <br><sub>[`build_genbank_submission`](docs/tools/design.md#build_genbank_submission)</sub> | What submission set (fasta with source modifiers and a feature table) does NCBI's table2asn take for this record, and what had to be refused or migrated? |
| **Export map SVG** <br><sub>[`export_map_svg`](docs/tools/pipelines.md#export_map_svg)</sub> | What does this molecule's map look like as a publication figure, circular or linear? |

</details>

#### 🔥 Primers, PCR & qPCR

<a id="primer-designer"></a>
<details>
<summary><b>Primer design</b> · 15 tools · `https://cadette.by-pm.workers.dev/mcp/primer-designer`</summary>

_Primers for every kind of PCR (standard, sequencing, bisulfite, degenerate and CODEHOP, LAMP), checked for structure, SNPs under the 3' end and specificity, screened as a set against several templates, and laid out as a plate order or an oligo-pool file._

| Tool | Use it to answer |
|---|---|
| **Build oligo order pack** <br><sub>[`build_oligo_order_pack`](docs/tools/cloning.md#build_oligo_order_pack)</sub> | What exactly do I upload to order these oligos, and what in the design cannot be ordered as it stands? |
| **Check primer specificity** <br><sub>[`check_primer_specificity`](docs/tools/analyze.md#check_primer_specificity)</sub> | Do these primer pairs make products off their template, and which pair ranks best by it? |
| **Design bisulfite primers** <br><sub>[`design_bisulfite_primers`](docs/tools/amplify.md#design_bisulfite_primers)</sub> | Which BSP or MSP primers work on the bisulfite-converted strands, and where are the CpG islands? |
| **Design CODEHOP** <br><sub>[`design_codehop`](docs/tools/amplify.md#design_codehop)</sub> | Which hybrid degenerate-core primers does a block of aligned protein give, for homologues too diverged for nucleotide design? |
| **Design degenerate primers** <br><sub>[`design_degenerate_primers`](docs/tools/amplify.md#design_degenerate_primers)</sub> | Which degenerate primers amplify every member of this aligned family, and how much of it does each cover? |
| **Design LAMP primers** <br><sub>[`design_lamp_primers`](docs/tools/amplify.md#design_lamp_primers)</sub> | Which four core LAMP oligos, and optional loop primers, does this template give, judged against PrimerExplorer V5's criteria? |
| **Design oligo plate order** <br><sub>[`design_oligo_plate_order`](docs/tools/design.md#design_oligo_plate_order)</sub> | In which wells, in the supplier's own fill order, does an oligo set go on a plate order? |
| **Design primer pairs** <br><sub>[`design_primer_pairs`](docs/tools/amplify.md#design_primer_pairs)</sub> | Which primer pairs in this window score best on Tm, dimers, hairpins, 3' stability, repeats, clamp and specificity under these weights? |
| **Design primers** <br><sub>[`design_primers`](docs/tools/amplify.md#design_primers)</sub> | Which primer pair amplifies this region, at what Tm, annealing temperature and cycling programme? |
| **Design sequencing primers** <br><sub>[`design_sequencing_primers`](docs/tools/amplify.md#design_sequencing_primers)</sub> | Which walk of primers reads this whole region, with what overlap, and what cannot be reached? |
| **Find primer SNPs** <br><sub>[`find_primer_snps`](docs/tools/analyze.md#find_primer_snps)</sub> | Which known dbSNP variants sit under these primers, and how far is each from the 3' end? |
| **Prepare oligo pool** <br><sub>[`prepare_oligo_pool`](docs/tools/cloning.md#prepare_oligo_pool)</sub> | What file do I upload to order these oligos as a Twist pool? |
| **Primer check** <br><sub>[`primer_check`](docs/tools/amplify.md#primer_check)</sub> | Where does a primer anneal on this molecule, and how well does each site match? |
| **Screen oligo structure** <br><sub>[`screen_oligo_structure`](docs/tools/crispr.md#screen_oligo_structure)</sub> | Which oligos in a set form hairpins, self-dimers or cross-dimers, at any position and at the 3' end? |
| **Screen primer library** <br><sub>[`screen_primer_library`](docs/tools/crispr.md#screen_primer_library)</sub> | Which primers in this set give a clean product on these templates, and which pair distinguishes them? |

</details>

<a id="pcr"></a>
<details>
<summary><b>PCR simulation</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/pcr`</summary>

_Run the PCR on paper: product, RT-PCR, fusion and multiplex PCR, and the thermocycler program to run it._

| Tool | Use it to answer |
|---|---|
| **Analyze rt PCR** <br><sub>[`analyze_rt_pcr`](docs/tools/analyze.md#analyze_rt_pcr)</sub> | Does this primer pair span an exon junction, and would genomic DNA amplify too? |
| **Fusion PCR** <br><sub>[`fusion_pcr`](docs/tools/amplify.md#fusion_pcr)</sub> | What single product does overlap-extension PCR give from fragments that share terminal homology? |
| **Multiplex PCR** <br><sub>[`multiplex_pcr`](docs/tools/amplify.md#multiplex_pcr)</sub> | What does a primer pool do on these templates: products, off-target binding, template-distinguishing pairs, and the dimer matrix? |
| **PCR amplify** <br><sub>[`pcr_amplify`](docs/tools/amplify.md#pcr_amplify)</sub> | What product does this primer pair amplify from the template? |
| **Plan thermocycler program** <br><sub>[`plan_thermocycler_program`](docs/tools/cloning.md#plan_thermocycler_program)</sub> | What cycling program does this amplicon need on this polymerase, by its manufacturer's protocol? |

</details>

<a id="tm-conditions"></a>
<details>
<summary><b>Melting temperature</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/tm-conditions`</summary>

_An oligo's Tm in your buffer, step by step, and a molecule's full melt profile with its HRM peaks._

| Tool | Use it to answer |
|---|---|
| **Melt profile** <br><sub>[`melt_profile`](docs/tools/qpcr.md#melt_profile)</sub> | How does this molecule melt: the helicity curve, its Tm50, and the domains that melt together behind each HRM peak? |
| **Melting temperature** <br><sub>[`melting_temperature`](docs/tools/qpcr.md#melting_temperature)</sub> | What is this oligo's melting temperature in this buffer under this model, step by step? |

</details>

<a id="qpcr"></a>
<details>
<summary><b>qPCR & digital PCR</b> · 21 tools · `https://cadette.by-pm.workers.dev/mcp/qpcr`</summary>

_From assay design to the figure: TaqMan and Scorpion checks, the standard to order and its dilutions, Cq calling, ΔΔCq with propagated uncertainty, several reference genes across several plates, detection and quantification limits, melt curves, RDML and EDS runs, ddPCR droplet gating and a MIQE checklist._

| Tool | Use it to answer |
|---|---|
| **Analyze melt curves** <br><sub>[`analyze_melt_curves`](docs/tools/qpcr.md#analyze_melt_curves)</sub> | What is each reaction's melting temperature, and does its melt show the product, an artifact, or no amplification? |
| **Bootstrap Cq** <br><sub>[`bootstrap_cq`](docs/tools/qpcr.md#bootstrap_cq)</sub> | How tightly do one reaction's observations pin down its Cq, efficiency and fitted coefficients? |
| **Call Cq** <br><sub>[`call_cq`](docs/tools/qpcr.md#call_cq)</sub> | What is each reaction's Cq and amplification efficiency, read off a fitted sigmoid under a named Cq definition? |
| **Check qPCR multiplex** <br><sub>[`check_qpcr_multiplex`](docs/tools/qpcr.md#check_qpcr_multiplex)</sub> | Which of these qPCR assays can be pooled in one reaction, and which pair clashes? |
| **Check scorpion stem** <br><sub>[`check_scorpion_stem`](docs/tools/design.md#check_scorpion_stem)</sub> | Does a Scorpion probe's stem melt below the loop-target duplex by the margin the design needs? |
| **Classify droplets** <br><sub>[`classify_droplets`](docs/tools/qpcr.md#classify_droplets)</sub> | Which population (NN, NP, PN, PP) does each two-channel ddPCR droplet belong to, under a fixed grid, k-means or a k-nearest-neighbour vote? |
| **Design qPCR assay** <br><sub>[`design_qpcr_assay`](docs/tools/qpcr.md#design_qpcr_assay)</sub> | Which primer pair and hydrolysis probe make a qPCR assay on this target, ranked by penalty? |
| **Discover reference concordance** <br><sub>[`discover_reference_concordance`](docs/tools/discovery.md#discover_reference_concordance)</sub> | Does a reference-gene stability ranking hold across conditions, and which candidates rank well everywhere? |
| **Estimate detection limits** <br><sub>[`estimate_detection_limits`](docs/tools/analyze.md#estimate_detection_limits)</sub> | How few copies does this qPCR assay detect reliably, and how few can it still count? |
| **Gate droplets** <br><sub>[`gate_droplets`](docs/tools/qpcr.md#gate_droplets)</sub> | What is the template concentration in each ddPCR well, from the raw droplet amplitudes rather than the instrument's count? |
| **MIQE checklist** <br><sub>[`miqe_checklist`](docs/tools/analyze.md#miqe_checklist)</sub> | Which MIQE 2.0 items does a qPCR paper provide, and where, or why are they omitted? |
| **Normalize across runs** <br><sub>[`normalize_across_runs`](docs/tools/analyze.md#normalize_across_runs)</sub> | How much is each target changed against the controls, once several reference genes and the differences between plates are accounted for? |
| **Plan qPCR standards** <br><sub>[`plan_qpcr_standards`](docs/tools/qpcr.md#plan_qpcr_standards)</sub> | What DNA do I order as the standard for this assay, and how do I dilute it to known copies per reaction? |
| **Propagate uncertainty** <br><sub>[`propagate_uncertainty`](docs/tools/qpcr.md#propagate_uncertainty)</sub> | How uncertain is a reported qPCR quantity, given the uncertainty of each measurement in it, and which measurement contributes most? |
| **Quantify dPCR** <br><sub>[`quantify_dpcr`](docs/tools/qpcr.md#quantify_dpcr)</sub> | What is the absolute concentration of a target from digital PCR partition counts, with a confidence interval? |
| **Quantify PCR for publication** <br><sub>[`quantify_pcr_for_publication`](docs/tools/analyze.md#quantify_pcr_for_publication)</sub> | Which of these qPCR and digital PCR results can be published, with what uncertainty, and what must be reported with them? |
| **Rank reference genes** <br><sub>[`rank_reference_genes`](docs/tools/analyze.md#rank_reference_genes)</sub> | Which candidate reference genes are most stable on this plate, by geNorm, NormFinder, BestKeeper, comparative delta-Ct and their consensus? |
| **Read eds run** <br><sub>[`read_eds_run`](docs/tools/analyze.md#read_eds_run)</sub> | What run, plate, dyes and amplification curves does this QuantStudio .eds hold? |
| **Read RDML run** <br><sub>[`read_rdml_run`](docs/tools/qpcr.md#read_rdml_run)</sub> | What does an RDML export hold, and what are one run's curves, Cq values, melts and partition counts as tables? |
| **Relative expression** <br><sub>[`relative_expression`](docs/tools/analyze.md#relative_expression)</sub> | How much does a gene's expression change between groups, by delta-delta-Ct, delta-Ct or the standard-curve model, with a significance test on request? |
| **Simulate TaqMan curve** <br><sub>[`simulate_taqman_curve`](docs/tools/qpcr.md#simulate_taqman_curve)</sub> | What amplification curve and Cq will a singleplex hydrolysis-probe qPCR assay draw, from its sequences and thermocycling programme? |

</details>

<a id="fragment-analysis"></a>
<details>
<summary><b>Fragment analysis</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/fragment-analysis`</summary>

_Size each peak of a capillary fragment run against its own size standard._

| Tool | Use it to answer |
|---|---|
| **Size fragments** <br><sub>[`size_fragments`](docs/tools/analyze.md#size_fragments)</sub> | What size in bases is each peak of this fragment run, against its own size standard? |

</details>

#### ✂️ Genome editing & mutagenesis

<a id="crispr"></a>
<details>
<summary><b>CRISPR</b> · 15 tools · `https://cadette.by-pm.workers.dev/mcp/crispr`</summary>

_Design and score guides (DeepHF, DeepSpCas9, Rule Set 3), survey off-targets, fold the guide, plan pooled libraries, analyse screens, quantify edits from traces with TIDE-style decomposition, and find which phages a genome's own CRISPR spacers target._

| Tool | Use it to answer |
|---|---|
| **CRISPR analyze screen** <br><sub>[`crispr_analyze_screen`](docs/tools/crispr.md#crispr_analyze_screen)</sub> | Which genes are hits in a pooled CRISPR screen, by gene-level Bayes factor? |
| **CRISPR design guides** <br><sub>[`crispr_design_guides`](docs/tools/crispr.md#crispr_design_guides)</sub> | Which CRISPR guides can be made against this target, and how good is each one on-target and off-target? |
| **CRISPR design library** <br><sub>[`crispr_design_library`](docs/tools/crispr.md#crispr_design_library)</sub> | Which oligos should be ordered for an sgRNA pool against these targets, with the vector's overhangs and optional barcodes? |
| **CRISPR quantify edits** <br><sub>[`crispr_quantify_edits`](docs/tools/crispr.md#crispr_quantify_edits)</sub> | How much of the edited population carries which indels, from a control and an edited trace (ICE)? |
| **CRISPR score DeepHF** <br><sub>[`crispr_score_deephf`](docs/tools/crispr.md#crispr_score_deephf)</sub> | What knockout efficiency does DeepHF predict for each guide under this nuclease and promoter? |
| **CRISPR score DeepSpCas9** <br><sub>[`crispr_score_deepspcas9`](docs/tools/crispr.md#crispr_score_deepspcas9)</sub> | What indel frequency does DeepSpCas9 predict for each 30-nt context? |
| **CRISPR score rule set 3** <br><sub>[`crispr_score_rule_set_3`](docs/tools/crispr.md#crispr_score_rule_set_3)</sub> | What does Rule Set 3 predict for each guide, under the tracrRNA it will be expressed with? |
| **Design knock in donor** <br><sub>[`design_knock_in_donor`](docs/tools/design.md#design_knock_in_donor)</sub> | What exact molecule do I order to make this edit by homology-directed repair, and will the vendor make it? |
| **Find CRISPR spacer targets** <br><sub>[`find_crispr_spacer_targets`](docs/tools/crispr.md#find_crispr_spacer_targets)</sub> | Which phages, plasmids or host loci do this genome's CRISPR spacers target, and what motif flanks the protospacers? |
| **Fold guide** <br><sub>[`fold_guide`](docs/tools/crispr.md#fold_guide)</sub> | Does a spacer base-pair into its sgRNA scaffold, and what does the whole guide RNA fold into? |
| **List sgRNA scaffolds** <br><sub>[`list_sgrna_scaffolds`](docs/tools/crispr.md#list_sgrna_scaffolds)</sub> | Which sgRNA scaffolds has this workbench sourced, for which nucleases, from which publication? |
| **Screen guides** <br><sub>[`screen_guides`](docs/tools/crispr.md#screen_guides)</sub> | Which guide spacers fail the pre-acceptance screens: GC, self-complementary hairpins, and hairpins against the sgRNA backbone? |
| **Search off targets** <br><sub>[`search_off_targets`](docs/tools/crispr.md#search_off_targets)</sub> | Which sites in this sequence could a guide also cut, and how specific is the guide within it? |
| **Survey off targets** <br><sub>[`survey_off_targets`](docs/tools/crispr.md#survey_off_targets)</sub> | How many off-target sites, by mismatch class, does each of these spacers have in this sequence? |
| **TIDE quantify indels** <br><sub>[`tide_quantify_indels`](docs/tools/crispr.md#tide_quantify_indels)</sub> | How abundant is each indel size in the edited population (TIDE)? |

</details>

<a id="mutagenesis"></a>
<details>
<summary><b>Mutagenesis</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/mutagenesis`</summary>

_Primers for point, multi-site, indel, codon-tiling and saturation mutagenesis, and the predicted effect of the change._

| Tool | Use it to answer |
|---|---|
| **Design codon tiling primers** <br><sub>[`design_codon_tiling_primers`](docs/tools/design.md#design_codon_tiling_primers)</sub> | Which primers tile this CDS, one degenerate codon per position, inside a Tm window? |
| **Design indel primers** <br><sub>[`design_indel_primers`](docs/tools/crispr.md#design_indel_primers)</sub> | Which back-to-back primers delete, insert or replace these residues, and what product do they make? |
| **Design multisite primers** <br><sub>[`design_multisite_primers`](docs/tools/cloning.md#design_multisite_primers)</sub> | Which one-reaction QCLM primers make several mutations at once, with codons from an organism's usage table? |
| **Design mutagenesis primers** <br><sub>[`design_mutagenesis_primers`](docs/tools/cloning.md#design_mutagenesis_primers)</sub> | Which primers introduce this point change in a CDS by SOE-PCR or QuikChange? |
| **Design saturation primers** <br><sub>[`design_saturation_primers`](docs/tools/cloning.md#design_saturation_primers)</sub> | Which overlapping primer pairs, one per site, carry a degenerate codon at every site in one reaction? |
| **Score variant effect** <br><sub>[`score_variant_effect`](docs/tools/variants.md#score_variant_effect)</sub> | How much less (or more) likely does ESM-2 find each substitution than the wild-type residue? |

</details>

<a id="deep-mutational-scanning"></a>
<details>
<summary><b>Deep mutational scanning</b> · 4 tools · `https://cadette.by-pm.workers.dev/mcp/deep-mutational-scanning`</summary>

_Score every variant of a mutational scan from its counts, combine the replicates with honest errors, map which positions tolerate change, and check that the library you screened is the one you designed._

| Tool | Use it to answer |
|---|---|
| **Check library coverage** <br><sub>[`check_library_coverage`](docs/tools/analyze.md#check_library_coverage)</sub> | Was the library we designed the library we screened? |
| **Combine scan replicates** <br><sub>[`combine_scan_replicates`](docs/tools/analyze.md#combine_scan_replicates)</sub> | What is this variant's score across the replicates, and which variants differ from the wild type? |
| **Map variant scores** <br><sub>[`map_variant_scores`](docs/tools/variants.md#map_variant_scores)</sub> | Which positions in this protein tolerate change, and which substitutions do not? |
| **Score variant scan** <br><sub>[`score_variant_scan`](docs/tools/variants.md#score_variant_scan)</sub> | What does each variant in this library do, and how sure is that number? |

</details>

#### 🎛️ Expression & synthetic biology

<a id="optimize"></a>
<details>
<summary><b>Sequence optimisation</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/optimize`</summary>

_Make a gene synthesizable and expressible: optimise under constraints, scrub restriction sites and cryptic splice sites, check every invariant still holds, and plan the gene-fragment order._

| Tool | Use it to answer |
|---|---|
| **Check invariants** <br><sub>[`check_invariants`](docs/tools/variants.md#check_invariants)</sub> | Is this designed sequence admissible: protein unchanged, forbidden sites absent, frame intact, length, GC and CAI within bounds? |
| **Check manufacturability** <br><sub>[`check_manufacturability`](docs/tools/design.md#check_manufacturability)</sub> | Does this sequence meet what a named synthesis vendor publishes it can make: length, GC, homopolymers and repeats? |
| **Design expression variants** <br><sub>[`design_expression_variants`](docs/tools/variants.md#design_expression_variants)</sub> | Which codon-optimised variants of this CDS does an expression trial need, and how do they differ? |
| **Design gene fragment order** <br><sub>[`design_gene_fragment_order`](docs/tools/design.md#design_gene_fragment_order)</sub> | What sheet does IDT's gene-fragment plate upload take for these fragments, and which of them can the product not be ordered as? |
| **Optimize sequence** <br><sub>[`optimize_sequence`](docs/tools/design.md#optimize_sequence)</sub> | What sequence satisfies these constraints and scores best on these objectives? |
| **Scan motif sites** <br><sub>[`scan_motif_sites`](docs/tools/protein.md#scan_motif_sites)</sub> | Where does a transcription-factor matrix match this sequence, on either strand, and how likely is each match by chance? |
| **Scan splice sites** <br><sub>[`scan_splice_sites`](docs/tools/analyze.md#scan_splice_sites)</sub> | Which splice donors and acceptors does this sequence spell, by maximum-entropy strength and by typicality against measured Arabidopsis sites? |
| **Scrub restriction sites** <br><sub>[`scrub_restriction_sites`](docs/tools/cloning.md#scrub_restriction_sites)</sub> | Which fewest silent codon changes remove the forbidden restriction sites from a CDS? |
| **Validate twist MGF pool** <br><sub>[`validate_twist_mgf_pool`](docs/tools/design.md#validate_twist_mgf_pool)</sub> | Does this MGF pool and its flanks meet Twist's orderable design constraints, and if not, which fragment or flank breaks which rule? |

</details>

<a id="codon-usage"></a>
<details>
<summary><b>Codon usage</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/codon-usage`</summary>

_Score CAI and rare codons against a host, match a gene to a genome's tRNA pool (tAI), compare codon usage, and fetch or build a codon table from your own CDSs._

| Tool | Use it to answer |
|---|---|
| **Build codon table from CDS** <br><sub>[`build_codon_table_from_cds`](docs/tools/design.md#build_codon_table_from_cds)</sub> | What codon usage does this genome show, across its highly-expressed genes or all of them? |
| **Codon optimality** <br><sub>[`codon_optimality`](docs/tools/design.md#codon_optimality)</sub> | What share of this CDS's codons are the optimal ones for this host (Fop)? |
| **Codon table fetch** <br><sub>[`codon_table_fetch`](docs/tools/design.md#codon_table_fetch)</sub> | What is this organism's codon usage, counted from its annotated CDS or as a published table? |
| **Codon tRNA adaptation** <br><sub>[`codon_trna_adaptation`](docs/tools/design.md#codon_trna_adaptation)</sub> | How well does this CDS match a genome's tRNA pool: tAI, and Fop on that pool? |
| **Codon usage analysis** <br><sub>[`codon_usage_analysis`](docs/tools/design.md#codon_usage_analysis)</sub> | How does this CDS's codon usage compare with an organism's: CAI, GC, rare codons, and the two reference-free bias measures? |
| **Codon usage distance** <br><sub>[`codon_usage_distance`](docs/tools/design.md#codon_usage_distance)</sub> | How far is this region's codon usage from the record's other genes (CUFS)? |

</details>

<a id="back-translate"></a>
<details>
<summary><b>Back-translation</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/back-translate`</summary>

_Turn a protein into DNA for a chosen host._

| Tool | Use it to answer |
|---|---|
| **Back translate** <br><sub>[`back_translate`](docs/tools/design.md#back_translate)</sub> | What coding sequence encodes this protein under this host's codon usage and this rule? |

</details>

<a id="rbs-operon"></a>
<details>
<summary><b>RBS & operons</b> · 4 tools · `https://cadette.by-pm.workers.dev/mcp/rbs-operon`</summary>

_Score the RBS in front of a start codon, design a 5'UTR for a target strength, lay out an operon, and find G-quadruplexes in a promoter or UTR._

| Tool | Use it to answer |
|---|---|
| **Assemble operon** <br><sub>[`assemble_operon`](docs/tools/cloning.md#assemble_operon)</sub> | What does an operon of these CDSs look like with a fresh RBS in front of each, designed against its real upstream context? |
| **Design RBS** <br><sub>[`design_rbs`](docs/tools/design.md#design_rbs)</sub> | Which 5'UTR puts a CDS's translation initiation at a target strength? |
| **Scan g quadruplexes** <br><sub>[`scan_g_quadruplexes`](docs/tools/analyze.md#scan_g_quadruplexes)</sub> | Where can one strand of this sequence fold into a G-quadruplex, how good is each candidate, and which gene does it sit by? |
| **Score RBS** <br><sub>[`score_rbs`](docs/tools/design.md#score_rbs)</sub> | How strong is the ribosome-binding site already in front of this start codon, and what sets that strength? |

</details>

<a id="circuits"></a>
<details>
<summary><b>Genetic circuits</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/circuits`</summary>

_Compile a logic function (named gate, truth table or Verilog) into characterised repressor gates with predicted dynamics, and fit a gate's response from your own measurements._

| Tool | Use it to answer |
|---|---|
| **Characterize Gate response** <br><sub>[`characterize_gate_response`](docs/tools/analyze.md#characterize_gate_response)</sub> | What are this gate's ymin, ymax, K and n, measured rather than assumed? |
| **Design genetic circuit** <br><sub>[`design_genetic_circuit`](docs/tools/design.md#design_genetic_circuit)</sub> | Which characterised repressor gates compute this logic function (given as a named gate, a truth table or a Verilog module) with what ON/OFF dynamic range, and what DNA does the circuit need? |

</details>

<a id="dna-origami"></a>
<details>
<summary><b>DNA origami & nanotech</b> · 7 tools · `https://cadette.by-pm.workers.dev/mcp/dna-origami`</summary>

_Route scaffolds and staples for rectangles and wireframes, export to oxDNA and simulate, and model strand equilibria and strand-displacement networks._

| Tool | Use it to answer |
|---|---|
| **Compute strand equilibrium** <br><sub>[`compute_strand_equilibrium`](docs/tools/design.md#compute_strand_equilibrium)</sub> | At this temperature and these concentrations, how much of each strand is paired with the other, with itself, or free? |
| **Design origami rectangle** <br><sub>[`design_origami_rectangle`](docs/tools/design.md#design_origami_rectangle)</sub> | What is the scaffold and staple routing of a rectangle of this many helices and 16-base columns? |
| **Design origami staples** <br><sub>[`design_origami_staples`](docs/tools/design.md#design_origami_staples)</sub> | Which staple sequences does this scaffold give this origami design, and where does each one pair on the scaffold? |
| **Design origami wireframe** <br><sub>[`design_origami_wireframe`](docs/tools/design.md#design_origami_wireframe)</sub> | What scaffolded DNA origami folds this 2D mesh, with every edge a DX tile of this many base pairs? |
| **Enumerate strand displacement** <br><sub>[`enumerate_strand_displacement`](docs/tools/design.md#enumerate_strand_displacement)</sub> | Which complexes and reactions can this strand-displacement system reach, how fast, and what does it condense to between resting states? |
| **Export origami oxDNA** <br><sub>[`export_origami_oxdna`](docs/tools/pipelines.md#export_origami_oxdna)</sub> | Where does each nucleotide of this origami design sit in oxDNA's coarse-grained model, as files oxDNA and oxView read? |
| **Simulate origami oxDNA** <br><sub>[`simulate_origami_oxdna`](docs/tools/design.md#simulate_origami_oxdna)</sub> | Where does this structure go under oxDNA's coarse-grained model, and how does its energy change on the way? |

</details>

<a id="barcode-design"></a>
<details>
<summary><b>Barcodes & indexes</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/barcode-design`</summary>

_Design index sets with guaranteed error correction, check color balance, hopping risk and whether the demultiplexer will accept your mismatch setting, demultiplex reads, and export the order sheet or SampleSheet._

| Tool | Use it to answer |
|---|---|
| **Assemble index oligos** <br><sub>[`assemble_index_oligos`](docs/tools/cloning.md#assemble_index_oligos)</sub> | What oligos does a synthesizer make for these indexes on these adapter arms or primer? |
| **Audit barcodes** <br><sub>[`audit_barcodes`](docs/tools/design.md#audit_barcodes)</sub> | What minimum distance does this index set have, how many errors does that correct, and which subset survives a stricter budget? |
| **Check color balance** <br><sub>[`check_color_balance`](docs/tools/design.md#check_color_balance)</sub> | Will the sequencer see a signal in every channel at every index cycle for these indexes, on each chemistry? |
| **Check demultiplex tolerance** <br><sub>[`check_demultiplex_tolerance`](docs/tools/design.md#check_demultiplex_tolerance)</sub> | At this mismatch tolerance, will the demultiplexer accept the set, and which pairs collide? |
| **Check index pool** <br><sub>[`check_index_pool`](docs/tools/design.md#check_index_pool)</sub> | Will this pool of sample indexes sequence: duplicates, length, pairwise distance, color balance and hopping risk? |
| **Demultiplex reads** <br><sub>[`demultiplex_reads`](docs/tools/sequencing.md#demultiplex_reads)</sub> | Which index did each read come from, and how many cannot be assigned reliably? |
| **Design barcodes** <br><sub>[`design_barcodes`](docs/tools/design.md#design_barcodes)</sub> | Which index set of this size has a guaranteed minimum distance, and what does it actually correct? |
| **Design FREE codes** <br><sub>[`design_free_codes`](docs/tools/design.md#design_free_codes)</sub> | Which barcodes of this length correct this many insertions, deletions and substitutions? |
| **Export barcodes** <br><sub>[`export_barcodes`](docs/tools/design.md#export_barcodes)</sub> | What does this index set look like as an order sheet, a FASTA, a SampleSheet, or the actual oligos? |

</details>

<a id="ish-probes"></a>
<details>
<summary><b>In-situ probes</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/ish-probes`</summary>

_Probe sets for FISH, HCR v3.0, padlock, MERFISH and Xenium panels, screened for off-target binding._

| Tool | Use it to answer |
|---|---|
| **Design HCR probes** <br><sub>[`design_hcr_probes`](docs/tools/design.md#design_hcr_probes)</sub> | Which HCR v3.0 split-initiator probe pairs tile this target within their composition and free-energy windows? |
| **Design ish probes** <br><sub>[`design_ish_probes`](docs/tools/design.md#design_ish_probes)</sub> | Which oligo set images this target best: tiled candidates meeting Tm, GC and composition, screened for off-target binding and abundant k-mers, and gathered into a set? |
| **Design MERFISH probes** <br><sub>[`design_merfish_probes`](docs/tools/design.md#design_merfish_probes)</sub> | Which encoding probes make this transcript readable in a MERFISH experiment under this codeword, and how specific is each? |
| **Design padlock probes** <br><sub>[`design_padlock_probes`](docs/tools/design.md#design_padlock_probes)</sub> | Which padlock probes target this transcript for in-situ sequencing, and which junctions could be ligated on another transcript? |
| **Design xenium probes** <br><sub>[`design_xenium_probes`](docs/tools/design.md#design_xenium_probes)</sub> | Which 40 nt targets of this transcript meet 10x's Xenium custom-panel rules, and which would another transcript also bind? |

</details>

#### 📈 Sequencing, reads & verification

<a id="chromatogram"></a>
<details>
<summary><b>Sanger traces</b> · 15 tools · `https://cadette.by-pm.workers.dev/mcp/chromatogram`</summary>

_Read the chromatogram: trim, re-call bases and mixed bases, build a contig or consensus, find indels, and measure base editing._

| Tool | Use it to answer |
|---|---|
| **Adopt trace calls** <br><sub>[`adopt_trace_calls`](docs/tools/sequencing.md#adopt_trace_calls)</sub> | Replace the open read's calls with TraceTuner's. |
| **Assemble sanger contig** <br><sub>[`assemble_sanger_contig`](docs/tools/cloning.md#assemble_sanger_contig)</sub> | What contig do these forward and reverse Sanger reads of one amplicon make, and where does each read disagree with it? |
| **Assemble sanger pool** <br><sub>[`assemble_sanger_pool`](docs/tools/cloning.md#assemble_sanger_pool)</sub> | Which of these Sanger reads come from the same molecule, which strand is each on, and what contig does each set make? |
| **Call bases from trace** <br><sub>[`call_bases_from_trace`](docs/tools/sequencing.md#call_bases_from_trace)</sub> | What bases does the signal call, independent of the instrument's calls? |
| **Call mixed bases from trace** <br><sub>[`call_mixed_bases_from_trace`](docs/tools/sequencing.md#call_mixed_bases_from_trace)</sub> | Where does a second allele sit under the primary call? |
| **Consensus from traces** <br><sub>[`consensus_from_traces`](docs/tools/sequencing.md#consensus_from_traces)</sub> | What is the consensus of these one or two reads? |
| **Detect trace indel** <br><sub>[`detect_trace_indel`](docs/tools/crispr.md#detect_trace_indel)</sub> | Does this trace split into two reads of different length, as a heterozygous indel does? |
| **Draw trace** <br><sub>[`draw_trace`](docs/tools/sequencing.md#draw_trace)</sub> | Draw this window of the read as a figure. |
| **Export trace** <br><sub>[`export_trace`](docs/tools/pipelines.md#export_trace)</sub> | Write this read in the format named. |
| **Load trace** <br><sub>[`load_trace`](docs/tools/analyze.md#load_trace)</sub> | What bases, qualities and trim bounds does this Sanger trace carry? |
| **Quantify base editing** <br><sub>[`quantify_base_editing`](docs/tools/crispr.md#quantify_base_editing)</sub> | What fraction of each base in the guide window was edited, from one trace (EditR)? |
| **Recompute trace quality** <br><sub>[`recompute_trace_quality`](docs/tools/sequencing.md#recompute_trace_quality)</sub> | What Phred quality does each of this trace's calls earn, measured from its peaks? |
| **Restore trace file calls** <br><sub>[`restore_trace_file_calls`](docs/tools/sequencing.md#restore_trace_file_calls)</sub> | Put the open read back on its file's own calls. |
| **Trace raw signal** <br><sub>[`trace_raw_signal`](docs/tools/sequencing.md#trace_raw_signal)</sub> | What did the instrument record before processing: scans, baselines and peak values per channel? |
| **Trim trace** <br><sub>[`trim_trace`](docs/tools/sequencing.md#trim_trace)</sub> | Where should this read's low-quality ends be cut, by the method named? |

</details>

<a id="splicecraft"></a>
<details>
<summary><b>Clone verification</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/splicecraft`</summary>

_Verify a clone against its design read by read, tell a bad clone from a bad run, and classify the parts of a Golden Gate grammar._

| Tool | Use it to answer |
|---|---|
| **Align read** <br><sub>[`align_read`](docs/tools/phylo.md#align_read)</sub> | How does one sequencing read align to the reference, as two gapped rows? |
| **Certify construct** <br><sub>[`certify_construct`](docs/tools/sequencing.md#certify_construct)</sub> | Do these sequencing reads show that this construct is the one on the map, base by base? |
| **Classify grammar part** <br><sub>[`classify_grammar_part`](docs/tools/cloning.md#classify_grammar_part)</sub> | Which Golden Braid, MoClo or Yeast ToolKit grammar, position and level does this record represent? |
| **Notebook cross refs** <br><sub>[`notebook_cross_refs`](docs/tools/data.md#notebook_cross_refs)</sub> | Which plasmids, actions and gels does a notebook entry refer to? |
| **Plan colony screen** <br><sub>[`plan_colony_screen`](docs/tools/cloning.md#plan_colony_screen)</sub> | Which PCR or digest, read on which gel, tells a correct clone from every wrong one this cloning can make? |
| **Plan primer walk** <br><sub>[`plan_primer_walk`](docs/tools/sequencing.md#plan_primer_walk)</sub> | Which sequencing reactions, with which primers, read every base of this construct that is still open? |
| **Read sequencing QC** <br><sub>[`read_sequencing_qc`](docs/tools/sequencing.md#read_sequencing_qc)</sub> | Is a disappointing read the clone's fault or the run's, from the provider's coverage table or summary? |
| **Verify construct** <br><sub>[`verify_construct`](docs/tools/sequencing.md#verify_construct)</sub> | Where does the sequencing result differ from the designed construct, and what does each difference land in? |
| **Verify read** <br><sub>[`verify_read`](docs/tools/sequencing.md#verify_read)</sub> | Does a sequencing read verify the reference, and which differences does it show? |

</details>

<a id="msa-and-sanger-compare"></a>
<details>
<summary><b>Alignment</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/msa-and-sanger-compare`</summary>

_Pairwise and multiple alignment, reads against a reference, redundancy and PCA of an alignment, profile HMMs built and searched, and whether an RNA alignment's covariation supports its structure._

| Tool | Use it to answer |
|---|---|
| **Align pair** <br><sub>[`align_pair`](docs/tools/phylo.md#align_pair)</sub> | How do these two sequences line up on their own, end to end or over their best-matching stretch? |
| **Align sequences** <br><sub>[`align_sequences`](docs/tools/phylo.md#align_sequences)</sub> | How do these sequences line up column by column, by partial-order alignment (a pile of reads over one locus) or progressive alignment (a family of homologous genes)? |
| **Alignment PCA** <br><sub>[`alignment_pca`](docs/tools/phylo.md#alignment_pca)</sub> | How do the rows of this alignment group, on the principal axes of their pairwise similarity or on a PaSiMap embedding of their pairwise alignment scores? |
| **Alignment redundancy** <br><sub>[`alignment_redundancy`](docs/tools/phylo.md#alignment_redundancy)</sub> | Which rows of this alignment are near-copies of a longer row, at what identity? |
| **Compare reads to reference** <br><sub>[`compare_reads_to_reference`](docs/tools/sequencing.md#compare_reads_to_reference)</sub> | Where do this set of reads, aligned in one frame, differ from the reference, and what does each change do to the protein? |
| **HMM build** <br><sub>[`hmm_build`](docs/tools/analyze.md#hmm_build)</sub> | What profile HMM does hmmbuild make of this alignment, and with what E-value statistics? |
| **HMM search** <br><sub>[`hmm_search`](docs/tools/analyze.md#hmm_search)</sub> | How well does each sequence score against this profile HMM, where does the model match, and does it clear the family’s own gathering cutoff? |
| **Read structure consensus** <br><sub>[`read_structure_consensus`](docs/tools/sequencing.md#read_structure_consensus)</sub> | Which base pairs does a Stockholm alignment's consensus structure state, and how many aligned rows actually form each one? |
| **Test RNA covariation** <br><sub>[`test_rna_covariation`](docs/tools/analyze.md#test_rna_covariation)</sub> | Which column pairs of this RNA alignment covary beyond what the phylogeny explains, and which base pairs of its structure do they support? |

</details>

<a id="read-mapping"></a>
<details>
<summary><b>Read mapping</b> · 3 tools · `https://cadette.by-pm.workers.dev/mcp/read-mapping`</summary>

_Trim reads, map them to a reference, or assemble them with no reference._

| Tool | Use it to answer |
|---|---|
| **Assemble reads** <br><sub>[`assemble_reads`](docs/tools/cloning.md#assemble_reads)</sub> | What sequence do these reads come from, with no reference to map them to? |
| **Map reads** <br><sub>[`map_reads`](docs/tools/sequencing.md#map_reads)</sub> | Where on the reference does each read or contig align, with what MAPQ, as SAM? |
| **Trim reads** <br><sub>[`trim_reads`](docs/tools/sequencing.md#trim_reads)</sub> | What do these FASTQ reads look like after the adapters and low-quality ends are trimmed, and how much was removed? |

</details>

<a id="alignment-bam"></a>
<details>
<summary><b>BAM & SAM</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/alignment-bam`</summary>

_Open a window of a BAM or SAM: reads, depth, pairing, and how well they agree with the reference._

| Tool | Use it to answer |
|---|---|
| **Alignment agreement** <br><sub>[`alignment_agreement`](docs/tools/phylo.md#alignment_agreement)</sub> | How well do the reads in this window agree with the reference beneath them? |
| **Alignment window** <br><sub>[`alignment_window`](docs/tools/phylo.md#alignment_window)</sub> | Which reads, what depth and what pairing does this window of the BAM or SAM hold? |

</details>

<a id="contamination-screen"></a>
<details>
<summary><b>Contamination screen</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/contamination-screen`</summary>

_Screen for vector, adapter and primer contamination against UniVec, and mask what a search should not seed on._

| Tool | Use it to answer |
|---|---|
| **Mask sequence** <br><sub>[`mask_sequence`](docs/tools/analyze.md#mask_sequence)</sub> | Which stretches of this sequence should a similarity search not seed on? |
| **Screen contamination** <br><sub>[`screen_contamination`](docs/tools/crispr.md#screen_contamination)</sub> | Does this sequence carry vector, adapter, linker or primer contamination from UniVec, and how strong is each match? |

</details>

<a id="base-modification"></a>
<details>
<summary><b>Methylation & base modification</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/base-modification`</summary>

_Methylation from every kind of read: nanopore and PacBio MM/ML tags by strand and haplotype, bisulfite and EM-seq with read-position bias checks, PacBio kinetics (m6A, m4C, 5mC), per-molecule patterns, and the motifs a genome's methyltransferases mark._

| Tool | Use it to answer |
|---|---|
| **Call base modifications** <br><sub>[`call_base_modifications`](docs/tools/sequencing.md#call_base_modifications)</sub> | How modified is each CpG (or other context) in this region, on each strand and haplotype, according to these reads' MM/ML calls? |
| **Call bisulfite methylation** <br><sub>[`call_bisulfite_methylation`](docs/tools/sequencing.md#call_bisulfite_methylation)</sub> | What fraction of reads reads each cytosine of this region as methylated, per context and strand, in this bisulfite or EM-seq library? |
| **Detect kinetic modifications** <br><sub>[`detect_kinetic_modifications`](docs/tools/sequencing.md#detect_kinetic_modifications)</sub> | Which bases of this reference make the polymerase pause longer than unmodified DNA would according to these PacBio subreads' kinetics, which modification (m6A, m4C, 5mC) explains each pause, and in what fraction of th… |
| **Discover methylation motifs** <br><sub>[`discover_methylation_motifs`](docs/tools/protein.md#discover_methylation_motifs)</sub> | Which sequence motifs are methylated in this genome, on which base, and which known methyltransferase specificities do they match? |
| **Profile methylation bias** <br><sub>[`profile_methylation_bias`](docs/tools/sequencing.md#profile_methylation_bias)</sub> | Does the methylation level depend on the position along the read in this bisulfite library, and which read ends should be left out of calling? |
| **Summarise read methylation** <br><sub>[`summarise_read_methylation`](docs/tools/sequencing.md#summarise_read_methylation)</sub> | Is each molecule over this region methylated as a whole, unmethylated as a whole, or partly, and do the reads fall into separate populations? |

</details>

<a id="dotplot"></a>
<details>
<summary><b>Dot plots</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/dotplot`</summary>

_Compare two sequences, or many, at a glance for repeats, inversions and rearrangements._

| Tool | Use it to answer |
|---|---|
| **Dot plot** <br><sub>[`dot_plot`](docs/tools/phylo.md#dot_plot)</sub> | Where does this sequence resemble itself or another, as a dot plot of repeats, inversions and shared regions? |
| **Dot plot grid** <br><sub>[`dot_plot_grid`](docs/tools/phylo.md#dot_plot_grid)</sub> | Which members of this sequence set share material with which, as an all-against-all grid of dot plots? |

</details>

<a id="sequence-properties"></a>
<details>
<summary><b>Sequence properties</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/sequence-properties`</summary>

_Molecular weight under the record's own topology, GC and AT, and the per-symbol census._

| Tool | Use it to answer |
|---|---|
| **Record composition** <br><sub>[`record_composition`](docs/tools/analyze.md#record_composition)</sub> | What is this record made of: molecular weight under its own topology, GC and AT, how unpredictable its residues are, and the per-symbol census? |

</details>

<a id="cgmlst"></a>
<details>
<summary><b>cgMLST typing</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/cgmlst`</summary>

_Type a strain for outbreak work: find or fetch a published scheme, or build one from your own genomes, call each strain's core-genome alleles, and count the loci that separate one strain from another._

| Tool | Use it to answer |
|---|---|
| **Build cgMLST scheme** <br><sub>[`build_cgmlst_scheme`](docs/tools/analyze.md#build_cgmlst_scheme)</sub> | Which loci do these genomes define, and which of them does nearly every genome carry? |
| **Call cgMLST alleles** <br><sub>[`call_cgmlst_alleles`](docs/tools/analyze.md#call_cgmlst_alleles)</sub> | Which allele does each strain carry at each locus of this scheme, and why has a locus none? |
| **Compare strain profiles** <br><sub>[`compare_strain_profiles`](docs/tools/analyze.md#compare_strain_profiles)</sub> | How many loci separate these strains, and which strain is each one closest to? |
| **Fetch typing scheme** <br><sub>[`fetch_typing_scheme`](docs/tools/data.md#fetch_typing_scheme)</sub> | What are this scheme’s loci and alleles today, and under what terms? |
| **List typing schemes** <br><sub>[`list_typing_schemes`](docs/tools/data.md#list_typing_schemes)</sub> | Which typing schemes exist for this organism, and how large is each? |

</details>

#### 🧫 Genomics & transcriptomics

<a id="vcf"></a>
<details>
<summary><b>Variants</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/vcf`</summary>

_Read a VCF, summarise it, predict each variant's consequence, sort which calls still need Sanger confirmation, and apply a call to the sequence._

| Tool | Use it to answer |
|---|---|
| **Apply variant call** <br><sub>[`apply_variant_call`](docs/tools/variants.md#apply_variant_call)</sub> | What sequence results from substituting this called ALT allele? |
| **Read variant calls** <br><sub>[`read_variant_calls`](docs/tools/variants.md#read_variant_calls)</sub> | Which records of this VCF or BCF match this query? |
| **Triage variant confirmation** <br><sub>[`triage_variant_confirmation`](docs/tools/variants.md#triage_variant_confirmation)</sub> | Which of these calls does the published quality policy clear, which need Sanger, and which need a copy-number method instead? |
| **Variant call summary** <br><sub>[`variant_call_summary`](docs/tools/variants.md#variant_call_summary)</sub> | What does bcftools stats say about this call set? |
| **Variant consequences** <br><sub>[`variant_consequences`](docs/tools/variants.md#variant_consequences)</sub> | What does each call in this VCF do to the transcripts of its reference? |

</details>

<a id="cytogenomics-array"></a>
<details>
<summary><b>Copy number</b> · 11 tools · `https://cadette.by-pm.workers.dev/mcp/cytogenomics-array`</summary>

_Segment copy number, call gains and losses, LOH, mosaicism and somatic changes, split alleles, and annotate and browse the regions._

| Tool | Use it to answer |
|---|---|
| **Annotate region** <br><sub>[`annotate_region`](docs/tools/design.md#annotate_region)</sub> | What genes, transcripts and dosage-sensitive regions does this genomic region overlap or contain? |
| **Browse region** <br><sub>[`browse_region`](docs/tools/variants.md#browse_region)</sub> | What does this window of the genome hold: bands, transcripts and nuclease sites? |
| **Copy number allele split** <br><sub>[`copy_number_allele_split`](docs/tools/variants.md#copy_number_allele_split)</sub> | What major and minor allele copy number does each segment carry? |
| **Copy number compare** <br><sub>[`copy_number_compare`](docs/tools/variants.md#copy_number_compare)</sub> | Which copy-number events do two samples share, and which only one carries? |
| **Copy number findings** <br><sub>[`copy_number_findings`](docs/tools/variants.md#copy_number_findings)</sub> | Which gains, losses and runs of homozygosity did the file's producer call? |
| **Copy number loh** <br><sub>[`copy_number_loh`](docs/tools/variants.md#copy_number_loh)</sub> | Where is heterozygosity lost, recomputed from the array's own genotype calls? |
| **Copy number mosaicism** <br><sub>[`copy_number_mosaicism`](docs/tools/variants.md#copy_number_mosaicism)</sub> | Which mosaic fraction class is each region of this chromosome closest to? |
| **Copy number read** <br><sub>[`copy_number_read`](docs/tools/variants.md#copy_number_read)</sub> | What does this Affymetrix copy-number file hold: algorithm, array, data sets and per-marker values? |
| **Copy number regions** <br><sub>[`copy_number_regions`](docs/tools/variants.md#copy_number_regions)</sub> | Which of the sample's own calls fall in each ClinGen curated region? |
| **Copy number segment** <br><sub>[`copy_number_segment`](docs/tools/variants.md#copy_number_segment)</sub> | Where are the breakpoints in this chromosome's copy-number signal, by each method named? |
| **Copy number somatic** <br><sub>[`copy_number_somatic`](docs/tools/variants.md#copy_number_somatic)</sub> | What somatic-mutation calls does this array result carry? |

</details>

<a id="rnaseq-de"></a>
<details>
<summary><b>RNA-seq & enrichment</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/rnaseq-de`</summary>

_Differential expression, then over-representation, GSEA and CAMERA on gene sets you can resolve by name, and the reference genes to use when you validate by qPCR._

| Tool | Use it to answer |
|---|---|
| **Differential expression** <br><sub>[`differential_expression`](docs/tools/discovery.md#differential_expression)</sub> | Differential expression from raw RNA-seq read counts, by one of the three standard count models. |
| **Gene set camera** <br><sub>[`gene_set_camera`](docs/tools/discovery.md#gene_set_camera)</sub> | Competitive gene set test that accounts for inter-gene correlation (camera; Wu & Smyth 2012), as limma 3.68.5 runs it: is a set more differentially expressed than the genes outside it, with the variance of its mean st… |
| **Gene set enrichment** <br><sub>[`gene_set_enrichment`](docs/tools/discovery.md#gene_set_enrichment)</sub> | Preranked gene set enrichment analysis (GSEA; Subramanian et al. 2005) with fgsea's multilevel p-values (Korotkevich et al.), either as clusterProfiler's GSEA() runs it (enrichit 0.2.6, with q-values; or its fixed-cou… |
| **Gene set overrepresentation** <br><sub>[`gene_set_overrepresentation`](docs/tools/discovery.md#gene_set_overrepresentation)</sub> | Over-representation analysis (ORA): which gene sets hold more of a gene list than chance, by the one-sided hypergeometric test against a background, as clusterProfiler's enricher() runs it (enrichit 0.2.6). |
| **Resolve gene sets** <br><sub>[`resolve_gene_sets`](docs/tools/discovery.md#resolve_gene_sets)</sub> | Which gene sets do GO or Reactome define for this organism right now? |
| **Select reference genes** <br><sub>[`select_reference_genes`](docs/tools/analyze.md#select_reference_genes)</sub> | Which genes should normalise my validation qPCR, and which should it measure? |

</details>

<a id="splice-junctions"></a>
<details>
<summary><b>Splice junctions</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/splice-junctions`</summary>

_Which introns RNA reads splice out, which compete, and which clusters change between groups._

| Tool | Use it to answer |
|---|---|
| **Analyze splice junctions** <br><sub>[`analyze_splice_junctions`](docs/tools/sequencing.md#analyze_splice_junctions)</sub> | Which introns do these RNA reads splice out, how often, on which strand, are they annotated, which ones compete for a splice site, which alternative-splicing events does the annotation hold, for full-length reads, whi… |
| **Test differential splicing** <br><sub>[`test_differential_splicing`](docs/tools/discovery.md#test_differential_splicing)</sub> | Which intron clusters are spliced differently between these two groups of samples, how strongly, and which introns gain or lose usage? |

</details>

<a id="rna-editing"></a>
<details>
<summary><b>RNA editing</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/rna-editing`</summary>

_Positions where the RNA reads differently from the genome, and what each change does to the protein._

| Tool | Use it to answer |
|---|---|
| **Call RNA editing** <br><sub>[`call_rna_editing`](docs/tools/sequencing.md#call_rna_editing)</sub> | Which positions does the RNA read differently from the genome, and what does each change do to the protein? |

</details>

<a id="ribosome-profiling"></a>
<details>
<summary><b>Ribosome profiling</b> · 4 tools · `https://cadette.by-pm.workers.dev/mcp/ribosome-profiling`</summary>

_P-site offsets, 3-nt periodicity, the ORFs a transcript actually translates, frameshifts, stop-codon read-through and short ORFs, regular read-end patterns, and the ping-pong signature of small RNAs._

| Tool | Use it to answer |
|---|---|
| **Profile ribosome footprints** <br><sub>[`profile_ribosome_footprints`](docs/tools/sequencing.md#profile_ribosome_footprints)</sub> | Where in these footprints is the ribosome's P site, are they 3-nt periodic, and which ORFs on this transcript are translated? |
| **Scan noncanonical translation** <br><sub>[`scan_noncanonical_translation`](docs/tools/sequencing.md#scan_noncanonical_translation)</sub> | Does a ribosome change frame, read through a stop codon, or translate a short ORF on any of these transcripts? |
| **Scan read end periodicity** <br><sub>[`scan_read_end_periodicity`](docs/tools/sequencing.md#scan_read_end_periodicity)</sub> | Do these reads end at regular intervals, at which period and in which register, and do they end at a fixed distance from a motif? |
| **Scan small RNA signature** <br><sub>[`scan_small_rna_signature`](docs/tools/sequencing.md#scan_small_rna_signature)</sub> | Do these small RNAs show a 10-nt ping-pong overlap, and how are their lengths and strands distributed? |

</details>

<a id="single-cell"></a>
<details>
<summary><b>Single cell</b> · 2 tools · `https://cadette.by-pm.workers.dev/mcp/single-cell`</summary>

_From a count matrix (your own, or a published study found in CELLxGENE or GEO) to quality filters, clusters, a UMAP, the genes that mark each cluster and a suggested cell type._

| Tool | Use it to answer |
|---|---|
| **Analyze single cells** <br><sub>[`analyze_single_cells`](docs/tools/analyze.md#analyze_single_cells)</sub> | What groups of cells are in these samples, which genes mark each one, and what kind of cell is it? |
| **Describe single cell file** <br><sub>[`describe_single_cell_file`](docs/tools/analyze.md#describe_single_cell_file)</sub> | What is in this single-cell file, and what can an analysis of it start from? |

</details>

#### 🧩 Proteins, structures & proteomics

<a id="protein-analysis"></a>
<details>
<summary><b>Protein properties</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/protein-analysis`</summary>

_Mass, pI, charge and hydropathy profiles, signal peptides, transmembrane topology and disorder._

| Tool | Use it to answer |
|---|---|
| **Protein disorder** <br><sub>[`protein_disorder`](docs/tools/protein.md#protein_disorder)</sub> | Which stretches of this protein does FoldIndex predict unfolded? |
| **Protein disorder metapredict** <br><sub>[`protein_disorder_metapredict`](docs/tools/protein.md#protein_disorder_metapredict)</sub> | What is this protein's per-residue disorder score, and which regions are IDRs, by metapredict? |
| **Protein membrane profile** <br><sub>[`protein_membrane_profile`](docs/tools/protein.md#protein_membrane_profile)</sub> | Which windows of this protein look transmembrane, globular or surface-seeking on an Eisenberg hydrophobic-moment plot? |
| **Protein profile** <br><sub>[`protein_profile`](docs/tools/protein.md#protein_profile)</sub> | How does a chosen physicochemical scale vary along this protein? |
| **Protein properties** <br><sub>[`protein_properties`](docs/tools/protein.md#protein_properties)</sub> | What are this protein's mass, formula, isoelectric point, instability index and amphipathicity? |
| **Protein signal peptide** <br><sub>[`protein_signal_peptide`](docs/tools/crispr.md#protein_signal_peptide)</sub> | Where would signal peptidase cut this protein, by von Heijne's weight matrix? |

</details>

<a id="protein-domains"></a>
<details>
<summary><b>Domains & motifs</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/protein-domains`</summary>

_Domains by CDD, SMART, Pfam-style HMMs and DELTA-BLAST, short linear motifs, membrane profile and annotated residue sites._

| Tool | Use it to answer |
|---|---|
| **DELTA BLAST SMART** <br><sub>[`delta_blast_smart`](docs/tools/protein.md#delta_blast_smart)</sub> | Which of these subject proteins resemble this one, by a profile built from its SMART domains? |
| **Find linear motifs** <br><sub>[`find_linear_motifs`](docs/tools/protein.md#find_linear_motifs)</sub> | Which short linear motifs from ELM does this protein carry, after ELM's own filters? |
| **Hmmscan** <br><sub>[`hmmscan`](docs/tools/analyze.md#hmmscan)</sub> | Which of these profile HMMs does the protein carry, in which domains, with what E-values? |
| **Jackhmmer** <br><sub>[`jackhmmer`](docs/tools/analyze.md#jackhmmer)</sub> | Which proteins in this database are homologs of the query, including the remote ones an iterated profile finds and a single search misses? |
| **Lookup residue sites** <br><sub>[`lookup_residue_sites`](docs/tools/protein.md#lookup_residue_sites)</sub> | Which catalytic, binding and interface residues do member databases annotate in this protein's domains? |
| **RPS BLAST CDD** <br><sub>[`rps_blast_cdd`](docs/tools/protein.md#rps_blast_cdd)</sub> | Which conserved domains does NCBI's CD-Search find in this protein? |
| **RPS BLAST SMART** <br><sub>[`rps_blast_smart`](docs/tools/protein.md#rps_blast_smart)</sub> | Which SMART domain models does this protein hit? |
| **RPSTBLASTN SMART** <br><sub>[`rpstblastn_smart`](docs/tools/protein.md#rpstblastn_smart)</sub> | Which SMART domains does this DNA encode in any of its six frames? |
| **Scan protein domains** <br><sub>[`scan_protein_domains`](docs/tools/protein.md#scan_protein_domains)</sub> | Which domains and families does InterProScan find in this protein? |

</details>

<a id="protein-families"></a>
<details>
<summary><b>Protein families</b> · 3 tools · `https://cadette.by-pm.workers.dev/mcp/protein-families`</summary>

_Fetch a protein set, search it for homologues of your query, and cluster it into families at an identity and coverage you choose, with a representative for each._

| Tool | Use it to answer |
|---|---|
| **Cluster proteins** <br><sub>[`cluster_proteins`](docs/tools/protein.md#cluster_proteins)</sub> | Which of these proteins belong together at this identity and coverage, and which one stands for each group? |
| **Fetch proteins** <br><sub>[`fetch_proteins`](docs/tools/protein.md#fetch_proteins)</sub> | Which proteins does this database hold for this query, organism or accession list? |
| **Search proteins** <br><sub>[`search_proteins`](docs/tools/protein.md#search_proteins)</sub> | Does this set of proteins hold a homologue of the query, how alike are they, and which residues align? |

</details>

<a id="protease-digest"></a>
<details>
<summary><b>Protease digest</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/protease-digest`</summary>

_Which peptides an enzyme (trypsin and dozens more) leaves, with masses and coverage._

| Tool | Use it to answer |
|---|---|
| **Protein digest** <br><sub>[`protein_digest`](docs/tools/cloning.md#protein_digest)</sub> | Which peptides, masses and m/z values does a proteolytic digest of this protein give? |

</details>

<a id="proteomics"></a>
<details>
<summary><b>Proteomics</b> · 13 tools · `https://cadette.by-pm.workers.dev/mcp/proteomics`</summary>

_Peptide and fragment masses, isotope envelopes, a database search of a whole run with trusted matches at a stated false discovery rate, TMT-style reporter quantification, protein inference (including Bayesian), and peptides placed back on the gene they came from._

| Tool | Use it to answer |
|---|---|
| **Bayesian protein inference** <br><sub>[`bayesian_protein_inference`](docs/tools/protein.md#bayesian_protein_inference)</sub> | What is the posterior probability that each protein, group and match is present? |
| **Fragment ions** <br><sub>[`fragment_ions`](docs/tools/analyze.md#fragment_ions)</sub> | Which theoretical fragment ions does this peptide give, at each charge? |
| **Infer proteins** <br><sub>[`infer_proteins`](docs/tools/protein.md#infer_proteins)</sub> | Which proteins do these peptide-spectrum matches support, and which cannot be told apart? |
| **Isotope envelope** <br><sub>[`isotope_envelope`](docs/tools/analyze.md#isotope_envelope)</sub> | What coarse isotope pattern does this peptide or formula show: the heights and masses of M, M+1, M+2 and beyond? |
| **Isotopic composition** <br><sub>[`isotopic_composition`](docs/tools/analyze.md#isotopic_composition)</sub> | Which isotopic composition is this peptide most likely to carry, and how abundant is it? |
| **Peptide mass** <br><sub>[`peptide_mass`](docs/tools/crispr.md#peptide_mass)</sub> | What is this peptide's monoisotopic and average mass, and its m/z at each charge? |
| **Place peptides on record** <br><sub>[`place_peptides_on_record`](docs/tools/crispr.md#place_peptides_on_record)</sub> | Where on this record did these peptides come from, and which of them does its annotation fail to explain? |
| **Quantify reporters** <br><sub>[`quantify_reporters`](docs/tools/pipelines.md#quantify_reporters)</sub> | How much of each spectrum's peptide, and of each protein, came from each labeled sample? |
| **Read MGF** <br><sub>[`read_mgf`](docs/tools/analyze.md#read_mgf)</sub> | What spectra does this MGF file hold? |
| **Read mzML** <br><sub>[`read_mzml`](docs/tools/analyze.md#read_mzml)</sub> | What spectra, precursors and acquisition metadata does this mzML run hold? |
| **Score spectrum** <br><sub>[`score_spectrum`](docs/tools/analyze.md#score_spectrum)</sub> | How well does this MS/MS spectrum match this peptide, by X!Tandem HyperScore? |
| **Search spectra** <br><sub>[`search_spectra`](docs/tools/data.md#search_spectra)</sub> | Which peptide of this protein database does each spectrum of the run match best, and how many matches can be trusted? |
| **Target decoy qvalues** <br><sub>[`target_decoy_qvalues`](docs/tools/analyze.md#target_decoy_qvalues)</sub> | What q-value does each peptide-spectrum match get by target-decoy competition, and how many pass a threshold? |

</details>

<a id="metabolomics"></a>
<details>
<summary><b>Metabolomics</b> · 7 tools · `https://cadette.by-pm.workers.dev/mcp/metabolomics`</summary>

_Untargeted LC-MS from raw runs to meaning: detect and align the ions, remove instrument drift, test which differ between groups, name candidates by accurate mass and MS/MS spectrum, link related molecules, and see which pathways changed._

| Tool | Use it to answer |
|---|---|
| **Annotate metabolite masses** <br><sub>[`annotate_metabolite_masses`](docs/tools/design.md#annotate_metabolite_masses)</sub> | Which known compounds have the mass of this ion, and as which adduct? |
| **Compare metabolite groups** <br><sub>[`compare_metabolite_groups`](docs/tools/analyze.md#compare_metabolite_groups)</sub> | Which ions differ between these groups of samples, and do the samples separate at all? |
| **Correct metabolite drift** <br><sub>[`correct_metabolite_drift`](docs/tools/analyze.md#correct_metabolite_drift)</sub> | How much of the variation in this table is the instrument, and what is left without it? |
| **Find metabolite features** <br><sub>[`find_metabolite_features`](docs/tools/analyze.md#find_metabolite_features)</sub> | Which ions are in these LC-MS runs, at what mass and retention time, and how much of each is in every sample? |
| **Match metabolite spectrum** <br><sub>[`match_metabolite_spectrum`](docs/tools/analyze.md#match_metabolite_spectrum)</sub> | Which reference compound does this fragment spectrum look like? |
| **Network metabolite spectra** <br><sub>[`network_metabolite_spectra`](docs/tools/analyze.md#network_metabolite_spectra)</sub> | Which of the molecules fragmented in this run are related to each other? |
| **Score metabolite pathways** <br><sub>[`score_metabolite_pathways`](docs/tools/analyze.md#score_metabolite_pathways)</sub> | Which pathways hold more of the changed ions than chance would put there? |

</details>

<a id="antibody"></a>
<details>
<summary><b>Antibodies</b> · 9 tools · `https://cadette.by-pm.workers.dev/mcp/antibody`</summary>

_Number and type a chain, find CDR canonical classes and liabilities, humanise or graft CDRs, compare antibodies and read position frequencies._

| Tool | Use it to answer |
|---|---|
| **Antibody canonical classes** <br><sub>[`antibody_canonical_classes`](docs/tools/protein.md#antibody_canonical_classes)</sub> | Which known loop conformation does each CDR of this antibody's variable domain most likely adopt? |
| **Antibody isotype** <br><sub>[`antibody_isotype`](docs/tools/protein.md#antibody_isotype)</sub> | Which immunoglobulin gene and allele is this chain's constant region, and where does each IMGT domain sit on it? |
| **Antibody liabilities** <br><sub>[`antibody_liabilities`](docs/tools/protein.md#antibody_liabilities)</sub> | Which sequence liabilities does this variable domain carry, and in which IMGT region does each sit? |
| **Antibody molecule** <br><sub>[`antibody_molecule`](docs/tools/protein.md#antibody_molecule)</sub> | What are an assembled Fab's or IgG's mass, isoelectric point, charge at a pH, and extinction coefficient reduced and oxidised? |
| **Antibody position frequencies** <br><sub>[`antibody_position_frequencies`](docs/tools/protein.md#antibody_position_frequencies)</sub> | Which residues of this variable domain are unusual at their IMGT position, measured against the species' germline alleles or an expressed repertoire? |
| **Compare antibodies** <br><sub>[`compare_antibodies`](docs/tools/analyze.md#compare_antibodies)</sub> | How do these antibodies' heavy (or light) variable domains differ position by position, and how do their lengths, pI, charge, hydropathy, extinction and CDR charge compare? |
| **Graft antibody CDRs** <br><sub>[`graft_antibody_cdrs`](docs/tools/protein.md#graft_antibody_cdrs)</sub> | Which human germline framework accepts this domain's CDRs, and what is the grafted sequence? |
| **Humanize antibody** <br><sub>[`humanize_antibody`](docs/tools/protein.md#humanize_antibody)</sub> | Which framework mutations does Sapiens make to humanize this variable domain, keeping the parental CDRs? |
| **Number antibody** <br><sub>[`number_antibody`](docs/tools/protein.md#number_antibody)</sub> | Which antibody or TCR variable domains does this protein hold, where, of what chain and species, and how close is each to its closest germline? |

</details>

<a id="structure-comparison"></a>
<details>
<summary><b>Structure comparison</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/structure-comparison`</summary>

_Do two chains or complexes share a fold (TM-score), what core a whole family shares, whether a model complex docks like the native one (CAPRI), which known structures share a chain's fold, and where chosen residues sit in it._

| Tool | Use it to answer |
|---|---|
| **Align structure family** <br><sub>[`align_structure_family`](docs/tools/phylo.md#align_structure_family)</sub> | Do these structures share one fold, which residues line up across all of them, where is their common core, and which member fits the family least? |
| **Align structures** <br><sub>[`align_structures`](docs/tools/phylo.md#align_structures)</sub> | Do these two protein or nucleic-acid chains (or whole complexes) share a fold, how much of it, and which residues and chains correspond? |
| **Compare interfaces** <br><sub>[`compare_interfaces`](docs/tools/analyze.md#compare_interfaces)</sub> | Does this model complex put its chains together the way the native complex does, interface by interface, and how good is it by the CAPRI criteria? |
| **Place sites on structure** <br><sub>[`place_sites_on_structure`](docs/tools/analyze.md#place_sites_on_structure)</sub> | Where in the fold do these residues sit, and which of them are on an interface? |
| **Search fold databases** <br><sub>[`search_fold_databases`](docs/tools/data.md#search_fold_databases)</sub> | Which known structures share the fold of this chain? |

</details>

<a id="structures"></a>
<details>
<summary><b>Structure files & complexes</b> · 2 tools</summary>

_Read a PDB or mmCIF file, and see which antibody residues touch which antigen residues, how close, and how._

| Tool | Use it to answer |
|---|---|
| **Read structure** <br><sub>[`read_structure`](docs/tools/analyze.md#read_structure)</sub> | What is in this structure file: chains, sequences, ligands, solvent, disulfides, modified residues, B-factors, cell, resolution and experiment? |
| **Antibody antigen contacts** <br><sub>[`antibody_antigen_contacts`](docs/tools/protein.md#antibody_antigen_contacts)</sub> | Which antibody residues touch which antigen residues in this complex, how close, and what kind of interaction is each? |

</details>

#### ⚗️ Chemistry

<a id="cheminformatics"></a>
<details>
<summary><b>Cheminformatics</b> · 18 tools · `https://cadette.by-pm.workers.dev/mcp/cheminformatics`</summary>

_Assess, compare and cluster molecules; tautomers, protonation states and conformers; scaffolds, R-groups, matched pairs and activity cliffs; reactions with atom maps; library search and chemical-space maps._

| Tool | Use it to answer |
|---|---|
| **Activity cliffs** <br><sub>[`activity_cliffs`](docs/tools/chem.md#activity_cliffs)</sub> | Which pairs of similar molecules differ most in activity (SALI)? |
| **Assess small molecule** <br><sub>[`assess_small_molecule`](docs/tools/chem.md#assess_small_molecule)</sub> | What are this molecule's RDKit descriptors, drug-likeness rule results and structural alerts? |
| **Canonical tautomer** <br><sub>[`canonical_tautomer`](docs/tools/chem.md#canonical_tautomer)</sub> | Which tautomers does this molecule have, and which is canonical? |
| **Cluster molecules** <br><sub>[`cluster_molecules`](docs/tools/chem.md#cluster_molecules)</sub> | How do these molecules cluster, or which are most diverse, on Morgan fingerprints? |
| **Compare molecules** <br><sub>[`compare_molecules`](docs/tools/chem.md#compare_molecules)</sub> | How similar are these two molecules under each fingerprint? |
| **Decompose r groups** <br><sub>[`decompose_r_groups`](docs/tools/chem.md#decompose_r_groups)</sub> | What R-groups does each molecule carry on this core? |
| **Enumerate protonation states** <br><sub>[`enumerate_protonation_states`](docs/tools/chem.md#enumerate_protonation_states)</sub> | Which protonation states does this molecule take across this pH window? |
| **Enumerate reaction** <br><sub>[`enumerate_reaction`](docs/tools/chem.md#enumerate_reaction)</sub> | What products does this reaction SMARTS give over these reactants? |
| **Find common substructure** <br><sub>[`find_common_substructure`](docs/tools/analyze.md#find_common_substructure)</sub> | What is the largest substructure all of these molecules share? |
| **Generate conformers** <br><sub>[`generate_conformers`](docs/tools/chem.md#generate_conformers)</sub> | What 3D conformers does this molecule take, and how is each scored? |
| **HELM oligo** <br><sub>[`helm_oligo`](docs/tools/analyze.md#helm_oligo)</sub> | What is this modified oligo, strand by strand, and how do its strands pair? |
| **Map chemical space** <br><sub>[`map_chemical_space`](docs/tools/chem.md#map_chemical_space)</sub> | Where does each molecule sit on the principal components of the property table or fingerprint bits? |
| **Map reaction atoms** <br><sub>[`map_reaction_atoms`](docs/tools/chem.md#map_reaction_atoms)</sub> | Which reactant atom does each product atom come from? |
| **Matched molecular pairs** <br><sub>[`matched_molecular_pairs`](docs/tools/chem.md#matched_molecular_pairs)</sub> | Which pairs of these molecules differ by one small change? |
| **Scaffold network** <br><sub>[`scaffold_network`](docs/tools/chem.md#scaffold_network)</sub> | What is the scaffold network of these molecules? |
| **Screen molecule library** <br><sub>[`screen_molecule_library`](docs/tools/crispr.md#screen_molecule_library)</sub> | How does each structure of this library fare against these rules and alerts? |
| **Search molecule library** <br><sub>[`search_molecule_library`](docs/tools/chem.md#search_molecule_library)</sub> | Which of these molecules contain this SMARTS substructure? |
| **Write structure library** <br><sub>[`write_structure_library`](docs/tools/chem.md#write_structure_library)</sub> | Write these molecules as one structure file. |

</details>

#### 🧪 Cells & the bench

<a id="flow-cytometry"></a>
<details>
<summary><b>Flow & mass cytometry</b> · 32 tools · `https://cadette.by-pm.workers.dev/mcp/flow-cytometry`</summary>

_From FCS to answer: QC, compensation and spectral unmixing (autofluorescence included), auto-gating, FlowSOM and SPADE clustering, batch normalisation, CyTOF bead normalisation and debarcoding, cell cycle, proliferation and differential abundance._

| Tool | Use it to answer |
|---|---|
| **Analyze flow cytometry** <br><sub>[`analyze_flow_cytometry`](docs/tools/analyze.md#analyze_flow_cytometry)</sub> | How many events fall in each gated population of this FCS file, and what are their per-channel intensities? |
| **Analyze flow cytometry ploidy** <br><sub>[`analyze_flow_cytometry_ploidy`](docs/tools/analyze.md#analyze_flow_cytometry_ploidy)</sub> | What are the cell-cycle phases and DNA content in this DNA-stained sample? |
| **Auto Gate flow cytometry** <br><sub>[`auto_gate_flow_cytometry`](docs/tools/analyze.md#auto_gate_flow_cytometry)</sub> | Where would openCyto place its automated gates on these two channels, and how many events fall on each side? |
| **Batch flow cytometry** <br><sub>[`batch_flow_cytometry`](docs/tools/analyze.md#batch_flow_cytometry)</sub> | How does each population change across samples, and between groups of samples? |
| **Calibrate flow cytometry beads** <br><sub>[`calibrate_flow_cytometry_beads`](docs/tools/analyze.md#calibrate_flow_cytometry_beads)</sub> | Which bead population is each event, and how does each channel map to MEF? |
| **Check flow cytometry quality** <br><sub>[`check_flow_cytometry_quality`](docs/tools/analyze.md#check_flow_cytometry_quality)</sub> | Which stretches of this acquisition were unstable, and which events should be removed? |
| **Classify flow cytometry events** <br><sub>[`classify_flow_cytometry_events`](docs/tools/analyze.md#classify_flow_cytometry_events)</sub> | Which population would a model trained on the gated ones assign each event to, or where does the density put a 2-D gate? |
| **Cluster flow cytometry events** <br><sub>[`cluster_flow_cytometry_events`](docs/tools/analyze.md#cluster_flow_cytometry_events)</sub> | Which clusters do the events of this population form, and how large is each? |
| **Cluster flow cytometry FlowSOM** <br><sub>[`cluster_flow_cytometry_flowsom`](docs/tools/analyze.md#cluster_flow_cytometry_flowsom)</sub> | Which cell populations does FlowSOM find in this file, and how large is each? |
| **Cluster flow cytometry SPADE** <br><sub>[`cluster_flow_cytometry_spade`](docs/tools/analyze.md#cluster_flow_cytometry_spade)</sub> | Which cell populations does SPADE find in this file, and how are they related? |
| **Compare flow cytometry populations** <br><sub>[`compare_flow_cytometry_populations`](docs/tools/variants.md#compare_flow_cytometry_populations)</sub> | Does this channel differ between these two populations, and by which test? |
| **Correct flow cytometry batches cyCombine** <br><sub>[`correct_flow_cytometry_batches_cycombine`](docs/tools/analyze.md#correct_flow_cytometry_batches_cycombine)</sub> | Where must each cell move so that the batches agree within every group of similar cells, without a control sample? |
| **Debarcode mass cytometry** <br><sub>[`debarcode_mass_cytometry`](docs/tools/design.md#debarcode_mass_cytometry)</sub> | Which barcoded sample does each event of a pooled mass cytometry acquisition belong to? |
| **Differential abundance flow cytometry** <br><sub>[`differential_abundance_flow_cytometry`](docs/tools/discovery.md#differential_abundance_flow_cytometry)</sub> | Which cell populations change in abundance between two groups of samples? |
| **Estimate cytof spillover** <br><sub>[`estimate_cytof_spillover`](docs/tools/analyze.md#estimate_cytof_spillover)</sub> | How much does each metal channel of this mass cytometry panel spill into the others? |
| **Estimate flow cytometry scale** <br><sub>[`estimate_flow_cytometry_scale`](docs/tools/analyze.md#estimate_flow_cytometry_scale)</sub> | Which transform parameters does this data itself support? |
| **Estimate spectra from controls** <br><sub>[`estimate_spectra_from_controls`](docs/tools/analyze.md#estimate_spectra_from_controls)</sub> | What spectral signatures do these single-stain controls imply? |
| **Estimate spillover from controls** <br><sub>[`estimate_spillover_from_controls`](docs/tools/analyze.md#estimate_spillover_from_controls)</sub> | What spillover matrix do these compensation controls imply? |
| **Export flow cytometry population** <br><sub>[`export_flow_cytometry_population`](docs/tools/variants.md#export_flow_cytometry_population)</sub> | Give me this population's events as a file another tool can open. |
| **Extract autofluorescence spectra** <br><sub>[`extract_autofluorescence_spectra`](docs/tools/analyze.md#extract_autofluorescence_spectra)</sub> | Which autofluorescence profiles does this unstained sample hold? |
| **Extract spectral variants** <br><sub>[`extract_spectral_variants`](docs/tools/variants.md#extract_spectral_variants)</sub> | How much does each fluorophore’s spectrum vary from cell to cell, and which fluorophores need per-cell optimization? |
| **Fit flow cytometry cell cycle** <br><sub>[`fit_flow_cytometry_cell_cycle`](docs/tools/analyze.md#fit_flow_cytometry_cell_cycle)</sub> | What share of these DNA-stained cells is in G1, S and G2/M? |
| **Fit flow cytometry COMPASS** <br><sub>[`fit_flow_cytometry_compass`](docs/tools/analyze.md#fit_flow_cytometry_compass)</sub> | Which cytokine combinations respond to stimulation in each subject, and how polyfunctional is the response? |
| **Fit flow cytometry proliferation** <br><sub>[`fit_flow_cytometry_proliferation`](docs/tools/analyze.md#fit_flow_cytometry_proliferation)</sub> | How many divisions have these dye-labeled cells gone through, and what share sits in each generation? |
| **Fit flow cytometry trajectory** <br><sub>[`fit_flow_cytometry_trajectory`](docs/tools/analyze.md#fit_flow_cytometry_trajectory)</sub> | Which developmental paths run through these clusters, and how far along each path is every event? |
| **Flow cytometry kinetics** <br><sub>[`flow_cytometry_kinetics`](docs/tools/analyze.md#flow_cytometry_kinetics)</sub> | How does this channel change over the acquisition, and what are its peak, slope and area in each time range? |
| **Impute flow cytometry infinity** <br><sub>[`impute_flow_cytometry_infinity`](docs/tools/analyze.md#impute_flow_cytometry_infinity)</sub> | What would every Infinity marker of the screen read on each cell, from the backbone alone? |
| **Normalize cytof beads** <br><sub>[`normalize_cytof_beads`](docs/tools/analyze.md#normalize_cytof_beads)</sub> | How much did the instrument's sensitivity drift over these acquisitions, and what are the counts with that drift taken out? |
| **Normalize flow cytometry batch** <br><sub>[`normalize_flow_cytometry_batch`](docs/tools/analyze.md#normalize_flow_cytometry_batch)</sub> | Do the same populations sit at the same place on each channel across these samples, and if not, by how much must each be moved? |
| **Normalize flow cytometry CytoNorm** <br><sub>[`normalize_flow_cytometry_cytonorm`](docs/tools/analyze.md#normalize_flow_cytometry_cytonorm)</sub> | How must each batch be moved so that its control sample matches the others, and what does that do to the samples of that batch? |
| **Synthesize flow cytometry** <br><sub>[`synthesize_flow_cytometry`](docs/tools/analyze.md#synthesize_flow_cytometry)</sub> | What does this file support, read before any question is asked? |
| **Test cytometry spatial interactions** <br><sub>[`test_cytometry_spatial_interactions`](docs/tools/analyze.md#test_cytometry_spatial_interactions)</sub> | Which cell types sit next to each other more, or less, often than a random arrangement of the same cells? |

</details>

<a id="bench"></a>
<details>
<summary><b>Bench calculations</b> · 6 tools · `https://cadette.by-pm.workers.dev/mcp/bench`</summary>

_Dilutions, serial dilutions, mass to moles and copies, master mixes, and buffers with their pH at your temperature._

| Tool | Use it to answer |
|---|---|
| **Convert mass moles** <br><sub>[`convert_mass_moles`](docs/tools/amplify.md#convert_mass_moles)</sub> | How many picomoles, or how many copies, is this much of this molecule? |
| **Plan buffer** <br><sub>[`plan_buffer`](docs/tools/amplify.md#plan_buffer)</sub> | How do I make this buffer, and what pH will it read at the temperature I use it at? |
| **Plan master mix** <br><sub>[`plan_master_mix`](docs/tools/amplify.md#plan_master_mix)</sub> | How much of each reagent goes into a master mix for this many reactions? |
| **Plan reaction setup sheet** <br><sub>[`plan_reaction_setup_sheet`](docs/tools/chem.md#plan_reaction_setup_sheet)</sub> | What do I pipette, in what order, to set this build up at the bench? |
| **Plan serial dilution** <br><sub>[`plan_serial_dilution`](docs/tools/amplify.md#plan_serial_dilution)</sub> | How do I make a dilution series from this stock? |
| **Solve dilution** <br><sub>[`solve_dilution`](docs/tools/amplify.md#solve_dilution)</sub> | How much stock, diluent or final concentration does a dilution need? |

</details>

<a id="curve-fitting"></a>
<details>
<summary><b>Curve fitting</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/curve-fitting`</summary>

_Turn plate-reader numbers into the constant you report, with its confidence interval: IC50 and EC50, Vmax, Km and the inhibition mechanism, growth rate and lag, ELISA concentrations off a standard curve that passes or fails, and a protein's melting shift with a ligand._

| Tool | Use it to answer |
|---|---|
| **Fit dose response** <br><sub>[`fit_dose_response`](docs/tools/analyze.md#fit_dose_response)</sub> | What dose gives half the effect, and how sure is that number? |
| **Fit enzyme kinetics** <br><sub>[`fit_enzyme_kinetics`](docs/tools/analyze.md#fit_enzyme_kinetics)</sub> | What are Vmax, Km and the inhibition constant, and which mechanism do these rates support? |
| **Fit growth curves** <br><sub>[`fit_growth_curves`](docs/tools/analyze.md#fit_growth_curves)</sub> | How fast is this culture growing, after what lag, and where does it level off? |
| **Fit thermal shift** <br><sub>[`fit_thermal_shift`](docs/tools/analyze.md#fit_thermal_shift)</sub> | At what temperature does this protein melt, and how far does the ligand move it? |
| **Quantify standard curve** <br><sub>[`quantify_standard_curve`](docs/tools/analyze.md#quantify_standard_curve)</sub> | What concentration does this sample's reading correspond to, and does the calibration curve pass? |

</details>

<a id="microscopy"></a>
<details>
<summary><b>Microscopy</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/microscopy`</summary>

_Measure the image instead of describing it: count nuclei and cells, size and brightness of each, nucleus-to-cytoplasm ratio, spots and stain overlap, image against image, in 3-D stacks, and cell tracks, speeds and divisions in a movie._

| Tool | Use it to answer |
|---|---|
| **Analyze microscopy image** <br><sub>[`analyze_microscopy_image`](docs/tools/analyze.md#analyze_microscopy_image)</sub> | How many nuclei, cells and spots are in this image, how big and bright is each, and where does the measured protein sit? |
| **Analyze microscopy volume** <br><sub>[`analyze_microscopy_volume`](docs/tools/analyze.md#analyze_microscopy_volume)</sub> | How many nuclei are in this stack, where is each, and how big and bright is it? |
| **Compare microscopy images** <br><sub>[`compare_microscopy_images`](docs/tools/analyze.md#compare_microscopy_images)</sub> | How do nucleus count, protein location and spots change from image to image? |
| **Describe microscopy image** <br><sub>[`describe_microscopy_image`](docs/tools/analyze.md#describe_microscopy_image)</sub> | What is in this image file, and is it fit to measure? |
| **Track microscopy movie** <br><sub>[`track_microscopy_movie`](docs/tools/analyze.md#track_microscopy_movie)</sub> | Where does each cell go, how fast, does it divide, and how does its signal change? |

</details>

#### 🧰 Everyday work, pipelines & figures

<a id="sequence-basics"></a>
<details>
<summary><b>Everyday sequence work</b> · 8 tools</summary>

_The small things asked fifty times a day: translate, reverse-complement, GC, ORFs, RNA folding, bacterial promoters and terminators, FASTQ QC._

| Tool | Use it to answer |
|---|---|
| **Translate sequence** <br><sub>[`translate_sequence`](docs/tools/analyze.md#translate_sequence)</sub> | What protein does this DNA encode, under the genetic code chosen? |
| **Reverse complement** <br><sub>[`reverse_complement`](docs/tools/analyze.md#reverse_complement)</sub> | What is the reverse complement of this sequence, with its annotations carried over? |
| **GC content** <br><sub>[`gc_content`](docs/tools/analyze.md#gc_content)</sub> | What is this sequence's GC fraction, overall or along a sliding window? |
| **Find ORFs** <br><sub>[`find_orfs`](docs/tools/analyze.md#find_orfs)</sub> | Which open reading frames does this molecule carry, on both strands? |
| **Fold RNA** <br><sub>[`fold_rna`](docs/tools/analyze.md#fold_rna)</sub> | What is the minimum-free-energy secondary structure of this sequence, and its free energy? |
| **Scan sigma70 promoters** <br><sub>[`scan_sigma70_promoters`](docs/tools/analyze.md#scan_sigma70_promoters)</sub> | Which sigma70 promoters does this bacterial sequence carry, and how strong is each by the La Fleur-Hossain-Salis biophysical model? |
| **Scan intrinsic terminators** <br><sub>[`scan_intrinsic_terminators`](docs/tools/analyze.md#scan_intrinsic_terminators)</sub> | Which rho-independent terminators does this bacterial sequence carry, and how good is each hairpin and tail? |
| **FASTQ QC** <br><sub>[`fastq_qc`](docs/tools/sequencing.md#fastq_qc)</sub> | Is this FASTQ run fit to use, module by module, the way a FastQC report would grade it? |

</details>

<a id="pipelines"></a>
<details>
<summary><b>Pipelines & checks</b> · 8 tools</summary>

_Chain tools into one reproducible call, and put the checks inside it: a value against a threshold, every row against a rule, filters, summaries and branches. Then export the session as a notebook a colleague can re-run._

| Tool | Use it to answer |
|---|---|
| **List workflow templates** <br><sub>[`list_workflow_templates`](docs/tools/pipelines.md#list_workflow_templates)</sub> | The built-in starter workflows: id, name, what each does and which tools it chains. |
| **Validate workflow** <br><sub>[`validate_workflow`](docs/tools/pipelines.md#validate_workflow)</sub> | Would this workflow graph run? |
| **Run workflow** <br><sub>[`run_workflow`](docs/tools/pipelines.md#run_workflow)</sub> | Run a workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, $whenExpression to make a step conditional, and scatter to run a step once per element of a list. |
| **Read answer window** <br><sub>[`read_answer_window`](docs/tools/pipelines.md#read_answer_window)</sub> | Read one window of an answer that came back cut to the size budget: the tool, the same arguments, the field its notice named, and which items or characters to return. |
| **Export run record** <br><sub>[`export_run_record`](docs/tools/pipelines.md#export_run_record)</sub> | A record of the work so far that a colleague can open without this conversation: pass each call you made (tool, arguments, receipt) and get a Jupyter notebook whose cells re-run them, or a Markdown log. |
| **Check rows** <br><sub>[`check_rows`](docs/tools/analyze.md#check_rows)</sub> | Does every row of this table satisfy the rule, and which rows broke it? |
| **Filter items** <br><sub>[`filter_items`](docs/tools/analyze.md#filter_items)</sub> | Which rows of this table meet the condition, and how many were dropped? |
| **Summarize rows** <br><sub>[`summarize_rows`](docs/tools/analyze.md#summarize_rows)</sub> | What is this table column's summary: its largest, smallest, median, mean or spread, overall or per group? |

</details>

<a id="figures"></a>
<details>
<summary><b>Figures</b> · 3 tools</summary>

_An alignment, a gel or a tree drawn by the engine, ready for a slide._

| Tool | Use it to answer |
|---|---|
| **Draw alignment** <br><sub>[`draw_alignment`](docs/tools/phylo.md#draw_alignment)</sub> | What does this window of an alignment look like as a figure? |
| **Draw gel** <br><sub>[`draw_gel`](docs/tools/cloning.md#draw_gel)</sub> | Where does each lane's fragments run on an agarose gel against the marker ladder? |
| **Draw tree** <br><sub>[`draw_tree`](docs/tools/phylo.md#draw_tree)</sub> | What does this tree look like as a figure? |

</details>

<a id="data-in"></a>
<details>
<summary><b>Getting data in</b> · 1 tools</summary>

_Bring records into a call: the bundled samples, the files you sent, and what each holds._

| Tool | Use it to answer |
|---|---|
| **List samples** <br><sub>[`list_samples`](docs/tools/data.md#list_samples)</sub> | Which bundled sample files can a project start from? |

</details>

#### ➕ More

<a id="clone-picks"></a>
<details>
<summary><b>Clone picks</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/clone-picks`</summary>

| Tool | Use it to answer |
|---|---|
| **Pick edited clones** <br><sub>[`pick_edited_clones`](docs/tools/sequencing.md#pick_edited_clones)</sub> | Which of these edited clones should be carried forward, and which discarded or read again? |

</details>

<a id="design-check"></a>
<details>
<summary><b>Design check</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/design-check`</summary>

| Tool | Use it to answer |
|---|---|
| **Check design** <br><sub>[`check_design`](docs/tools/cloning.md#check_design)</sub> | Should this construct, assembly or primer set go to the bench, and what exactly would I change so it can? |

</details>

<a id="genome-comparison"></a>
<details>
<summary><b>Genome comparison</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/genome-comparison`</summary>

| Tool | Use it to answer |
|---|---|
| **Compare genomes** <br><sub>[`compare_genomes`](docs/tools/analyze.md#compare_genomes)</sub> | Which stretches and genes do these genomes share, which are inverted or missing, and which genomes are most alike? |

</details>

<a id="immune-repertoire"></a>
<details>
<summary><b>Immune repertoire</b> · 5 tools · `https://cadette.by-pm.workers.dev/mcp/immune-repertoire`</summary>

| Tool | Use it to answer |
|---|---|
| **Assign vdj** <br><sub>[`assign_vdj`](docs/tools/analyze.md#assign_vdj)</sub> | Which germline V, D and J genes did this read rearrange, where are its framework and CDR regions, and is it productive? |
| **Define clones** <br><sub>[`define_clones`](docs/tools/analyze.md#define_clones)</sub> | Which of these rearrangements descend from the same original V(D)J recombination, and at what distance was that decided? |
| **Lineage tree** <br><sub>[`lineage_tree`](docs/tools/phylo.md#lineage_tree)</sub> | Within this clone, which sequence gave rise to which, and how many mutations lie on each branch? |
| **Repertoire diversity** <br><sub>[`repertoire_diversity`](docs/tools/analyze.md#repertoire_diversity)</sub> | How diverse is this repertoire, how completely was it sampled, and which germline genes does it use? |
| **Repertoire mutations** <br><sub>[`repertoire_mutations`](docs/tools/analyze.md#repertoire_mutations)</sub> | How much somatic hypermutation does each read carry against its germline, and is it replacing amino acids or silent? |

</details>

<a id="strain-archive"></a>
<details>
<summary><b>Strain archive</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/strain-archive`</summary>

| Tool | Use it to answer |
|---|---|
| **Plan glycerol stock** <br><sub>[`plan_glycerol_stock`](docs/tools/cloning.md#plan_glycerol_stock)</sub> | What do I grow, what do I mix it with, where does the vial go, and what does the log say it rests on? |

</details>

<a id="transformation"></a>
<details>
<summary><b>Transformation</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/transformation`</summary>

| Tool | Use it to answer |
|---|---|
| **Plan transformation selection** <br><sub>[`plan_transformation_selection`](docs/tools/cloning.md#plan_transformation_selection)</sub> | Which plates do I pour, how much do I spread on them, and what do I plate beside them? |

</details>

<a id="variant-shortlist"></a>
<details>
<summary><b>Variant shortlist</b> · 1 tools · `https://cadette.by-pm.workers.dev/mcp/variant-shortlist`</summary>

| Tool | Use it to answer |
|---|---|
| **Shortlist cohort variants** <br><sub>[`shortlist_cohort_variants`](docs/tools/variants.md#shortlist_cohort_variants)</sub> | Which calls in this cohort are worth bench time, what does each one rest on, and what experiment would settle it? |

</details>

<!-- TOOLS:END -->

## 🆕 Newest domains

Six fields joined most recently, each on its own endpoint:
[curve fitting](#curve-fitting), [deep mutational scanning](#deep-mutational-scanning),
[metabolomics](#metabolomics), [microscopy](#microscopy), [protein families](#protein-families) and
[single cell](#single-cell). What the domains opened in December answer, and what each was graded
against: [**docs/roadmap.md**](docs/roadmap.md).

## 📚 Reference

| Read | For |
|---|---|
| [**Protocol guide**](docs/protocol.md) | The endpoint and handshake; naming the molecule with `_subject` (sequence, accession, bundled sample or your own file) and passing more records with `_files`; what a result holds (`structuredContent`, the synthesis block, figures); the three kinds of error; every metadata field; `describe_tools`, long answers and workflows |
| [**Tool reference**](docs/tools/README.md) | Every tool the server lists, by section and A–Z: full description, every argument with type, default, range and allowed values, output schema with units, contract, and a minimal call |
| [**Task index**](docs/task-index.md) | From what you want to do to the tool that does it, for every tool in the catalogue |
| [**Plain tool list**](docs/tool-list.md) | Every tool name with one line on what it answers, ready to copy |
| [**For AI agents**](llms-install.md) | The install steps an agent can follow on its own |
| [**Roadmap**](docs/roadmap.md) | What the newest domains answer, and what each was graded against |
| [**Publishing**](docs/publishing.md) | How Cadette is listed in Claude's directory and as a plugin, and how it is updated and removed |

The catalogue and the tool reference are generated from the live server by
[`scripts/catalogue.py`](scripts/catalogue.py).

## ❓ FAQ

**Is it really free?** Yes. No account, no API key, no paid tier behind the URL.

**Is my data stored?** No. What you send is used to compute that answer and is not kept, and tool
arguments and results are never logged. Usage is counted without knowing who you are (tool name,
client, country, status, duration, and a one-way identifier that changes monthly). Some tools query
public scientific databases and services (such as NCBI, EMBL-EBI, UniProt and UCSC), sending only what the request needs.
[Privacy policy](https://cadette.by-pm.workers.dev/privacy).

**Which assistants work?** Any MCP client: Claude, Claude Code, ChatGPT, Cursor, VS Code, Windsurf,
Cline, and agent frameworks that speak MCP.

**How do I know a result is right?** Each engine that makes a scientific claim is tested against the
reference implementation of its field before it ships — the count in the line under the title is
read off those declarations, not asserted — and its result carries a synthesis block: the
conclusion, what would undermine it, and how it was derived, with the inputs and parameters. If you find a wrong answer,
[open an issue](https://github.com/genmnz/cadette-mcp/issues): wrong answers are treated as bugs.

**What is "discovery first"?** Beyond running the tool you name, Cadette's discovery tools look for what
is unusual in a corpus, register it as a hypothesis, and test it by falsification with the false
discovery rate controlled. See [Discovery first](#-discovery-first).

**Is there a visual interface?** Yes. The same engine runs in your browser at
[cadette.by-pm.workers.dev](https://cadette.by-pm.workers.dev): a plasmid and sequence editor with cloning
simulation, primer design, gel and Sanger views, and the same synthesis blocks under every result.
Free, no account.

## 🤝 Community

| | |
|---|---|
| **Found a wrong answer?** | [Report it](https://github.com/genmnz/cadette-mcp/issues/new?template=1-wrong-answer.yml). These come first |
| **Missing a tool?** | [Ask for it](https://github.com/genmnz/cadette-mcp/issues/new?template=3-tool-request.yml) |
| **Used Cadette in your work?** | [Tell us in Discussions](https://github.com/genmnz/cadette-mcp/discussions): what you asked, and what you learned |
| **What is new?** | [Changelog](CHANGELOG.md) and [releases](https://github.com/genmnz/cadette-mcp/releases) |
| **Citing it in a paper?** | Use **Cite this repository** at the top of the page |

If Cadette saved you an experiment, a ⭐ helps other scientists find it.

[Contributing](CONTRIBUTING.md) · [Getting help](SUPPORT.md) · [Security](SECURITY.md)

## About

**Cadette** is proprietary software by **Project Melad** (PM), © Project Melad, all rights
reserved, offered as the hosted service above. This repository is its public listing and holds no
source code. The registry entry `io.github.genmnz/cadette` (formerly `io.github.genmnz/cadet` and `io.github.genmnz/jean`) and the catalogue above are kept current
automatically.

<sub>**Keywords:** MCP server · Model Context Protocol · remote MCP · research tool · scientific discovery ·
hypothesis testing · false discovery rate · AI for science · AI scientist · AI proofreading · lab copilot ·
scientific computing · life sciences · bioinformatics · computational biology · molecular biology ·
synthetic biology · genomics · lab software · DNA · RNA · protein · plasmid · plasmid map · vector design ·
molecular cloning · in silico cloning · restriction digest · ligation · Gibson assembly · Golden Gate ·
MoClo · Gateway cloning · site-directed mutagenesis · PCR · primer design · melting temperature ·
Tm calculator · qPCR · RT-qPCR · ΔΔCq · digital PCR · ddPCR · LAMP · bisulfite sequencing ·
degenerate primers · CRISPR · Cas9 · sgRNA design · off-target · base editing · Sanger sequencing ·
chromatogram · NGS · nanopore · PacBio · methylation · sequence alignment · MSA · phylogenetics ·
maximum likelihood · dN/dS · genetic code · variant calling · VCF · copy number · population genetics ·
Fst · differential expression · gene set enrichment · splicing · RNA editing · ribosome profiling ·
single-cell RNA-seq · deep mutational scanning · metabolomics · LC-MS · microscopy · image analysis ·
IC50 · dose-response · enzyme kinetics · ELISA · protein clustering · flow cytometry · CyTOF · proteomics · mass spectrometry · antibody numbering · protein structure ·
TM-score · cheminformatics · drug discovery · target validation · codon optimization · RBS design ·
genetic circuits · DNA origami · DNA barcodes · in-situ probes · MERFISH · GenBank · FASTA · RDML ·
NCBI · EMBL-EBI · UCSC · UniProt · Claude connector · ChatGPT app · Cursor · VS Code</sub>
