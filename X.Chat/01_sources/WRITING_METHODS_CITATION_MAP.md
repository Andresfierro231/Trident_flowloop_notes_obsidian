---
title: Writing-method insights and their actual use
status: maintained
owner: OPS-012 / notes skill pack
updated: 2026-12-02
tags: [project/trident, doc/specification, domain/writing]
---

# Writing-method citation and adoption map

This worked map records sources actually consulted for the writing tree. It is
not a thermal-hydraulic literature review or an instruction to cite software skill
repositories in an engineering paper. IDs WM01–WM05 are local to this map; existing
scientific source/claim IDs are unchanged. Reading scope is the linked passages,
not every dependency, study or original work cited by those repositories.

| ID | Source and exact locator | Supported insight | Actual Trident use | Limits / manuscript use |
|---|---|---|---|---|
| WM01 | [Song et al., PaperOrchestra, §4 Step1](https://arxiv.org/html/2604.05018v1#S4) | The outline contains a section writing plan and targeted literature strategy. | [Argument guidance](../../.agents/skills/trident-writing/references/argument.md) plans claim, evidence and reader progression. | Adapted writing workflow implemented; no claim of improved manuscript outcomes. No engineering bibliography insertion. |
| WM02 | [PaperOrchestra, §4 Steps3–5 and AppendixA](https://arxiv.org/html/2604.05018v1#S4) | Publication matching, a citation registry and bounded revision are explicit pipeline stages. | [Literature tracking](../../.agents/skills/trident-writing/references/literature-to-research.md) separates identity from passage support; [review guidance](../../.agents/skills/trident-writing/references/review-and-workshop.md) preserves revisions. | Our passage/adoption checks extend the example; the paper does not establish their effectiveness for Trident. No automatic scores/agents/visual review adopted. |
| WM03 | [Academic voice, Make the voice legible / Prefer explanation](https://raw.githubusercontent.com/msimchowitz/writing-skills/214981fe02326f27b0fc8790d00eb4b731607073/for-agents/academic-voice/SKILL.md) | Concrete relations and connected reasoning can replace abstract or managerial phrasing while preserving uncertainty. | [Academic voice](../../.agents/skills/trident-writing/references/academic-voice.md). | Original local wording; author voice and technical meanings retained. Repository guidance is not empirical proof of quality. |
| WM04 | [Humanizer, How to work / Staging instead of stating](https://raw.githubusercontent.com/blader/humanizer/a32f24407364c74c812b43c15926d638bee1e072/SKILL.md) | Review paragraph structure and empty emphasis; check facts and claims after rewriting. | [Clarity edit](../../.agents/skills/trident-writing/references/clarity-edit.md) checks meaning and preservation. | No mandatory multi-draft ceremony, detector score or blanket punctuation rule. |
| WM05 | [Plain writing, Word choice / Be precise](https://raw.githubusercontent.com/docwriter-org/plain-writing-skill/f0d3630983ac7a82aa580f1c1509d72df739ee12/skills/plain-writing/SKILL.md) | Specific actions and available evidence are more informative than general praise. | [Clarity examples](../../.agents/skills/trident-writing/references/clarity-edit.md) and [workshop template](../../.agents/skills/trident-writing/templates/workshop-log.md). | Examples adapted conceptually; no invented numbers, forbidden technical vocabulary or enforced sentence-length formula. |

## Status and follow-through

- Source identity: exact repository revisions and SHA-256 records are in
  [.agents/skills/_support/sources.json](../../.agents/skills/_support/sources.json).
  The PaperOrchestra article is the explicit v1 source, §4 and AppendixA.
- Research use: writing guidance and templates implemented, not a native scientific
  method, new study result or completed quality assessment.
- Manuscript citation: none inserted; no new bibliography keys invented. This map
  supports the writing tools. Scientific manuscripts use their own primary sources.
- Review: maintainer scenario/fixture checks and offline packaging tests are recorded
  with the modeling run `runs/2026-12-02_OPS-012_writing_skill_tree/`. Independent
  agent performance and author acceptance of edited passages remain unobserved.
- Next workshop: use an author-selected passage and preserve the exact correction,
  evidence status and remaining uncertainty using the tree's workshop template.

For actual project literature, start with the existing
[literature resources](MainVault/Box/Andres_Obsidian_Notes_Box/Trident_FlowLoop_Notes/X.Chat/00_navigation/LITERATURE_RESOURCES.md) and the modeling
literature hub, not this methods-only map. The framework provides a way to track
insights; it does not retroactively certify every previous citation or reading.
