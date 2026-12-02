---
title: Strengthen existing Trident skills
status: maintained
owner: OPS-012 / Trident coordinator
updated: 2026-12-02
tags: [project/trident, doc/handoff, domain/agent_coordination]
---

# Existing skills strengthened

The author requested selective improvements informed by mattpocock/skills.
Seven existing skills retain their names, descriptions and discovery routes.
No upstream pack, installer, automatic subagent or new task system was added.

- Debugging now distinguishes symptom-specific reproduction, competing causal
  explanations, synthetic replay limits and launch/observer/solver/physical failure.
- Review checks useful interfaces and actual behavior rather than test counts;
  abstraction recommendations require demonstrated repetition or variation.
- Equation audits define observable support/weights and bind conservation/source
  allocation to executed discrete equations, not only a reference formula.
- HPC guidance separates intended/observed launch settings and native/scientific
  admission, and addresses blocking observation work without relaxing live proofs.
- Manuscript/source guidance explains engineering consequences plainly and keeps
  inspected/planned artifacts separate from executed evidence. Current manuscript
  format comes from its owner, replacing a stale universal bullet-format claim.
- Notes maintenance explicitly follows the existing verified Box delivery workflow.
- Pack-maintenance guidance adds concise triggers, explicit completion evidence
  and realistic instruction walkthroughs. The catalog remains metadata-generated.

## Provenance and checks

The prior November4 pack already adapted selected debugging/review concepts;
this is a further improvement, not first adoption. `_support/sources.json` retains
that historical pin and adds reviewed upstream revision
`fe3b143d813e0d9f0b22531e4e4c5f239745d643`, four source paths/digests and exclusions.
The existing MIT notice still matches the reviewed upstream license.

Seven official schema checks, the pack catalog/size/link checks, 11 existing
smoke tests and maintained notes-navigation checks passed. Largest entry is
2218 characters against the existing 2600 ceiling; no budget was raised.
A maintainer desk walkthrough covers seven realistic scenarios. This is not an
independent agent experiment and does not demonstrate solver or physical validity.
The first schema-validator invocation encountered a broken user-site YAML import;
using the existing environment with user-site imports disabled passed, without
installing or changing dependencies.

The original shared notes checkout had unrelated author work. Edits were prepared
in an isolated clean clone after pulling main; the unrelated deletion and new note
are preserved. Exact operational checks, pre-edit status, upstream hashes and
publication receipts live in the modeling owner's run:
`runs/2026-12-02_OPS-012_skill_strengthening/`.
Git and Box delivery are recorded separately there; a pushed commit alone is not
Box verification. The latest pulled workflow identifies the dated pre_git Box
folder as active, superseding the historical undated target.

No scientific input, accepted result, native workflow, manuscript or extension
configuration was changed. Existing process permissions and evidence gates apply.

Publication reconciliation found independent Box link edits in `1. Setup and Geometry/1.1.2 Sensors.md`, with no concurrent Git change. Imported those bytes unchanged rather than overwriting the author’s note. Before/import hashes are in the operational receipt; no PDF/image content was viewed or source meaning revised. Box-only smoke-test and publication metadata remain preserved.
