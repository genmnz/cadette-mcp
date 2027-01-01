# Calling Cadette over MCP

How a client talks to the Cadette server: the endpoint, the handshake, the arguments every tool
shares, the shape of a result, and how errors look. The per-tool arguments and outputs are in the
[tool reference](tools/README.md).

Blocks between `<!-- … -->` markers are written by `scripts/catalogue.py` from the live server.
The rest is prose, and every example below is a real exchange with the server.

## Contents

- [Endpoint and transport](#endpoint-and-transport)
- [Smaller listings: `/mcp/discover` and sections](#smaller-listings-mcpdiscover-and-sections)
  - [One endpoint per domain](#one-endpoint-per-domain)
- [The server](#the-server)
- [The server's own instructions](#the-servers-own-instructions)
- [A raw session with curl](#a-raw-session-with-curl)
- [Naming the molecule: `_subject`](#naming-the-molecule-_subject)
- [More records: `_files`](#more-records-_files)
- [What a result contains](#what-a-result-contains)
- [Working on part of a record](#working-on-part-of-a-record)
- [Coordinates, units and the conventions behind them](#coordinates-units-and-the-conventions-behind-them)
- [Errors and refusals](#errors-and-refusals)
- [Tool metadata](#tool-metadata)
- [Full descriptions: `describe_tools`](#full-descriptions-describe_tools)
- [Long answers: `read_answer_window`](#long-answers-read_answer_window)
- [Workflows: one call, many tools](#workflows-one-call-many-tools)
- [Typed wiring: what may feed what](#typed-wiring-what-may-feed-what)
- [Receipts, and a record a colleague can re-run](#receipts-and-a-record-a-colleague-can-re-run)

## Endpoint and transport

| | |
|---|---|
| URL | `https://cadette.by-pm.workers.dev/mcp` |
| Transport | [Streamable HTTP](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#streamable-http): JSON-RPC 2.0 requests sent by `POST` |
| Request headers | `content-type: application/json` and `accept: application/json, text/event-stream` |
| Response | an event stream; the JSON-RPC reply is the `data:` line |
| Authentication | none |
| State | none. Nothing is kept between calls, so every call carries its own data |

The server moved here from `vercel.app` in version 4.0.0. The earlier addresses (`cadette`, `cadett`,
`jeanpm` and `jeanslabs`, all on `vercel.app`) no longer run the engine: at best they redirect here with a
`308`, which some HTTP libraries (Python's `urllib`, for one) do not follow on a `POST`. Configure the URL
above.

## Smaller listings: `/mcp/discover` and sections

The full endpoint lists every tool, which costs a model a lot of context before it has done anything.
Two kinds of endpoint list less and run the same engine, under the same contract.

**`https://cadette.by-pm.workers.dev/mcp/discover`** lists no science tools directly. It lists the workflow
tools, `read_answer_window`, and two more:

| Tool | Does |
|---|---|
| `find_tools` | searches the whole catalogue and returns each match with its full description and input schema |
| `call_tool` | runs one tool by name, with its arguments |

Use it when a client should reach every tool but hold few of them at once.

**`https://cadette.by-pm.workers.dev/mcp/<section>`** lists one part of the catalogue. `?scope=<section>` on
the main URL does the same.

| Section | Holds |
|---|---|
| `amplify` | PCR, primers and thermocycling |
| `cloning` | digests, ligation, Gibson, Golden Gate, Gateway and assembly planning |
| `design` | codon optimisation, RBS and operons, probes, barcodes, circuits |
| `sequencing` | Sanger traces, reads, construct verification |
| `analyze` | sequence, protein, variant, expression and the other analyses |
| `record` | public databases and records |
| `expression` | everything needed to plan an expression construct, end to end |
| `knockout` | everything needed to plan a CRISPR knockout, end to end |

An unknown section is refused with the list of valid ones. (`workspace` also exists, but its tools act
on the open project inside the Cadette workbench, so they do nothing over this stateless endpoint.)

### One endpoint per domain

**`https://cadette.by-pm.workers.dev/mcp/<domain>`** lists one field's tools: every tab of that field's panel
in the workbench, and nothing else. A lab that only runs qPCR connects `/mcp/qpcr` and its model sees
Cq calling, melt curves, relative expression, reference genes and digital PCR, with no cloning or
phylogenetics competing for its attention. A new domain gets its endpoint the day its tools ship; the
server derives the list, and a plain `GET https://cadette.by-pm.workers.dev/mcp` names it under `domains`.

A few general tools belong to no one field (reverse complement, translation, GC content, the workflow
helpers). They stay on the full endpoint and in their section above.

The table below is generated from the live server's own listing of each domain endpoint.

<!-- DOMAINS:START -->
| Domain | Endpoint | Tools |
|---|---|---|
| `alignment-bam` | `https://cadette.by-pm.workers.dev/mcp/alignment-bam` | [`alignment_agreement`](tools/phylo.md#alignment_agreement), [`alignment_window`](tools/phylo.md#alignment_window), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `antibody` | `https://cadette.by-pm.workers.dev/mcp/antibody` | [`antibody_canonical_classes`](tools/protein.md#antibody_canonical_classes), [`antibody_isotype`](tools/protein.md#antibody_isotype), [`antibody_liabilities`](tools/protein.md#antibody_liabilities), [`antibody_molecule`](tools/protein.md#antibody_molecule), [`antibody_position_frequencies`](tools/protein.md#antibody_position_frequencies), [`compare_antibodies`](tools/analyze.md#compare_antibodies), [`export_run_record`](tools/pipelines.md#export_run_record), [`graft_antibody_cdrs`](tools/protein.md#graft_antibody_cdrs), [`humanize_antibody`](tools/protein.md#humanize_antibody), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`number_antibody`](tools/protein.md#number_antibody), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `assembly-plan` | `https://cadette.by-pm.workers.dev/mcp/assembly-plan` | [`assembly_plan_simulate`](tools/cloning.md#assembly_plan_simulate), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `auto-annotate` | `https://cadette.by-pm.workers.dev/mcp/auto-annotate` | [`auto_annotate`](tools/design.md#auto_annotate), [`discover_motifs`](tools/protein.md#discover_motifs), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_insertion_sequences`](tools/analyze.md#find_insertion_sequences), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`match_part_by_sequence`](tools/analyze.md#match_part_by_sequence), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `back-translate` | `https://cadette.by-pm.workers.dev/mcp/back-translate` | [`back_translate`](tools/design.md#back_translate), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `barcode-design` | `https://cadette.by-pm.workers.dev/mcp/barcode-design` | [`assemble_index_oligos`](tools/cloning.md#assemble_index_oligos), [`audit_barcodes`](tools/design.md#audit_barcodes), [`check_color_balance`](tools/design.md#check_color_balance), [`check_demultiplex_tolerance`](tools/design.md#check_demultiplex_tolerance), [`check_index_pool`](tools/design.md#check_index_pool), [`demultiplex_reads`](tools/sequencing.md#demultiplex_reads), [`design_barcodes`](tools/design.md#design_barcodes), [`design_free_codes`](tools/design.md#design_free_codes), [`export_barcodes`](tools/design.md#export_barcodes), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `base-modification` | `https://cadette.by-pm.workers.dev/mcp/base-modification` | [`call_base_modifications`](tools/sequencing.md#call_base_modifications), [`call_bisulfite_methylation`](tools/sequencing.md#call_bisulfite_methylation), [`detect_kinetic_modifications`](tools/sequencing.md#detect_kinetic_modifications), [`discover_methylation_motifs`](tools/protein.md#discover_methylation_motifs), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`profile_methylation_bias`](tools/sequencing.md#profile_methylation_bias), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`summarise_read_methylation`](tools/sequencing.md#summarise_read_methylation), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `bench` | `https://cadette.by-pm.workers.dev/mcp/bench` | [`convert_mass_moles`](tools/amplify.md#convert_mass_moles), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`plan_buffer`](tools/amplify.md#plan_buffer), [`plan_master_mix`](tools/amplify.md#plan_master_mix), [`plan_reaction_setup_sheet`](tools/chem.md#plan_reaction_setup_sheet), [`plan_serial_dilution`](tools/amplify.md#plan_serial_dilution), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`solve_dilution`](tools/amplify.md#solve_dilution), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `bio-connectors` | `https://cadette.by-pm.workers.dev/mcp/bio-connectors` | [`export_run_record`](tools/pipelines.md#export_run_record), [`extract_paper_facts`](tools/data.md#extract_paper_facts), [`fetch_article`](tools/data.md#fetch_article), [`fetch_clinvar_vcf`](tools/data.md#fetch_clinvar_vcf), [`fetch_record`](tools/data.md#fetch_record), [`find_accessions`](tools/data.md#find_accessions), [`find_assemblies`](tools/cloning.md#find_assemblies), [`find_single_cell_data`](tools/data.md#find_single_cell_data), [`list_databases`](tools/data.md#list_databases), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`lookup_clinical`](tools/data.md#lookup_clinical), [`lookup_compound`](tools/chem.md#lookup_compound), [`lookup_gene`](tools/data.md#lookup_gene), [`lookup_omics`](tools/data.md#lookup_omics), [`lookup_ontology`](tools/data.md#lookup_ontology), [`lookup_protein`](tools/protein.md#lookup_protein), [`lookup_variant`](tools/variants.md#lookup_variant), [`query_database`](tools/data.md#query_database), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`screen_literature`](tools/crispr.md#screen_literature), [`search_literature`](tools/data.md#search_literature), [`search_literature_works`](tools/data.md#search_literature_works), [`search_records`](tools/data.md#search_records), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `cgmlst` | `https://cadette.by-pm.workers.dev/mcp/cgmlst` | [`build_cgmlst_scheme`](tools/analyze.md#build_cgmlst_scheme), [`call_cgmlst_alleles`](tools/analyze.md#call_cgmlst_alleles), [`compare_strain_profiles`](tools/analyze.md#compare_strain_profiles), [`export_run_record`](tools/pipelines.md#export_run_record), [`fetch_typing_scheme`](tools/data.md#fetch_typing_scheme), [`list_typing_schemes`](tools/data.md#list_typing_schemes), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `cheminformatics` | `https://cadette.by-pm.workers.dev/mcp/cheminformatics` | [`activity_cliffs`](tools/chem.md#activity_cliffs), [`assess_small_molecule`](tools/chem.md#assess_small_molecule), [`canonical_tautomer`](tools/chem.md#canonical_tautomer), [`cluster_molecules`](tools/chem.md#cluster_molecules), [`compare_molecules`](tools/chem.md#compare_molecules), [`decompose_r_groups`](tools/chem.md#decompose_r_groups), [`enumerate_protonation_states`](tools/chem.md#enumerate_protonation_states), [`enumerate_reaction`](tools/chem.md#enumerate_reaction), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_common_substructure`](tools/analyze.md#find_common_substructure), [`generate_conformers`](tools/chem.md#generate_conformers), [`helm_oligo`](tools/analyze.md#helm_oligo), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`map_chemical_space`](tools/chem.md#map_chemical_space), [`map_reaction_atoms`](tools/chem.md#map_reaction_atoms), [`matched_molecular_pairs`](tools/chem.md#matched_molecular_pairs), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`scaffold_network`](tools/chem.md#scaffold_network), [`screen_molecule_library`](tools/crispr.md#screen_molecule_library), [`search_molecule_library`](tools/chem.md#search_molecule_library), [`validate_workflow`](tools/pipelines.md#validate_workflow), [`write_structure_library`](tools/chem.md#write_structure_library) |
| `chromatogram` | `https://cadette.by-pm.workers.dev/mcp/chromatogram` | [`adopt_trace_calls`](tools/sequencing.md#adopt_trace_calls), [`assemble_sanger_contig`](tools/cloning.md#assemble_sanger_contig), [`assemble_sanger_pool`](tools/cloning.md#assemble_sanger_pool), [`call_bases_from_trace`](tools/sequencing.md#call_bases_from_trace), [`call_mixed_bases_from_trace`](tools/sequencing.md#call_mixed_bases_from_trace), [`consensus_from_traces`](tools/sequencing.md#consensus_from_traces), [`detect_trace_indel`](tools/crispr.md#detect_trace_indel), [`draw_trace`](tools/sequencing.md#draw_trace), [`export_run_record`](tools/pipelines.md#export_run_record), [`export_trace`](tools/pipelines.md#export_trace), [`list_traces`](tools/workspace.md#list_traces), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`load_trace`](tools/analyze.md#load_trace), [`quantify_base_editing`](tools/crispr.md#quantify_base_editing), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`recompute_trace_quality`](tools/sequencing.md#recompute_trace_quality), [`restore_trace_file_calls`](tools/sequencing.md#restore_trace_file_calls), [`run_workflow`](tools/pipelines.md#run_workflow), [`trace_raw_signal`](tools/sequencing.md#trace_raw_signal), [`trim_trace`](tools/sequencing.md#trim_trace), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `circuits` | `https://cadette.by-pm.workers.dev/mcp/circuits` | [`characterize_gate_response`](tools/analyze.md#characterize_gate_response), [`design_genetic_circuit`](tools/design.md#design_genetic_circuit), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `clone-picks` | `https://cadette.by-pm.workers.dev/mcp/clone-picks` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`pick_edited_clones`](tools/sequencing.md#pick_edited_clones), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `codon-usage` | `https://cadette.by-pm.workers.dev/mcp/codon-usage` | [`build_codon_table_from_cds`](tools/design.md#build_codon_table_from_cds), [`codon_optimality`](tools/design.md#codon_optimality), [`codon_table_fetch`](tools/design.md#codon_table_fetch), [`codon_trna_adaptation`](tools/design.md#codon_trna_adaptation), [`codon_usage_analysis`](tools/design.md#codon_usage_analysis), [`codon_usage_distance`](tools/design.md#codon_usage_distance), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `contamination-screen` | `https://cadette.by-pm.workers.dev/mcp/contamination-screen` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`mask_sequence`](tools/analyze.md#mask_sequence), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`screen_contamination`](tools/crispr.md#screen_contamination), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `crispr` | `https://cadette.by-pm.workers.dev/mcp/crispr` | [`crispr_analyze_screen`](tools/crispr.md#crispr_analyze_screen), [`crispr_design_guides`](tools/crispr.md#crispr_design_guides), [`crispr_design_library`](tools/crispr.md#crispr_design_library), [`crispr_quantify_edits`](tools/crispr.md#crispr_quantify_edits), [`crispr_score_deephf`](tools/crispr.md#crispr_score_deephf), [`crispr_score_deepspcas9`](tools/crispr.md#crispr_score_deepspcas9), [`crispr_score_rule_set_3`](tools/crispr.md#crispr_score_rule_set_3), [`design_knock_in_donor`](tools/design.md#design_knock_in_donor), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_crispr_spacer_targets`](tools/crispr.md#find_crispr_spacer_targets), [`fold_guide`](tools/crispr.md#fold_guide), [`list_sgrna_scaffolds`](tools/crispr.md#list_sgrna_scaffolds), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`screen_guides`](tools/crispr.md#screen_guides), [`search_off_targets`](tools/crispr.md#search_off_targets), [`survey_off_targets`](tools/crispr.md#survey_off_targets), [`tide_quantify_indels`](tools/crispr.md#tide_quantify_indels), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `curve-fitting` | `https://cadette.by-pm.workers.dev/mcp/curve-fitting` | [`export_run_record`](tools/pipelines.md#export_run_record), [`fit_dose_response`](tools/analyze.md#fit_dose_response), [`fit_enzyme_kinetics`](tools/analyze.md#fit_enzyme_kinetics), [`fit_growth_curves`](tools/analyze.md#fit_growth_curves), [`fit_thermal_shift`](tools/analyze.md#fit_thermal_shift), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`quantify_standard_curve`](tools/analyze.md#quantify_standard_curve), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `cytogenomics-array` | `https://cadette.by-pm.workers.dev/mcp/cytogenomics-array` | [`annotate_region`](tools/design.md#annotate_region), [`browse_region`](tools/variants.md#browse_region), [`copy_number_allele_split`](tools/variants.md#copy_number_allele_split), [`copy_number_compare`](tools/variants.md#copy_number_compare), [`copy_number_findings`](tools/variants.md#copy_number_findings), [`copy_number_loh`](tools/variants.md#copy_number_loh), [`copy_number_mosaicism`](tools/variants.md#copy_number_mosaicism), [`copy_number_read`](tools/variants.md#copy_number_read), [`copy_number_regions`](tools/variants.md#copy_number_regions), [`copy_number_segment`](tools/variants.md#copy_number_segment), [`copy_number_somatic`](tools/variants.md#copy_number_somatic), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `deep-mutational-scanning` | `https://cadette.by-pm.workers.dev/mcp/deep-mutational-scanning` | [`check_library_coverage`](tools/analyze.md#check_library_coverage), [`combine_scan_replicates`](tools/analyze.md#combine_scan_replicates), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`map_variant_scores`](tools/variants.md#map_variant_scores), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`score_variant_scan`](tools/variants.md#score_variant_scan), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `design-check` | `https://cadette.by-pm.workers.dev/mcp/design-check` | [`check_design`](tools/cloning.md#check_design), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `digest-gel` | `https://cadette.by-pm.workers.dev/mcp/digest-gel` | [`account_measured_bands`](tools/analyze.md#account_measured_bands), [`check_methylation_block`](tools/cloning.md#check_methylation_block), [`digest_fragments`](tools/cloning.md#digest_fragments), [`digest_reaction_conditions`](tools/cloning.md#digest_reaction_conditions), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_restriction_sites`](tools/cloning.md#find_restriction_sites), [`find_star_sites`](tools/cloning.md#find_star_sites), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`plan_diagnostic_digest`](tools/cloning.md#plan_diagnostic_digest), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_gel_image`](tools/cloning.md#read_gel_image), [`run_gel_lane`](tools/cloning.md#run_gel_lane), [`run_gel_plate`](tools/cloning.md#run_gel_plate), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `dna-origami` | `https://cadette.by-pm.workers.dev/mcp/dna-origami` | [`compute_strand_equilibrium`](tools/design.md#compute_strand_equilibrium), [`design_origami_rectangle`](tools/design.md#design_origami_rectangle), [`design_origami_staples`](tools/design.md#design_origami_staples), [`design_origami_wireframe`](tools/design.md#design_origami_wireframe), [`enumerate_strand_displacement`](tools/design.md#enumerate_strand_displacement), [`export_origami_oxdna`](tools/pipelines.md#export_origami_oxdna), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`simulate_origami_oxdna`](tools/design.md#simulate_origami_oxdna), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `dotplot` | `https://cadette.by-pm.workers.dev/mcp/dotplot` | [`dot_plot`](tools/phylo.md#dot_plot), [`dot_plot_grid`](tools/phylo.md#dot_plot_grid), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `ebi-remote-services` | `https://cadette.by-pm.workers.dev/mcp/ebi-remote-services` | [`blast_project_sequences`](tools/analyze.md#blast_project_sequences), [`blast_search`](tools/analyze.md#blast_search), [`build_blast_hit_network`](tools/analyze.md#build_blast_hit_network), [`build_blast_hit_tree`](tools/phylo.md#build_blast_hit_tree), [`collect_ebi_job`](tools/analyze.md#collect_ebi_job), [`ebi_align`](tools/phylo.md#ebi_align), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `experimental-design` | `https://cadette.by-pm.workers.dev/mcp/experimental-design` | [`calculate_power`](tools/design.md#calculate_power), [`calculate_rnaseq_power`](tools/design.md#calculate_rnaseq_power), [`estimate_effect_size`](tools/design.md#estimate_effect_size), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`plan_rnaseq_experiment`](tools/pipelines.md#plan_rnaseq_experiment), [`rank_tradeoffs`](tools/design.md#rank_tradeoffs), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`simulate_rnaseq_power`](tools/design.md#simulate_rnaseq_power), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `file-format-compatibility` | `https://cadette.by-pm.workers.dev/mcp/file-format-compatibility` | [`apply_feature_file`](tools/data.md#apply_feature_file), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `flow-cytometry` | `https://cadette.by-pm.workers.dev/mcp/flow-cytometry` | [`analyze_flow_cytometry`](tools/analyze.md#analyze_flow_cytometry), [`analyze_flow_cytometry_ploidy`](tools/analyze.md#analyze_flow_cytometry_ploidy), [`auto_gate_flow_cytometry`](tools/analyze.md#auto_gate_flow_cytometry), [`batch_flow_cytometry`](tools/analyze.md#batch_flow_cytometry), [`calibrate_flow_cytometry_beads`](tools/analyze.md#calibrate_flow_cytometry_beads), [`check_flow_cytometry_quality`](tools/analyze.md#check_flow_cytometry_quality), [`classify_flow_cytometry_events`](tools/analyze.md#classify_flow_cytometry_events), [`cluster_flow_cytometry_events`](tools/analyze.md#cluster_flow_cytometry_events), [`cluster_flow_cytometry_flowsom`](tools/analyze.md#cluster_flow_cytometry_flowsom), [`cluster_flow_cytometry_spade`](tools/analyze.md#cluster_flow_cytometry_spade), [`compare_flow_cytometry_populations`](tools/variants.md#compare_flow_cytometry_populations), [`correct_flow_cytometry_batches_cycombine`](tools/analyze.md#correct_flow_cytometry_batches_cycombine), [`debarcode_mass_cytometry`](tools/design.md#debarcode_mass_cytometry), [`differential_abundance_flow_cytometry`](tools/discovery.md#differential_abundance_flow_cytometry), [`estimate_cytof_spillover`](tools/analyze.md#estimate_cytof_spillover), [`estimate_flow_cytometry_scale`](tools/analyze.md#estimate_flow_cytometry_scale), [`estimate_spectra_from_controls`](tools/analyze.md#estimate_spectra_from_controls), [`estimate_spillover_from_controls`](tools/analyze.md#estimate_spillover_from_controls), [`export_flow_cytometry_population`](tools/variants.md#export_flow_cytometry_population), [`export_run_record`](tools/pipelines.md#export_run_record), [`extract_autofluorescence_spectra`](tools/analyze.md#extract_autofluorescence_spectra), [`extract_spectral_variants`](tools/variants.md#extract_spectral_variants), [`fit_flow_cytometry_cell_cycle`](tools/analyze.md#fit_flow_cytometry_cell_cycle), [`fit_flow_cytometry_compass`](tools/analyze.md#fit_flow_cytometry_compass), [`fit_flow_cytometry_proliferation`](tools/analyze.md#fit_flow_cytometry_proliferation), [`fit_flow_cytometry_trajectory`](tools/analyze.md#fit_flow_cytometry_trajectory), [`flow_cytometry_kinetics`](tools/analyze.md#flow_cytometry_kinetics), [`impute_flow_cytometry_infinity`](tools/analyze.md#impute_flow_cytometry_infinity), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`normalize_cytof_beads`](tools/analyze.md#normalize_cytof_beads), [`normalize_flow_cytometry_batch`](tools/analyze.md#normalize_flow_cytometry_batch), [`normalize_flow_cytometry_cytonorm`](tools/analyze.md#normalize_flow_cytometry_cytonorm), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`synthesize_flow_cytometry`](tools/analyze.md#synthesize_flow_cytometry), [`test_cytometry_spatial_interactions`](tools/analyze.md#test_cytometry_spatial_interactions), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `fragment-analysis` | `https://cadette.by-pm.workers.dev/mcp/fragment-analysis` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`size_fragments`](tools/analyze.md#size_fragments), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `gene-finding` | `https://cadette.by-pm.workers.dev/mcp/gene-finding` | [`export_run_record`](tools/pipelines.md#export_run_record), [`find_genes`](tools/analyze.md#find_genes), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `genetic-code` | `https://cadette.by-pm.workers.dev/mcp/genetic-code` | [`export_run_record`](tools/pipelines.md#export_run_record), [`infer_genetic_code`](tools/analyze.md#infer_genetic_code), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `genome-comparison` | `https://cadette.by-pm.workers.dev/mcp/genome-comparison` | [`compare_genomes`](tools/analyze.md#compare_genomes), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `gibson` | `https://cadette.by-pm.workers.dev/mcp/gibson` | [`assemble_multiple_inserts`](tools/cloning.md#assemble_multiple_inserts), [`design_combinatorial_library`](tools/cloning.md#design_combinatorial_library), [`design_gibson_primers`](tools/cloning.md#design_gibson_primers), [`design_ligation_independent_primers`](tools/cloning.md#design_ligation_independent_primers), [`export_run_record`](tools/pipelines.md#export_run_record), [`gibson_assemble`](tools/cloning.md#gibson_assemble), [`ligation_independent_clone`](tools/cloning.md#ligation_independent_clone), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `golden-gate` | `https://cadette.by-pm.workers.dev/mcp/golden-gate` | [`build_assembly_report`](tools/cloning.md#build_assembly_report), [`check_golden_gate_parts`](tools/cloning.md#check_golden_gate_parts), [`design_fusion_site_primers`](tools/cloning.md#design_fusion_site_primers), [`design_overhang_set`](tools/cloning.md#design_overhang_set), [`design_split_sites`](tools/cloning.md#design_split_sites), [`domesticate_part`](tools/cloning.md#domesticate_part), [`export_run_record`](tools/pipelines.md#export_run_record), [`golden_gate_assemble`](tools/cloning.md#golden_gate_assemble), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`score_overhang_fidelity`](tools/cloning.md#score_overhang_fidelity), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `immune-repertoire` | `https://cadette.by-pm.workers.dev/mcp/immune-repertoire` | [`assign_vdj`](tools/analyze.md#assign_vdj), [`define_clones`](tools/analyze.md#define_clones), [`export_run_record`](tools/pipelines.md#export_run_record), [`lineage_tree`](tools/phylo.md#lineage_tree), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`repertoire_diversity`](tools/analyze.md#repertoire_diversity), [`repertoire_mutations`](tools/analyze.md#repertoire_mutations), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `interoperability` | `https://cadette.by-pm.workers.dev/mcp/interoperability` | [`build_addgene_deposit`](tools/pipelines.md#build_addgene_deposit), [`build_deposit_pack`](tools/pipelines.md#build_deposit_pack), [`build_ena_submission`](tools/design.md#build_ena_submission), [`build_genbank_submission`](tools/design.md#build_genbank_submission), [`export_map_svg`](tools/pipelines.md#export_map_svg), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `ish-probes` | `https://cadette.by-pm.workers.dev/mcp/ish-probes` | [`design_hcr_probes`](tools/design.md#design_hcr_probes), [`design_ish_probes`](tools/design.md#design_ish_probes), [`design_merfish_probes`](tools/design.md#design_merfish_probes), [`design_padlock_probes`](tools/design.md#design_padlock_probes), [`design_xenium_probes`](tools/design.md#design_xenium_probes), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `ligation` | `https://cadette.by-pm.workers.dev/mcp/ligation` | [`export_run_record`](tools/pipelines.md#export_run_record), [`ligate_fragments`](tools/cloning.md#ligate_fragments), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`restriction_ligate`](tools/cloning.md#restriction_ligate), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `metabolomics` | `https://cadette.by-pm.workers.dev/mcp/metabolomics` | [`annotate_metabolite_masses`](tools/design.md#annotate_metabolite_masses), [`compare_metabolite_groups`](tools/analyze.md#compare_metabolite_groups), [`correct_metabolite_drift`](tools/analyze.md#correct_metabolite_drift), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_metabolite_features`](tools/analyze.md#find_metabolite_features), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`match_metabolite_spectrum`](tools/analyze.md#match_metabolite_spectrum), [`network_metabolite_spectra`](tools/analyze.md#network_metabolite_spectra), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`score_metabolite_pathways`](tools/analyze.md#score_metabolite_pathways), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `microscopy` | `https://cadette.by-pm.workers.dev/mcp/microscopy` | [`analyze_microscopy_image`](tools/analyze.md#analyze_microscopy_image), [`analyze_microscopy_volume`](tools/analyze.md#analyze_microscopy_volume), [`compare_microscopy_images`](tools/analyze.md#compare_microscopy_images), [`describe_microscopy_image`](tools/analyze.md#describe_microscopy_image), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`track_microscopy_movie`](tools/analyze.md#track_microscopy_movie), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `msa-and-sanger-compare` | `https://cadette.by-pm.workers.dev/mcp/msa-and-sanger-compare` | [`align_pair`](tools/phylo.md#align_pair), [`align_sequences`](tools/phylo.md#align_sequences), [`alignment_pca`](tools/phylo.md#alignment_pca), [`alignment_redundancy`](tools/phylo.md#alignment_redundancy), [`compare_reads_to_reference`](tools/sequencing.md#compare_reads_to_reference), [`export_run_record`](tools/pipelines.md#export_run_record), [`hmm_build`](tools/analyze.md#hmm_build), [`hmm_search`](tools/analyze.md#hmm_search), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_structure_consensus`](tools/sequencing.md#read_structure_consensus), [`run_workflow`](tools/pipelines.md#run_workflow), [`test_rna_covariation`](tools/analyze.md#test_rna_covariation), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `mutagenesis` | `https://cadette.by-pm.workers.dev/mcp/mutagenesis` | [`design_codon_tiling_primers`](tools/design.md#design_codon_tiling_primers), [`design_indel_primers`](tools/crispr.md#design_indel_primers), [`design_multisite_primers`](tools/cloning.md#design_multisite_primers), [`design_mutagenesis_primers`](tools/cloning.md#design_mutagenesis_primers), [`design_saturation_primers`](tools/cloning.md#design_saturation_primers), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`score_variant_effect`](tools/variants.md#score_variant_effect), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `novelty-discovery` | `https://cadette.by-pm.workers.dev/mcp/novelty-discovery` | [`audit_cds_annotations`](tools/design.md#audit_cds_annotations), [`cancel_research_run`](tools/data.md#cancel_research_run), [`check_assay_decay`](tools/analyze.md#check_assay_decay), [`confirm_literature_hit`](tools/data.md#confirm_literature_hit), [`describe_discovery_corpus`](tools/discovery.md#describe_discovery_corpus), [`discover_annotation_contradictions`](tools/design.md#discover_annotation_contradictions), [`discover_codon_outliers`](tools/design.md#discover_codon_outliers), [`discover_defect_rates`](tools/discovery.md#discover_defect_rates), [`discover_flag_rates`](tools/discovery.md#discover_flag_rates), [`discover_gene_tree_discordance`](tools/phylo.md#discover_gene_tree_discordance), [`discover_reference_stability`](tools/discovery.md#discover_reference_stability), [`discover_site_avoidance`](tools/discovery.md#discover_site_avoidance), [`discover_target_validation`](tools/discovery.md#discover_target_validation), [`discover_tree_incongruence`](tools/phylo.md#discover_tree_incongruence), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_research_runs`](tools/data.md#list_research_runs), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`rank_next_tests`](tools/design.md#rank_next_tests), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`research_run_status`](tools/data.md#research_run_status), [`resume_research_run`](tools/data.md#resume_research_run), [`run_discovery_programme`](tools/discovery.md#run_discovery_programme), [`run_workflow`](tools/pipelines.md#run_workflow), [`test_against_shuffles`](tools/analyze.md#test_against_shuffles), [`test_stratified_counts`](tools/analyze.md#test_stratified_counts), [`validate_gene_trait`](tools/discovery.md#validate_gene_trait), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `optimize` | `https://cadette.by-pm.workers.dev/mcp/optimize` | [`check_invariants`](tools/variants.md#check_invariants), [`check_manufacturability`](tools/design.md#check_manufacturability), [`design_expression_variants`](tools/variants.md#design_expression_variants), [`design_gene_fragment_order`](tools/design.md#design_gene_fragment_order), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`optimize_sequence`](tools/design.md#optimize_sequence), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`scan_motif_sites`](tools/protein.md#scan_motif_sites), [`scan_splice_sites`](tools/analyze.md#scan_splice_sites), [`scrub_restriction_sites`](tools/cloning.md#scrub_restriction_sites), [`validate_twist_mgf_pool`](tools/design.md#validate_twist_mgf_pool), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `pcr` | `https://cadette.by-pm.workers.dev/mcp/pcr` | [`analyze_rt_pcr`](tools/analyze.md#analyze_rt_pcr), [`export_run_record`](tools/pipelines.md#export_run_record), [`fusion_pcr`](tools/amplify.md#fusion_pcr), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`multiplex_pcr`](tools/amplify.md#multiplex_pcr), [`pcr_amplify`](tools/amplify.md#pcr_amplify), [`plan_thermocycler_program`](tools/cloning.md#plan_thermocycler_program), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `phylogenetics` | `https://cadette.by-pm.workers.dev/mcp/phylogenetics` | [`build_tree`](tools/phylo.md#build_tree), [`compare_trees`](tools/phylo.md#compare_trees), [`export_run_record`](tools/pipelines.md#export_run_record), [`export_tree`](tools/phylo.md#export_tree), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`select_substitution_model`](tools/phylo.md#select_substitution_model), [`test_tree_topologies`](tools/phylo.md#test_tree_topologies), [`transform_tree`](tools/phylo.md#transform_tree), [`tree_statistics`](tools/phylo.md#tree_statistics), [`tree_taxon_annotations`](tools/design.md#tree_taxon_annotations), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `plasmid-editor` | `https://cadette.by-pm.workers.dev/mcp/plasmid-editor` | [`enzyme_cut_counts`](tools/analyze.md#enzyme_cut_counts), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `population-genetics` | `https://cadette.by-pm.workers.dev/mcp/population-genetics` | [`compare_phasings`](tools/sequencing.md#compare_phasings), [`export_run_record`](tools/pipelines.md#export_run_record), [`genotype_from_reads`](tools/sequencing.md#genotype_from_reads), [`genotype_pca`](tools/analyze.md#genotype_pca), [`haplotag_reads`](tools/sequencing.md#haplotag_reads), [`linkage_disequilibrium`](tools/analyze.md#linkage_disequilibrium), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`phase_from_tagged_reads`](tools/sequencing.md#phase_from_tagged_reads), [`phase_haplotypes`](tools/sequencing.md#phase_haplotypes), [`phase_polyploid_haplotypes`](tools/sequencing.md#phase_polyploid_haplotypes), [`population_ancestry`](tools/variants.md#population_ancestry), [`population_diversity`](tools/variants.md#population_diversity), [`population_fst`](tools/variants.md#population_fst), [`population_site_stats`](tools/variants.md#population_site_stats), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`remove_phasing`](tools/sequencing.md#remove_phasing), [`run_workflow`](tools/pipelines.md#run_workflow), [`split_reads_by_haplotype`](tools/sequencing.md#split_reads_by_haplotype), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `primer-designer` | `https://cadette.by-pm.workers.dev/mcp/primer-designer` | [`build_oligo_order_pack`](tools/cloning.md#build_oligo_order_pack), [`check_primer_specificity`](tools/analyze.md#check_primer_specificity), [`design_bisulfite_primers`](tools/amplify.md#design_bisulfite_primers), [`design_codehop`](tools/amplify.md#design_codehop), [`design_degenerate_primers`](tools/amplify.md#design_degenerate_primers), [`design_lamp_primers`](tools/amplify.md#design_lamp_primers), [`design_oligo_plate_order`](tools/design.md#design_oligo_plate_order), [`design_primer_pairs`](tools/amplify.md#design_primer_pairs), [`design_primers`](tools/amplify.md#design_primers), [`design_sequencing_primers`](tools/amplify.md#design_sequencing_primers), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_primer_snps`](tools/analyze.md#find_primer_snps), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`prepare_oligo_pool`](tools/cloning.md#prepare_oligo_pool), [`primer_check`](tools/amplify.md#primer_check), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`screen_oligo_structure`](tools/crispr.md#screen_oligo_structure), [`screen_primer_library`](tools/crispr.md#screen_primer_library), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `protease-digest` | `https://cadette.by-pm.workers.dev/mcp/protease-digest` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`protein_digest`](tools/cloning.md#protein_digest), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `protein-analysis` | `https://cadette.by-pm.workers.dev/mcp/protein-analysis` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`protein_disorder`](tools/protein.md#protein_disorder), [`protein_disorder_metapredict`](tools/protein.md#protein_disorder_metapredict), [`protein_membrane_profile`](tools/protein.md#protein_membrane_profile), [`protein_profile`](tools/protein.md#protein_profile), [`protein_properties`](tools/protein.md#protein_properties), [`protein_signal_peptide`](tools/crispr.md#protein_signal_peptide), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `protein-domains` | `https://cadette.by-pm.workers.dev/mcp/protein-domains` | [`delta_blast_smart`](tools/protein.md#delta_blast_smart), [`export_run_record`](tools/pipelines.md#export_run_record), [`find_linear_motifs`](tools/protein.md#find_linear_motifs), [`hmmscan`](tools/analyze.md#hmmscan), [`jackhmmer`](tools/analyze.md#jackhmmer), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`lookup_residue_sites`](tools/protein.md#lookup_residue_sites), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`rps_blast_cdd`](tools/protein.md#rps_blast_cdd), [`rps_blast_smart`](tools/protein.md#rps_blast_smart), [`rpstblastn_smart`](tools/protein.md#rpstblastn_smart), [`run_workflow`](tools/pipelines.md#run_workflow), [`scan_protein_domains`](tools/protein.md#scan_protein_domains), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `protein-families` | `https://cadette.by-pm.workers.dev/mcp/protein-families` | [`cluster_proteins`](tools/protein.md#cluster_proteins), [`export_run_record`](tools/pipelines.md#export_run_record), [`fetch_proteins`](tools/protein.md#fetch_proteins), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`search_proteins`](tools/protein.md#search_proteins), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `proteomics` | `https://cadette.by-pm.workers.dev/mcp/proteomics` | [`bayesian_protein_inference`](tools/protein.md#bayesian_protein_inference), [`export_run_record`](tools/pipelines.md#export_run_record), [`fragment_ions`](tools/analyze.md#fragment_ions), [`infer_proteins`](tools/protein.md#infer_proteins), [`isotope_envelope`](tools/analyze.md#isotope_envelope), [`isotopic_composition`](tools/analyze.md#isotopic_composition), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`peptide_mass`](tools/crispr.md#peptide_mass), [`place_peptides_on_record`](tools/crispr.md#place_peptides_on_record), [`quantify_reporters`](tools/pipelines.md#quantify_reporters), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_mgf`](tools/analyze.md#read_mgf), [`read_mzml`](tools/analyze.md#read_mzml), [`run_workflow`](tools/pipelines.md#run_workflow), [`score_spectrum`](tools/analyze.md#score_spectrum), [`search_spectra`](tools/data.md#search_spectra), [`target_decoy_qvalues`](tools/analyze.md#target_decoy_qvalues), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `provenance` | `https://cadette.by-pm.workers.dev/mcp/provenance` | [`assemble_construct_dossier`](tools/cloning.md#assemble_construct_dossier), [`compare_constructions`](tools/pipelines.md#compare_constructions), [`export_construction_record`](tools/pipelines.md#export_construction_record), [`export_run_record`](tools/pipelines.md#export_run_record), [`get_construction_history`](tools/pipelines.md#get_construction_history), [`history_protocol`](tools/data.md#history_protocol), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `qpcr` | `https://cadette.by-pm.workers.dev/mcp/qpcr` | [`analyze_melt_curves`](tools/qpcr.md#analyze_melt_curves), [`bootstrap_cq`](tools/qpcr.md#bootstrap_cq), [`call_cq`](tools/qpcr.md#call_cq), [`check_qpcr_multiplex`](tools/qpcr.md#check_qpcr_multiplex), [`check_scorpion_stem`](tools/design.md#check_scorpion_stem), [`classify_droplets`](tools/qpcr.md#classify_droplets), [`design_qpcr_assay`](tools/qpcr.md#design_qpcr_assay), [`discover_reference_concordance`](tools/discovery.md#discover_reference_concordance), [`estimate_detection_limits`](tools/analyze.md#estimate_detection_limits), [`export_run_record`](tools/pipelines.md#export_run_record), [`gate_droplets`](tools/qpcr.md#gate_droplets), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`miqe_checklist`](tools/analyze.md#miqe_checklist), [`normalize_across_runs`](tools/analyze.md#normalize_across_runs), [`plan_qpcr_standards`](tools/qpcr.md#plan_qpcr_standards), [`propagate_uncertainty`](tools/qpcr.md#propagate_uncertainty), [`quantify_dpcr`](tools/qpcr.md#quantify_dpcr), [`quantify_pcr_for_publication`](tools/analyze.md#quantify_pcr_for_publication), [`rank_reference_genes`](tools/analyze.md#rank_reference_genes), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_eds_run`](tools/analyze.md#read_eds_run), [`read_rdml_run`](tools/qpcr.md#read_rdml_run), [`relative_expression`](tools/analyze.md#relative_expression), [`run_workflow`](tools/pipelines.md#run_workflow), [`simulate_taqman_curve`](tools/qpcr.md#simulate_taqman_curve), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `rbs-operon` | `https://cadette.by-pm.workers.dev/mcp/rbs-operon` | [`assemble_operon`](tools/cloning.md#assemble_operon), [`design_rbs`](tools/design.md#design_rbs), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`scan_g_quadruplexes`](tools/analyze.md#scan_g_quadruplexes), [`score_rbs`](tools/design.md#score_rbs), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `read-mapping` | `https://cadette.by-pm.workers.dev/mcp/read-mapping` | [`assemble_reads`](tools/cloning.md#assemble_reads), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`map_reads`](tools/sequencing.md#map_reads), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`trim_reads`](tools/sequencing.md#trim_reads), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `recombination` | `https://cadette.by-pm.workers.dev/mcp/recombination` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`recombine`](tools/cloning.md#recombine), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `repeats-mobile-elements` | `https://cadette.by-pm.workers.dev/mcp/repeats-mobile-elements` | [`export_run_record`](tools/pipelines.md#export_run_record), [`find_repeats`](tools/analyze.md#find_repeats), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `ribosome-profiling` | `https://cadette.by-pm.workers.dev/mcp/ribosome-profiling` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`profile_ribosome_footprints`](tools/sequencing.md#profile_ribosome_footprints), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`scan_noncanonical_translation`](tools/sequencing.md#scan_noncanonical_translation), [`scan_read_end_periodicity`](tools/sequencing.md#scan_read_end_periodicity), [`scan_small_rna_signature`](tools/sequencing.md#scan_small_rna_signature), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `rna-editing` | `https://cadette.by-pm.workers.dev/mcp/rna-editing` | [`call_rna_editing`](tools/sequencing.md#call_rna_editing), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `rnaseq-de` | `https://cadette.by-pm.workers.dev/mcp/rnaseq-de` | [`differential_expression`](tools/discovery.md#differential_expression), [`export_run_record`](tools/pipelines.md#export_run_record), [`gene_set_camera`](tools/discovery.md#gene_set_camera), [`gene_set_enrichment`](tools/discovery.md#gene_set_enrichment), [`gene_set_overrepresentation`](tools/discovery.md#gene_set_overrepresentation), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`resolve_gene_sets`](tools/discovery.md#resolve_gene_sets), [`run_workflow`](tools/pipelines.md#run_workflow), [`select_reference_genes`](tools/analyze.md#select_reference_genes), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `selection-dnds` | `https://cadette.by-pm.workers.dev/mcp/selection-dnds` | [`codon_pattern_null`](tools/design.md#codon_pattern_null), [`codon_site_models`](tools/design.md#codon_site_models), [`estimate_dn_ds`](tools/analyze.md#estimate_dn_ds), [`estimate_pool_pin_pis`](tools/analyze.md#estimate_pool_pin_pis), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`mcdonald_kreitman_test`](tools/analyze.md#mcdonald_kreitman_test), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `sequence-properties` | `https://cadette.by-pm.workers.dev/mcp/sequence-properties` | [`export_run_record`](tools/pipelines.md#export_run_record), [`get_open_record`](tools/workspace.md#get_open_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`record_composition`](tools/analyze.md#record_composition), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `single-cell` | `https://cadette.by-pm.workers.dev/mcp/single-cell` | [`analyze_single_cells`](tools/analyze.md#analyze_single_cells), [`describe_single_cell_file`](tools/analyze.md#describe_single_cell_file), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `splice-junctions` | `https://cadette.by-pm.workers.dev/mcp/splice-junctions` | [`analyze_splice_junctions`](tools/sequencing.md#analyze_splice_junctions), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`test_differential_splicing`](tools/discovery.md#test_differential_splicing), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `splicecraft` | `https://cadette.by-pm.workers.dev/mcp/splicecraft` | [`align_read`](tools/phylo.md#align_read), [`certify_construct`](tools/sequencing.md#certify_construct), [`classify_grammar_part`](tools/cloning.md#classify_grammar_part), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`notebook_cross_refs`](tools/data.md#notebook_cross_refs), [`plan_colony_screen`](tools/cloning.md#plan_colony_screen), [`plan_primer_walk`](tools/sequencing.md#plan_primer_walk), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_sequencing_qc`](tools/sequencing.md#read_sequencing_qc), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow), [`verify_construct`](tools/sequencing.md#verify_construct), [`verify_read`](tools/sequencing.md#verify_read) |
| `strain-archive` | `https://cadette.by-pm.workers.dev/mcp/strain-archive` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`plan_glycerol_stock`](tools/cloning.md#plan_glycerol_stock), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `structure-comparison` | `https://cadette.by-pm.workers.dev/mcp/structure-comparison` | [`align_structure_family`](tools/phylo.md#align_structure_family), [`align_structures`](tools/phylo.md#align_structures), [`compare_interfaces`](tools/analyze.md#compare_interfaces), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`place_sites_on_structure`](tools/analyze.md#place_sites_on_structure), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`search_fold_databases`](tools/data.md#search_fold_databases), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `tm-conditions` | `https://cadette.by-pm.workers.dev/mcp/tm-conditions` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`melt_profile`](tools/qpcr.md#melt_profile), [`melting_temperature`](tools/qpcr.md#melting_temperature), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `transformation` | `https://cadette.by-pm.workers.dev/mcp/transformation` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`plan_transformation_selection`](tools/cloning.md#plan_transformation_selection), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `variant-shortlist` | `https://cadette.by-pm.workers.dev/mcp/variant-shortlist` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_workflow`](tools/pipelines.md#run_workflow), [`shortlist_cohort_variants`](tools/variants.md#shortlist_cohort_variants), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
| `vcf` | `https://cadette.by-pm.workers.dev/mcp/vcf` | [`apply_variant_call`](tools/variants.md#apply_variant_call), [`export_run_record`](tools/pipelines.md#export_run_record), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`read_variant_calls`](tools/variants.md#read_variant_calls), [`run_workflow`](tools/pipelines.md#run_workflow), [`triage_variant_confirmation`](tools/variants.md#triage_variant_confirmation), [`validate_workflow`](tools/pipelines.md#validate_workflow), [`variant_call_summary`](tools/variants.md#variant_call_summary), [`variant_consequences`](tools/variants.md#variant_consequences) |
| `workflow` | `https://cadette.by-pm.workers.dev/mcp/workflow` | [`export_run_record`](tools/pipelines.md#export_run_record), [`list_protocols`](tools/workspace.md#list_protocols), [`list_workflow_templates`](tools/pipelines.md#list_workflow_templates), [`read_answer_window`](tools/pipelines.md#read_answer_window), [`run_protocol`](tools/workspace.md#run_protocol), [`run_workflow`](tools/pipelines.md#run_workflow), [`validate_workflow`](tools/pipelines.md#validate_workflow) |
<!-- DOMAINS:END -->

## The server

The `initialize` handshake reports:

<!-- SERVER:START -->
| | |
|---|---|
| Name | `jane-engine` |
| Title | Cadette · Bioinformatics Tools That Proofread AI |
| Version | `4.0.0` |
| Protocol version | `2025-06-18` |
| Capabilities | `tools` (listChanged), `resources` (listChanged) |
| Resource | `ui://jane/result.html` (text/html;profile=mcp-app) |
<!-- SERVER:END -->

The resource is the HTML view that clients supporting
[MCP Apps](https://modelcontextprotocol.io/extensions/apps) open for a result. Each tool points
to it in `_meta.ui.resourceUri`.

## The server's own instructions

The server sends these instructions to every client at `initialize`. They are the shortest
statement of the calling contract, quoted exactly:

<!-- INSTRUCTIONS:START -->
> Golden-validated life-science tools: cloning and assembly simulation, primer and CRISPR guide design, sequence and protein analysis, Sanger traces, variant and copy-number calls, qPCR, flow cytometry, antibodies, population genetics and phylogenetics.
>
> This server holds no project. Name the molecule to act on as `_subject`, by exactly one of: `sequence` (the bases), `accession` (+ `source`; `search_records` finds one), `sample` (a bundled file; `list_samples` lists them) or `file` ({name, text} or {name, base64}). A tool that needs one and is not given it refuses by name rather than guessing.
>
> Pass further files as `_files` (a list of the same references): their records become the library documents a tool's `sequences`/`parts`/`document` arguments name, and `list_library` shows what they held. A published single-cell study goes here as {accession, source: "geo" or "cellxgene"}; `find_single_cell_data` lists them. A file holding several records sent as `_subject` is refused with the list, so you choose one by `record_index`.
>
> Results carry `structuredContent` matching each tool's `outputSchema`. Numbers come from the engine; none are estimated here.
>
> Outputs and inputs are typed by a shared carrier vocabulary (25 carriers: a tree, an alignment, a variant set, a structure, residue sites, and so on), declared on each parameter as `x-port-type` with the carrier's shape and defining format beside it. A carrier may be wired wherever the carrier it refines is accepted, never the reverse: an alignment reaches a `sequence` parameter, a bare sequence never reaches an `alignment` one. `plan_next_tools` walks that graph: give it the tool you have just run and it names what can take its outputs, on which parameter, with each carrier's contract.
>
> Each tool description here is its opening sentences; `describe_tools` returns the full text for the tools you name.
>
> Every answer ends with a `receipt`. Keep it with the call: when the person wants a record of the work, `export_run_record` takes the calls and their receipts, runs them again and returns a notebook or a log that says which answers reproduced.
>
> Figures (plasmid maps, gels, trees, chromatograms, alignment blocks, and every profile, curve, histogram and heatmap a tool declares) arrive as PNG images beside the JSON, drawn by the engine: refer to them rather than redrawing or re-describing the data. In a client that supports MCP Apps the whole result also opens as an interactive view in the chat.
<!-- INSTRUCTIONS:END -->

## A raw session with curl

```bash
curl -sS -X POST https://cadette.by-pm.workers.dev/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"find_restriction_sites","arguments":{"_subject":{"sequence":"GGATCCAAAA"},"enzymes":["BamHI"]}}}'
```

The `data:` line of the reply carries the result:

```json
{
  "content": [
    { "type": "text", "text": "[{\"top\":1,\"bot\":5,\"kind\":\"5'\",\"overhangSeq\":\"GATC\",\"enzyme\":\"BamHI\",\"wraps\":false}]" },
    { "type": "text", "text": "1 cut from 1 of the 1 enzymes asked for; BamHI cuts exactly once.\n\nWhat would undermine this:\n…" }
  ],
  "structuredContent": {
    "sites": [{ "top": 1, "bot": 5, "kind": "5'", "overhangSeq": "GATC", "enzyme": "BamHI", "wraps": false }]
  }
}
```

`tools/list` returns <!-- TOTAL:START -->493<!-- TOTAL:END --> tools, each with an `inputSchema`,
`annotations` and `_meta`, and all but five with an `outputSchema`: the three workflow tools,
`read_answer_window` and `describe_tools`, whose output shape depends on what they are asked to run
or read. `resources/list` returns the result view. The server
has no prompts or resource templates.

### How many tools, and which number answers which question

Every figure here is read off the live server when this page is generated, so a number written
anywhere else is either one of these or out of date.

| Figure | Now | What it counts | Use it when |
|---|---|---|---|
| **Listed** | <!-- TOTAL:START -->493<!-- TOTAL:END --> | everything `tools/list` returns on the full endpoint | you are saying what a client will hold after connecting. A reader can check it with one call, which no other figure here allows |
| **Scientific** | <!-- SCIENTIFIC:START -->481<!-- SCIENTIFIC:END --> | the listed tools minus the <!-- WORKSPACE:START -->11<!-- WORKSPACE:END --> workspace tools — the record, library, workflow and introspection plumbing that answers no scientific question | you are describing what the engine can work out, or pairing the number with a claim about science |
| **Validated** | <!-- VALIDATED:START -->427<!-- VALIDATED:END --> | the scientific tools that declare, in their contract, the reference implementation they are graded against | you are saying "validated". The remainder are database lookups, figures and export tools, which no oracle grades |
| **Domains** | <!-- DOMAINCOUNT:START -->74<!-- DOMAINCOUNT:END --> | the domain endpoints the server's own card names | you are counting fields rather than tools |

The three tool figures move every time the engine ships, and they do not move together. Any number
in outside material should be re-read from the server on the day it goes out, and a number kept in a
dated measurement row should carry its date, because a stale figure reads as a different definition.

## Naming the molecule: `_subject`

Every tool that acts on a record takes `_subject`, and it names **exactly one** of these:

| Field | Give | Example |
|---|---|---|
| `sequence` | the bases or residues, with optional `name`, `circular` (topology) and `features` | `{"sequence": "AATTCTTAGGATCCG", "circular": true}` |
| `accession` + `source` | an archive accession. `source` is one of <!-- SOURCES:START -->`ncbi` · `refseq-gene` · `ncbi-protein` · `ena` · `uniprot` · `igem` · `addgene` · `dbfetch` · `geo` · `cellxgene`<!-- SOURCES:END -->. `db` and `format` apply only to `dbfetch`. An NCBI accession may carry a window: `NC_005816 REGION: 5000..7000` | `{"accession": "U49845", "source": "ncbi"}` |
| `sample` | a bundled real data file, by the `id` that `list_samples` returns | `{"sample": "data/DnaChisel/tests/data/10_emma_genbanks/p8_Linker1.gb"}` |
| `file` | your own file, as `{name, text}` or `{name, base64}`. The format is read from the content and the name | `{"file": {"name": "clone.gb", "text": "LOCUS …"}}` |

`record_index` (0-based) picks one record from a file or accession that holds several. Without
it, a multi-record subject is refused, and the refusal lists the records so you can choose.

The result echoes what it acted on in a `resolved:` text block. For example, from `design_primers`
on the sample above:

```text
resolved: {"subject":{"id":"sample:data/DnaChisel/tests/data/10_emma_genbanks/p8_Linker1.gb","name":"p8_Linker1","length":1864,"circular":false,"features":11,"unit":"bp","from":"the bundled sample data/DnaChisel/tests/data/10_emma_genbanks/p8_Linker1.gb"}}
```

**Not every tool takes `_subject`.** A tool whose input is not a record takes the molecule as its
own named argument instead, and giving `_subject` alone is not enough: `melting_temperature`
takes `oligo`, `protein_properties` takes `protein`, `relative_expression` takes `ct_table`, and the
`lookup_*` and `search_*` tools take `query` with a `source`. The refusal names the properties the
tool does take, so one wrong call tells you the right shape.

To find a subject:

- `search_records` searches NCBI, ENA, UniProtKB and iGEM by free text and returns accessions.
- `list_samples` lists the bundled files. Filter with `query` and `kind`.

## More records: `_files`

`_files` is a list of references shaped like `_subject`. The records in them become the library
that `sequences`, `parts` and `document` arguments name, the way a multi-part assembly names its
fragments. A trace or an alignment is found by its file name. `list_library` shows what the files
held.

**This is how the project-shaped tools are reached without a project**, and their refusals do not
say so. Give each reference a `name`, then name it in the argument that wants it:

```json
{"_files": [{"file": {"name": "design.gb", "text": "LOCUS …"}},
            {"sequence": "ATGAGT…", "name": "result"}],
 "design": "design.gb", "result": "result"}
```

A chromatogram is passed the same way and named in `document`:
`{"_files": [{"file": {"name": "read_F.ab1", "base64": "…"}}], "document": "read_F.ab1"}`. Every
Sanger tool — base calling, mixed bases, trimming, consensus, indel detection, the trace figure —
runs on that, although a call without `document` refuses with *no project is open, so there is
nothing to read a trace from*. Read that message as "no file was named".

**One call carries at most 4 MB** (4,194,304 bytes, and base64 adds a third to a binary file). A larger
file is refused with HTTP 413: send a public record by `accession`, a subset, or open the file in the
[browser workbench](https://cadette.by-pm.workers.dev), which reads larger files.

## What a result contains

A successful `tools/call` returns:

| Part | What it is |
|---|---|
| `structuredContent` | the answer as JSON, matching the tool's `outputSchema`. This is the part to compute from. <!-- XUNIT:START -->67<!-- XUNIT:END --> of the <!-- XUNIT_TOTAL:START -->493<!-- XUNIT_TOTAL:END --> tools name the unit of an output field in `x-unit` (`°C`, `bp`, `nM`, …); for the rest the unit is the one in [Coordinates, units and the conventions behind them](#coordinates-units-and-the-conventions-behind-them) or the default of the input that chose it |
| `content[0]` | the full engine result as JSON text. It is often richer than `structuredContent`: `design_primers`, for example, adds each primer's footprint, coordinates and GC, and the product sequence |
| `content` `resolved:` block | the subject the tool acted on, and where it came from |
| `content` explanation block | the conclusion in a sentence; **What would undermine this**, the caveats this particular run earned; **How it was derived**, the method and its citation; then the readouts as `name: value` |
| image blocks | figures (plasmid maps, gels, trees, chromatograms, alignments, curves, histograms, heatmaps) as PNG, drawn by the engine, for tools that declare them |

The explanation is generated from the run, not fixed text. For `design_primers` it began:

```text
A 1864 bp product from a 17 / 14 nt pair melting at 59.5 / 59.8 °C, annealing at 58.6 °C on the Taq program.

What would undermine this:
- Both primers sit on the template's own ends, so this amplifies the WHOLE open record (1864 bp) rather than a part of it …
- No buffer was stated, so every temperature here is in the nearest-neighbour defaults rather than in your mix. … Set `conditions` to design in the reaction you will run.
```

## Working on part of a record

There is no tool that cuts a feature out of a record, and `find_tools` does not point at one,
because the extraction happens in the argument rather than in a step of its own. Two ways in:

- <!-- FEATURESCOPED:START -->10<!-- FEATURESCOPED:END --> tools take a `feature` argument and scope
  themselves to it: <!-- FEATURELIST:START -->`blast_project_sequences` · `blast_search` · `check_manufacturability` · `codon_usage_analysis` · `codon_usage_distance` · `design_expression_variants` · `design_gene_fragment_order` · `discover_annotation_contradictions` · `place_peptides_on_record` · `translate_sequence`<!-- FEATURELIST:END -->.
- Every other tool acts on the whole subject. To work on a region, run `auto_annotate` (or
  `find_genes`), take the feature's `start` and `end`, and pass that span as the `sequence` of
  `_subject`. The end is inclusive, so the span is `seq[start:end + 1]`, and a feature with
  `forward: false` needs reverse-complementing before it is translated.

Worked through on pUC19: `auto_annotate` reports Ampicillin at 1625–2485 on the reverse strand;
that span, designed on with `design_primers`, gives a 21 nt pair at 54.9 / 55.2 °C, and
`pcr_amplify` on the whole plasmid with that pair returns one 861 bp product at an annealing
temperature of 57 °C — the gene, not the plasmid. `design_primers` itself takes no region argument,
so handing it the whole record amplifies the whole record.

## Coordinates, units and the conventions behind them

Two numbers can be right and still disagree, and nothing in a schema says which convention produced
one. Everything in this section was established by **calling the tool on an input whose answer is
known by construction** — a 16 bp sequence with one BamHI site at a counted position, a built ORF of
known length, a 51 bp fragment — and comparing what came back. None of it was read off a schema or a
description; where the two differ, what the server does is what is written here.

### Coordinates

| Reported by | Base | End | Strand |
|---|---|---|---|
| features (`auto_annotate`, `find_genes`), ORFs (`find_orfs`), guides (`crispr_design_guides`), primer footprints | **0-based** | **inclusive**: `end - start + 1` bases | always the **forward** strand, whichever strand the thing is on; a separate `forward` flag says which. A reverse feature's own sequence is the reverse complement of `seq[start:end+1]` |
| fragments (`digest_fragments`) | **0-based** | **exclusive**: `end - start` bases | top strand. A fragment crossing the origin of a circular record has `end` **less than** `start`, with `wraps: true` |
| cut sites (`find_restriction_sites`) | **0-based** | `top` and `bot` are the positions the two strands are cut at, counted as the number of bases before the cut | an `overhangSeq` of `bot - top` bases and `kind` of `5'` or `3'` |
| alignments (`align_pair`, `align_sequences` summaries, `spans`) | **1-based** | **inclusive** | n/a |
| `primer_check` | `foot_start` is **0-based**; the sentence in the same result says "position 1" for the same site, because prose is written for a bench reader | | `strand` is `1` or `-1` |

Worked examples, each one a real exchange:

```text
AAAAAGGATCCAAAAA with BamHI → {"top": 6, "bot": 10, "overhangSeq": "GATC", "kind": "5'"}
```

The site begins at index 5 and BamHI cuts `G^GATCC`, so six bases sit before the cut on the top
strand and ten before it on the bottom. **Biopython reports 7 for the same cut**, because
`Bio.Restriction` counts from 1; subtract one to compare.

```text
GGG ATG AAAAAAAAAAAAAAAAAAAAAAAAAAA TAA GGG → {"start": 3, "end": 35, "length": 33}
```

The `A` of the start codon is index 3 and the last base of the stop codon is index 35: 33 bases, so
`end` is inclusive.

```text
pUC19 cut with EcoRI and HindIII → {"start": 396, "end": 447, "top_seq": 51 bases}
                                   {"start": 447, "end": 396, "wraps": true, "top_seq": 2635 bases}
```

`447 - 396` is 51, so a fragment's `end` is exclusive — the one place in the catalogue where it is.
The second fragment runs the other way round the circle, which is what `end < start` means.

### Units

| Reported by | Unit | Watch for |
|---|---|---|
| `gc_content` | a **fraction**: `{"gc": 0.5}` | `record_composition` reports the same quantity as `gcPercent: 50`. Both are correct; they are not interchangeable |
| `convert_mass_moles` | `amount` is in the unit of `amount_unit`, which **defaults to `pmol`**, and `mass` in that of `mass_unit`, which defaults to `ng` | the result does not echo either unit, so a caller that leaves them unset and reads `amount` as moles is out by 10¹² |
| `melting_temperature`, every `*_temperature` argument | °C | — |
| `quantify_dpcr` | `lambda` is copies per partition, `copiesPerUl` copies per µl of the analysed volume | — |
| `protein_properties` | `mw` in Da, `pI` dimensionless | — |

### The handoffs are tested

`scripts/handoffs.py` runs thirteen of these workflows against the live server on every scheduled
run and asserts what a scientist would check: that a digest's fragments add up to the plasmid, that
a coding feature cut out at its own coordinates translates to the protein it is named for, that
every guide's spacer really sits where the guide says. Four checks are expected to fail today —
each recorded in the file with the reason and the fix — and the script exits non-zero if one of
them starts passing, so a fix is reported as loudly as a regression. The worst of the four is worth
knowing before you chain anything: a fragment length computed as `end - start` is negative for the
fragment that crosses the origin, and `draw_gel` accepts it and silently draws one band fewer.

### Checking one of these yourself

Pick a tool, give it an input whose answer you can count, and compare. The sequence above is the
whole method:

```bash
curl -sS -X POST https://cadette.by-pm.workers.dev/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"find_restriction_sites",
       "arguments":{"_subject":{"sequence":"AAAAAGGATCCAAAAA"},"enzymes":["BamHI"]}}}'
```

## Errors and refusals

There are three kinds, and only the first is a JSON-RPC error:

| Kind | Looks like | Real example |
|---|---|---|
| Unknown tool | JSON-RPC `error`, code `-32602` | `{"error":{"code":-32602,"message":"Tool nope not found"}}` |
| Arguments that break the schema | result with `isError: true`, text starting `Input validation error:` | `Input validation error: Invalid arguments for tool design_primers: invalid arguments: data/target_tm must be number` |
| The engine declines | result with `isError: true`, text starting `the engine declined this request:` and naming what is missing | `the engine declined this request: no record is open — open a sequence in the editor, or wire a record into this step's \`_subject\`` |

A refusal is a real answer. It names the missing or contradictory input rather than returning an
empty list that reads as "nothing found". Over MCP, "no record is open" means `_subject` was not
given.

One gap in the validation errors: a value outside an **enumerated** set is refused with
`data/source must be equal to one of the allowed values` and no list of them, where a misspelled
property name is refused with the properties the tool does take. The values are in the tool's own
input schema, so read them from `tools/list`, from `find_tools` on that tool's name, or from its
entry in [tools/](tools/README.md), rather than guessing a second time. The spelling is exact:
`lookup_gene` takes `ncbi-gene`, not `ncbi_gene`.

## Tool metadata

Every tool carries standard MCP `annotations` and Cadette's own `_meta`. The reference shows both on
each entry.

| Key | Meaning |
|---|---|
| `annotations.title` | display name |
| `annotations.readOnlyHint` | `true`: reads or lists only |
| `annotations.destructiveHint` | `false` wherever it is set: no tool deletes anything, because the server holds nothing |
| `annotations.openWorldHint` | `true`: the tool reaches an outside service (an archive, a literature index) |
| `_meta["bio.jane/capability"]` | the engine area (`amplify`, `cloning`, `sequencing`, `design`, `record`, `analyze`, `workspace`) |
| `_meta["bio.jane/category"]` | the kind of step: `read` (answers about what it is given), `design`, `build` (makes a new construct) or `export` |
| `_meta["bio.jane/async"]` | `true`: the tool runs long (seconds to minutes). Allow a generous client timeout |
| `_meta["bio.jane/deliverable"]` | the tool assembles a complete package (a knockout design, an expression set) |
| `_meta["bio.jane/contract"].question` | the scientific question the tool answers |
| `….assumptions` / `….limits` | what the answer takes for granted, and what it deliberately does not do (and which tool does) |
| `….validatedBy` | the golden suites that check the engine against the field's reference implementation |
| `….network` | `local` (computed on the engine) or `remote-service` (queries an outside archive or service) |
| `….randomness` | `none`, or `seeded`: give the tool's seed argument to reproduce a run exactly |
| `….writes` | `true`: the result includes new records (a product, an assembled construct) a later step can take |
| `….noScientificClaim` / `….noReading` | the tool computes nothing (a lister or a reader), or which rows of its output carry no reading of their own |
| `_meta.ui.resourceUri` | the MCP Apps view for the result |

## Full descriptions: `describe_tools`

To keep `tools/list` small, each listed description is only its opening sentences.
`describe_tools` returns the full text: what the tool computes, its models and options, and what
it refuses.

```json
{ "name": "describe_tools", "arguments": { "names": ["design_primers"] } }
```

```json
{ "tools": [{ "name": "design_primers", "description": "Design a forward + reverse primer pair to amplify the subject (pydna `primer_design`), with Tm, Ta and suggested Taq/Phusion cycling programs. Emits both primers so a downstream pcr_amplify runs on them — the design→PCR→gel loop." }], "unknown": [] }
```

Names it does not know come back in `unknown`. The tool reference prints every tool's full description.

## Long answers: `read_answer_window`

An answer larger than the size budget comes back cut, with a notice naming the field that was
cut. `read_answer_window` takes the same tool, the same `arguments`, that `field`, and an
`offset` and `limit`, and returns that window of the answer. The answer is derived again, so the
window comes from the same result.

## Workflows: one call, many tools

| Tool | Does |
|---|---|
| `list_workflow_templates` | lists the built-in starter workflows. Pass an `id` to get its graph |
| `validate_workflow` | reports what would stop a graph from running (an unknown tool, a wire into a missing port, a cycle), naming the node and the port, without running anything |
| `run_workflow` | runs a graph and returns per-node status, outputs and errors in topological order |

A graph is nodes naming tools and wires carrying one node's output into another's input, plus
two things a single call cannot express: `$whenExpression` (run this node only if …) and
`scatter` (run it once per element of a list and gather the outputs). Start from a template:
`list_workflow_templates` with an `id` returns a graph ready for `run_workflow`.

## Typed wiring: what may feed what

A tree, an alignment, a variant set and a guide set are different things, and Cadette types them so that one
is never quietly passed as another. <!-- TYPED:START -->197<!-- TYPED:END --> tools declare an `x-port-type` on
the arguments or outputs that carry one of these. Two tools use it:

- **`validate_workflow`** checks a graph before anything runs. Wiring the restriction sites of one step into
  `draw_tree` comes back refused, naming both ends:

  ```json
  { "ok": false, "issues": [{ "level": "error", "edgeId": "e",
      "message": "type mismatch: sites ↛ tree (a.sites → b.newick)" }] }
  ```

  Wiring `build_tree`'s `newick` there instead returns `{ "ok": true, "issues": [] }`. A port that does not
  exist is named the same way: `"draw_tree" has no input slot "nope"`.
- **`plan_next_tools`** answers "what can I do with this?". Give it `{"after": "align_sequences"}` and it lists
  the tools that accept one of that tool's outputs, on which argument, with each one's question and limits.
  Add `target_type` (for example `"tree"`) to ask for the shortest chains that reach it.

A more specific type may go where a more general one is accepted, never the reverse: an alignment can feed a
`sequence` argument, a bare sequence cannot feed an `alignment` one.

## Receipts, and a record a colleague can re-run

Every answer ends with a receipt, in the text and in `structuredContent.receipt`:

```text
receipt: 3.0.0+c47d4b8/2026-12-25T17:17:17Z/bad130cef38d8e8c/15d7bae2da208c7c
```

It names the engine version, the time, a hash of the input and a hash of the answer. It detects a
difference; it is not a signature.

The server keeps no history, so the caller keeps each call with its receipt. `export_run_record` takes them as
`runs` (`tool`, `arguments`, `receipt` and an optional `note`), runs each one again, and returns a Jupyter
notebook or a Markdown log that marks every call reproduced, changed or refused. A call that asks an outside
service is listed without its answer. The call above comes back as:

```json
{ "tool": "find_restriction_sites", "status": "reproduced",
  "statement": "The same arguments gave an identical answer." }
```
