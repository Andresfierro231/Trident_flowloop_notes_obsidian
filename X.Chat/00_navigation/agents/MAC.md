---
title: Mac notes-agent map
status: maintained
owner: Mac writer
updated: 2026-11-06
tags: [project/trident, doc/specification]
---

# Mac startup and local sources

- Select this map for verified Darwin hosts. Recorded local notes checkout:
  `/Users/andres/Library/CloudStorage/Box-Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/`.
- Recorded proposal:
  `/Users/andres/projects/research/Paper_and_Presentations/Andres_Fierro_Dissertation_Proposal/`.
  Read its `doc_support/agent/LOCAL.md` for its own source/library routes.
- Existing vault root is `/Users/andres/ObsidianVaults`; `MainVault` is inside it.
  Stable notes route: `MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/`,
  was recorded as a per-machine alias on November3. The author clarified
  November6 that active Obsidian uses Box. Re-verify the actual active folder;
  preserve the dated snapshot and do not redirect the vault by assumption.
- The library and Papers aliases belong to this Mac. Verify them before use;
  keep `X.Chat/80_repository_links/` and `03_proposal/current` outside recursive
  writers/staging. Recreate aliases only through the existing explicit setup
  helper with this machine's verified paths; never copy external repositories
  into the notes tree to make links resolve.
- Use vault-root wikilinks to existing files under the established `MainVault/`
  layout. Preserve extensions and PDF fragments; escape `\|` in tables.
  `X.Chat/00_navigation/OBSIDIAN_LINKS.md` owns the detailed local convention.
- Full local link validation: `python3 X.Chat/tools/obsidian_links.py --vault-root "$HOME/ObsidianVaults"`.
  Do not run a bulk normalizer across historical records or external aliases.
- The Mac writer may lack live HPC state. Use scoped Git questions with exact
  source IDs and wait for the actual response; backup catalogs are historical.
- Build the proposal with its own script/toolchain and explicit output directory.
  Reconcile local unpublished notes before replacing a working checkout.

These are recorded Mac locations, not access claims from the current TACC task.
If they change, the Mac agent updates this map and `LOCATIONS.md` after checking.

## Skill discovery — OPS-012

The notes checkout carries the canonical `.agents/skills/` and generated
`SKILLS.md` on Git pull. Use native metadata first; no global install or full-pack
reading. For another verified checkout, run the notes pack's offline
`catalog.py link --target '<actual-owner-root>' --apply` after its dry run.
The command and collision/ignore rules are in
`.agents/skills/_support/README.md` inside this repository. Setup is once per
machine/checkout; never guess another machine's paths. Existing Git and research
ownership rules still apply.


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
