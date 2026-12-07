---
title: PhD goals discussion sources
status: proposed
last_updated: 2026-10-20
tags: [project/trident, doc/index, domain/experiments, facility/shared]
---

# PhD goals discussion sources

Tags: #project/trident #doc/index #domain/experiments #facility/shared

Owner: trident_modeling_initiative; discussion task DOC-034.
User supplied this folder on 2026-10-20. Raw notes retain their original wording.
They describe questions and possible directions, not approved objective changes,
verified literature conclusions, experimental evidence or execution assignments.
Repository entry points: ../../AGENTS.md and ../../START_HERE.md.

| Raw source | Purpose |
|---|---|
| [Clarno notes](Raw_notes/14-oct_clarno_proposal_ideas.md) | Steady-first emphasis, input/output uncertainty, model interface, proof of concept and CFD boundary communication. |
| [Moser abstract notes](Raw_notes/14_Oct-moser_abstract.md) | MSR motivation, decision-relevant outputs, reduction driven by required information, impact and feasibility. |
| [Literature-review ideas](Raw_notes/20_Oct_lit_rev_ideas.md) | UQ in ROMs, inverse formulation, MSR heat balance and open application questions; linked NEMO paper. |
| [Tim Head notes](Raw_notes/Tim_head.md) | Operator questions: temperature extrema, limits, freeze protection, pressure/level effects, changes and future automation. Facility applicability requires clarification. |
| [Rough timeline](Raw_notes/rough_timeline_proposal.md) | Proposed sequence from proposal through steady, transient and operations work; dates/dependencies require discussion. |

`intake_manifest.json` records source bytes and SHA-256 at intake. Filenames
mention October14/20; Tim Head note date is unstated. Timeline states November13
for the proposal but does not explicitly assign years to later milestones.

`Codex_refined/` now indexes the author-approved synthesis below. The initial workflow was to discuss intent,
then candidate goals, then repository incorporation, then literature-review
requests. Existing approved contribution remains
[DOC-029](../../reports/proposal/2026/10/14/2026-10-14_DOC-029_rom_framework/AUTHOR_DIRECTIONS.md).

The note's NEMO reference is [Real-time inverse solutions via neural matrix
operators](https://arxiv.org/abs/2608.24833), Pham, O'Leary-Roseberry, Ghattas and
Willcox. Identity and abstract checked 2026-10-20; detailed suitability for this
project is not established. The MSRE discrepancy percentage, CHF relevance and
pressure/circulation mechanisms are research questions to verify.

## Approved October20 incorporation

The notes remain original discussion sources. The subsequent author message
approves scope changes recorded in [DOC-034 directions](../../reports/proposal/2026/10/20/2026-10-20_DOC-034_goal_integration/AUTHOR_DIRECTIONS.md)
and the maintained [research roadmap](../../docs/project/RESEARCH_ROADMAP.md).
[Refined index](Codex_refined/README.md) routes to these owners rather than
maintaining a second copy of the goals. Exact numeric criteria and theory/method
choices are still open; scope approval does not verify all claims in raw notes.

## December 7, 2026: Cole proposal feedback

- [Preserved feedback](Feedback_historic/'26_dec_7_cole_Proposal_feedback.md): professor’s structural/technical requests and wording examples; original bytes retained.
- [Complete request register and revision plan](Codex_refined/2026/12/07/cole_feedback_revision_plan/README.md): 55 traceable requests, 17 work packages, current proposal anchors and acceptance tests; all 55 items now addressed in the revised manuscript/specification; proposed studies are not completed research.
- [Required engineering-writing guidance](../../.agents/skills/trident-writing/references/engineering-writing.md): author-adopted general rules; writing/manuscript skills and agent instructions route here.
