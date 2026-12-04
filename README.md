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


# Trident FlowLoop notes

Writer, literature and research-note collaboration for Trident. Agents use GitHub; the author uses Box-backed Obsidian. After every notes
Git push, agents must update and verify the active Box notes folder under
[GIT_WORKFLOW.md](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/GIT_WORKFLOW.md). The HPC initiative retains current research
direction and project/evidence authority; see [agent instructions](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/AGENTS.md)
and [HPC context](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/HPC_CONTEXT.md).

- [On-demand skill catalog](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/SKILLS.md): metadata-first discovery; detailed workflows load only when needed.
- Begin with [the project map](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/PROJECT_MAP.md), [notes status](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/STATUS.md) and [research home](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/README.md), then the relevant handoff.
- Read [Git workflow and local-machine cutover](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/GIT_WORKFLOW.md) before editing.
- Original subject notes and attachments retain their paths and source identity.
- [Initial intake provenance](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/SOURCE_INTAKE.json) records the Box source and hashes.

Remote: `git@github.com:Andresfierro231/Trident_flowloop_notes_obsidian.git`.
The original Box folder was copied at cutover. The author now confirms the
dated `pre_git` folder is the active Obsidian editing folder (OPS-015). Changes remaining
only on Box/local Obsidian after the intake require deliberate Git reconciliation.

- November 3 local reconciliation: X.Chat/05_handoffs/2026-11-03_03_notes_git_sync.md. That historical receipt records an outside-Box Git checkout and alias. November6 author clarification controls current behavior: Obsidian uses Box; agents must publish every notes push to the verified active Box folder. Latest clarification: the author edits the dated pre_git folder; preserve before-publication backups and publish there. See X.Chat/05_handoffs/2026-11-06_OPS-015_active_box_reconciliation.md.

- [[MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/01_sources/REFERENCE_INPUTS.md|Reference inputs and proposal feedback]]: the complete former HPC reference collection now travels in this Git repository.

- [Canonical reference collection](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Reference/INDEX.md): use X.Reference only; legacy HPC source paths are supported by the compatibility symlink and resolver.

- [OPS-015: active dated Box folder and verified local reconciliation](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/05_handoffs/2026-11-06_OPS-015_active_box_reconciliation.md). Existing undated vault-root links still resolve through the local Git alias; they can open the Git copy. No vault rewiring or frozen-link rewrite was performed.
