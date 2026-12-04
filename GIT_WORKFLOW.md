# Git and Box: one working notes folder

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

## Daily use

Save Obsidian notes normally; Box Drive handles their uploads. From the Box notes
folder, inspect `git status` before pulling. If author edits remain, review and
commit their explicit paths first; do not overwrite or stash them automatically.

```bash
python3 tools/git_session.py begin
# Read instructions, edit and check the intended files.
python3 tools/git_session.py finish --message 'Describe the change' --paths <explicit-paths>
```

`begin` requires a clean worktree and pulls with `--ff-only`. `finish` stages only
named paths, checks whitespace, commits changes, pulls and pushes. If histories
diverge, preserve both and reconcile explicitly. No force pushes. After a remote
session, pull its changes into this Box working tree at a clean checkpoint.

## Box verification and machine setup

Box uploads regular files continuously while running and signed in. Check its
error queue and verify cloud files after significant updates; local writes alone
do not establish service delivery. Hidden files (including `.git`, `.agents` and
`.obsidian`) and symlink targets are not a Box backup. GitHub stores tracked hidden
files and history. The separate Git database belongs to this Mac only; another
machine must create its own clone/database, never reuse a copied `.git` pointer.
Keep the real notes folder available offline. Do not run deletion mirrors or
export scripts over this live worktree. Prior `BOX_PUBLICATION.json` receipts are
historical, not evidence of ongoing continuous synchronization.

The existing Obsidian vault root remains `/Users/andres/ObsidianVaults`; existing
`MainVault/Box/.../Trident_FlowLoop_Notes/` links lead to the real Box folder.
The retired Projects copy is recovery evidence, not another editable owner.

## Recovery

The December 4 migration evidence is outside the vault at
`/Users/andres/TridentMigration/2026-12-04`: complete before-file SHA-256 manifests,
verified snapshots, original Git history, local patch and reconciliation report.
Do not restore an old snapshot over current notes; compare changes first.
See `X.Chat/05_handoffs/2026-12-04_OPS-016_single_box_worktree.md`.
