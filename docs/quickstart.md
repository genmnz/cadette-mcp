# Quickstart: from nothing to a real answer

For a scientist at a bench, not a developer. There is nothing to install, no account and no key:
you point your assistant at one URL, then ask for things in your own words.

Every output on this page is a real reply from `https://cadette.by-pm.workers.dev/mcp`, pasted
unedited, with the exact call that produced it, so you can reproduce any of them yourself.

## Contents

- [Connect](#connect)
- [1. Will these four enzymes open my plasmid cleanly?](#1-will-these-four-enzymes-open-my-plasmid-cleanly)
- [2. Give me primers and a cycling program](#2-give-me-primers-and-a-cycling-program)
- [3. What does my qPCR plate actually say?](#3-what-does-my-qpcr-plate-actually-say)
- [Reproducing these yourself](#reproducing-these-yourself)
- [Where to go next](#where-to-go-next)

## Connect

In Claude Desktop, Claude Code, ChatGPT, Cursor or any other MCP client, add a remote server:

| | |
|---|---|
| Name | `cadette` |
| URL | `https://cadette.by-pm.workers.dev/mcp` |
| Transport | Streamable HTTP |
| Authentication | none |

For clients configured by file, that is one line:

```json
{ "mcpServers": { "cadette": { "url": "https://cadette.by-pm.workers.dev/mcp" } } }
```

Then check it answers, by asking for something you can verify by eye: *"find the BamHI sites in
GGATCCAAAA"*. One site, cutting after position 1. If you get a confident answer with no tool call
visible, the server was not added and your assistant is guessing, which is the whole thing this is
here to stop.

If the whole catalogue is more than your client wants to hold at once, connect
`https://cadette.by-pm.workers.dev/mcp/discover` instead: a handful of tools, a search and a runner among them,
reaching all of the rest. One field only, say qPCR, is `https://cadette.by-pm.workers.dev/mcp/qpcr`. See
[protocol.md](protocol.md#smaller-listings-mcpdiscover-and-sections).

## 1. Will these four enzymes open my plasmid cleanly?

The question before a cloning step: which of my enzymes cut my vector exactly once, and what ends do
they leave? Ask for it with the accession and nothing else — the record is fetched for you.

> Check pUC19 (NCBI L09137) for EcoRI, HindIII, PstI and XbaI sites. Which of them cut only once?

```
4 cuts from 4 of the 4 enzymes asked for; EcoRI, HindIII, PstI, XbaI cut exactly once.

What would undermine this:
- 4 of the 4 enzymes cut exactly ONCE (EcoRI, HindIII, PstI, XbaI), which is what linearises a
  circular molecule in one piece and is the property a cloning site is chosen for. On a LINEAR
  molecule the same single cut gives two fragments instead, so the count is the fact and the
  topology decides what it means.

- asked for: EcoRI, HindIII, PstI, XbaI
- cuts per enzyme: EcoRI 1 · HindIII 1 · PstI 1 · XbaI 1
- ends: 3 with a 5' overhang · 1 with a 3' overhang
- positions: EcoRI at 397 (AATT) · XbaI at 424 (CTAG) · PstI at 440 (TGCA) · HindIII at 448 (AGCT)
```

Four single cutters, all inside 51 bp of each other in the pUC19 polylinker, each with the overhang
it leaves. The reply also names what it did **not** check, which is the part worth reading:
the host's own methylation can block a site (`check_methylation_block`), and the wrong buffer adds
sites that are not in the sequence at all (`find_star_sites`).

It also tells you what it read, so a number can always be traced back to a record:

```
resolved: {"subject":{"id":"ncbi:L09137","name":"SYNPUC19CV","length":2686,"circular":true,
  "provenance":{"db":"ncbi","label":"NCBI Nucleotide","accession":"L09137",
  "fetchedAt":"2026-12-22T18:22:39.996Z"}}}
```

## 2. Give me primers and a cycling program

Paste a coding sequence and say what you want to run it at. Here, the 720 bp EGFP CDS at a 60 °C
target:

> Design primers for this sequence with a 60 °C target Tm, and give me the cycling program.

```
forward  ATGGTGAGCAAGGGCG         16 nt   60.7 °C   62.5% GC
reverse  TTACTTGTACAGCTCGTCCATG   22 nt   60.5 °C   45.5% GC
product  720 bp · 61.5% GC · melts at 84.2 °C · anneals at 62.2 °C

|95°C|95°C               |    |tmf:60.7
|____|_____          72°C|72°C|tmr:60.5
|3min|30s  \ 62.2°C _____|____|45s/kb
|    |      \______/ 0:32|5min|GC 61%
|    |       30s         |    |720bp
```

A program you can type into the machine, and a second one for a proofreading enzyme. The caveats
come with it, and the third is the one that catches people:

```
- You asked for 60 °C and got 60.7 / 60.5 °C: the footprint grows one base at a time from the
  template end and stops at the first length that reaches the target.
- The 62.2 °C annealing temperature is not a primer melting temperature: 70% of it is the
  AMPLICON's 84.2 °C (0.3*60.5 + 0.7*84.2 - 14.9 = 62.2), so it tracks the product's GC and
  length rather than the oligos.
- No buffer was stated, so every temperature here is in the nearest-neighbour defaults rather
  than in your mix. That is not a labelling detail: the buffer picks the oligo, because the
  search stops at a Tm it measures in whatever salt it was given. Measured on this corpus
  against the tool's own target: the defaults design an 18/16 nt pair, and 200 mM Na with
  6 mM Mg designs 14/13 nt from the same template. Set `conditions` to design in the reaction
  you will run.
```

## 3. What does my qPCR plate actually say?

No sequence needed: your own Ct values, as they come off the instrument. Three control wells and
three LPS-treated, IL6 against ACTB.

> Here are my Ct values for IL6 and ACTB, three controls and three LPS. What is the fold change?

```
IL6     ACTB
28.4    19.8     control
28.7    20.1     control
28.5    19.9     control
24.9    19.9     LPS
25.3    20.2     LPS
25.1    20.0     LPS
```

```
# the two result rows, rounded
LPS      IL6   relative expression 11.58   (9.72 – 13.78)   ΔΔCt -3.53
control  IL6   relative expression  1.00   (0.86 –  1.16)   the denominator

What would undermine this:
- delta-delta-Ct ASSUMES "ACTB" and every target amplify at the same efficiency, and nothing in
  this run checked that: there is no dilution series behind these numbers. Pass
  `standard_ct_table` and `amounts` with `assess_efficiency` to turn the assumption into a
  measurement.
- no significance test ran: the bounds on each row are propagated measurement error, not a
  confidence interval from a test, and nothing here is a p value. `sig_test` is what adds one.

How it was derived:
Every row of the reference group is 1 by construction — it is the denominator, not a result — and
a fold change is a ratio between group means of a log-scale quantity, so its interval is
asymmetric around 1 whatever the test says.
```

An 11.6-fold induction, and the two sentences that stop it being quoted as more than it is. Two
other models are a word away: `delta_ct` calibrates to the control group without a reference gene,
and `relative_curve` fits your real dilution series instead of assuming an efficiency of 2.

## Reproducing these yourself

The three calls above, verbatim. Each returns an event stream, so the reply is the `data:` line.

```bash
call() { curl -sS -X POST "https://cadette.by-pm.workers.dev/mcp$1" \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  --data-binary "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",
    \"params\":{\"name\":\"$2\",\"arguments\":$3}}" | sed -n 's/^data: //p'; }

# 1
call "" find_restriction_sites \
  '{"_subject":{"accession":"L09137","source":"ncbi"},
    "enzymes":["EcoRI","HindIII","PstI","XbaI"]}'

# 2 — paste the whole EGFP CDS (720 bp) in place of the ellipsis
call /primer-designer design_primers \
  '{"_subject":{"sequence":"ATGGTGAGCAAGGGCGAGGAG…TACAAGTAA"},"target_tm":60}'

# 3
call /qpcr relative_expression \
  '{"ct_table":"IL6\tACTB\n28.4\t19.8\n28.7\t20.1\n28.5\t19.9\n24.9\t19.9\n25.3\t20.2\n25.1\t20.0\n",
    "groups":"control\ncontrol\ncontrol\nLPS\nLPS\nLPS",
    "reference_gene":"ACTB","reference_group":"control","model":"delta_delta_ct"}'
```

## Where to go next

- The molecule you act on, the shape of a reply and how errors look: [protocol.md](protocol.md).
- Every tool's arguments and outputs, by field: [tools/](tools/README.md).
- What is being built next: [roadmap.md](roadmap.md).
