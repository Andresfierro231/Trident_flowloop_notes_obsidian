---
title: Shared notes-agent workflow
status: maintained
owner: notes coordination
updated: 2026-11-06
tags: [project/trident, doc/specification]
---

# Shared notes-agent workflow

1. Identify hostname/OS and actual Git root, origin, branch and worktree.
   Read exactly one machine map: `MAC.md` or `TACC.md`. For an unknown machine,
   verify owner paths before mutation; do not translate paths by substitution.
2. Synchronize notes and proposal independently under their existing Git rules.
   Read root `STATUS.md`, `PROJECT_MAP.md`, the relevant task/handoff and exact
   sources. Do not scan archives, inventories or the whole workspace at startup.
3. Claim a small scope with a unique owner/task in notes status; use the
   proposal status for manuscript edits and HPC board for scientific work.
   One agent edits a shared file at a time; use another clone/branch for
   simultaneous work. Preserve unrelated edits and source bytes.
4. Follow `X.Chat/00_navigation/ORGANIZATION.md`: one maintained topic owner,
   stable names/IDs, dated evidence and explicit current/historical roles.
   Record source/revision, facility/run, units and reading depth as relevant.
5. Add or revise map/index routes with important content. For a move, preserve
   hash/old/new path, update current incoming links, and leave issued evidence
   identities unchanged. Do not follow per-machine repository aliases in scans.
6. Run `python3 tools/check_organization.py` for maintained navigation and new
   conventions; use `--all-active` to report wider local/external link debt.
   Perform source/numerical/build checks when the task requires them. Treat
   images and CAD under the existing explicit-approval rules.
7. Leave one task handoff with changes, sources/limits, checks, Git commits,
   remaining work and actual acknowledgment state. Commit explicit paths,
   pull again on a clean tree immediately before push, and push each edited
   repository. A failed push is pending work; never force/discard unknown work.

HPC owns current research direction and qualified results; notes own literature,
synthesis and writing coordination. The proposal owns its rendered manuscript.
Explicit author direction controls intent. File recency does not alone resolve
a scientific contradiction or authorize execution.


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
