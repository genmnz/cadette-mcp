# Publishing Cadette to Claude: launch kit

Everything needed to list Cadette in Claude's directory, ship it as a plugin, update it and take it down.
Checked against Anthropic's docs and the live server on 2026-12-25. The listing name is **Cadette**;
the server, URLs and repository are unchanged.

There are two listings. Both are submitted in the same developer portal,
**[claude.ai/directory/manage](https://claude.ai/directory/manage)** ("Submit new"). Any paid plan,
including Pro, can submit.

| Listing | What a user gets | Submit as |
|---|---|---|
| **Connector** (do this first) | Cadette's tools in Claude chat, Desktop, Cowork and Claude Code | "MCP connector" |
| **Plugin** | The same connector plus a skill that teaches Claude how to call Cadette | "Plugin bundle", from [`plugin/`](../plugin) |

Anthropic's docs recommend listing the server as a connector and, separately, a plugin that points at
the same URL, so users don't see two copies of the tools.

---

## 0. Before you submit

**Already true (checked 2026-12-25):**

- [x] All <!-- TOTAL:START -->469<!-- TOTAL:END --> tools the endpoint lists carry a `title`, a `readOnlyHint` and a
  `destructiveHint`. The directory requires this.
- [x] No catch-all tool takes an HTTP method. Reads and writes are separate tools.
- [x] Privacy policy is live: https://cadette.by-pm.workers.dev/privacy
- [x] Docs are live: https://cadette.by-pm.workers.dev/docs/api/mcp
- [x] `claude plugin validate ./plugin --profile directory` finds nothing to report.

**Still to do:**

- [ ] **Connect your GitHub account to claude.ai**, with push access to this repository. The plugin form
  asks for it before it accepts a submission.
- [ ] **Run the tools yourself as a custom connector** (§4). The form asks you to confirm it.
- [ ] **Refresh this repository's About box** on github.com (the gear beside "About"): it still names Jean, 326
  tools and a retired website.
- [x] The engine no longer lists the eleven tools that only work inside the browser workbench.
- [ ] **Registry entry** `io.github.genmnz/cadette` publishes itself once the renamed server is live. The old
  entries `io.github.genmnz/cadet` (3.0.0) and `io.github.genmnz/jean` (2.0.0) stay, because published versions cannot be deleted.
- [x] The plugin folder carries an MIT license (`plugin/LICENSE`, and `license` in `plugin.json`). It
  covers only the manifest and instructions in that folder; the server stays proprietary.

---

## 1. Which button to press

Three places look alike. Only one of them publishes.

| Button | Where | What it does | Who sees it |
|---|---|---|---|
| **Create a plugin** | claude.ai → Customize → Plugins → Add | Writes a new plugin with Claude or in an editor | Only you |
| **Upload plugin** | claude.ai → Customize → Plugins → Add → Upload plugin | Installs a plugin from a folder, `.zip` or `.plugin` file (a zip holding one `.claude-plugin/plugin.json`) | Only you (Team and Enterprise can share inside the organisation) |
| **Submit new** | [claude.ai/directory/manage](https://claude.ai/directory/manage) | Sends a listing for review: **MCP connector** or **Plugin bundle** | Everyone, once published |

To publish Cadette, use **Submit new** twice: first **MCP connector**, then **Plugin bundle**. You do not
need to create or upload anything: the plugin is already in this repository.

**Claude Science.** "Claude Science: Life sciences" is a bundle Anthropic curates (PubMed, bioRxiv,
ChEMBL, ClinicalTrials.gov and others). Its docs describe no way for a third party to apply, and the
directory docs do not publish the form's category list. What you control: pick the categories in §2, make the listing strong, and once it is published, ask Anthropic about
featuring through the portal, or at the MCP review address the directory's own support page gives.

---

## 2. Connector listing: copy and paste

Submit new → **MCP connector**.

**Server name**

```
Cadette
```

**One-liner** (max 200; this one is 182)

```
A free, private research and discovery engine for the life sciences: 450+ tools in 67 domains, most validated, that flag what is unusual, test hypotheses and proofread their answers.
```

**Description** (max 2,000; this one is 1,899). It names every domain the server serves.

```
Cadette is a free, private research and discovery engine for the life sciences. Claude computes with 450+ tools in 67 domains, most validated against their field's reference software, instead of recalling numbers that can be fluent and wrong.

Discovery first: Cadette flags what is unusual (restriction sites a genome avoids, codon-usage outliers, gene trees that reject the species tree, assays drifting from circulating genomes), tests it with the false discovery rate controlled, and ranks the next experiment.

Proofreading built in: a scientific answer carries an expert-designed synthesis block (conclusion, what would undermine it, how it was derived), so Claude checks its story against the engine's. Inputs and outputs are typed, so steps that do not fit are refused before they run.

Domains: novelty discovery, experimental design, databases and literature, BLAST; phylogenetics, dN/dS, genetic code, gene finding, repeats, population genetics; plasmid maps, digests and gels, ligation, Gibson, Golden Gate, recombination, assembly plans, annotation, feature files, provenance, GenBank/ENA export; primers, PCR, Tm, qPCR/ddPCR, fragment analysis; CRISPR, mutagenesis, deep mutational scanning; codon usage and optimization, back-translation, RBS, circuits, DNA origami, barcodes, in-situ probes; Sanger, clone verification, alignment, read mapping, BAM, contamination, methylation, dot plots, sequence properties, cgMLST; variants, copy number, RNA-seq, splicing, RNA editing, ribosome profiling, single cell; protein properties, domains, families, digests, proteomics, metabolomics, antibodies, structures; cheminformatics; cytometry, microscopy, curve fitting (IC50, Km, ELISA), bench math.

Free and private: no account or key. What you send is used for that answer and not kept; arguments and results are never logged. No ads, data sales or training. For research use, not diagnosis.
```

**Categories** (1 to 5). The public directory filters by `Health & life sciences` and `Data & analytics`, among
others; choose those two, in that order. The form's own wording has not been seen from here, so pick the closest
match. Leave out `Healthcare` and `Consumer health`: Cadette is for research, not patients.

**Keywords.** The connector form documents no keyword field, so the search terms are in the one-liner and the
description. The plugin's are the `keywords` in `plugin.json`.

**Tools.** Not typed in: the form reads them from the server. The same list as text is in
[`tool-list.md`](tool-list.md).

| Field | Value |
|---|---|
| Server URL | `https://cadette.by-pm.workers.dev/mcp?via=claude-directory` (the `via` tag only labels usage counts; the server answers the same without it. The plugin uses this exact URL too, so someone who installs both sees one set of tools) |
| Transport | Streamable HTTP |
| Authentication | None |
| Documentation URL | `https://cadette.by-pm.workers.dev/docs/api/mcp` |
| Privacy policy URL | `https://cadette.by-pm.workers.dev/privacy` |
| Support contact | `https://github.com/genmnz/cadette-mcp/issues` (or a support email you check) |
| Company | Project Melad |
| Website | `https://cadette.by-pm.workers.dev` |
| Icon | [`plugin/.claude-plugin/icon.png`](../plugin/.claude-plugin/icon.png) (1024 × 1024) |
| URL slug | `cadette` (**locked after publication**) |
| Test account | Not needed: there is no sign-in |

**Use cases** (paste one per field, in this order; if the form takes fewer, keep the first ones: they lead with discovery and proofreading)

```
Find what is unusual in a genome: Claude asks which restriction sites a phage avoids beyond what its composition predicts, and which genes use codons their own genome does not explain, then tests each finding with the false discovery rate controlled.
```

```
Check that a published diagnostic assay still works: Claude measures how often its primers and probe mismatch the genomes circulating now, and where in each oligo the mismatches sit.
```

```
Decide whether a gene is worth pursuing as a drug target: Claude compiles the evidence into a dossier and tests the hypothesis against public expression and GWAS data by sequential falsification.
```

```
Get answers you can check: every result comes with the engine's conclusion, what would undermine it and how it was derived, so Claude passes on the caveat that matters (the wrong reading frame, the wrong genetic code, too few reads) instead of a confident number.
```

```
Hand over work a colleague can re-run: Claude chains typed tools into one checked workflow, then exports the session as a notebook that runs every call again and says which answers reproduced.
```

```
Clone a gene in one conversation: "Put EGFP into pET-28a by Gibson." Claude designs the primers with their overlaps, simulates the assembly, and predicts the diagnostic digest and gel, so the plan is checked before anything is ordered.
```

```
Plan a CRISPR knockout or knock-in end to end: Claude picks and scores guides, surveys off-targets, builds a repair template with real homology arms, designs screening primers outside the arms, and lists the protocol and every oligo to buy.
```

```
Verify a clone from its sequencing result: Claude compares the reads with the construct you designed and reports every difference, where it is, and which feature it lands in.
```

```
Analyse a qPCR run: Cq values called from the raw amplification curves, relative expression by ΔΔCq with its uncertainty propagated, reference genes ranked by stability, and a MIQE checklist.
```

```
Read a genome with the right genetic code: Claude infers which code a mitochondrial, ciliate or metagenomic sequence actually uses before translating it, optimising it or calling variant effects.
```

```
Build a phylogeny and test for selection: Claude aligns the sequences, picks the substitution model, infers a tree with branch support, and estimates dN/dS across the codon alignment.
```

```
Analyse a flow cytometry experiment: quality control, compensation, auto-gating, FlowSOM clustering and differential abundance between conditions, from the FCS files.
```

```
Interpret an RNA-seq experiment: differential expression between conditions, gene-set enrichment on the result, and the splice junctions that change between groups.
```

```
Plan the experiment before running it: how many samples a t-test, ANOVA or RNA-seq design needs for the power you want, and the effect size a pilot supports.
```

```
Assess an antibody: Claude numbers and types the chains, finds CDR canonical classes and developability liabilities, and proposes a humanised sequence by CDR grafting.
```

```
Go from accession to answer: Claude fetches a record from NCBI, UniProt or EMBL-EBI and passes it straight to any tool, with no copying and pasting of sequences.
```

```
Turn plate-reader numbers into a constant you can report: IC50, Km, growth rate or ELISA concentrations with confidence intervals, and a warning when the doses tested cannot support the value.
```

```
Measure a microscope image instead of describing it: Claude counts nuclei and cells, reports size, brightness and nucleus-to-cytoplasm ratio for each, and follows cells through a movie.
```

```
Check a gel photograph against the digest you planned: every band sized from the ladder, and each lane marked as matching the prediction or not.
```

```
Explore a single-cell study: quality filters, clusters, a UMAP, the genes that mark each cluster and a suggested cell type, from your own matrix or a published one.
```

```
Take an untargeted metabolomics run from raw files to pathways: detect and align ions, remove drift, test groups, name candidates by mass and MS/MS spectrum, and see which pathways changed.
```

```
Score a deep mutational scan: a score and standard error for every variant, replicates combined, and a map of which positions tolerate change.
```

**The form's other questions**

| Question | Answer |
|---|---|
| What people need before connecting | `Nothing. No account, API key or subscription.` |
| Reads, writes or both | Read. If it asks why: `Cadette only computes and looks things up. Tools that design or assemble return a new sequence and are therefore not marked read-only, but nothing is stored or changed in any account or outside service.` |
| Whose API is it | Your own. Some tools also query public scientific databases you do not control, which the data-handling text says. |
| Personal health data | No. Cadette is a research tool and is not meant for identifiable patient data. |
| Sponsored content | No |
| Allowed link URIs | Leave empty |

**Screenshots.** Cadette's results open as interactive views, so the form asks for 3 to 5 PNG images at
least 1,000 px wide, showing only the app's response, with the prompt typed separately beside each. These
are real results, in [`assets/listing/`](../assets/listing):

| Image | Prompt to paste beside it |
|---|---|
| [`plasmid-map.png`](../assets/listing/plasmid-map.png) | `Draw the plasmid map of pEGFP-N1 with its common cloning sites.` |
| [`microscopy-nuclei.png`](../assets/listing/microscopy-nuclei.png) | `Count the nuclei in this image and tell me how much of the FKHR-GFP is in the nucleus.` |
| [`phage-t7-site-avoidance.png`](../assets/listing/phage-t7-site-avoidance.png) | `Which restriction sites does phage T7 (V01146) avoid more than its composition predicts?` |
| [`dose-response-ic50.png`](../assets/listing/dose-response-ic50.png) | `Fit these dose-response curves and give me the IC50 of each herbicide with its confidence interval.` |
| [`gel-photo-check.png`](../assets/listing/gel-photo-check.png) | `Size the bands on this gel photo against the ladder. Does every plasmid show the 2.1 and 2.8 kb fragments I expected?` |

The microscope image is BBBC013 (Broad Bioimage Benchmark Collection); the gel photograph is figure 7B of
Goto & Nagano 2013 ([PLOS ONE](https://doi.org/10.1371/journal.pone.0056530), CC BY 4.0).

**Data handling**

```
Cadette needs no account. The sequences, files and parameters sent with a call are used to compute that answer and are not kept; nothing is carried between calls, and tool arguments and results are never logged. To count usage, each request records the tool name, client, host-reported country, status and duration, with a one-way identifier that changes monthly in place of the IP address. Tools that query public scientific databases and services (such as NCBI, EMBL-EBI, UniProt and UCSC) send them only what the request needs: the query, or the sequence for a remote search such as BLAST. Four tools that submit EMBL-EBI jobs also pass on a contact email, because EMBL-EBI requires one; Cadette does not keep it. Cadette is for research use and is not intended for identifiable patient data. No ads, no data sales, no model training.
```

Then confirm on **Test & launch** that you ran the tools yourself (§4), complete the seven compliance
acknowledgments and submit. Anthropic scans the submission
automatically. When it is approved (as a Community connector by default), press **Publish**.

---

## 3. Plugin listing

The plugin lives in [`plugin/`](../plugin). This repository is deliberately **not** a marketplace: with a
`marketplace.json` at the root, the directory scans the whole repository and refuses it, because of the
catalogue script, the workflow, and generated docs over 256 KB. Keep everything the plugin needs inside
`plugin/`, and keep only Markdown, JSON and images there.

```
plugin/
  .claude-plugin/plugin.json   name, version, links, icon
  .claude-plugin/icon.png      listing icon (used only the first time it is saved in the portal)
  .mcp.json                    the Cadette server, type http
  skills/cadette/SKILL.md         how to name the molecule (_subject), find tools, report results
  README.md                    the listing text the directory reads
  LICENSE                      MIT, for the plugin folder only; the Cadette server stays proprietary
```

**Installing it before the listing is live.** A plugin can only be installed through a marketplace:
`claude plugin install <path>` is refused, and `claude plugin marketplace add genmnz/cadette-mcp`
fails with "Marketplace file not found" because there is no `marketplace.json` at the root. So the
manifest lives at [`docs/marketplace.json`](marketplace.json) instead, which `marketplace add` takes
as a URL, and which names the plugin by repository and path:

```bash
claude plugin marketplace add https://raw.githubusercontent.com/genmnz/cadette-mcp/main/docs/marketplace.json
claude plugin install cadette@cadette-by-pm
```

Checked on 2026-12-23 with Claude Code 2.1.357: the marketplace is accepted, the plugin installs
from `plugin/` on the default branch and reports `enabled`. Keeping the manifest out of the root is
what lets the directory go on validating `plugin/` alone.

**Submit to the directory:** portal → Submit new → **Plugin bundle**. In the **Repository** field paste
the folder's link, not the repository's:

```
https://github.com/genmnz/cadette-mcp/tree/main/plugin
```

That fills in the path `plugin` and the branch `main`. Without the path, the portal validates the
repository root, which is not a plugin: it reports "No plugin.json", a missing license, and findings
in the docs and the workflow that are not part of the plugin. The repository must be public (it is).
The form then reads the listing from the folder, asks the data questions below, takes a
contact email and four acknowledgements, and offers automatic checks for new commits.

| Data handling question | Answer |
|---|---|
| Does it read or store personal data? | `No storage. The plugin has no account and keeps nothing. Four tools that submit EMBL-EBI jobs take a contact email, which EMBL-EBI requires; it is passed on and not kept.` |
| Does it send data to services other than its declared connectors? | `The plugin itself talks only to the Cadette server. For database lookups that server queries public scientific services (such as NCBI, EMBL-EBI, UniProt and UCSC) and sends only what the request needs.` |
| How long does it keep data? | `Inputs and results are not kept after the answer is returned. Usage records (tool name, client, country, status, duration and a one-way identifier that changes monthly) are kept for counting and are not tied to a person.` |
| Is it intended for people under 18? | `No` |

 Press **Submit for
review**, then **Publish** once it passes. The first organization to submit this folder owns the listing,
so submit it from the account that will keep it.

The plugin's name and description come from `plugin/.claude-plugin/plugin.json` and
`plugin/README.md`.

**Before the listing is live**, anyone can still use the server itself, as a custom connector (§4) or in
Claude Code with `claude mcp add --transport http cadette https://cadette.by-pm.workers.dev/mcp`. Once the plugin
is published, it installs from the directory.

---

## 4. Try it yourself first (Pro)

1. Open [claude.ai/customize/connectors](https://claude.ai/customize/connectors) → **Add custom connector**.
2. Name `Cadette`, URL `https://cadette.by-pm.workers.dev/mcp`, authentication **none**. Add, then Connect.
3. In a new chat: *"Find BamHI sites in GGATCCAAAA."* It should call `find_restriction_sites`.

Or use the prefilled **Add Cadette as a connector** link in the README. Remove the custom connector before you install the listed
one, or the tools appear twice.

---

## 5. Updating

**What changes what:**

| You changed… | What to do | Who sees it |
|---|---|---|
| Tools: new domain, new tool, a fix | Deploy the engine. Users get the tools at once. Then send a listing edit in the portal so the tool names shown on the listing match (reviewed). | Every connector and plugin user, at their next session |
| Server name, description, version | Edit `apps/web/server.json` in the engine **and bump `version`**, then deploy | MCP Registry, at the next daily sync |
| Connector tagline, description, categories, links, icon, support contact | Portal → your connector → edit → save → submit for review | Directory, once approved |
| Connector name | Portal. A published name change goes through re-review. | Directory, once approved |
| Connector URL slug | **Cannot be changed** after publication | — |
| Plugin name, description or skill | Edit the files in `plugin/` on github.com, **bump `version` in `plugin.json`**, commit to `main`, then portal → **Check for new commits**. Each version is re-scanned; the old one keeps serving until the new one passes. | Directory and plugin users |
| Plugin contact, data answer, tracked branch, auto-publish | Portal → plugin → Settings (self-serve) | — |
| Plugin repository or folder | Cannot be changed. It needs a new submission. | — |
| Plugin `name` in `plugin.json` (`cadette`) | Do not change it after publication. Change `displayName` instead. | — |

**This repository follows the server on its own.** The daily workflow
([`registry.yml`](../.github/workflows/registry.yml)) regenerates the README catalogue and
[`docs/tools/`](tools/README.md) from the live server, and republishes the registry entry when the
server reports a new version. To run it now, on github.com: Actions → *Sync MCP Registry listing and tool
reference* → Run workflow. When a domain from [`roadmap.md`](roadmap.md) ships, move its row from "coming" to
"live" there.

**Plugin users get a new version** once it passes the directory's scan (§5 table: bump `version`, then
**Check for new commits** in the portal).

### Example: the MCP router

The router is already live. `https://cadette.by-pm.workers.dev/mcp/discover` lists 7 tools (`find_tools`
searches the catalogue, `call_tool` runs a match, the rest run workflows and read long answers), and `https://cadette.by-pm.workers.dev/mcp/<section>` lists
one section, for example `/mcp/cloning`. The full endpoint lists every tool, which costs every chat
a lot of context.

- **Tell people about it** (no resubmission): add the URL to the README and the docs page, and to the
  listing description in the portal (reviewed edit).
- **Make the plugin use it**: change `plugin/.mcp.json`'s `url` to `.../mcp/discover`, add a line to
  `skills/cadette/SKILL.md` saying to call `find_tools` first, and bump `version` in `plugin.json` to
  the next version. Try the URL as a custom connector first (§4).
- **Make the connector use it**: the listed URL is part of the reviewed listing, so change it in the
  portal and expect re-review. A second listing (for example "Cadette (lite)") is the alternative.

The same pattern holds for any new capability: if it is behind the same URL, deploying is enough. If
it needs a new URL or new instructions, change the plugin (bump the version) or the listing (portal
review).

---

## 6. Taking it down

| What | How |
|---|---|
| **Directory connector** | Write to the MCP review address on the directory's support page and ask for the listing to be removed. The portal has no delist button for connectors. The same address handles edits the portal cannot make. |
| **Directory plugin** | Portal → plugin → **Delist plugin**. It can take a while to disappear from every app, and relisting is a request. Before publication: **Withdraw submission** or **Delete draft**. |
| **MCP Registry** | Published versions can never be deleted. Stop publishing new ones by disabling the workflow on github.com (Actions → the workflow → ⋯ → Disable workflow). |
| **For a single user** | claude.ai: Customize → Connectors (or Plugins) → Cadette → remove. Claude Code: `/plugin` → Installed → Cadette → uninstall. |

Taking the server offline breaks every install at once. Do it only after the listings are gone.

---

**Sources:** [plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference.md) ·
[marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace.md) ·
[publishing plugins](https://code.claude.com/docs/en/plugins/publish.md) ·
[connector submission](https://claude.com/docs/connectors/building/submission.md) ·
[review criteria](https://claude.com/docs/connectors/building/review-criteria.md) ·
[after publishing](https://claude.com/docs/connectors/building/after-publishing.md) ·
[directory](https://claude.com/docs/directory/publish.md)
