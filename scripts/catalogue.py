"""Regenerate every tool listing in this repository from the live server.

Writes, from https://cadette.by-pm.workers.dev/mcp at run time:

- README.md: the tool and domain counts and the catalogue (TOOLS markers): every domain with its
  day-to-day line, every tool with the question it answers, linked to its reference entry;
- plugin/README.md: the counts and one line per domain (PLUGIN markers);
- docs/tools/<section>.md: the full reference for every tool: its question, full description,
  every argument (nested options flattened, with type, default, range, unit and allowed values),
  every output field, its contract (assumptions, limits, validation, network, randomness);
- docs/tools/README.md: the section index and an A–Z table of every tool;
- docs/tool-list.md: every tool the server lists as plain `name: what it does` lines, ready to copy;
- docs/task-index.md: every tool its hand-written tables do not reach (REST markers);
- docs/protocol.md: the handshake, the server's own instructions, the subject sources and one row
  per domain endpoint (read off the endpoint card's `domains`), between their markers (the prose
  around them is written by hand).

Nothing in those files is typed by hand, so they can never describe a tool the server does not
have. Run daily by .github/workflows/registry.yml; by hand with `python3 scripts/catalogue.py`
(`--cache DIR` reuses saved server responses while you iterate, instead of calling the server).
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

ENDPOINT = "https://cadette.by-pm.workers.dev/mcp"
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
PLUGIN_README = ROOT / "plugin" / "README.md"
DOCS = ROOT / "docs"
TOOLS_DIR = DOCS / "tools"
PROTOCOL = DOCS / "protocol.md"
PUBLISHING = DOCS / "publishing.md"
TOOL_LIST = DOCS / "tool-list.md"
TASK_INDEX = DOCS / "task-index.md"

# Shown in this order. A tool lands in the first section whose rule matches; anything unmatched
# falls into its server-declared capability, so a new tool is never dropped from the list.
SECTIONS = [
    ("cloning", "🧬 Cloning & assembly", "Digests, ligations, Gibson, Golden Gate, Gateway-style recombination, part grammars and assembly planning."),
    ("amplify", "🔥 PCR, primers & thermocycling", "Primer design for every kind of PCR, melting temperatures and reaction simulation."),
    ("crispr", "✂️ CRISPR & genome editing", "Guide design and scoring, off-targets, screens, and editing outcomes measured from traces."),
    ("sequencing", "📈 Sanger, sequencing & verification", "Trace reading, base calling, construct verification, read QC and alignment to a reference."),
    ("qpcr", "🧪 qPCR & digital PCR", "Amplification and melt curves, RDML runs, droplet gating, uncertainty and relative quantification."),
    ("design", "🎛️ Design & expression", "Codon optimisation, RBS and operons, probes, barcodes, genetic circuits and annotation."),
    ("phylo", "🌳 Alignment & phylogenetics", "Pairwise and multiple alignment, dot plots, model selection, trees and tree comparison."),
    ("variants", "🧫 Genomics, variants & copy number", "Variant calls, copy-number segmentation, LOH and mosaicism, genome regions."),
    ("protein", "🧩 Proteins, domains & proteomics", "Domains and motifs, residue sites, protein properties and peptide evidence."),
    ("chem", "⚗️ Cheminformatics", "Molecules, conformers, scaffolds, reactions, chemical space and library screening."),
    ("discovery", "🔬 Expression & hypothesis testing", "Differential expression, gene-set enrichment and falsification-tested discovery programmes."),
    ("data", "🗄️ Public databases & records", "Search and fetch from NCBI, EMBL-EBI, UCSC, UniProt and more, then hand the record to any tool."),
    ("analyze", "📊 Sequence analysis", "Everything else a bench scientist asks of a sequence."),
    ("pipelines", "🔗 Pipelines & lab records", "Chain tools into reproducible workflows, export records, keep lab notes."),
]

RULES = [
    ("cloning", r"gel|digest|ligat|gibson|golden_gate|assembl|domesticat|overhang"),
    ("design", r"codon|back_translate|rbs|operon|probe|circuit|barcode|index_oligo|annotat"),
    ("protein", r"antibody|antigen"),
    ("crispr", r"crispr|guide|sgrna|off_?target|base_edit|indel|tide|screen_"),
    ("qpcr", r"qpcr|cq|melt|rdml|droplet|dpcr|taqman|uncertainty|amplification"),
    ("phylo", r"tree|phylo|align|dot_plot|substitution|msa"),
    ("variants", r"variant|copy_number|region|cnv|loh|mosaic|population"),
    ("chem", r"molecul|compound|tautomer|conformer|scaffold|reaction|protonation|r_groups|activity_cliff|chemical|structure_library"),
    ("protein", r"protein|domain|motif|residue|peptide|blast_cdd|smart|proteom"),
    ("discovery", r"discover|differential|gene_set|enrichment|hypothes|gene_trait|falsif"),
    ("data", r"search_|fetch_|lookup_|query_database|list_databases|literature|accession|find_assemblies|list_samples|ontology|omics"),
    ("pipelines", r"workflow|experiment|export|deposit|construction|preference|collection|report"),
]

# The README catalogue is grouped by the server's own domain endpoints (`/mcp/<domain>`, read off
# the endpoint card at run time), each with one hand-written line on the day-to-day work it does.
# A domain the server adds that is not named here still appears, under "More domains", with its
# tools; a tool in no domain lands in one of the CORE groups below, or in "More tools".
FAMILIES = [
    ("discovery", "🔬 Discovery & research"),
    ("evolution", "🌳 Evolution & genome biology"),
    ("cloning", "🧬 Cloning & construct design"),
    ("amplify", "🔥 Primers, PCR & qPCR"),
    ("editing", "✂️ Genome editing & mutagenesis"),
    ("synbio", "🎛️ Expression & synthetic biology"),
    ("sequencing", "📈 Sequencing, reads & verification"),
    ("genomics", "🧫 Genomics & transcriptomics"),
    ("protein", "🧩 Proteins, structures & proteomics"),
    ("chem", "⚗️ Chemistry"),
    ("cells", "🧪 Cells & the bench"),
    ("everyday", "🧰 Everyday work, pipelines & figures"),
    ("more", "➕ More"),
]

DOMAINS = {
    # discovery
    "novelty-discovery": ("discovery", "Novelty discovery", "Turn a hunch into a pre-registered test: flag what is unusual (restriction sites a genome avoids, codon-usage outliers, discordant gene trees, assay oligos drifting away from circulating genomes, annotations a predictor contradicts), run falsification programmes with the false discovery rate controlled, rank the next experiment by what it would teach, test a motif against shuffled sequence, and check whether a paper already reported the finding."),
    "experimental-design": ("discovery", "Experimental design", "Before the experiment: how many samples a t-test, ANOVA, proportion or RNA-seq design needs for the power you want, the effect size a pilot supports, and which candidates are best across competing objectives."),
    "bio-connectors": ("discovery", "Public data & literature", "Pull the evidence in: search and fetch records from NCBI, EMBL-EBI, UCSC and UniProt; look up genes, variants, proteins, compounds, trials, ontologies, expression and published single-cell files; search and screen the literature; extract the accessions and values a paper reports, verbatim."),
    "ebi-remote-services": ("discovery", "BLAST & EMBL-EBI services", "BLAST your sequences or run EMBL-EBI aligners, then turn the hits into a tree or a similarity network; search and cluster your own protein set with no remote service."),
    # evolution
    "phylogenetics": ("evolution", "Phylogenetics", "Build a tree the way a paper does: choose the substitution model, infer maximum-likelihood, Bayesian, distance or parsimony trees with support, test which candidate topologies the data reject, then compare, reroot, annotate and export them."),
    "selection-dnds": ("evolution", "Selection (dN/dS)", "Measure selection on coding sequences: pairwise dN/dS, codon site and branch-site models that name the codons under positive selection, the McDonald-Kreitman test within and between species, and πN/πS inside a pooled sample."),
    "repeats-mobile-elements": ("evolution", "Repeats & mobile elements", "Find what a sequence repeats and where a mobile element ends: tandem arrays, inverted repeats and palindromes, direct repeats, transposon ends with their target-site duplication, whether reads show the element present or excised, and telomeric ends."),
    "genetic-code": ("evolution", "Genetic code inference", "Read which genetic code a genome really uses off its own sequence (mitochondria, ciliates, Mycoplasma, metagenomes) before translating, optimising or calling variant effects with the wrong one."),
    "gene-finding": ("evolution", "Gene finding", "Annotate a raw prokaryotic or viral contig: protein-coding, tRNA, tmRNA and other non-coding RNA genes, ready for every other tool."),
    "population-genetics": ("evolution", "Population genetics", "From a VCF and a population map: per-site statistics, linkage disequilibrium, Fst, nucleotide diversity, genotype PCA and ancestry proportions. From long reads: which alleles share a chromosome copy (diploid or polyploid), and which haplotype each read came from."),
    # cloning
    "plasmid-editor": ("cloning", "Plasmid map", "See how often each enzyme cuts the map you are editing, to pick single and double cutters at a glance."),
    "digest-gel": ("cloning", "Digests & gels", "Plan the diagnostic digest: sites (with star activity and methylation blocking), NEB buffer and temperature, the fragments, and a virtual gel lane or a whole plate before you pour one. Afterwards, size the bands on the gel photograph and see which predicted fragment each one is."),
    "ligation": ("cloning", "Ligation", "Simulate a ligation or a one-pot restriction–ligation and see which products the ends allow."),
    "gibson": ("cloning", "Gibson & LIC", "Plan Gibson, multi-insert and ligation-independent cloning: primers with Tm-matched overlaps, the assembled product, and combinatorial libraries member by member."),
    "golden-gate": ("cloning", "Golden Gate & MoClo", "Golden Gate end to end: domesticate internal sites, add fusion-site primers, choose high-fidelity overhang sets or split points, check the parts, simulate the assembly and report it."),
    "recombination": ("cloning", "Recombination", "Gateway BP/LR, Cre/loxP, integrases and homology arms: the product before the reaction is set up."),
    "assembly-plan": ("cloning", "Assembly plans", "Simulate a multi-level assembly plan, each level's products becoming the next level's parts."),
    "auto-annotate": ("cloning", "Annotation", "Find the known parts a sequence carries (origins, markers, tags, lox and att sites), the iGEM part that matches it exactly, its insertion sequences, and the motifs a set of sequences shares."),
    "file-format-compatibility": ("cloning", "Feature files", "Lay a GTF's features onto a record and see which ones do not fit."),
    "provenance": ("cloning", "Construct provenance", "Recover what a construct was built from, compare two builds step by step, and write the build as a numbered bench protocol."),
    "interoperability": ("cloning", "Submission & export", "Get a record out the door: NCBI GenBank and ENA submission sets, an Addgene deposit sheet, a publication-ready map."),
    # amplify
    "primer-designer": ("amplify", "Primer design", "Primers for every kind of PCR (standard, sequencing, bisulfite, degenerate and CODEHOP, LAMP), checked for structure, SNPs under the 3' end and specificity, screened as a set against several templates, and laid out as a plate order or an oligo-pool file."),
    "pcr": ("amplify", "PCR simulation", "Run the PCR on paper: product, RT-PCR, fusion and multiplex PCR, and the thermocycler program to run it."),
    "tm-conditions": ("amplify", "Melting temperature", "An oligo's Tm in your buffer, step by step, and a molecule's full melt profile with its HRM peaks."),
    "qpcr": ("amplify", "qPCR & digital PCR", "From assay design to the figure: TaqMan and Scorpion checks, the standard to order and its dilutions, Cq calling, ΔΔCq with propagated uncertainty, several reference genes across several plates, detection and quantification limits, melt curves, RDML and EDS runs, ddPCR droplet gating and a MIQE checklist."),
    "fragment-analysis": ("amplify", "Fragment analysis", "Size each peak of a capillary fragment run against its own size standard."),
    # editing
    "crispr": ("editing", "CRISPR", "Design and score guides (DeepHF, DeepSpCas9, Rule Set 3), survey off-targets, fold the guide, plan pooled libraries, analyse screens, quantify edits from traces with TIDE-style decomposition, and find which phages a genome's own CRISPR spacers target."),
    "mutagenesis": ("editing", "Mutagenesis", "Primers for point, multi-site, indel, codon-tiling and saturation mutagenesis, and the predicted effect of the change."),
    "deep-mutational-scanning": ("editing", "Deep mutational scanning", "Score every variant of a mutational scan from its counts, combine the replicates with honest errors, map which positions tolerate change, and check that the library you screened is the one you designed."),
    # synbio
    "optimize": ("synbio", "Sequence optimisation", "Make a gene synthesizable and expressible: optimise under constraints, scrub restriction sites and cryptic splice sites, check every invariant still holds, and plan the gene-fragment order."),
    "codon-usage": ("synbio", "Codon usage", "Score CAI and rare codons against a host, match a gene to a genome's tRNA pool (tAI), compare codon usage, and fetch or build a codon table from your own CDSs."),
    "back-translate": ("synbio", "Back-translation", "Turn a protein into DNA for a chosen host."),
    "rbs-operon": ("synbio", "RBS & operons", "Score the RBS in front of a start codon, design a 5'UTR for a target strength, lay out an operon, and find G-quadruplexes in a promoter or UTR."),
    "circuits": ("synbio", "Genetic circuits", "Compile a logic function (named gate, truth table or Verilog) into characterised repressor gates with predicted dynamics, and fit a gate's response from your own measurements."),
    "dna-origami": ("synbio", "DNA origami & nanotech", "Route scaffolds and staples for rectangles and wireframes, export to oxDNA and simulate, and model strand equilibria and strand-displacement networks."),
    "barcode-design": ("synbio", "Barcodes & indexes", "Design index sets with guaranteed error correction, check color balance, hopping risk and whether the demultiplexer will accept your mismatch setting, demultiplex reads, and export the order sheet or SampleSheet."),
    "ish-probes": ("synbio", "In-situ probes", "Probe sets for FISH, HCR v3.0, padlock, MERFISH and Xenium panels, screened for off-target binding."),
    # sequencing
    "chromatogram": ("sequencing", "Sanger traces", "Read the chromatogram: trim, re-call bases and mixed bases, build a contig or consensus, find indels, and measure base editing."),
    "splicecraft": ("sequencing", "Clone verification", "Verify a clone against its design read by read, tell a bad clone from a bad run, and classify the parts of a Golden Gate grammar."),
    "msa-and-sanger-compare": ("sequencing", "Alignment", "Pairwise and multiple alignment, reads against a reference, redundancy and PCA of an alignment, profile HMMs built and searched, and whether an RNA alignment's covariation supports its structure."),
    "read-mapping": ("sequencing", "Read mapping", "Trim reads, map them to a reference, or assemble them with no reference."),
    "alignment-bam": ("sequencing", "BAM & SAM", "Open a window of a BAM or SAM: reads, depth, pairing, and how well they agree with the reference."),
    "contamination-screen": ("sequencing", "Contamination screen", "Screen for vector, adapter and primer contamination against UniVec, and mask what a search should not seed on."),
    "base-modification": ("sequencing", "Methylation & base modification", "Methylation from every kind of read: nanopore and PacBio MM/ML tags by strand and haplotype, bisulfite and EM-seq with read-position bias checks, PacBio kinetics (m6A, m4C, 5mC), per-molecule patterns, and the motifs a genome's methyltransferases mark."),
    "dotplot": ("sequencing", "Dot plots", "Compare two sequences, or many, at a glance for repeats, inversions and rearrangements."),
    "sequence-properties": ("sequencing", "Sequence properties", "Molecular weight under the record's own topology, GC and AT, and the per-symbol census."),
    "cgmlst": ("sequencing", "cgMLST typing", "Type a strain for outbreak work: find or fetch a published scheme, or build one from your own genomes, call each strain's core-genome alleles, and count the loci that separate one strain from another."),
    # genomics
    "vcf": ("genomics", "Variants", "Read a VCF, summarise it, predict each variant's consequence, sort which calls still need Sanger confirmation, and apply a call to the sequence."),
    "cytogenomics-array": ("genomics", "Copy number", "Segment copy number, call gains and losses, LOH, mosaicism and somatic changes, split alleles, and annotate and browse the regions."),
    "rnaseq-de": ("genomics", "RNA-seq & enrichment", "Differential expression, then over-representation, GSEA and CAMERA on gene sets you can resolve by name, and the reference genes to use when you validate by qPCR."),
    "splice-junctions": ("genomics", "Splice junctions", "Which introns RNA reads splice out, which compete, and which clusters change between groups."),
    "rna-editing": ("genomics", "RNA editing", "Positions where the RNA reads differently from the genome, and what each change does to the protein."),
    "ribosome-profiling": ("genomics", "Ribosome profiling", "P-site offsets, 3-nt periodicity, the ORFs a transcript actually translates, frameshifts, stop-codon read-through and short ORFs, regular read-end patterns, and the ping-pong signature of small RNAs."),
    "single-cell": ("genomics", "Single cell", "From a count matrix (your own, or a published study found in CELLxGENE or GEO) to quality filters, clusters, a UMAP, the genes that mark each cluster and a suggested cell type."),
    # protein
    "protein-analysis": ("protein", "Protein properties", "Mass, pI, charge and hydropathy profiles, signal peptides, transmembrane topology and disorder."),
    "protein-domains": ("protein", "Domains & motifs", "Domains by CDD, SMART, Pfam-style HMMs and DELTA-BLAST, short linear motifs, membrane profile and annotated residue sites."),
    "protein-families": ("protein", "Protein families", "Fetch a protein set, search it for homologues of your query, and cluster it into families at an identity and coverage you choose, with a representative for each."),
    "protease-digest": ("protein", "Protease digest", "Which peptides an enzyme (trypsin and dozens more) leaves, with masses and coverage."),
    "proteomics": ("protein", "Proteomics", "Peptide and fragment masses, isotope envelopes, a database search of a whole run with trusted matches at a stated false discovery rate, TMT-style reporter quantification, protein inference (including Bayesian), and peptides placed back on the gene they came from."),
    "metabolomics": ("protein", "Metabolomics", "Untargeted LC-MS from raw runs to meaning: detect and align the ions, remove instrument drift, test which differ between groups, name candidates by accurate mass and MS/MS spectrum, link related molecules, and see which pathways changed."),
    "antibody": ("protein", "Antibodies", "Number and type a chain, find CDR canonical classes and liabilities, humanise or graft CDRs, compare antibodies and read position frequencies."),
    "structure-comparison": ("protein", "Structure comparison", "Do two chains or complexes share a fold (TM-score), what core a whole family shares, whether a model complex docks like the native one (CAPRI), which known structures share a chain's fold, and where chosen residues sit in it."),
    # chem
    "cheminformatics": ("chem", "Cheminformatics", "Assess, compare and cluster molecules; tautomers, protonation states and conformers; scaffolds, R-groups, matched pairs and activity cliffs; reactions with atom maps; library search and chemical-space maps."),
    # cells
    "flow-cytometry": ("cells", "Flow & mass cytometry", "From FCS to answer: QC, compensation and spectral unmixing (autofluorescence included), auto-gating, FlowSOM and SPADE clustering, batch normalisation, CyTOF bead normalisation and debarcoding, cell cycle, proliferation and differential abundance."),
    "bench": ("cells", "Bench calculations", "Dilutions, serial dilutions, mass to moles and copies, master mixes, and buffers with their pH at your temperature."),
    "curve-fitting": ("cells", "Curve fitting", "Turn plate-reader numbers into the constant you report, with its confidence interval: IC50 and EC50, Vmax, Km and the inhibition mechanism, growth rate and lag, ELISA concentrations off a standard curve that passes or fails, and a protein's melting shift with a ligand."),
    "microscopy": ("cells", "Microscopy", "Measure the image instead of describing it: count nuclei and cells, size and brightness of each, nucleus-to-cytoplasm ratio, spots and stain overlap, image against image, in 3-D stacks, and cell tracks, speeds and divisions in a movie."),
}

# Tools the server serves in no domain endpoint: the everyday and cross-cutting ones.
CORE = [
    ("sequence-basics", "everyday", "Everyday sequence work", "The small things asked fifty times a day: translate, reverse-complement, GC, ORFs, RNA folding, bacterial promoters and terminators, FASTQ QC.",
     ["translate_sequence", "reverse_complement", "gc_content", "find_orfs", "fold_rna", "scan_sigma70_promoters", "scan_intrinsic_terminators", "fastq_qc"]),
    ("planning", "discovery", "Planning & decision support", "Decide what to do next: whether a target is worth pursuing and on whose evidence, which of several is further along, which assembly chemistry to use and at what cost and risk, a complete knockout or knock-in package, and the variants an expression trial needs.",
     ["compile_target_dossier", "compare_targets", "rank_strategies", "design_knockout_package", "design_expression_variants", "plan_next_tools"]),
    ("codon-patterns", "evolution", "Codon pattern test", "Before reading meaning into CpG content, a motif or a run of rare codons in a gene: is it beyond what the gene's own protein and codon usage already explain?",
     ["codon_pattern_null"]),
    ("structures", "protein", "Structure files & complexes", "Read a PDB or mmCIF file, and see which antibody residues touch which antigen residues, how close, and how.",
     ["read_structure", "antibody_antigen_contacts"]),
    ("pipelines", "everyday", "Pipelines & checks", "Chain tools into one reproducible call, and put the checks inside it: a value against a threshold, every row against a rule, filters, summaries and branches. Then export the session as a notebook a colleague can re-run.",
     ["list_workflow_templates", "validate_workflow", "run_workflow", "read_answer_window", "export_run_record", "check_value", "check_rows", "filter_items", "summarize_rows", "pick_first"]),
    ("figures", "everyday", "Figures", "An alignment, a gel or a tree drawn by the engine, ready for a slide.",
     ["draw_alignment", "draw_gel", "draw_tree"]),
    ("data-in", "everyday", "Getting data in", "Bring records into a call: the bundled samples, the files you sent, and what each holds.",
     ["list_samples", "load_record", "list_library", "describe_project", "get_selection"]),
]

# Editor-state tools: they read or write the open project inside the workbench. Over this stateless
# endpoint they have no project to act on, so the README leaves them out; the reference lists them
# in their own section so a client that sees them in tools/list can look them up.
WORKSPACE = ("workspace", "🖥️ Workbench state", "Tools that read or write the open project inside the Cadette workbench. Over this stateless endpoint there is no open project, so they matter only to the in-app assistant.")
SKIP_CAPABILITIES = {"workspace"}
# Tools whose state (lab notebook, sample registry, saved enzyme collections, preferences) lives in the
# user's own browser tab. This endpoint can only refuse them, so they are listed with the workbench
# tools and never counted or advertised as something an assistant can call.
BROWSER_ONLY = {
    "enzyme_collection", "save_enzyme_collection", "remember_lab_preference",
    "list_experiments", "record_experiment", "add_notebook_figure",
    "list_inventory", "register_entity", "place_entity", "use_entity",
    "protein_topology",
}
# The server's index of its own listing (the full text of each brief description), not a tool.
# docs/protocol.md documents it.
SKIP_NAMES = {"describe_tools"}
ENVELOPE = {"_subject", "_files"}


# ── server ─────────────────────────────────────────────────────────────────────────────────────

class Server:
    def __init__(self, cache=None):
        self.cache = Path(cache) if cache else None
        self.next_id = 0

    def card(self):
        """The endpoint card a plain GET answers: names every scope, domains included."""
        path = self.cache / "card.json" if self.cache else None
        if path and path.exists():
            return json.loads(path.read_text())
        req = urllib.request.Request(ENDPOINT, headers={
            "accept": "application/json",
            "user-agent": "cadette-catalogue/1 (+https://github.com/genmnz/cadette-mcp)",
        })
        with urllib.request.urlopen(req, timeout=120) as r:
            card = json.loads(r.read().decode())
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(card))
        return card

    def rpc(self, method, params=None, key=None, url=ENDPOINT):
        path = self.cache / f"{key or method.replace('/', '_')}.json" if self.cache else None
        if path and path.exists():
            return json.loads(path.read_text())
        self.next_id += 1
        body = json.dumps({"jsonrpc": "2.0", "id": self.next_id, "method": method, "params": params or {}}).encode()
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "content-type": "application/json",
                "accept": "application/json, text/event-stream",
                # Cloudflare's browser integrity check refuses urllib's default agent (error 1010).
                "user-agent": "cadette-catalogue/1 (+https://github.com/genmnz/cadette-mcp)",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                text = r.read().decode()
        except urllib.error.HTTPError as e:
            if 300 <= e.code < 400:
                sys.exit(f"{ENDPOINT} moved ({e.code}) to {e.headers.get('location')}: update ENDPOINT here, "
                         "in .github/workflows/registry.yml and in every connect snippet.")
            raise
        line = next(l for l in text.splitlines() if l.startswith("data: "))
        msg = json.loads(line[6:])
        if "error" in msg:
            sys.exit(f"{method}: {msg['error']}")
        result = msg["result"]
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(result))
        return result

    def full_descriptions(self, names):
        """describe_tools, in batches: the listing carries only each description's opening."""
        out = {}
        for i in range(0, len(names), 50):
            batch = names[i:i + 50]
            res = self.rpc("tools/call", {"name": "describe_tools", "arguments": {"names": batch}}, key=f"describe_{i}")
            data = res.get("structuredContent") or json.loads(res["content"][0]["text"])
            out.update({t["name"]: t["description"] for t in data.get("tools", [])})
        return out


# ── text helpers ───────────────────────────────────────────────────────────────────────────────

def cell(text):
    return re.sub(r"\s*\n\s*", " ", str(text)).replace("|", "\\|").strip()


def contract_of(tool):
    return tool.get("_meta", {}).get("bio.jane/contract", {})


def title_of(tool):
    return tool.get("annotations", {}).get("title", tool["name"])


def one_line(tool, limit=220):
    contract = contract_of(tool)
    text = contract.get("question") or tool.get("description", "")
    text = re.sub(r"`([^`]*)`", r"\1", text).replace("\n", " ").strip()
    # Workbench phrasing: over MCP the caller passes the data; there is no open project.
    text = re.sub(r"THIS PROJECT'S OWN records", "your own records", text)
    text = re.sub(r"\s+(in|into|from) this project\b", "", text)
    text = text.replace("the open record", "the record").replace("on the trace that is open", "on the trace")
    if not contract.get("question"):
        text = re.split(r"(?<=[.!?])(?<!et al\.)\s|\s—\s", text, maxsplit=1)[0]
    return text if len(text) <= limit else text[:limit - 3].rstrip() + "…"


def is_workspace(tool):
    return (tool["name"] in BROWSER_ONLY
            or tool.get("_meta", {}).get("bio.jane/capability") in SKIP_CAPABILITIES)


def section_of(tool):
    cap = tool.get("_meta", {}).get("bio.jane/capability")
    if is_workspace(tool):
        return "workspace"
    name = tool["name"]
    for key, pattern in RULES:
        if re.search(pattern, name, re.I):
            return key
    if cap == "record":
        return "data"
    if cap in {s[0] for s in SECTIONS}:
        return cap
    return "pipelines" if cap is None else "analyze"


def link(tool, from_dir):
    page = f"{section_of(tool)}.md#{tool['name']}"
    return page if from_dir == "tools" else f"docs/tools/{page}"


# ── schema flattening ──────────────────────────────────────────────────────────────────────────

def type_of(s):
    if "enum" in s:
        return " · ".join(f"`{json.dumps(v, ensure_ascii=False)}`" for v in s["enum"])
    if "anyOf" in s or "oneOf" in s:
        return " or ".join(type_of(x) for x in s.get("anyOf") or s.get("oneOf"))
    t = s.get("type")
    if isinstance(t, list):
        return " or ".join(t)
    if t == "array":
        items = s.get("items") or {}
        inner = type_of(items) if items else "any"
        return f"{inner}[]" if " " not in inner else f"({inner})[]"
    return t or "any"


def bounds(s):
    parts = []
    lo, hi = s.get("minimum", s.get("exclusiveMinimum")), s.get("maximum", s.get("exclusiveMaximum"))
    if lo is not None and hi is not None:
        parts.append(f"{lo}–{hi}")
    elif lo is not None:
        parts.append(f"≥ {lo}")
    elif hi is not None:
        parts.append(f"≤ {hi}")
    if "minItems" in s or "maxItems" in s:
        parts.append(f"{s.get('minItems', 0)}–{s.get('maxItems', '∞')} items")
    if "minLength" in s or "maxLength" in s:
        parts.append(f"{s.get('minLength', 0)}–{s.get('maxLength', '∞')} chars")
    if s.get("contentEncoding"):
        parts.append(s["contentEncoding"])
    return ", ".join(parts)


def flatten(schema, prefix="", required=(), depth=0):
    """Yield (path, schema, required) for every property, nested objects and object arrays included."""
    for name, s in (schema.get("properties") or {}).items():
        if not prefix and name in ENVELOPE:
            continue
        path = f"{prefix}{name}"
        yield path, s, name in required
        if depth < 6:
            if s.get("properties"):
                yield from flatten(s, f"{path}.", s.get("required", ()), depth + 1)
            items = s.get("items") or {}
            if s.get("type") == "array" and items.get("properties"):
                yield from flatten(items, f"{path}[].", items.get("required", ()), depth + 1)


def input_table(schema):
    rows = list(flatten(schema, required=schema.get("required", ())))
    if not rows:
        return "_No arguments beyond the shared `_subject` and `_files`._" if takes_subject(schema) else "_No arguments._"
    out = ["| Argument | Type | Required | Default | Range | Description |", "|---|---|---|---|---|---|"]
    for path, s, req in rows:
        default = f"`{json.dumps(s['default'], ensure_ascii=False)}`" if "default" in s else ""
        out.append(f"| `{path}` | {cell(type_of(s))} | {'**yes**' if req else ''} | {cell(default)} | {cell(bounds(s))} | {cell(s.get('description', ''))} |")
    return "\n".join(out)


def output_table(schema):
    rows = list(flatten(schema or {}))
    if not rows:
        return None
    out = ["| Field | Type | Unit | Description |", "|---|---|---|---|"]
    for path, s, _ in rows:
        out.append(f"| `{path}` | {cell(type_of(s))} | {cell(s.get('x-unit', ''))} | {cell(s.get('description', ''))} |")
    return "\n".join(out)


def takes_subject(schema):
    return "_subject" in (schema.get("properties") or {})


def skeleton(tool):
    """The smallest arguments object the schema accepts: required fields only, each shown by its type."""
    schema = tool["inputSchema"]
    def value(s):
        if "default" in s:
            return s["default"]
        if "enum" in s:
            return s["enum"][0]
        t = s.get("type")
        if t == "object" and s.get("properties"):
            return {k: value(v) for k, v in s["properties"].items() if k in s.get("required", ())}
        return {"string": "<string>", "number": "<number>", "integer": "<integer>", "boolean": False,
                "array": [], "object": {}}.get(t if isinstance(t, str) else None, "<value>")
    args = {k: value(v) for k, v in (schema.get("properties") or {}).items() if k in schema.get("required", ())}
    if takes_subject(schema):
        args["_subject"] = {"sequence": "<bases, or use accession / sample / file>"}
    return json.dumps({"name": tool["name"], "arguments": args}, ensure_ascii=False, indent=2)


# ── renderers ──────────────────────────────────────────────────────────────────────────────────

def behaviour(tool):
    a, c = tool.get("annotations", {}), contract_of(tool)
    meta = tool.get("_meta", {})
    items = []
    items.append("read-only" if a.get("readOnlyHint") else "returns new records" if c.get("writes") else "computes")
    net = c.get("network")
    if net:
        items.append({"local": "runs locally on the engine", "remote-service": "calls a public database or service"}.get(net, f"network: {net}"))
    if a.get("openWorldHint"):
        items.append("open-world (reaches outside services)")
    rnd = c.get("randomness")
    if rnd and rnd != "none":
        items.append({"seeded": "randomised, reproducible with its seed"}.get(rnd, f"randomness: {rnd}"))
    if meta.get("bio.jane/async"):
        items.append("long-running")
    if meta.get("bio.jane/deliverable"):
        items.append(f"deliverable: {meta['bio.jane/deliverable']}")
    return " · ".join(items)


def render_tool(tool, full):
    c = contract_of(tool)
    out = [f"### {tool['name']}", "", f"**{title_of(tool)}**" + (f": _{c['question']}_" if c.get("question") else ""), ""]
    out += [full.get(tool["name"]) or tool.get("description", ""), ""]
    out += [f"<sub>{behaviour(tool)}</sub>", ""]
    if c.get("assumptions"):
        out += ["**Assumes:**", *[f"- {cell(x)}" for x in c["assumptions"]], ""]
    if c.get("limits"):
        out += ["**Does not:**", *[f"- {cell(x)}" for x in c["limits"]], ""]
    if c.get("noScientificClaim"):
        out += [f"**No scientific claim:** {cell(c['noScientificClaim'])}", ""]
    if c.get("noReading"):
        out += [f"**Not read from this result:** {cell(c['noReading'])}", ""]
    n = len(c.get("validatedBy") or [])
    if n:
        out += [f"**Validated:** against the reference implementation by {n} golden suite{'s' if n > 1 else ''}.", ""]
    elif c.get("unvalidated"):
        out += [f"**Not yet validated:** {cell(c['unvalidated'])}", ""]
    if c.get("reads"):
        out += [f"**Reads bundled data:** {', '.join(Path(r).name for r in c['reads'])}", ""]
    out += ["**Arguments**", "", input_table(tool["inputSchema"]), ""]
    if takes_subject(tool["inputSchema"]):
        out += ["Plus [`_subject` and `_files`](../protocol.md#naming-the-molecule-_subject), shared by every tool that acts on a record.", ""]
    table = output_table(tool.get("outputSchema"))
    if table:
        out += ["<details><summary><b>Output</b> (<code>structuredContent</code>)</summary>", "", table, "", "</details>", ""]
    out += ["<details><summary><b>Minimal call</b></summary>", "", "```json", skeleton(tool), "```", "", "</details>", "",
            "[↑ top](#contents)", "", "---", ""]
    return "\n".join(out)


def all_sections():
    return [*SECTIONS, WORKSPACE]


def render_section_page(key, heading, blurb, items, full):
    head = [f"# {heading}", "", f"_{blurb}_", "",
            f"{len(items)} tools. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. "
            "How to call any of them: [protocol](../protocol.md). All sections: [index](README.md).", "",
            "## Contents", "", "| Tool | What it answers |", "|---|---|"]
    head += [f"| [`{t['name']}`](#{t['name']}) | {cell(one_line(t))} |" for t in items]
    head += ["", "---", ""]
    return "\n".join(head) + "\n" + "\n".join(render_tool(t, full) for t in items)


def render_index(groups, total, listed_total):
    skipped = ", ".join(f"`{n}`" for n in sorted(SKIP_NAMES))
    out = ["# Tool reference", "",
           f"`tools/list` serves **{listed_total}** tools; this reference documents **{total}** of them, "
           f"all but {skipped}, which the [protocol guide](../protocol.md) covers instead. "
           "Generated from the live server by `scripts/catalogue.py`; "
           "do not edit by hand. Read [the protocol guide](../protocol.md) first: it explains the arguments every tool shares.", "",
           "## Sections", "", "| Section | Tools | Covers |", "|---|---|---|"]
    for key, heading, blurb in all_sections():
        if groups.get(key):
            out.append(f"| [{heading}]({key}.md) | {len(groups[key])} | {blurb} |")
    out += ["", "## A–Z", "", "| Tool | Title | Section |", "|---|---|---|"]
    names = {k: h for k, h, _ in all_sections()}
    every = sorted((t for v in groups.values() for t in v), key=lambda t: t["name"])
    out += [f"| [`{t['name']}`]({link(t, 'tools')}) | {cell(title_of(t))} | {names[section_of(t)]} |" for t in every]
    return "\n".join(out) + "\n"


def domain_groups(server, card, tools):
    """The README's groups: one per domain endpoint the live card names, then the CORE groups,
    then anything left over. Returns [(key, family, heading, daily, endpoint or None, [tools])]."""
    by_name = {t["name"]: t for t in tools}
    shown = {n for n, t in by_name.items() if not is_workspace(t)}
    listed = {}
    for url in card.get("domains") or []:
        domain = url.rsplit("/", 1)[-1]
        names = [t["name"] for t in server.rpc("tools/list", key=f"domain_{domain}", url=f"{ENDPOINT}/{domain}")["tools"]]
        listed[domain] = [n for n in names if n in shown]
    # A tool every domain serves (the workflow tools) belongs to no one domain.
    count = defaultdict(int)
    for names in listed.values():
        for n in names:
            count[n] += 1
    shared = {n for n, c in count.items() if c > 3}
    placed, out = set(), []
    for domain, names in listed.items():
        own = sorted((n for n in names if n not in shared), key=lambda n: title_of(by_name[n]).lower())
        if not own:
            continue
        family, heading, daily = DOMAINS.get(domain, ("more", domain.replace("-", " ").capitalize(), ""))
        out.append((domain, family, heading, daily, f"{ENDPOINT}/{domain}", [by_name[n] for n in own]))
        placed.update(own)
    for key, family, heading, daily, names in CORE:
        own = [by_name[n] for n in names if n in shown and n not in placed]
        if own:
            out.append((key, family, heading, daily, None, own))
            placed.update(t["name"] for t in own)
    rest = sorted((by_name[n] for n in shown - placed), key=lambda t: title_of(t).lower())
    if rest:
        out.append(("more-tools", "more", "More tools", "", None, rest))
    order = {k: i for i, (k, _) in enumerate(FAMILIES)}
    within = {k: i for i, k in enumerate([*DOMAINS, *(c[0] for c in CORE)])}
    return sorted(out, key=lambda g: (order.get(g[1], len(order)), within.get(g[0], len(within))))


def render_readme_catalogue(groups):
    families = dict(FAMILIES)
    out = ["### Every domain at a glance", "",
           "| | Domain | Tools | In a day's work |", "|---|---|---|---|"]
    last = None
    for key, family, heading, daily, endpoint, items in groups:
        fam = families.get(family, family) if family != last else ""
        last = family
        name = f"[**{heading}**](#{key})"
        if endpoint:
            name += f"<br><sub>`/mcp/{key}`</sub>"
        out.append(f"| {fam} | {name} | {len(items)} | {cell(daily)} |")
    out += ["", "### Every tool, and the question it answers", ""]
    last = None
    for key, family, heading, daily, endpoint, items in groups:
        if family != last:
            out.append(f"#### {families.get(family, family)}\n")
            last = family
        where = f" · `{endpoint}`" if endpoint else ""
        out.append(f'<a id="{key}"></a>\n<details>\n<summary><b>{heading}</b> · {len(items)} tools{where}</summary>\n')
        if daily:
            out.append(f"_{daily}_\n")
        out.append("| Tool | Use it to answer |\n|---|---|")
        for t in items:
            out.append(f"| **{cell(title_of(t))}** <br><sub>[`{t['name']}`]({link(t, 'root')})</sub> | {cell(one_line(t))} |")
        out.append("\n</details>\n")
    return "\n".join(out)


def render_plugin_domains(groups):
    """The plugin README's list: one line per domain, grouped by family."""
    families, out, last = dict(FAMILIES), [""], None
    for key, family, heading, daily, endpoint, items in groups:
        if not daily:
            continue
        if family != last:
            out.append(f"\n**{families.get(family, family)}**\n")
            last = family
        where = f" (`/mcp/{key}`)" if endpoint else ""
        out.append(f"- **{heading}**{where}: {daily}")
    return "\n".join(out) + "\n"


def render_tool_list(groups, listed):
    """Every tool in `tools/list`, one plain line each, under the domain that owns it."""
    placed = {t["name"] for g in groups for t in g[5]}
    plumbing = sorted((t for t in listed if t["name"] not in placed), key=lambda t: t["name"])
    blocks = [(heading, items) for _, _, heading, _, _, items in groups] + [("Session and server helpers", plumbing)]
    seen, body = set(), []
    for heading, items in blocks:
        own = [t for t in items if t["name"] not in seen]
        seen.update(t["name"] for t in own)
        if own:
            body += [f"## {heading}", "", "```text",
                     *(f"{t['name']}: {re.sub(r'  +', ' ', one_line(t, 600))}" for t in sorted(own, key=lambda t: t["name"])),
                     "```", ""]
    assert len(seen) == len(listed), "a tool is missing from the plain list"
    return "\n".join(["# Every tool, as plain text", "",
                      f"All **{len(listed)}** tools `tools/list` serves, each once, as `name: what it answers`, for pasting into a form "
                      "or a prompt. Generated from the live server by `scripts/catalogue.py`; do not edit by hand. "
                      "Arguments and outputs: [tool reference](tools/README.md).", "", *body])


def render_rest(groups, text):
    """The task index's tail: every catalogued tool the hand-written tables above it do not name."""
    by_hand = set(re.findall(r"`(\w+)`", text.split("<!-- REST:START -->")[0]))
    out, seen = [""], set()
    for _, _, heading, _, _, items in groups:
        own = [t for t in items if t["name"] not in by_hand | seen]
        seen.update(t["name"] for t in own)
        if not own:
            continue
        out += [f"### {heading}", "", "| The question | Tool | Required arguments |", "|---|---|---|"]
        for t in own:
            needs = ", ".join(f"`{a}`" for a in t["inputSchema"].get("required", ())) or "none by name; see its entry"
            out.append(f"| {cell(one_line(t, 600))} | [`{t['name']}`]({link(t, 'root').removeprefix('docs/')}) | {needs} |")
        out.append("")
    return "\n".join(out)


def render_server(init, resources):
    info = init["serverInfo"]
    caps = ", ".join(f"`{k}`" + (" (listChanged)" if v.get("listChanged") else "") for k, v in init["capabilities"].items())
    rows = [("Name", f"`{info['name']}`"), ("Title", info.get("title", "")), ("Version", f"`{info.get('version', '')}`"),
            ("Protocol version", f"`{init['protocolVersion']}`"), ("Capabilities", caps)]
    rows += [("Resource", f"`{r['uri']}` ({r.get('mimeType', '')})") for r in resources.get("resources", [])]
    return "\n| | |\n|---|---|\n" + "\n".join(f"| {k} | {cell(v)} |" for k, v in rows) + "\n"


def render_sources(tools):
    for t in tools:
        src = (t["inputSchema"].get("properties", {}).get("_subject", {}).get("properties", {}).get("source") or {})
        if src.get("enum"):
            return " · ".join(f"`{v}`" for v in src["enum"])
    return "_(none declared)_"


def render_domains(server, card, by_name):
    """One row per domain endpoint the live card names, with the tools its own listing serves."""
    urls = card.get("domains") or []
    if not urls:
        return "\n_The live server names no domain endpoints yet._\n"
    rows = ["", "| Domain | Endpoint | Tools |", "|---|---|---|"]
    for url in urls:
        domain = url.rsplit("/", 1)[-1]
        listed = server.rpc("tools/list", key=f"domain_{domain}", url=f"{ENDPOINT}/{domain}")["tools"]
        names = sorted(t["name"] for t in listed if t["name"] in by_name)
        tools = ", ".join(f"[`{n}`](tools/{link(by_name[n], 'tools')})" for n in names)
        rows.append(f"| `{domain}` | `{ENDPOINT}/{domain}` | {tools} |")
    return "\n".join(rows) + "\n"


def replace_between(path, text, tag, body):
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"{path.name} has no {tag} markers")
    return pattern.sub(lambda m: f"{m.group(1)}{body}{m.group(3)}", text)


def rewrite(path, pairs):
    text = path.read_text(encoding="utf-8")
    for tag, body in pairs:
        text = replace_between(path, text, tag, body)
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", help="directory of saved server responses to reuse (and fill)")
    server = Server(ap.parse_args().cache)

    init = server.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                     "clientInfo": {"name": "catalogue", "version": "1"}})
    resources = server.rpc("resources/list")
    # `listed` is what the door serves; `tools` is what this reference documents. They differ by
    # SKIP_NAMES, and the difference is stated wherever a number is printed, so no reader has to
    # reconcile two totals that count different things.
    listed = server.rpc("tools/list")["tools"]
    tools = [t for t in listed if t["name"] not in SKIP_NAMES]
    full = server.full_descriptions([t["name"] for t in tools])

    groups = defaultdict(list)
    for t in tools:
        groups[section_of(t)].append(t)
    for v in groups.values():
        v.sort(key=lambda t: title_of(t).lower())
    shown = sum(len(v) for k, v in groups.items() if k != "workspace")
    # "validated" is a claim, so it is counted, not asserted: a tool earns it by declaring what it
    # was graded against in its contract.
    validated = sum(1 for k, v in groups.items() if k != "workspace"
                    for t in v if (contract_of(t).get("validatedBy") or []))

    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    keep = set()
    for key, heading, blurb in all_sections():
        if groups.get(key):
            page = TOOLS_DIR / f"{key}.md"
            page.write_text(render_section_page(key, heading, blurb, groups[key], full), encoding="utf-8", newline="\n")
            keep.add(page.name)
    for stale in TOOLS_DIR.glob("*.md"):
        if stale.name not in keep | {"README.md"}:
            stale.unlink()
    (TOOLS_DIR / "README.md").write_text(render_index(groups, len(tools), len(listed)), encoding="utf-8", newline="\n")

    card = server.card()
    readme_groups = domain_groups(server, card, tools)
    domains = sum(1 for g in readme_groups if g[4])
    rewrite(README, [("COUNT", str(shown)), ("VALIDATED", str(validated)), ("DOMAINS", str(domains)),
                     ("TOTAL", str(len(listed))),
                     ("TOOLS", "\n" + render_readme_catalogue(readme_groups) + "\n")])
    rewrite(PLUGIN_README, [("COUNT", str(shown)), ("VALIDATED", str(validated)), ("DOMAINS", str(domains)),
                            ("PLUGIN", render_plugin_domains(readme_groups))])
    TOOL_LIST.write_text(render_tool_list(readme_groups, listed), encoding="utf-8", newline="\n")
    rewrite(TASK_INDEX, [("REST", render_rest(readme_groups, TASK_INDEX.read_text(encoding="utf-8")))])
    # How many tools name the unit of an output field, so the protocol guide can tell a caller when
    # to fall back to the conventions table instead of asserting that every unit is declared.
    with_units = sum(1 for t in listed if '"x-unit"' in json.dumps(t.get("outputSchema") or {}))
    # Which tools can scope themselves to a feature, so the "working on part of a record" section
    # never goes stale against the catalogue, and how big the full listing is in a client's context.
    scoped = sorted(t["name"] for t in listed
                    if "feature" in (t.get("inputSchema", {}).get("properties") or {}))
    list_mb = len(json.dumps({"tools": listed})) / 1024 / 1024
    rewrite(README, [("LISTBYTES", f"{list_mb:.1f} MB")])
    rewrite(PROTOCOL, [("SERVER", render_server(init, resources)),
                       ("XUNIT", str(with_units)), ("XUNIT_TOTAL", str(len(listed))),
                       ("FEATURESCOPED", str(len(scoped))),
                       ("FEATURELIST", " · ".join(f"`{n}`" for n in scoped)),
                       ("SCIENTIFIC", str(shown)), ("VALIDATED", str(validated)),
                       ("TYPED", str(sum(1 for t in listed if '"x-port-type"' in json.dumps([t["inputSchema"], t.get("outputSchema")])))),
                       ("WORKSPACE", str(len(groups.get("workspace") or []))),
                       ("DOMAINCOUNT", str(domains)),
                       ("INSTRUCTIONS", "\n" + "\n".join(f"> {l}" if l else ">" for l in init.get("instructions", "").splitlines()) + "\n"),
                       ("SOURCES", render_sources(tools)),
                       ("DOMAINS", render_domains(server, card, {t["name"]: t for t in tools})),
                       ("TOTAL", str(len(listed)))])
    rewrite(PUBLISHING, [("TOTAL", str(len(listed)))])
    print(f"{shown} tools in the README; {len(tools)} in docs/tools/")


if __name__ == "__main__":
    main()
