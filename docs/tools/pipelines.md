# 🔗 Pipelines & lab records

_Chain tools into reproducible workflows, export records, keep lab notes._

15 tools. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. How to call any of them: [protocol](../protocol.md). All sections: [index](README.md).

## Contents

| Tool | What it answers |
|---|---|
| [`build_addgene_deposit`](#build_addgene_deposit) | Fill Addgene's deposit spreadsheet from this record. |
| [`build_deposit_pack`](#build_deposit_pack) | What does Addgene need to accept this construct, and what is still missing? |
| [`compare_constructions`](#compare_constructions) | Were these two constructs built the same way, step by step? |
| [`export_construction_record`](#export_construction_record) | Write this construct's recorded build as the document named. |
| [`export_map_svg`](#export_map_svg) | What does this molecule's map look like as a publication figure, circular or linear? |
| [`export_origami_oxdna`](#export_origami_oxdna) | Where does each nucleotide of this origami design sit in oxDNA's coarse-grained model, as files oxDNA and oxView read? |
| [`export_run_record`](#export_run_record) | A record of the work so far that a colleague can open without this conversation: pass each call you made (tool, arguments, receipt) and get a Jupyter notebook whose cells re-run them, or a Markdown log. |
| [`export_trace`](#export_trace) | Write this read in the format named. |
| [`get_construction_history`](#get_construction_history) | What was this construct built from, by which recorded operations? |
| [`list_workflow_templates`](#list_workflow_templates) | The built-in starter workflows: id, name, what each does and which tools it chains. |
| [`plan_rnaseq_experiment`](#plan_rnaseq_experiment) | For an RNA-seq experiment testing thousands of genes at a target false discovery rate, how many biological replicates per group are needed, and what power does a given number give? |
| [`quantify_reporters`](#quantify_reporters) | How much of each spectrum's peptide, and of each protein, came from each labeled sample? |
| [`read_answer_window`](#read_answer_window) | Read one window of an answer that came back cut to the size budget: the tool, the same arguments, the field its notice named, and which items or characters to return. |
| [`run_workflow`](#run_workflow) | Run a workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, $whenExpression to make a step conditional, and scatter to run a step once per element of a list. |
| [`validate_workflow`](#validate_workflow) | Would this workflow graph run? |

---

### build_addgene_deposit

**Build addgene deposit**: _Fill Addgene's deposit spreadsheet from this record._

Fill Addgene's own deposit spreadsheet from a record: one row per plasmid with its name and sequence, plus your answers for every plasmid (purpose, plasmid type, cloning method, resistance, growth strain and the other drop-downs). The sheet is fetched from Addgene each run, so its columns and choices are current; a value it would refuse is left out and named, and `columns` lists every column with its choices. It WRITES A FILE and sends nothing.

<sub>read-only · runs locally on the engine · long-running</sub>

**No scientific claim:** Fills a submission form from the record and the user's answers; computes nothing.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `genbank` | string | **yes** |  |  | the plasmids to deposit, as GenBank text: one row per nucleotide record. |
| `answers` | object |  | `{}` |  | the sheet's columns to fill for every plasmid, header → value, e.g. {"Purpose": "Expresses EGFP in E. coli", "Bacterial Resistance": "Ampicillin"}. A drop-down column takes one of its own choices; run once without answers to read them from `columns`. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `file` | any |  | the filled workbook: `name`, and its bytes as `base64` |
| `written` | number |  | plasmids written into the sheet |
| `problems` | any |  | every value left out because the sheet would refuse it, with the plasmid, the column and the reason |
| `columns` | any |  | every column of Addgene's sheet: its header, Addgene's help text, and its choices where it has a drop-down |
| `reading` | string |  | what was written and what is left for the depositor, generated from the run |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_addgene_deposit",
  "arguments": {
    "genbank": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### build_deposit_pack

**Build deposit pack**: _What does Addgene need to accept this construct, and what is still missing?_

Turn one finished construct into the pack its depositor hands Addgene: Addgene's own spreadsheet filled in, the annotated GenBank file, the map, a covering message, and the verification certificate and construct dossier behind them, in one zip. Every field is filled from the record and says where from, or is named as the depositor's to answer; every blocker says what clears it. Run it once without answers to read the open fields and their choices, then again with them. It WRITES FILES and sends nothing.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The record given is the plasmid being deposited, and its name is the final one: Addgene's sheet says later changes mean amending legal agreements.

**Does not:**
- It is for one plasmid and one repository, Addgene. Other repositories' requirements are not covered.
- It never certifies, consents or signs. The biosafety, hazard and agreement statements are left to the depositor and their institution.
- Contact details and the Addgene username are not asked for. They are bracketed gaps in the covering message.
- Needs the network, to fetch the sheet Addgene is using now.

**No scientific claim:** Fills a repository's form from the record and the depositor's answers. The certificate inside it carries its own evidence.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `genbank` | string |  |  |  | the construct, as GenBank text. Left out, the open record is used. |
| `answers` | object |  | `{}` |  | your answers, by the column names of Addgene's sheet, e.g. {"Purpose": "Expresses EGFP in E. coli", "Growth Temp": "37 C"}. A drop-down takes one of its own choices, listed in `fields`. An answer here replaces what the record filled in. |
| `distribution` | `"Hold for Publication"` · `"Distribute Pending QC"` |  |  |  | when Addgene may release it. |
| `principal_investigator` | string |  |  |  | the PI whose lab first made the construct. Also names the spreadsheet file. |
| `organization` | string |  |  |  | the organization where the construct was first made. |
| `reads` | string[] |  |  |  | the construct's sequencing reads, by file name or id, for the enclosed certificate. Left out, the certificate already issued for this construct is enclosed, or one is issued on every trace and FASTQ there is. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `verdict` | string |  | blocked, waiting (nothing blocks it but required answers are missing) or ready. Gate on this |
| `headline` | string |  | that verdict in one sentence, with its counts |
| `blockers` | any |  | what stops the deposit: the field, why, what clears it, and whose requirement it is. Empty when nothing does |
| `questions` | any |  | the required fields only the depositor can answer, with the choices, Addgene's own words, and anything the record suggests |
| `fields` | any |  | every field of the deposit with its status, its value, where the value came from, and the requirement behind it: published with its page, not verified, or Cadette's own |
| `files` | any |  | the files in the pack: each name and what it is |
| `submission_markdown` | string |  | SUBMISSION.md: the whole pack read as one page |
| `archive` | any |  | the pack as a zip: `name`, and its bytes as `base64` |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "build_deposit_pack",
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

### compare_constructions

**Compare constructions**: _Were these two constructs built the same way, step by step?_

Align two constructs' build procedures step by step, in order: was this built the same way as that? Works across formats: a build received as a SnapGene binary and the same build received as an OpenCloning strategy align, because each step's identity is derived from the reaction and its parameters rather than assigned.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- Each step's identity is derived from its reaction and parameters.

**Does not:**
- Compares recorded procedures, not the resulting sequences.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | File id or name for THIS side. The focused document when omitted. |
| `against` | string | **yes** |  |  | File id or name of the construct to compare against, in the same project. |
| `key` | `"abstract"` · `"processId"` |  | `"abstract"` |  | what to align on: `abstract` is the PROCEDURE (the command with its molecules abstracted away, so the same method on different DNA still matches); `processId` is the EXACT recorded operation, identical only when the very same step ran on the very same molecules. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `similarity` | number | % | shared steps as a percentage of the alignment |
| `shared` | number |  | steps both procedures have, in the same order |
| `rows` | any |  | the whole aligned history, row by row: shared, only-here, or only-there |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "compare_constructions",
  "arguments": {
    "against": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### export_construction_record

**Export construction record**: _Write this construct's recorded build as the document named._

Write a construct's recorded build out as a document: a methods section, a step spreadsheet, the full decoded record, the molecule carrying its own history as GenBank qualifiers, the whole strategy as an OpenCloning document, the runnable QUEEN script that rebuilds it, or the build as an SBOL 2 document. This is the Export tab of the History & Provenance panel (the same seven writers), refusing the same formats that source cannot produce.

<sub>read-only · runs locally on the engine · long-running</sub>

**Does not:**
- Refuses a format the recorded history cannot produce.

**Not read from this result:** An export: the construction history written in the format asked for, with nothing inferred; the Provenance panel's reading is on the history itself.

**Validated:** against the reference implementation by 3 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | File id or name. The focused document when omitted, exactly as the panel. |
| `format` | `"methods"` · `"steps_csv"` · `"record_json"` · `"genbank"` · `"opencloning"` · `"queen_script"` · `"sbol"` |  | `"methods"` |  | which document to write. `methods` is the default because it is the panel’s first row and the only one every source can produce; the other six each need something of the record, and asking for one a source cannot carry is refused by name rather than answered with an empty file. Values: methods (Methods (Markdown)), record_json (Full record (JSON)), genbank (GenBank with construction history), opencloning (OpenCloning document (JSON)), queen_script (Reconstruction script (Python)), sbol (SBOL 2 construction record). |
| `sbol_syntax` | `"rdfxml"` · `"turtle"` · `"ntriples"` · `"nquads"` · `"trig"` · `"jsonld"` |  | `"rdfxml"` |  | which RDF syntax to write the SBOL record in. SBOL is RDF and the six concrete syntaxes encode ONE graph, so this changes how the document is written down and never what it says. `rdfxml` is the default because it is what the writer composes and what libSBOLj validates; the rest are re-serialised from that exact document. Ignored unless `format` is `sbol`, and saying so is refused rather than silently dropped. Only when format is sbol. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `text` | string |  | the document itself, byte for byte what the panel’s download writes |
| `syntax` | string |  | the RDF syntax the SBOL record was written in, echoed because it is defaulted. Empty for every other format, which do not have one |
| `filename` | string |  | the name the panel saves it under, so a pipeline writing several agrees with it |
| `format` | string |  | the format actually written: echoed because it is defaulted, not required |
| `source` | string |  | which of the 5 records this was written from: the workbench log, a SnapGene .dna reaction graph, a QUEEN build script, an OpenCloning strategy, or an SBOL 2/3 construction record |
| `available` | any |  | the formats THIS record can produce, and for each one it cannot, why: the panel’s own enabled/disabled derivation, so a pipeline can branch on it instead of failing |
| `caution` | string |  | what the panel warns about after this write, when it warns. Empty is the healthy case: a GenBank whose construct carries no other annotation will not read its own history back, and the file looks perfect either way |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_construction_record",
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

### export_map_svg

**Export map SVG**: _What does this molecule's map look like as a publication figure, circular or linear?_

Render the open record's map to a publication SVG string, circular or linear: the same figure the Export panel draws, with the same knobs and the same defaults. Give it enzymes to draw the restriction sites. The linear layout can draw both strands' bases and a window of the record (start/end), which is the sequence view as a figure.

<sub>read-only · runs locally on the engine</sub>

**Does not:**
- Draws the record's features and the chosen enzymes' sites; it infers nothing.

**Not read from this result:** A rendering: the map drawn as SVG, with nothing inferred.

**Validated:** against the reference implementation by 1 golden suite.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `title` | string |  | `""` |  | figure title; left empty, the record's own name is used. |
| `size` | number |  | `1400` | 300–8000 | square canvas edge, before a legend strip is added below it. In px. |
| `transparent` | boolean |  | `false` |  | omit the backing rect, so the figure drops onto any ground. |
| `show_labels` | boolean |  | `true` |  | draw each feature's name beside its arc. |
| `collapse_duplicate_labels` | boolean |  | `true` |  | fold leader labels that would repeat a name into one row, as `misc_binding ×13`: the same rule the interactive map uses. Off reproduces the upstream renderer's figure exactly, one leader per feature. |
| `show_sites` | boolean |  | `true` |  | draw the outer restriction-site ring. |
| `legend` | boolean |  | `false` |  | add a colour key on its own strip below the map. |
| `font` | `"sans"` · `"serif"` · `"mono"` |  | `"sans"` |  | figure font · one of the three stacks that survive an SVG-to-PDF conversion without substitution. |
| `layout` | `"circular"` · `"linear"` |  | `"circular"` |  | circular: the ring; linear: the record unrolled into rows, features in lanes under a ruler and sites above it. |
| `show_bases` | boolean |  | `false` |  | linear only: draw both strands' bases over the ruler; rows wrap to keep each base readable. Only when layout is linear. |
| `start` | number |  |  | ≥ 1 | linear only: first base of the window to draw (1-based); left unset, the record's first base. In bp. Only when layout is linear. |
| `end` | number |  |  | ≥ 1 | linear only: last base of the window to draw (1-based, inclusive); left unset, the record's last base. In bp. Only when layout is linear. |
| `enzymes` | string[] |  |  |  | enzymes whose cut sites fill the site ring: resolved against the bundled cut catalog (REBASE spellings; smaller than the REBASE dossier the editor shows). Left unset, the run uses your active enzyme collection; with none active the ring is drawn empty rather than silently filled. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `svg` | string or null |  | publication SVG string |
| `width` | number | px | rendered width in px |
| `height` | number | px | rendered height in px: taller than the width when a legend strip was added |
| `sites` | number |  | cut sites drawn (the outer ring, or the ticks above a linear map's ruler) |
| `rows` | number |  | rows a linear map wrapped into; 0 for the circular layout |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_map_svg",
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

### export_origami_oxdna

**Export origami oxDNA**: _Where does each nucleotide of this origami design sit in oxDNA's coarse-grained model, as files oxDNA and oxView read?_

Write a DNA origami design as oxDNA input (a configuration .dat and a topology .top) or as an oxView file, for coarse-grained simulation in oxDNA or 3D inspection in oxView. Reads a cadnano v2 or scadnano design; when it has one scaffold strand the scaffold you choose fixes every staple, otherwise every base is written as T. Nucleotide positions follow the design's lattice, helix groups and geometry, in oxDNA length units (0.8518 nm).

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- B-form helices placed on the design's lattice (rise 0.332 nm, 10.5 bp per turn, 150° minor groove unless the file says otherwise), as scadnano places them.
- Loopouts on a straight line between their neighbours, extensions stepping outward from the attached base: a starting configuration to relax, not an equilibrium structure.

**Does not:**
- A starting configuration only: no simulation is run here.
- Strand modifications are not written.

**Not read from this result:** A format conversion: the outputs are the oxDNA topology and configuration (or the oxView file) for this design, which a simulation reads; positions are placed, not predicted, so there is no result to read.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `design` | string | **yes** |  |  | the design file's text: a cadnano .json (v2, which carries `vstrands`, or cadnano 2.5's own v3, which carries `parts`) or a scadnano .sc (it carries `helices` and `strands`). |
| `scaffold` | `"open"` · `"p7249"` · `"p7560"` · `"p8064"` · `"p8634"` · `"p7308"` · `"p7704"` · `"p8100"` · `"M13KO7"` · `"lambda"` |  | `"p7249"` |  | the scaffold the design folds: the open molecule, or a shipped M13mp18 scaffold. Values: open (The open molecule), p7249 (M13mp18 (7,249 nt), NEB's record), p7560 (M13mp18 variant 7560 (7,560 nt), GenBank FJ565687.1), p8064 (M13mp18 variant 8064 (8,064 nt), GenBank FJ565688.1), p8634 (M13mp18 variant 8634 (8,634 nt), GenBank FJ565685.1), p7308 (scaffold p7308 (7,308 nt), GenBank FJ565684.1), p7704 (scaffold p7704 (7,704 nt), GenBank FJ565686.1), p8100 (scaffold p8100 (8,100 nt), GenBank FJ565689.1), M13KO7 (M13KO7 helper phage (8,669 nt), GenBank GN064341.1), lambda (λ cI857ind1 Sam7 (48,502 nt), GenBank NC_001416.1 with NEB's point mutations). |
| `start_base` | number |  | `5588` | ≥ 1 | the scaffold base, counted from 1, that sits at the scaffold strand's 5′ end. 5588 is the convention for M13mp18 that scadnano defaults to. In nt. |
| `scaffold_strand` | number |  | `1` | ≥ 1 | which scaffold strand gets the sequence when the design has more than one, counted from 1 in file order. Advanced. |
| `circular_start` | string |  |  |  | only for a circular scaffold path: the domain 5′ end the sequence starts at, written helix[offset] as cadnano names it. Empty starts where the file's walk closed the loop. Advanced. |
| `staples` | `"drawn"` · `"auto"` · `"auto_break"` |  | `"drawn"` |  | which staples: the ones the design file draws, or new ones routed over the scaffold by cadnano's Auto-staple, optionally cut to length by cadnano's AutoBreak. Routing needs a cadnano design (v2, or cadnano 2.5's v3 read as its own v2 export), whose lattice it uses. Values: drawn (As drawn in the file), auto (Auto-staple), auto_break (Auto-staple, then AutoBreak). |
| `lattice` | `"honeycomb"` · `"square"` |  | `"honeycomb"` |  | the lattice Auto-staple crosses over on. A cadnano v2 file does not record it: a base count that is a multiple of 32 only is square and of 21 only is honeycomb, and this is used only where the count decides neither. Values: honeycomb (Honeycomb (21 bases per period)), square (Square (32 bases per period)). Only when staples is not drawn. Advanced. |
| `min_length` | number |  | `15` | ≥ 1 | AutoBreak: the shortest staple a cut may leave. In nt. Only when staples is auto_break. |
| `max_length` | number |  | `60` | ≥ 1 | AutoBreak: the longest staple a cut may leave. In nt. Only when staples is auto_break. |
| `target_length` | number |  | `35` | ≥ 1 | AutoBreak: the staple length the cuts aim for; the cuts chosen deviate least from it in total. cadnano's dialog shows 49 but always applies 35. In nt. Only when staples is auto_break. |
| `min_leg` | number |  | `3` | ≥ 2 | AutoBreak: the fewest bases a cut leaves between itself and a crossover. In nt. Only when staples is auto_break. Advanced. |
| `format` | `"oxdna"` · `"oxview"` |  | `"oxdna"` |  | which files to write: oxDNA's configuration and topology, or one oxView file. Values: oxdna (oxDNA (.dat and .top)), oxview (oxView (.oxview)). |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `dat` | string |  | the oxDNA configuration: box, then each nucleotide's position, backbone-base versor and helix direction; empty when the format is oxview |
| `top` | string |  | the oxDNA topology: each nucleotide's strand, base, 3' and 5' neighbours; empty when the format is oxview |
| `oxview` | string |  | the oxView file, with base pairs and strand colors; empty unless the format is oxview |
| `nucleotides` | number |  | nucleotides written |
| `sequenced` | boolean |  | whether bases come from the scaffold (true) or are all T because the design has no single scaffold strand |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_origami_oxdna",
  "arguments": {
    "design": "<string>",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### export_run_record

**Export run record**

A record of the work so far that a colleague can open without this conversation: pass each call you made (tool, arguments, receipt) and get a Jupyter notebook whose cells re-run them, or a Markdown log. Each call is run again here and marked reproduced, changed or refused; one that asks an outside service is listed without its answer. This server keeps no history, so only the calls you pass are in it.

<sub>read-only</sub>

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `title` | string |  |  |  | what this work was, for the document’s heading |
| `format` | `"notebook"` · `"markdown"` |  | `"notebook"` |  |  |
| `runs` | object[] | **yes** |  | 1–100 items | the calls to record, in the order they were made |
| `runs[].tool` | string | **yes** |  |  | the tool that was called, or `run_workflow` for a graph |
| `runs[].arguments` | object |  |  |  | exactly the arguments of that call |
| `runs[].receipt` | string |  |  |  | the receipt its answer carried |
| `runs[].note` | string |  |  |  | why it was run or what you took from it |

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_run_record",
  "arguments": {
    "runs": []
  }
}
```

</details>

[↑ top](#contents)

---

### export_trace

**Export trace**: _Write this read in the format named._

Write a Sanger read out in any of the eight formats the trace editor's Export section offers, and hand the file back as TEXT in the pipeline rather than as a download. Reports what the chosen target DROPPED (a read written as FASTA loses its annotations, and every target but FASTQ loses the per-base quality) because those losses are invisible in the file itself. Trims the ends first when asked, by the same three methods the Trim section offers, so a graph does not need a separate step to write a trimmed read.

<sub>read-only · runs locally on the engine · long-running</sub>

**Does not:**
- The formats the trace editor exports.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | which trace file to write: its name (`read_F.ab1`) or its project file id. A file id is project-specific, so a template ships this unset. |
| `format` | `"raw"` · `"plaintext"` · `"fasta"` · `"fastq"` · `"genbank"` · `"embl"` · `"gcg"` · `"nexus"` |  | `"fasta"` |  | the target. FASTQ is the only one that carries the per-base Phred; GenBank and EMBL are the only two that carry annotations; the rest are a bare sequence. |
| `trim` | `"none"` · `"auto"` · `"mott"` · `"window"` |  | `"none"` |  | trim the ends before writing, the same three ways the Trim section does. `none` writes the file's calls as they are; `auto` uses the file's own Mott record when it has one and the sliding window when it does not; `mott` is the instrument's record, which SCF and ZTR never carry; `window` always computes it here. |
| `use_internal_name` | boolean |  | `false` |  | name the record and the filename from the instrument's own sample record (ABIF `SMPL`) rather than from the file name. The instrument's name is often a plate well that means nothing outside the run; a file with no internal record uses its filename either way, and says so. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `text` | string |  | the file, as text. A VALUE and not a download, deliberately: a graph step that wrote to disk could not be composed with the step after it |
| `filename` | string |  | the name this would be saved as, with the user's own extension for this format applied |
| `sequence` | string |  | just the bases that were written, so a downstream step does not have to parse the record back apart |
| `bases` | number |  | how many bases the file carries |
| `fileBases` | number |  | how many calls the trace file holds. Read it against `bases`: the difference is what the bounds cut |
| `carriedQuality` | boolean |  | whether the per-base Phred reached the file. False on every target but FASTQ, and on a read that never had one |
| `firstBaseKept` | number |  | 1-based inclusive, the same convention `trim_trace` reports in and every trim readout in the editor uses |
| `lastBaseKept` | number |  | 1-based inclusive |
| `trimUsed` | string |  | which trim actually ran. `auto` answers `window` on a file with no Mott record, so a pipeline that assumed otherwise trimmed on a threshold nobody chose: the same trap `trim_trace`'s `methodUsed` exists for |
| `reading` | string |  | the same sentence the editor shows for this export, generated from it |
| `cautions` | any |  | what this export does and does not carry: the per-base quality on a target that cannot hold it, manual calls, annotations, and bases the bounds cut |
| `counts` | any |  | the accounting: calls in the trace file, bases written, and the manual calls and annotations carried |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "export_trace",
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

### get_construction_history

**Get construction history**: _What was this construct built from, by which recorded operations?_

What a construct was BUILT from: the recorded operations, the molecules they consumed, how many rounds deep the build goes, and which of the 5 sources the record came from. This is the build history, not the edit history — for what CHANGED in a document and when, call get_document_history instead.

<sub>read-only · runs locally on the engine · long-running</sub>

**Assumes:**
- The history recorded in the file (SnapGene, QUEEN, OpenCloning or SBOL).

**Does not:**
- Only what the file recorded; an unrecorded step is absent.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `document` | string |  |  |  | File id or name. The focused document when omitted, exactly as the panel. |
| `limit` | number |  |  | 1–500 | How many steps to return, oldest first. All of them when omitted. |
| `molecule` | string |  |  |  | Keep only the steps that produced or consumed this molecule, by its recorded name: the panel’s graph-node filter. Names that are not in the history are refused with the list of the ones that are. |
| `query` | string |  |  |  | Free text over the operation, the recorded command, its info field, the process id and name, and every molecule the step names: the panel’s step filter. Composes with `molecule` rather than replacing it. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `conclusion` | string |  | one generated sentence: how much was recorded, over how many rounds, from how many starting materials, and on whose authority. The same `conclusionOf` the panel headlines |
| `source` | string |  | which of the 5 records this came from: the workbench log, a SnapGene .dna reaction graph, a QUEEN build script, an OpenCloning strategy, or an SBOL 2/3 construction record |
| `steps` | any |  | the recorded operations, oldest first, with their inputs, products and enzymes. A step that records a coordinate also carries `window`: the bounds as the file writes them, the molecule they are an index INTO (never this one), and the intervals of this record they project onto through the map QUEEN writes into it; empty, with a stated reason, when those bases are not in the finished molecule |
| `matched` | number |  | how many steps the `molecule`/`query` filters kept: the panel prints `matched/total`, and collapsing the two would make "12 of 12" and "12 of 76" the same answer |
| `total` | number |  | recorded operations in the whole build, before any filter |
| `origin` | string |  | the record this was decoded out of, which is NOT always the document asked for: a file with no history falls back to the project, and this names what actually answered |
| `enzymes` | any |  | the enzymes this build cut with, as the history records them |
| `derivation` | any |  | the chain behind the answer: this history ← decoder ← read from ← graded against. The last link is absent for a build recorded here, which has no oracle behind it |
| `analysis` | any |  | what the record is evidence of, and the shape of the build: headed notes generated from this decode, the same tier the panel shows under its headline |
| `counts` | any |  | the accounting behind the sentence: recorded steps, steps the filters kept, starting materials, rounds and enzymes |
| `depth` | number |  | longest chain of operations from a starting material to the construct: 1 is a single round, and more means it was built on builds |
| `graph` | any |  | the lineage itself: `levels`, the molecule names by round with the starting materials at 0, and `edges`, every parent → product pair. This is the Graph and Lineage tabs’ own derivation, and without it a caller holding `steps` would have to rebuild it from the recorded commands |
| `process_flow` | any |  | the build as named processes: `groups` (the author’s process names, each with its operations in execution order), `operations` (the quinable call, its depth, what it consumed and produced, and its recorded arguments), and `depth`. Absent for a record that carries no re-executable command list (only a QUEEN history does) and `unavailable` with the upstream reason for the one build shape QUEEN cannot draw itself |
| `inputs` | number |  | molecules the history starts from: nothing recorded produced them |
| `cautions` | any |  | only what THIS history earned: a step the decoder could not follow, products a reaction could not have made, or a limitation of the source format. Empty is the healthy case |
| `protocol` | string |  | the same numbered bench-recipe protocol the panel renders and exports |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "get_construction_history",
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

### list_workflow_templates

**List workflow templates**

The built-in starter workflows: id, name, what each does and which tools it chains. Pass an `id` to get that template’s graph back, ready to hand to `run_workflow`. This server is stateless, so these are the shipped templates only, not anything a person has saved in their own editor.

<sub>read-only</sub>

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `id` | string |  |  |  | one template id; omit for the whole listing |

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "list_workflow_templates",
  "arguments": {}
}
```

</details>

[↑ top](#contents)

---

### plan_rnaseq_experiment

**Plan rnaseq experiment**: _For an RNA-seq experiment testing thousands of genes at a target false discovery rate, how many biological replicates per group are needed, and what power does a given number give?_

How many biological replicates an RNA-seq experiment needs when the question is about the WHOLE experiment rather than one gene: the exact negative-binomial test with the per-gene α derived from a target false discovery rate across m genes of which m1 are expected to move (RnaSeqSampleSize 2.23.0, Zhao et al. 2018; the test is Robinson & Smyth 2008's, edgeR's exactTest), or the AVERAGE power across genes whose effects differ, with the FDR controlled (ssizeRNA 1.3.3, Bi & Liu 2016). Give `solve_for` n to size the experiment or power to score a design. With `counts` and `dispersions` from a pilot, the power is computed per gene over that real distribution rather than for one idealised gene. Unlike calculate_rnaseq_power this makes no normal approximation, so it is the one to use at small n or low counts.

<sub>read-only · runs locally on the engine · randomised, reproducible with its seed</sub>

**Assumes:**
- Counts are negative binomial; the gene-level test is the exact conditional test on the two groups' totals, not a normal approximation.
- `exact` holds every prognostic gene at one average count and one dispersion unless `counts` and `dispersions` are given; `average_power` lets each gene's log-fold-change vary, drawn from a normal.
- The per-gene α is derived from the FDR as m1·power·f / ((m − m1)(1 − f)), which is the FDR-to-α step both packages use.

**Does not:**
- `exact` solves power on a whole-percent grid, so a power it returns is quantised to 0.01: that is upstream's resolution, not a rounding here.
- `average_power` reaches its answer through a minimizer whose critical value is pinned to about 1e-3; the sample size it returns is exact, the power behind it to about 2e-7.
- A dispersion estimated from a small pilot is itself uncertain, and the answer is more sensitive to it than to the fold change.
- Power by simulating whole experiments through edgeR, stratified by expression, is simulate_rnaseq_power's; ssizeRNA's own voom/limma simulation wrapper is not ported.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `method` | `"exact"` · `"average_power"` |  | `"exact"` |  | which question. `exact` powers one prognostic gene with the exact negative-binomial test at an α derived from the FDR; `average_power` asks what the mean power across genes is when each gene's effect is drawn from a normal. Values: exact (Exact negative-binomial test), average_power (Average power across genes). |
| `solve_for` | `"n"` · `"power"` |  | `"n"` |  | size the experiment, or score a design you already have. Values: n (Replicates per group). |
| `power` | number |  | `0.8` | 0–1 | the power to reach, when solving n. |
| `n` | number |  |  | ≥ 2 | biological replicates in the control group, when solving power. Only when solve_for is power. |
| `fdr` | number |  | `0.05` | 0–1 | the false discovery rate to control across the experiment. |
| `m` | number |  | `20000` | ≥ 2 | genes tested. Only when method is exact. |
| `m1` | number |  | `200` | ≥ 1 | genes expected to be differentially expressed. Only when method is exact. |
| `fold_change` | number |  | `2` | ≥ 0 | ρ, the minimum fold change to detect in a prognostic gene. Only when method is exact. |
| `count` | number |  | `5` | ≥ 0 | λ₀, the average read count for a prognostic gene in the control group. Only when method is exact. |
| `dispersion` | number |  | `0.5` | ≥ 0 | φ₀, the negative-binomial dispersion of a prognostic gene: the square of the biological coefficient of variation. Only when method is exact. |
| `size_ratio` | number |  | `1` | ≥ 0 | k, the ratio of treatment to control group size. Only when method is exact. Advanced. |
| `normalization_ratio` | number |  | `1` | ≥ 0 | w, the ratio of the two groups' normalization factors. Only when method is exact. Advanced. |
| `counts` | number[] |  |  |  | a pilot's average read count per gene. With `dispersions`, the power is computed for each of these genes and averaged, instead of for one idealised gene. Only when method is exact. |
| `dispersions` | number[] |  |  |  | the dispersion of each gene in `counts`, in the same order. Only when method is exact. |
| `pilot_table` | string |  |  |  | a pilot experiment's RAW read counts: genes in rows with the gene ID first, samples in columns, tab- or comma-separated, a header row naming the samples. edgeR estimates each gene's average count and dispersion from it (RnaSeqSampleSize's est_count_dispersion), and the design is sized over what that pilot actually shows instead of a typed guess. Only when method is exact. |
| `pilot_groups` | string |  |  |  | each pilot column's group, in the header's order, separated by commas (e.g. 'control, control, treated, treated'). Dispersion is estimated WITHIN groups, so leaving this unset on a pilot that compared two conditions counts the treatment as biological variation and oversizes the design. Only when pilot_table is set. |
| `pilot_genes` | number |  | `100` | ≥ 0 | how many of the pilot's genes are drawn at random to represent the distribution (RnaSeqSampleSize's repNumber). Every answer is a mean over THESE genes, so this is the Monte-Carlo size of the estimate: raising it steadies the answer and costs time, and 0 uses every gene above the count floor for the exact value it estimates. Only when pilot_table is set. |
| `pilot_seed` | number |  | `1` |  | the seed that draw runs under; the same table, settings and seed always select the same genes and give the same answer. Upstream draws unseeded, so its own answer moves between runs. Only when pilot_table is set. Advanced. |
| `pilot_min_count` | number |  | `5` | ≥ 1 | genes whose average count in the pilot is below this are not asked about (RnaSeqSampleSize's minAveCount). Only when pilot_table is set. Advanced. |
| `pilot_max_count` | number |  | `2000` | ≥ 1 | counts at or above this are held at it, because power is flat up there (maxAveCount). Only when pilot_table is set. Advanced. |
| `pilot_lib_size` | number |  |  | ≥ 1 | the library size the planned experiment will be sequenced at; every pilot count is scaled by it, so a pilot sequenced shallower does not make the design look underpowered. Left unset, the pilot's own. Only when pilot_table is set. Advanced. |
| `effect_mean` | number |  | `1.2` |  | the mean of the normal each gene's true log-fold-change is drawn from. Only when method is average_power. |
| `effect_sd` | number |  | `0.1` | ≥ 0 | the spread of those true effects ACROSS genes; 0 would make every gene identical. Only when method is average_power. |
| `sigma` | number |  | `1` | ≥ 0 | the common within-gene standard deviation on that scale. Only when method is average_power. |
| `pi0` | number[] |  |  |  | the proportion of genes with no effect. A list asks the question once per proportion, which is how the answer's sensitivity to it is read. Only when method is average_power. |
| `max_n` | number |  | `35` | ≥ 3 | the largest replicate count to search. Only when method is average_power. Advanced. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `method` | string or null |  | which of the two questions was answered |
| `solved` | string or null |  | which quantity was solved |
| `n` | number or null |  | replicates per group (the control group, when the groups differ) |
| `power` | number or null |  | the power that number of replicates gives |
| `alpha` | number or null |  | the per-gene α the FDR target implies |
| `curve` | object or null |  | power against replicates, which is the plot this question is read from |
| `curve.x` | number[] |  |  |
| `curve.series` | object[] |  |  |
| `curve.series[].name` | string |  |  |
| `curve.series[].y` | (number or null)[] |  |  |
| `curve.xLabel` | string |  |  |
| `curve.yLabel` | string |  |  |
| `curve.mark` | `"line"` · `"bar"` · `"point"` |  |  |
| `curve.title` | string |  |  |
| `curve.rules` | object[] |  |  |
| `curve.rules[].y` | number |  |  |
| `curve.rules[].label` | string |  |  |
| `curve.xScale` | `"linear"` · `"log"` |  |  |
| `curve.xRules` | object[] |  |  |
| `curve.xRules[].x` | number |  |  |
| `curve.xRules[].label` | string |  |  |
| `curve.xRules[].name` | string |  |  |
| `curve.points` | object[] |  |  |
| `curve.points[].name` | string |  |  |
| `curve.points[].x` | number[] |  |  |
| `curve.points[].y` | number[] |  |  |
| `curve.points[].excluded` | boolean[] |  |  |
| `curve.points[].flagged` | boolean[] |  |  |
| `curve.points[].low` | (number or null)[] |  |  |
| `curve.points[].high` | (number or null)[] |  |  |
| `curve.points[].places` | string[] |  |  |
| `curve.bands` | object[] |  |  |
| `curve.bands[].name` | string |  |  |
| `curve.bands[].low` | (number or null)[] |  |  |
| `curve.bands[].high` | (number or null)[] |  |  |
| `rows` | any |  | each (n, power) the search evaluated, one row per n in n order, or every (pi0, n, power) for average power |
| `perGene` | any |  | the power of each gene in `counts`, when a pilot distribution was given, named when it came from a pilot table |
| `pilot` | any |  | what was read off a `pilot_table`: genes in it, genes kept, its samples and their groups, edgeR's common dispersion and BCV, and the library size the counts were scaled to |
| `rCall` | string or null |  | the R call that reproduces the answer |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "plan_rnaseq_experiment",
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

### quantify_reporters

**Quantify reporters**: _How much of each spectrum's peptide, and of each protein, came from each labeled sample?_

Compare labeled samples in a TMT, TMTpro or iTRAQ run (MGF or mzML): reads every spectrum's reporter ions, corrects the reagent's isotope impurities and, given the identified peptides and the protein database, adds them up into each protein's abundance per sample. Validated against OpenMS IsobaricQuantifier and PeptideAndProteinQuant on PXD000001.

<sub>read-only · runs locally on the engine</sub>

**Assumes:**
- The kit chosen is the one the samples were labeled with; the median offset of each channel shows when it is not.
- The impurity percentages are the reagent lot's. The defaults are typical values, not your lot's.

**Does not:**
- Relative amounts between samples of one peptide or protein, not absolute amounts, and not comparable between proteins.
- Peptides isolated together share their reporters, which pulls ratios toward 1; precursor purity is not measured here.
- MS2 reporters only: a run that measured them in MS3 scans is not read.
- No test of significance: that needs replicates across the channels.

**Validated:** against the reference implementation by 2 golden suites.

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `run` | string | **yes** |  |  | the run file's contents, MGF or mzML with its spectra centroided; only MS/MS (MS level 2) scans are used. |
| `kit` | `"TMT 6-plex (127N, 129N)"` · `"TMT 6-plex (127C, 129C)"` · `"TMT 10-plex"` · `"TMT 11-plex"` · `"TMTpro 16-plex"` · `"TMTpro 18-plex"` · `"iTRAQ 4-plex"` · `"iTRAQ 8-plex"` | **yes** |  |  | the reagent set the samples were labeled with. The two 6-plex sets differ by 6 mTh at 127 and 129. |
| `tolerance` | number |  | `0.002` | ≥ 0 | a reporter must lie closer than this to its channel's m/z. In Th. |
| `minIntensity` | number |  | `0` | ≥ 0 | a weaker reporter counts as absent. |
| `completeOnly` | boolean |  | `false` |  | leave out a spectrum in which any channel is absent. |
| `correctImpurities` | boolean |  | `true` |  | give back to each channel the signal its reagent leaks into its neighbors. |
| `impurities` | string |  | `""` |  | one line per channel in the kit's order, percentages split by slashes as on the data sheet, NA where the sheet has none; empty uses typical values. Only when correctImpurities is true. |
| `normalizeTo` | string |  |  |  | divide each channel by its median ratio to this one, which assumes most peptides are unchanged; empty leaves intensities as measured. |
| `psms` | string |  | `""` |  | the matches to add up into proteins, as search_spectra writes them: a table with spectrum (its number in the run, or its title), peptide, charge and score. Leave out matches you do not trust. |
| `database` | string |  | `""` |  | the proteins searched, as FASTA. Only when psms is set. |
| `topN` | number |  | `3` | ≥ 0 | average this many of each protein's most abundant peptides; 0 uses them all. Only when psms is set. |
| `includeAll` | boolean |  | `false` |  | report a protein with fewer peptides than that from the ones it has. Only when psms is set. |
| `aggregate` | `"median"` · `"mean"` · `"weighted mean"` · `"sum"` |  | `"median"` |  | how a protein's peptides become one number. Only when psms is set. |
| `fixPeptides` | boolean |  | `false` |  | choose one set of peptides per protein for all channels, so a ratio never compares different peptides. Only when psms is set. |
| `equalizeChannels` | boolean |  | `false` |  | scale each channel so its median peptide abundance is the same, which removes unequal loading and assumes most proteins are unchanged. Only when psms is set. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>

| Field | Type | Unit | Description |
|---|---|---|---|
| `table` | string or null |  | one tab-separated row per spectrum: its number in the run, its peptide when given, one intensity per channel (0 is absent) and its title |
| `channels` | any |  | per channel: name, m/z, spectra with a reporter, median offset from the expected m/z (Th), normalization factor |
| `quantified` | number or null |  | spectra with at least one reporter |
| `proteins` | any |  | with identified peptides: per protein its accessions (more than one when the evidence cannot tell them apart), spectra, peptides and abundance per channel, null where too few peptides were seen |
| `proteinTable` | string or null |  | the same proteins as a tab-separated table |
| `method` | string or null |  | how the reporters were read, corrected and added up, named |

</details>

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "quantify_reporters",
  "arguments": {
    "run": "<string>",
    "kit": "TMT 6-plex (127N, 129N)",
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### read_answer_window

**Read answer window**

Read one window of an answer that came back cut to the size budget: the tool, the same arguments, the field its notice named, and which items or characters to return. The answer is derived again, so the window is the one that was cut.

<sub>read-only</sub>

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `tool` | string | **yes** |  |  | the tool whose answer was cut |
| `arguments` | object |  |  |  | the same arguments as that call |
| `field` | string | **yes** |  |  | the field the notice named ('' for the answer itself) |
| `offset` | integer |  | `0` | ≥ 0 |  |
| `limit` | integer |  | `1000` | ≥ 1 |  |

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "read_answer_window",
  "arguments": {
    "tool": "<string>",
    "field": "<string>"
  }
}
```

</details>

[↑ top](#contents)

---

### run_workflow

**Run workflow**

Run a workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, `$whenExpression` to make a step conditional, and `scatter` to run a step once per element of a list. Returns the run record: per-node status, outputs and errors, in topological order.

<sub>computes · open-world (reaches outside services)</sub>

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `graph` | object | **yes** |  |  | A workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, and the two constructs a single tool call cannot express, `$whenExpression` (run this node only if…) and `scatter` (run it once per element of a list input, gathering every output into an array). |
| `graph.id` | string |  |  |  | graph id; any stable string |
| `graph.name` | string |  |  |  | a label for the run record |
| `graph.nodes` | object[] | **yes** |  |  | one entry per step: `{ id, tool, params }`, where `params` are that tool’s own arguments as the tool listing documents them. Add `"$whenExpression": "subject.length > 500"` to make the step conditional, Operators: == != < > <= >= and or not && \|\| ! + - * / % ?? (`and`/`or`/`not` are the words for `&&`/`\|\|`/`!`). Functions: abs, ceil, contains, floor, isset, len, lower, max, min, number, round, upper. Property access and indexing work (`subject.length`, `rows[0].name`); method calls do not, and there is no ternary — a condition returns one verdict. — or `scatter: ["port"]` to run it once per element of that input. |
| `graph.edges` | object[] |  |  |  | the wires: `{ id, from: { node, port }, to: { node, port } }`, naming a node by its `id` and a port by the output or input name the tool listing gives. Wire an output into `$subject` to hand the product downstream, or into `$when` to gate a step on an upstream result. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "run_workflow",
  "arguments": {
    "graph": {
      "nodes": []
    },
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---

### validate_workflow

**Validate workflow**

Would this workflow graph run? Returns the blocking errors (an unknown tool, a wire into a port that does not exist, a cycle) each naming the node and the port, without running anything.

<sub>read-only</sub>

**Arguments**

| Argument | Type | Required | Default | Range | Description |
|---|---|---|---|---|---|
| `graph` | object | **yes** |  |  | A workflow graph: nodes naming tools, wires carrying one node’s output into another’s input, and the two constructs a single tool call cannot express, `$whenExpression` (run this node only if…) and `scatter` (run it once per element of a list input, gathering every output into an array). |
| `graph.id` | string |  |  |  | graph id; any stable string |
| `graph.name` | string |  |  |  | a label for the run record |
| `graph.nodes` | object[] | **yes** |  |  | one entry per step: `{ id, tool, params }`, where `params` are that tool’s own arguments as the tool listing documents them. Add `"$whenExpression": "subject.length > 500"` to make the step conditional, Operators: == != < > <= >= and or not && \|\| ! + - * / % ?? (`and`/`or`/`not` are the words for `&&`/`\|\|`/`!`). Functions: abs, ceil, contains, floor, isset, len, lower, max, min, number, round, upper. Property access and indexing work (`subject.length`, `rows[0].name`); method calls do not, and there is no ternary — a condition returns one verdict. — or `scatter: ["port"]` to run it once per element of that input. |
| `graph.edges` | object[] |  |  |  | the wires: `{ id, from: { node, port }, to: { node, port } }`, naming a node by its `id` and a port by the output or input name the tool listing gives. Wire an output into `$subject` to hand the product downstream, or into `$when` to gate a step on an upstream result. |

Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.

<details><summary><b>Minimal call</b></summary>

```json
{
  "name": "validate_workflow",
  "arguments": {
    "graph": {
      "nodes": []
    },
    "_subject": {
      "sequence": "<bases, or use accession / sample / file>"
    }
  }
}
```

</details>

[↑ top](#contents)

---
