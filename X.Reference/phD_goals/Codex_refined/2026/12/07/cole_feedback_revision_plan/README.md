---
title: Dr. Cole feedback — complete revision plan
status: implemented_in_draft
created_date: 2026-12-07
work_dates: [2026-12-07]
owner: proposal writer for manuscript; notes for writing guidance
---

# Dr. Cole feedback: diagnosis and implementation plan

The draft names the right broad activities but leaves too many choices unspecified
for a reader to judge the study. The central repair is a conventional 1D formulation
with explicit closure choices and one fully specified comparison. Opening structure,
terminology, repeated explanations and excessive appendices then need revision around
that argument. The author subsequently authorized full implementation. All 55 feedback items
are now addressed in the revised manuscript or persistent guidance; see the
[current item-by-item dispositions](IMPLEMENTATION.md) and [nine-question review](NINE_QUESTION_REVIEW.md).
The proposed CFD/experimental studies remain future work, not completed evidence.

The [complete request register](REQUEST_REGISTER.md) and [structured inventory](REQUESTS.json)
preserve every substantive feedback paragraph/example, original line/page locator,
current manuscript source anchor, task and disposition. The original feedback note
remains unchanged. The professor’s opening and appendix directions are direct;
he identifies the nine wording-category examples as ChatGPT-assisted suggestions.
Their technical examples require source/physics review rather than adoption as facts.
The exact reviewed PDF/commit was not supplied. Current mapping is to the proposal
revision recorded in `REQUESTS.json`; quoted page numbers must not be assumed to
match the current PDF. A changed quotation is not proof that the underlying issue
has been fixed.

## Received-draft diagnosis — before implementation

The abstract and opening still lead with test-loop operation. The methods already
contain 1D mass, momentum and energy equations, enthalpy transport, a conventional /
exterior / internal-exchange comparison, and developed/entry/F6 hydraulic alternatives.
These are useful foundations to reorganize, not missing equations to recreate.
However, the internal film baseline is still an unnamed `Nu_0`; numeric fit bounds
are explicitly deferred; flow inertia is left as a future formulation choice; and
acceptance tolerances and runtime requirements lack a first concrete specification.
The pressure alternatives distinguish apparent development from pure loss in some
places, while nearby prose still uses “pressure demand” broadly. The resistance
handoff and mass-flux/enthalpy explanation need physical clarification.

The current source compiles the property appendix and continuum-to-network appendix;
the simulation-case appendix is already withheld. A reduction of appendix length
therefore requires a content/owner disposition and reference repair, not uncommenting
or indiscriminately deleting material. Some earlier fixes already improved reader
flow and preserved planned-campaign status, but the present feedback remains
substantive. No scientific run or new validation is implied by this diagnosis.

## Persistent writing guidance delivered with this plan

The canonical rule set is the Trident writing skill’s
`references/engineering-writing.md`. Both writing and manuscript skill entry points
require it for engineering drafting/material revision. Notes and proposal agent
instructions and the outer Trident instructions route to it. The writing guide
makes it discoverable by task. This is one maintained source of general rules;
proposal-specific scientific choices stay in the proposal/model owners.

The rules cover the nine review questions, objective-first argument, conventional
formulation and closure assumptions, concrete provisional decisions, comparable
quantities, technical precision, functional collaborator descriptions, and purposeful
appendices. They preserve citations, credit, uncertainty, owner scope and existing
execution holds. They do not turn a proposed example into a universal law or require
all reports to adopt this proposal’s reactor opening.

## Proposed revised reading order

Retain the four-chapter architecture while changing emphasis and sequence internally:

1. **Purpose and contribution:** MSR prediction for real-time feedback/control
   optimization support; natural-circulation relevance; represented thermal-hydraulic
   phenomena; ACU/VCU study setting; need for 1D speed and closure accuracy; specific
   research question and planned contribution. Do not add a reactor-validation or
   autonomous-control dissertation objective.
2. **Experimental basis and preparation:** what each facility/protocol can provide;
   local versus bulk observations; master’s CFD reduction as preparation; exact CFD
   reference requirements and present availability. Keep future paired tests distinct
   from earlier VCU observations and inherited TAMU evidence.
3. **Research methods:** conventional 1D balances, assumptions and lost information;
   closure inventory and applicability; one end-to-end study specification; matched
   CFD reductions; observation/resistance definitions; parameter estimation and
   separate-condition testing; transient formulation, numerical/reference uncertainty
   and error/runtime criteria. Explain supporting methods where they serve that study.
4. **Execution and deliverables:** first comparison, branching next actions, dependency-
   based work sequence, schedule and fallback decisions; replay then conditional live
   demonstration; precise expected products and their operating decisions.

Keep only indispensable appendix material. Place short equations/property assumptions
that change a closure choice in the methods beside that choice. Retain stable topic
labels or repair every incoming reference when moving paragraphs.

## Work packages and completion tests

The request register assigns each source request to one primary work package;
related packages below can share its implementation. W00 is the delivered instruction work. W01–W16 are now implemented as manuscript
and research-specification changes; the table preserves their scope/dependencies
and acceptance checks. Scientific execution remains proposed and separately owned.

| Task | Scope and concrete output | Dependencies / completion test |
|---|---|---|
| W00 — Persistent engineering-writing rules | Canonical style reference; required routes from both skills and agent instructions; exact source intake and current plan. | Complete only when source bytes, routes, skill validation, publication and local skill availability are checked. These checks establish delivery, not writing quality. |
| W01 — Repair motivation | Rewrite abstract/opening and apparatus/secondary-circuit discussion; remove color narration/repeated buoyancy definition. Explain represented phenomena and scope. | Draft local structure now; final abstract after W03–W11. Reader reaches closure question through MSR objective and natural circulation without a new control scope. Verify existing literature supports reactor/facility relationship. |
| W02 — Put conventional formulation first | Reorder existing governing equations; create symbol crosswalk with SAM theory; identify states/inputs/outputs, averaging and lost information. Route each unresolved term to a closure. | Read original governing definitions; reconcile signs, units and assumptions before any notation edit. No duplicated contradictory equation sets; every studied closure has a balance term. |
| W03 — Name closure baselines | Closure applicability table: region/term, named correlation/source, equations/variables, geometry, flow/development and thermal BCs, suspected violation, alternative and discriminating quantity. | W02 plus verified original sources/current case. Include heat exchange, distributed/entry/local momentum and cooler/exterior paths actually studied. No unnamed `Nu_0` anchoring first test; do not assume a fully developed uniform-heat-flux law fits a developing heated wall. |
| W04 — Specify first complete comparison | One study card: facility/reference status, actual geometry/materials/BCs, first heater/cooler perturbation, primary output, conventional model and one alternative, fitted group and numeric bounds with basis. Use current baseline/exterior/internal alternatives as candidates, not three mandatory simultaneous fits. | W03, W05, W08 supply the initial card; W06 supplies its final acceptance criteria. Writer can prepare card; responsible research decisions must resolve values before card is “ready.” Give provisional choices with revision evidence; no plausible invented bounds. |
| W05 — Define CFD cases and withheld assessment | Case-role matrix with exact available/development/reserved conditions, source inputs, prior use, regional wall heat, mass/enthalpy flux, wall/bulk/probe temperature, momentum terms, turbulence/mesh/time uncertainty. State expected CFD method and sensitivity. | Read case sources before selection; no new execution. Complete when named first reference and withheld condition have documented admissibility or a precise missing-input decision. Previously fitted Salt2–4 cannot become blind tests by relabeling. |
| W06 — Fix acceptance and uncertainty criteria | Numeric primary-output tolerance and error statistic, common sampling/horizon, reference uncertainty comparison, numerical budget/refinement thresholds, sample-count/interval convergence and comparison to local-sensitivity intervals. | W04/W05; technical/operating basis for values. Define retain conventional / retain correction / unresolved, including tradeoff and failure gates. Do not equate fitted improvement with assessment or require improvement below reference resolution. |
| W07 — Review pressure and energy terminology | Term-by-term pressure sign/reference-plane ledger; distinguish head, total pressure difference, developing momentum change and irreversible loss. Correct watts versus heat-transfer claim. | W02; contextual equation audit if meaning changes. Preserve developed/entry alternatives and avoid double counting. No global replacement of pressure-demand tokens. |
| W08 — Repair observation/resistance definitions | Diagram or native equation/table defining local/area/mass-flux enthalpy observations, fiber comparison, cooler outputs; two-temperature resistance path, area/units/layers and equivalent boundary versus film estimate. | Current physical/source definitions. Check dimensional/series-path algebra; define constant-cp temperature equivalence explicitly. Verify actual estimation/forward handoff if description changes its calculation; writing alone does not fix software. |
| W09 — Explain estimation and reconstruction | Descriptive heading; parameter/data grouping; bounded estimation; rerun calibration case with fitted quantities, then freeze and predict separate condition. | W04–W08. State what each step tests, heat budget and observations, and quantities fixed/re-estimated; remove inverse/forward slogan. |
| W10 — Choose transient momentum treatment | Starting formulation with retained/omitted inertia, rationale, characteristic times or available comparison, test/output threshold for adding dynamic momentum; storage and initial states explicit. | W02/W04/W06 and available owner evidence. A provisional justified choice is sufficient for proposal; no claim a future comparison has been run. |
| W11 — Specify horizon and cost target | Numeric physical horizon, update interval/runtime target, machine/problem size, startup/state-estimation inclusion, output availability and runtime measurement procedure. | W04/W06/W10 plus operational-use basis. Distinguish requested target from measured performance, wall time from simulated time; update abstract only after specification. |
| W12 — Explain integration and facility transfer | Function-first protocol/data/interface prose; procedure before coefficient transfer; required code closure capability; recorded replay before conditional live demonstration; concrete operator decision. | W04/W11, documented protocol/credit. Keep code selection open, no autonomous control; retain required collaborator attribution once in suitable location; Dr. Nick Luciano then Dr. Luciano when named. Protocol citation only if verified and citable. |
| W13 — Turn aims repetition into execution | Sequence first comparison → explicit outcomes → next closure/profile/storage/observation test; schedule dependencies and fallback paths; evidence and runtime deliverables. | W03–W12. Every scheduled stage has input, product and completion criterion; first result changes the next action. Preserve 12-month framing without inventing delivery dates. |
| W14 — Shorten appendices safely | Paragraph/equation/table disposition: keep essential, move explanation beside choice, or retain in owner model docs. Correct HITEC source/range, extrapolation rationale, geometry revision and first-cell/floor explanation wherever retained. | W02/W03/W07/W08. Preserve original .tex/history; identify receiving model-document owner, exact destination, source/version/hash and links before removing compilation. Repair all labels, citations and body references; no unreviewed source law or omitted result explanation. |
| W15 — Nine-question whole-document pass | Review abstract, four chapters, retained appendices, captions, tables and headings under all nine questions; contextual candidate hits with before/after dispositions. | Structural/technical decisions W01–W14 first. Resolve each request ID; preserve deliberate/quoted uses and math/identifiers. Review by meaning, not zero keyword count. |
| W16 — Verify and publish integrated revision | Source/comment completeness, source/equation/citation checks appropriate to changes, build in new directory, compiler/log/asset checks, final change summary and task dispositions. | W15 and all required decisions resolved or explicitly reported outstanding. Build after substantive .tex edits; no visual inspection needed for text checks. Separate Git repositories and notes Box publication follow their owners. Do not mark entire feedback implemented while decision requests remain open. |

## Implementation order and handoffs

1. Preserve intake and install guidance (W00); prepare opening/section outline
   (W01) without final abstract claims. Establish conventional model and physical
   definitions (W02, W07, W08).
2. Verify baseline sources/applicability and case-use/reference availability
   (W03, W05). Draft W04’s first-study card with proposed scope, output and bounds.
3. Resolve quantitative error/refinement/uncertainty criteria (W06), starting
   transient formulation (W10) and horizon/runtime target (W11). Finalize W04
   with those values and their basis. W04 has a draft and final stage; W06 uses
   the draft, so this is an iterative specification step, not a circular prerequisite.
4. Rewrite estimation, transfer/integration and work sequence (W09, W12, W13).
   Complete main-text/appendix disposition (W14); finalize opening/abstract (W01)
   against the actual settled method. Each technical question goes to the
   responsible research/author decision, with writer-owned wording thereafter.
5. Perform the nine-question full-source pass (W15), reconcile all 55 request
   dispositions, then validate/build/publish the substantive revision (W16).

Local prose changes do not wait for new simulations, but missing scientific
specifications must remain visible as tasks until resolved. Source-review and
existing-evidence decisions can proceed without compute. Execution-dependent
claims require a separate authorized modeling task and actual evidence; this
plan does not submit those jobs or mark them complete.

## First comparison: required decision packet

Before rewriting the methods as a finished plan, fill one card with these fields:

| Choice to settle | Required basis and output |
|---|---|
| Physical/reference setting | Choose the first admissible existing TAMU/constructed method case or documented facility case; state whether synthetic, numerical or measured. TAMU preparation is not ACU/VCU validation. |
| Geometry, material and BCs | Exact heated length, bore/orientation, heater/wall source allocation, solid path, coolant/ambient inputs, property laws/ranges and initial state from actual source. |
| Conventional relation and alternative | Verified named heat-transfer baseline matching those BCs; explicit developing/buoyancy/profile limitation; one specified correction form and its physical interpretation. Hydraulic study can be a separate card. |
| Parameter bounds | Numerical lower/upper values, dimensionless or physical units, source/physical limits, treatment of nuisance inputs and what evidence changes the range. |
| Development and withheld conditions | Exact case IDs/input changes and full-condition split; source fields and permitted prior use. No time-point split presented as independent condition testing. |
| Judging output | One primary observable/prediction with region, location/time rule, units, error statistic and numerical tolerance; secondary checks and uncertainty rule. |
| Transient/cost specification | Starting momentum/storage model, first change magnitude/duration, physical horizon, output cadence and wall-time target with estimation/init included or excluded. |
| Numerical and decision gates | What to refine and thresholds; reference uncertainty; interval convergence; retain baseline/correction/unresolved rule; next action for each outcome. |

Do not invent numbers to close this table. Prepare a proposed value with engineering
basis where sources permit; identify author/research-owner decisions when they do
not. The task list requires resolving these choices, so a later manuscript cannot
satisfy the feedback merely by writing “will be specified.” No execution is authorized
by this planning packet. New scientific work follows its owning board and authorization.

Existing nominal Salt2–4 have development use in the inherited F6 fit. Check the
actual case-use ledger and protected perturbation restrictions before designating a
reference. If only reused conditions exist, label a comparison exploratory or use a
properly described leave-one-condition-out development assessment; neither creates
an untouched validation set. The Box service also lists a December 4 VCU protocol overview and phase/calibration
PDFs. Their presence was observed, not their scientific contents verified; W05/W12
should check those actual protocols before claiming a current test matrix or a
citable protocol, and must not treat VCU protocol availability as ACU evidence.
The forthcoming paired campaign must retain its actual
reserved tests and future status. ACU processing hold and deferred near-ambient VCU
inference remain in effect; prioritize heated VCU where separately authorized.

## Pattern review procedure

Run the compact audit command documented in [PATTERN_REVIEW.md](PATTERN_REVIEW.md)
against the actual compiled source list. Group candidate hits under the professor’s
nine questions. Read each affected paragraph with its equation/table/caption; identify
whether the issue is structure, repetition, wording, missing support or a research
choice. Record exact source, before text, repair and request IDs. Re-run after
restructuring to catch new locations, not to enforce word bans. Review all retained
text as well: absence of a searched token does not establish compliance.

Special care: changing pressure wording, resistance paths or transported-state
meaning may reveal an implementation error. Separate manuscript correction from
an owner-scoped software/mathematical follow-up. Preserve the original issue and
evidence; do not claim a scientific repair from a prose edit.

## Attribution, appendix and publication decisions

Prior author directions require collaborator roles and honorifics. The proposed
resolution is function-first main narrative with one concise appropriate credit/role
location, preserving genuine diagram/source credits and protocol authorship. Dr. Cole’s
examples do not cancel those author requirements. Do not cite personal plan names as
verified literature or imply the future campaign has delivered records.

Keep a versioned source copy before appendix reduction. Detailed model documentation
must remain with its owning repository, not become an unqualified notes-derived source.
The exact receiving paths are a W14 deliverable: verify them before any transfer;
listing a plausible directory here would not establish ownership. For frozen originals,
prefer linking over moving. Committee text retains enough physical explanation to
judge the chosen comparison, while detailed internal history stays outside it.

This packet is the single maintained task plan in notes. Proposal support stores
operational receipts, source snapshots and links; it does not maintain another editable
task list. GitHub and Box delivery must be recorded separately. The pulled December 4 owner
workflow supersedes the old export setup: the Mac must pull into its clean live
Box worktree; a remote agent must not export over it. A TACC push alone leaves
Mac/Box delivery pending. The original intake delivered instruction/navigation updates; the later full
implementation also revised the manuscript. The proposal owns those edits: its .tex and current PDF are revised under the subsequent full-implementation
authorization, with the final source revision recorded in `REQUESTS.json`.
