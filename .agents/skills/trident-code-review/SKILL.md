---
name: trident-code-review
description: "Review a scoped diff for requirement fidelity and correctness when asked for a code review or a substantial implementation check."
---

# Scoped review

Identify the owner, requested behavior and exact diff or files. Use the supplied
baseline; otherwise inspect the current task diff without attributing pre-existing
dirty work to this task. Read only affected contracts and dependencies.

Review two distinct questions:
- Requirement fidelity: does the change implement the approved behavior and
  selected physical model? Trace consequential equations, observations and
  acceptance criteria to actual code/configuration and relevant checks.
- Correctness and design: does it preserve conservation, interfaces, failure
  handling and owner conventions? Examine early exits, missing/stale artifacts,
  cleanup and evidence labels where they can change the outcome.

For repeated execution/receiving logic, ask whether one cohesive interface can
contain the complexity now repeated by callers. Its contract includes ordering,
resources, side effects and failure meanings, not just arguments. Recommend an
abstraction for demonstrated repetition or variation; avoid speculative layers
and broad rewrites in a scoped fix. Test through the interface where possible;
mocked lifecycle checks do not establish real scheduler or solver behavior.

Reuse deterministic tooling for rules it already enforces. Evaluate whether tests
would catch the reported defect and material regressions; test count is not an
acceptance argument. No new tracker, mandatory spec or parallel reviewers by default.

Report actionable findings with file/line, concrete trigger, consequence and
severity. Separate demonstrated defects, unresolved questions and optional design
improvements. If there are no findings, state checked behavior and remaining
limits. Explain why a finding matters before specialist detail. Review alone does
not authorize editing or committing another owner's files.
