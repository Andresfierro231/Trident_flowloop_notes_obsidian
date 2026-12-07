# Intake, routing and packaging checks

Checks performed December 7, 2026 on TACC (`c318-009`, Linux). The source and
manuscript revision are pinned in `REQUESTS.json`.

- All **55 nonempty substantive feedback paragraphs/examples** are represented;
  the nine category headings are represented in the required style reference.
  All 55 IDs have current source anchors and one primary work package.
- Original feedback bytes and SHA-256 are preserved. Current anchor excerpts
  match the pinned proposal files; the initial audit covers all seven active
  prose sources and all nine questions (158 contextual category/line candidates).
- New packet/reference links resolve in the notes tree. The maintained-navigation
  checker passed: 17 documents, 107 local links, zero errors/debt in that scope.
- Both changed skills pass `quick_validate.py`. The existing catalog check passes:
  eight skills, unchanged discovery metadata, largest entry point 2,434 characters.
- A contextual walkthrough distinguishes a heat-rate wording error, a pressure
  replacement that would change meaning, a campaign-status qualification to
  preserve, and missing numeric bounds requiring a research decision. This is a
  source-based check of guidance, not independent agent or human-reader testing.
- Git whitespace checks pass. No `.tex`, bibliography, model law, raw data or
  simulation input is changed; no compiler or scientific run is required here.
  Subsequent substantive manuscript changes need the owner’s build/checks.

The notes Git commit is recorded in operational support after publication. The
December 4 single-Box-worktree workflow requires a clean Mac pull to update the
live Box tree; a TACC GitHub push does not establish Mac or Box delivery. Remote
export is prohibited by that newer owner direction. Per-project local skill
copies on TACC are refreshed/routed to the canonical notes rules. Unrelated
working changes remain preserved. Packaging and link success do not establish
scientific correctness, implementation of the manuscript tasks, or reader understanding.
