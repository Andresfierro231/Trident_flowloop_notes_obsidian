## Current single working tree — December 4, 2026

Explicit author direction supersedes the November 3/6 split-copy setup.
On this Mac the only editable notes tree is the real Box folder:
`/Users/andres/Library/CloudStorage/Box-Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes`.
Git metadata stays outside Box at `/Users/andres/.local/share/trident-notes/git`;
the worktree's `.git` file points there. Run ordinary Git commands and
`tools/git_session.py` from the Box folder. Pulls update those actual files.
Do not recreate the retired Projects notes checkout or publish an old local copy.
Box Drive uploads saved regular files; Git commits/pushes are separate checkpoints.
Keep this folder available offline. Box does not synchronize hidden configuration,
Git metadata or symlink targets; restore machine configuration from Git/backups.
Do not run Git writers concurrently or edit the same notes from multiple machines.
Never automatically stash, reset, force-push or overwrite unsaved author edits.

On other machines, keep their independent Git clones and pull before editing.
After their pushes, this Mac must pull while its Box worktree is clean; a remote
push alone does not update Box. There is no unattended bidirectional copier or
scheduled automatic Git pull. Remote agents must not export over this live Git
worktree. Report GitHub and Box service verification separately.
Preserve historical receipts; they describe earlier destinations and revisions.
See `GIT_WORKFLOW.md` and the December 4 migration handoff for recovery evidence.


# Where things live

- Current machine maps: `agents/MAC.md` and `agents/TACC.md`. TACC owner paths were verified on November 3 by OPS-008; historical archive locators below retain their snapshot role. The root PROJECT_MAP.md supplies geometry/material/sensor routes.

- Use [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/00_navigation/LITERATURE_RESOURCES.md|literature resources]] for scientific context, [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/01_sources/HPC_REPORT_MAP.md|HPC report map]] for implementation/research evidence, and [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/02_synthesis/WORKING_UNDERSTANDING.md|working understanding]] for the cross-source interpretation.
- Local paths below are verified locations; historical HPC roots come from the saved backup manifest and must be confirmed by the receiving HPC researcher.

| Material | Where / exact owner | Role and authority |
|---|---|---|
| Current editable literature reviews | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/lit_rev_codex/PhD_internal_litRev/README.md\|PhD_internal_litRev]] | Current LaTeX A/B, source registry, dossiers and canonical 62-question JSON |
| Literature parent folder | lit_rev_codex — `MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/lit_rev_codex/` (folder) | Container for current checkout, frozen releases and X.Reference/acquisition packages |
| Frozen final review delivery | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/lit_rev_codex/final_2026-10-21/README.md\|final_2026-10-21]] | Issued snapshot; does not replace later editable LaTeX |
| Reference/acquisition context | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/lit_rev_codex/reference_2026-10-21/START_HERE.md\|reference_2026-10-21]] | Historical source intake/dossiers/PDF locations; current registry controls source identities |
| Canonical editable proposal | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Andres_Fierro_Dissertation_Proposal/main.tex\|proposal]] | Single manuscript authoring owner; shared through Git |
| Archived proposal packages | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/03_proposal/2026-11-02/README.md\|dated writing package]] | November 3 package applied; dated source trees frozen |
| Obsidian research record | notes root — `MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/` (folder) | Existing subject notes and photo embeds; preserved in place |
| This organizational layer | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/README.md\|X.Chat home]] | Navigation, synthesis, decisions and exchange records |
| HPC saved project | TRIDENT_Modeling_Archives — `MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/` (folder) | October 13/20 saves and newer October 23 checkpoint, completed October 26 per its receipt |
| Latest inspected checkpoint | [[MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/2026-10-23_OPS-002_results_backup_20261023T192726Z/README.md\|checkpoint]] | Saved working/source/report state, not a live checkout |
| Code history at checkpoint | [[MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/2026-10-23_OPS-002_results_backup_20261023T192726Z/git/repository_10.bundle\|repository_10.bundle]] | `andrew_WorkSpace`, HEAD `a9dd025ae1c4ce95cfb554da65d749dbe4402bd7`; uncommitted state is captured separately |
| Saved working documents | [[MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/2026-10-23_OPS-002_results_backup_20261023T192726Z/andrew_workspace/working.tar.zst\|working.tar.zst]] | Theory, decisions, project/collaboration contracts; use archive-member paths in the catalog |
| Saved reports | [[MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/2026-10-23_OPS-002_results_backup_20261023T192726Z/andrew_workspace/reports.tar.zst\|reports.tar.zst]] | 791 Markdown records cataloged; report count is not experiment count or proof of scientific review |
| Source/result storage manifest | [[MainVault/Box/VCU ACU Shared Research/TRIDENT_Modeling_Archives/2026-10-23_OPS-002_results_backup_20261023T192726Z/release_index.json\|release_index.json]] | Eight source owners, archive mapping, known external-link gaps |
| Local ↔ HPC questions | [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/06_hpc_exchange/README.md\|exchange home]] | User-requested Git-mediated written exchange; historical Box records preserved; prepared ≠ acknowledged |

## HPC roots recorded in the saved manifest

- Outer workspace: `/scratch/09748/andresfierro231/projects_scratch/Trident/`.
- Thermal-model project: `andrew_WorkSpace/trident_modeling_initiative/` relative to that outer workspace.
- Historical distinct owners: `FlowLoopDT`, `ACU_VCUFlowLoop`, `acu-flowloop-site`, `vcu-flowloop-site`; project/papers owners are listed in the release index.
- These are snapshot locators, not a statement that those paths still exist today. The first HPC request asks for current equivalents.
- The archived literature Git bundle is an older bootstrap head; the current local literature checkout has subsequent integrated reviews. Do not overwrite current literature with the older bundle.

## Current routes — November 3

- [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/00_navigation/AGENT_START.md|Startup]]; [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Andres_Fierro_Dissertation_Proposal/doc_support/agent/LOCAL.md|verified Mac map]]; [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Andres_Fierro_Dissertation_Proposal/doc_support/agent/TACC.md|TACC bootstrap/map]].
- Books/papers: /Users/andres/ObsidianVaults/MainVault/Box/books/research/; [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/00_navigation/BOX_LITERATURE.md|discovery guide]].
- Live alias: 03_proposal/current/; dated snapshots: archive/staged/. [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/03_proposal/ARCHIVE_MOVE_MAP.json|Move map]].

## Notes Git owner — November 3

- Canonical local notes: /Users/andres/projects/research/Trident/Trident_flowloop_notes_obsidian/; origin git@github.com:Andresfierro231/Trident_flowloop_notes_obsidian.git.
- Existing vault-root wikilinks keep MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/ through a local alias. The dated sibling was initially preserved, but the author confirms it is now the active Obsidian editing folder (OPS-015). Back it up before updates.
- Remote notes handoff reports HPC owner under initiative box/Trident_FlowLoop_Notes/ as of November 2; verify on actual host.

## Author-specified program context and feedback — November 3

- Preferred Clarno source folder: /Users/andres/projects/research/Paper_and_Presentations/Trident_papers/Clarno_writeup/; the user-supplied MainVault/Documents path resolves here.
- [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/Clarno_writeup/Clarno_trident_vision/main.tex|TRIDENT Vision]] (rev0.16, October 19, 2026); [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Trident_papers/Clarno_writeup/clarno_trident_modSim_overview/main.tex|TRIDENT Modeling Overview]] (rev0.1, October 19, 2026). Both are read-only external draft sources. Their inspected bytes match the older reference copies; this directory is now the preferred local access route.
- N12: [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/M. Meeting Notes/'26 Oct 14 - Moser meeting feedback on abstract.md|Moser feedback]]. Use its decision → QoI → inputs/outputs → model form → impact questions to guide proposal framing. Implementation coverage is in proposal doc_support/reconciliation/2026-11-03/MOSER_FEEDBACK_COVERAGE.md.

## Local proposal build layout — November 3 reorganization

- Canonical root: /Users/andres/projects/research/Paper_and_Presentations/Andres_Fierro_Dissertation_Proposal/; X.Chat/03_proposal/current/ aliases that checkout.
- [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/80_repository_links/Papers/Andres_Fierro_Dissertation_Proposal/build/current/main.pdf|Current compiled proposal]] remains at build/current/main.pdf.
- Older generated runs now live in build/past/ (folder), matching the author's supplied X.Chat/03_proposal/current/build/past/ route. Observed subfolders: consolidation-2026-11-03, editorial_intermediate_2026-11-03, editorial_intermediate_2_2026-11-03, reconciliation-2026-11-02, root_outputs_before_editorial_2026-11-03.
- Earlier handoff pointers of the form build/<older-run>/ should be resolved as build/past/<older-run>/ on this Mac. Historical records retain their original paths.
- build/citation-commands/ remains beside current/ and past/; build/current-build.log remains the current invocation log.
- Compile current output with bash scripts/build_proposal.sh build/current. Git ignores generated build folders; synchronization carries this map, not the local generated files.

## Committee proposal structure — November 3

- Active files follow reading order: 01_motivation.tex, 02_evidence.tex, 03_methods.tex, 04_aims_plan.tex under the proposal sections/outline/ directory.
- Internal editorial/evidence owner: proposal doc_support/committee/; SECTION_MOVE_MAP.json preserves former filenames. Existing IDs remain as chapter-level homes; old dated page maps are historical.
- [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/06_hpc_exchange/2026-11-03/PROPOSAL_RESULTS_REQUEST.md|Specific HPC result request]] supplies plots, tables and insertion slots for the committee draft.

- Four chapter jobs: motivation and why it matters → experiments/CFD and preliminary evidence → integrated methods (model, sensors, learning, assessment, uncertainty) → formal aims, twelve-month plan and deliverables. Proposal doc_support/committee/STRUCTURE.md owns the rationale and concept sequence. This supersedes the earlier Chapter 3 aims arrangement.

## November 6 author clarification: actual Obsidian is Box-backed

Earlier alias paths are historical receipts, not proof of the active vault.
The author explicitly says current Obsidian uses Box. Verify its actual folder
on the Mac. The earlier November 6 service listing showed the dated folder.
Latest author confirmation (OPS-015): the active editing folder is
`Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes_pre_git_2026-11-03`
(rclone `box:Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes_pre_git_2026-11-03`). This supersedes the undated
target recorded by OPS-014. Preserve a verified backup before updating this
actively edited dated folder. Agents must update
and checksum-verify that confirmed Box notes folder after EVERY notes Git push,
under root GIT_WORKFLOW.md. GitHub publication and local aliases alone do not
establish cloud delivery. Do not rewire the author's vault during this task.
