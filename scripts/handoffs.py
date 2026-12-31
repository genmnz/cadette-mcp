#!/usr/bin/env python3
"""Test what happens when one Cadette tool's output is fed into the next.

Every tool on this server answers its own question correctly; what breaks is the HANDOFF, because
two tools can hold different conventions for the same quantity. A caller — a script, or an agent
chaining calls — hits that, and the result is usually not an error but a believable wrong answer.

So each check here runs a real two- or three-step workflow against the live endpoint and asserts
the thing a scientist would care about: that the fragments of a digest add up to the plasmid, that
a coding feature cut out and translated gives the protein it is named for, that a target which can
obviously be tiled yields probes. Nothing is mocked and nothing is hand-repaired between steps.

FOUR CHECKS ARE EXPECTED TO FAIL TODAY. They are listed in KNOWN below with the reason and what
would fix them, and they are the point of the file: they fail loudly until the server changes.

    python3 scripts/handoffs.py            # exits 0 while reality matches KNOWN
    python3 scripts/handoffs.py --verbose  # print every check's evidence

The exit code is 1 when a check that should pass fails, AND when a known failure starts passing —
a fix is news too, and the entry below should then be deleted.

Needs biopython for the independent translations: pip install biopython
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time

ENDPOINT = os.environ.get("CADETTE_ENDPOINT", "https://cadette.by-pm.workers.dev/mcp")

# A plasmid every molecular biologist can check by eye, fetched from NCBI rather than from Cadette,
# so no step of this file takes its input from the thing under test.
PUC19 = "L09137.2"

KNOWN = {
    "digest_to_gel": (
        "draw_gel accepts a negative or zero fragment length and silently draws one band fewer. "
        "A caller computing end - start gets -51 for the fragment that crosses the origin, and the "
        "gel then reads as a plasmid cut once. Fix: refuse a length that cannot exist, by name."),
    "end_convention_is_uniform": (
        "digest_fragments reports an exclusive end where features, ORFs and guides report an "
        "inclusive one. Fix: one convention, or a field that names which."),
    "alignment_span_coordinates": (
        "align_pair reports spans 1-based and inclusive where every sequence coordinate in the "
        "product is 0-based. Fix: report the same base throughout."),
    "gc_bound_survives_the_handoff": (
        "min_gc is a percent in design_ish_probes and a fraction in check_invariants, so the "
        "number gc_content measured switches the filter off or empties the design. Fix: one unit, "
        "or an x-unit on both."),
}


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        f.write(body)
        path = f.name
    try:
        p = subprocess.run(
            ["curl", "-sS", "-X", "POST", ENDPOINT,
             "-H", "content-type: application/json",
             "-H", "accept: application/json, text/event-stream",
             "--data-binary", "@" + path],
            capture_output=True, text=True, timeout=300)
    finally:
        os.unlink(path)
    frames = [l[6:] for l in p.stdout.splitlines() if l.startswith("data: ")]
    if not frames:
        raise RuntimeError(f"no reply from {ENDPOINT}: {p.stdout[:200]}{p.stderr[:200]}")
    return json.loads(frames[-1])


def call(name, args):
    """One tool call. Returns structuredContent, or {'_refused': text} for a refusal."""
    r = rpc("tools/call", {"name": name, "arguments": args})
    if "error" in r:
        return {"_rpcerr": r["error"]["message"]}
    res = r["result"]
    if res.get("isError"):
        return {"_refused": res["content"][0]["text"]}
    sc = res.get("structuredContent")
    return sc if sc is not None else json.loads(res["content"][0]["text"])


def fetch_puc19():
    """pUC19 from NCBI over curl, which honours a proxy where urllib does not."""
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
           f"?db=nuccore&id={PUC19}&rettype=fasta&retmode=text")
    last = ""
    for attempt in range(4):                      # NCBI answers 429 under repeated calls
        p = subprocess.run(["curl", "-sS", "--max-time", "60", url],
                           capture_output=True, text=True)
        last = (p.stdout or p.stderr)[:200]
        if p.stdout.startswith(">"):
            return "".join(p.stdout.splitlines()[1:]).upper()
        time.sleep(2 ** attempt)
    raise RuntimeError(f"could not fetch pUC19 from NCBI: {last}")


# --- the checks -----------------------------------------------------------------------------
# Each returns (ok, evidence). The name is the key in KNOWN for the ones expected to fail.

def digest_adds_up(seq):
    """A digest's fragments must account for every base of the plasmid."""
    fr = call("digest_fragments", {"_subject": {"sequence": seq, "circular": True},
                                   "enzymes": ["EcoRI", "HindIII"]})["fragments"]
    total = sum(len(f["top_seq"]) for f in fr)
    return total == len(seq), f"{len(fr)} fragments totalling {total} bp against {len(seq)} bp"


def digest_to_gel(seq):
    """A gel drawn from a digest must show a band per fragment, or refuse the lengths.

    The handoff is the length itself: `end - start` is right for every fragment but the one that
    crosses the origin, where it is negative. A gel that accepts that silently is the fault.
    """
    fr = call("digest_fragments", {"_subject": {"sequence": seq, "circular": True},
                                   "enzymes": ["EcoRI", "HindIII"]})["fragments"]
    naive = [f["end"] - f["start"] for f in fr]
    true = [len(f["top_seq"]) for f in fr]
    drawn = call("draw_gel", {"lanes": [{"name": "digest", "lengths": naive}],
                              "ladder": "generuler_1kb"})
    honest = call("draw_gel", {"lanes": [{"name": "digest", "lengths": true}],
                               "ladder": "generuler_1kb"})
    refused = "_refused" in drawn or "_rpcerr" in drawn
    same_picture = (not refused) and drawn.get("bandCount") == honest.get("bandCount")
    return refused or same_picture, (
        f"lengths {naive} -> {drawn.get('bandCount', drawn)} bands; "
        f"lengths {true} -> {honest.get('bandCount')} bands")


def end_convention_is_uniform(seq):
    """Two tools reporting a span must mean the same thing by `end`."""
    fr = call("digest_fragments", {"_subject": {"sequence": seq, "circular": True},
                                   "enzymes": ["EcoRI", "HindIII"]})["fragments"][0]
    orf = max(call("find_orfs", {"_subject": {"sequence": seq, "circular": True},
                                 "min_size": 300})["orfs"], key=lambda o: o["length"])
    frag_inclusive = len(fr["top_seq"]) == fr["end"] - fr["start"] + 1
    orf_inclusive = orf["length"] == orf["end"] - orf["start"] + 1
    return frag_inclusive == orf_inclusive, (
        f"fragment {fr['start']}-{fr['end']} holds {len(fr['top_seq'])} bp "
        f"(inclusive: {frag_inclusive}); ORF {orf['start']}-{orf['end']} holds {orf['length']} bp "
        f"(inclusive: {orf_inclusive})")


def coding_feature_translates(seq):
    """A CDS cut out at its reported coordinates must give the protein it is named for.

    This is the reverse-strand case: the span is on the forward strand whichever strand the
    feature is on, so the protein is the reverse complement of it.
    """
    from Bio.Seq import Seq
    feats = call("auto_annotate", {"_subject": {"sequence": seq, "circular": True}})["features"]
    bla = next(f for f in feats if f["type"] == "CDS" and "mpicillin" in f["name"])
    span = seq[bla["start"]:bla["end"] + 1]
    coding = span if bla["forward"] else str(Seq(span).reverse_complement())
    theirs = call("translate_sequence", {"_subject": {"sequence": coding}})["protein"]
    mine = str(Seq(coding).translate())
    ok = theirs == mine and theirs.startswith("M") and theirs.endswith("*") and len(theirs) == 287
    return ok, (f"{bla['name']} at {bla['start']}-{bla['end']} (forward={bla['forward']}) -> "
                f"{len(theirs)} residues, {theirs[:3]}…{theirs[-3:]}; Biopython agrees: "
                f"{theirs == mine}")


def orf_span_translates(seq):
    """An ORF cut out at its reported coordinates must end in a stop codon."""
    from Bio.Seq import Seq
    orf = max((o for o in call("find_orfs", {"_subject": {"sequence": seq, "circular": True},
                                             "min_size": 300})["orfs"] if o["forward"]),
              key=lambda o: o["length"])
    span = seq[orf["start"]:orf["end"] + 1]
    prot = str(Seq(span).translate())
    return prot.endswith("*") and len(span) % 3 == 0, (
        f"ORF {orf['start']}-{orf['end']} -> {len(span)} bp, protein ends '{prot[-4:]}'")


def guide_span_matches_spacer(seq):
    """A guide's spacer must be at the coordinates reported for it, on either strand."""
    from Bio.Seq import Seq
    target = seq[:1500]
    guides = call("crispr_design_guides", {"_subject": {"sequence": target}})["guides"]
    bad = []
    for g in guides:
        span = target[g["start"]:g["end"] + 1]
        want = span if g["forward"] else str(Seq(span).reverse_complement())
        if want.upper() != g["spacer"].upper():
            bad.append(g["id"])
    return not bad, f"{len(guides)} guides, {len(bad)} whose spacer is not at its coordinates"


def alignment_span_coordinates(seq):
    """A span reported by an alignment must be readable in the same base as every other span."""
    a, b = seq[200:320], seq[203:320]
    sp = call("align_pair", {"sequences": [a, b]})["spans"][0]
    zero_based = a[sp[0]:sp[1]]
    return len(zero_based) == len(a), (
        f"spans {sp} over a {len(a)} bp sequence; read 0-based that is {len(zero_based)} bp")


def scan_window_maps_back(seq):
    """A hit found in a window must be at the same place when the whole record is scanned.

    Both scans report the strongest promoters and the whole-record list is capped, so the
    comparison is on the window's best hit rather than on every hit it found.
    """
    start = 1300
    win = call("scan_sigma70_promoters", {"_subject": {"sequence": seq[start:start + 300]}})
    whole = call("scan_sigma70_promoters", {"_subject": {"sequence": seq, "circular": True}})
    best = win["promoters"][0]["tss"] + start
    found = {h["tss"] for h in whole["promoters"]}
    return best in found, (
        f"the window's strongest promoter sits at {best} on the record; the whole-record scan "
        f"reports {sorted(t for t in found if start <= t < start + 300)[:4]}")


def gc_bound_survives_the_handoff(seq):
    """A GC bound measured by one tool must mean the same to the tool that consumes it."""
    gc = call("gc_content", {"_subject": {"sequence": seq, "circular": True}})["gc"]
    as_measured = call("design_ish_probes", {"_subject": {"sequence": seq},
                                             "min_gc": round(gc, 4), "max_gc": 0.7})
    refused = "_refused" in as_measured
    designed = as_measured.get("oligoCount") or 0
    # pUC19 tiles easily: the same call with the bound as a percent returns dozens of oligos.
    return refused or designed > 0, (
        f"gc_content measured {gc:.4f}; as min_gc that designed {designed} oligos"
        f"{' (refused)' if refused else ''}")


def designed_primers_amplify(seq):
    """Primers designed on a template must amplify that template's span."""
    from Bio.Seq import Seq
    region = seq[1000:1900]
    p = call("design_primers", {"_subject": {"sequence": region}})
    amp = call("pcr_amplify", {"_subject": {"sequence": region},
                               "forward": p["forward"], "reverse": p["reverse"]})
    product = amp["record"]["seq"]
    expected = region[region.find(p["forward"]):
                      region.find(str(Seq(p["reverse"]).reverse_complement())) + len(p["reverse"])]
    return product == expected and len(product) == p["productLen"], (
        f"{p['productLen']} bp designed, {len(product)} bp amplified, identical to the template "
        f"span: {product == expected}")


def cut_position_opens_the_circle(seq):
    """Slicing at a reported cut must give the engine's own fragment."""
    site = call("find_restriction_sites", {"_subject": {"sequence": seq, "circular": True},
                                           "enzymes": ["EcoRI"]})["sites"][0]
    opened = seq[site["top"]:] + seq[:site["top"]]
    frag = call("digest_fragments", {"_subject": {"sequence": seq, "circular": True},
                                     "enzymes": ["EcoRI"]})["fragments"][0]
    return opened == frag["top_seq"], (
        f"cut at {site['top']}; the caller's slice and the engine's fragment are "
        f"{'identical' if opened == frag['top_seq'] else 'different'} ({len(opened)} bp)")


def mass_to_moles_is_self_consistent(seq):
    """Mass, amount and copies in one result must agree with each other."""
    m = call("convert_mass_moles", {"_subject": {"sequence": seq, "circular": True},
                                    "mass": 50, "mass_unit": "ng", "amount_unit": "fmol"})
    expected_fmol = 50e-9 / m["molecularWeight"] * 1e15
    expected_copies = expected_fmol * 1e-15 * 6.02214076e23
    ok = (abs(m["amount"] - expected_fmol) / expected_fmol < 1e-6
          and abs(m["copies"] - expected_copies) / expected_copies < 1e-3)
    return ok, (f"50 ng at {m['molecularWeight']:.0f} g/mol -> {m['amount']:.4f} fmol "
                f"(expected {expected_fmol:.4f}), {m['copies']:.3e} copies "
                f"(expected {expected_copies:.3e})")


def qpcr_cq_reaches_expression(seq):
    """A Cq table handed to the expression step must move the fold change as arithmetic says."""
    ct = "GOI\tREF\n25.0\t20.0\n25.2\t20.1\n22.0\t20.0\n22.1\t20.05\n"
    r = call("relative_expression", {"ct_table": ct,
                                     "groups": "control\ncontrol\ntreated\ntreated\n",
                                     "reference_gene": "REF", "reference_group": "control"})
    if "_refused" in r or "_rpcerr" in r:
        return False, json.dumps(r)[:200]
    treated = next(row for row in r["rows"] if row["group"] == "treated")
    # mean ddCt = ((22.0 + 22.1)/2 - (20.0 + 20.05)/2) - ((25.0 + 25.2)/2 - (20.0 + 20.1)/2)
    ddct = ((22.0 + 22.1) / 2 - (20.0 + 20.05) / 2) - ((25.0 + 25.2) / 2 - (20.0 + 20.1) / 2)
    expected = 2 ** -ddct
    ok = abs(treated["relative_expression"] - expected) / expected < 1e-9
    return ok, (f"ddCt {ddct:.4f} -> fold change {expected:.6f}; the tool reports "
                f"{treated['relative_expression']:.6f} (CI {treated['lower']:.3f}-"
                f"{treated['upper']:.3f})")


CHECKS = [
    ("digest_adds_up", digest_adds_up, "digest_fragments"),
    ("digest_to_gel", digest_to_gel, "digest_fragments -> draw_gel"),
    ("end_convention_is_uniform", end_convention_is_uniform, "digest_fragments vs find_orfs"),
    ("coding_feature_translates", coding_feature_translates, "auto_annotate -> translate_sequence"),
    ("orf_span_translates", orf_span_translates, "find_orfs -> translate"),
    ("guide_span_matches_spacer", guide_span_matches_spacer, "crispr_design_guides -> slice"),
    ("alignment_span_coordinates", alignment_span_coordinates, "align_pair -> slice"),
    ("scan_window_maps_back", scan_window_maps_back, "scan_sigma70_promoters on a window"),
    ("gc_bound_survives_the_handoff", gc_bound_survives_the_handoff,
     "gc_content -> design_ish_probes"),
    ("designed_primers_amplify", designed_primers_amplify, "design_primers -> pcr_amplify"),
    ("cut_position_opens_the_circle", cut_position_opens_the_circle,
     "find_restriction_sites -> digest_fragments"),
    ("mass_to_moles_is_self_consistent", mass_to_moles_is_self_consistent, "convert_mass_moles"),
    ("qpcr_cq_reaches_expression", qpcr_cq_reaches_expression, "Cq table -> relative_expression"),
]


def main():
    ap = argparse.ArgumentParser(description="Run the handoff checks against the live server.")
    ap.add_argument("--verbose", action="store_true", help="print each check's evidence")
    args = ap.parse_args()

    seq = fetch_puc19()
    print(f"pUC19 {PUC19} from NCBI: {len(seq)} bp. Endpoint: {ENDPOINT}\n")

    unexpected_fail, unexpected_pass, passed = [], [], []
    for name, fn, chain in CHECKS:
        try:
            ok, evidence = fn(seq)
        except Exception as e:                       # a broken check is a failing check
            ok, evidence = False, f"{type(e).__name__}: {e}"
        known = name in KNOWN
        if ok and known:
            mark, _ = "FIXED", unexpected_pass.append(name)
        elif not ok and known:
            mark = "known"
        elif ok:
            mark, _ = "ok", passed.append(name)
        else:
            mark, _ = "FAIL", unexpected_fail.append(name)
        print(f"  [{mark:5}] {name:34} {chain}")
        if args.verbose or mark in ("FAIL", "FIXED"):
            print(f"           {evidence}")
        if mark == "known":
            print(f"           expected today: {KNOWN[name]}")

    print(f"\n{len(passed)} handoffs clean, {len(KNOWN) - len(unexpected_pass)} failing as "
          f"recorded, {len(unexpected_fail)} failing unexpectedly, "
          f"{len(unexpected_pass)} newly fixed.")
    if unexpected_fail:
        print("A handoff that used to work is broken: " + ", ".join(unexpected_fail))
    if unexpected_pass:
        print("Fixed on the server — delete these from KNOWN: " + ", ".join(unexpected_pass))
    return 1 if (unexpected_fail or unexpected_pass) else 0


if __name__ == "__main__":
    sys.exit(main())
