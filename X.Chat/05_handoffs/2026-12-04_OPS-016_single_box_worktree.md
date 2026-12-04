---
title: One Box notes working tree
status: maintained
owner: OPS-016 / Mac
updated: 2026-12-04
tags: [project/trident, doc/handoff]
---

# December 4 notes reconciliation and cutover

Explicit author direction: reconcile all content, retire the Projects copy and
make Git pulls update the real Box notes folder. This supersedes OPS-015's
split-copy publication arrangement.

Before state: Projects HEAD 38ad9d5; GitHub main 91f8c39. Box's December 3
publication receipt names 91f8c39. Fresh complete SHA-256 snapshots contain
1,544 Projects entries and 1,569 Box entries (four symlinks each), 193/197
subdirectories and about 273 MB of regular files per tree. 1,456 shared entries
are identical. Only Projects-exclusive file is Finder metadata. Box has newer
GitHub skill/source/handoff additions and historical operational receipts.

All 70 local uncommitted edits change link destinations only. Against current
GitHub, Box has 1,476 identical regular files, 82 link-only differences and seven
untracked metadata/smoke-test files. No competing prose or binary changes found.
Latest GitHub additions and active Box link repairs are retained. Active links
use the canonical Box route; frozen historical/reference source bytes use Git's
issued originals, with both pre-migration link variants preserved in snapshots.
No scientific content was reinterpreted. The Box-only smoke-test note is retained.

Canonical Mac tree:
`/Users/andres/Library/CloudStorage/Box-Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes`.
Git database: `/Users/andres/.local/share/trident-notes/git`.
Obsidian keeps its existing `/Users/andres/ObsidianVaults` root, preserving
`MainVault/Box/...` links. The former Projects owner is retired outside the vault;
no compatibility symlink to Box is left there to create overlapping vault routes.
External Papers/proposal links remain local aliases and are not Box content.

Evidence and recovery: `/Users/andres/TridentMigration/2026-12-04`, including
`projects-manifest.json`, `box-manifest.json`, `comparison.json`,
`box-vs-github.json`, `reconciliation-decisions.json`, exact before snapshots,
original history mirror, uncommitted patch and pre-cutover Obsidian settings.
`verification.json` records actual final checks and cloud limitations separately.
Do not treat before snapshots or retired checkout as editable working owners.

Git checkpoints are explicit; there is no scheduled pull or uncontrolled copier.
Other agents push to GitHub, then this Mac pulls at a clean checkpoint. Box Drive
uploads saved regular files. Machine-only hidden files/Git metadata need Git or
local backup; Box alone is not their backup. Never export over the live worktree.

## Additional cloud folder discovered and preserved

The cloud-only folder with ID 435165846992 occupied the undated name behind the
local shortcut. It was renamed to Trident_cloud_before_2026-12-04 for comparison.
The complete service ZIP contains 1,532 files; CRC checks passed. All 1,530 files
visible through Box Drive match the hash-verified recovery snapshot; the ZIP also
contains .gitignore and .gitattributes. No unique source notes or attachments are
missing from the reconciled tree. Differing contents match known historical Git
versions except the preserved historical BOX_PUBLICATION.json receipt.
The canonical live folder retains service ID 363409108726 and is now named
Trident_FlowLoop_Notes. The redundant cloud tree is archived inside the existing Box publication-history
folder as `20261204_cutover_cloud_before` after its verified local ZIP and file
snapshot are complete. Finder offered immediate deletion, so that action was
cancelled; nothing was permanently deleted. This archive is recovery evidence,
not another editable notes owner.

Active-navigation validation: 104 documents, 339 resolving local links, zero
errors or active local link debt. The wider Obsidian X.Chat scan reports 18
pre-existing archived/external targets, with no unsafe OS-path Markdown links.
Obsidian visibly lists the canonical folder and opens its actual Home Note.
No images/CAD were inspected. Git database integrity check passed.
