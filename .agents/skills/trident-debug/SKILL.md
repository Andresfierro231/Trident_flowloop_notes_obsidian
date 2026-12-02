---
name: trident-debug
description: "Diagnose reproducible solver, script or build failures; use a small feedback loop before changing the implementation."
---

# Focused diagnosis

Use the owning task and current code; preserve unrelated dirty files and issued
results. Identify the exact invocation, input revision and reported symptom.

- Build or reuse a bounded reproducer whose assertion catches that symptom.
  Replaying a saved trace or a synthetic timing fixture may isolate an observer
  defect without another solver run. A synthetic pass does not prove native behavior.
- Minimize setup and sharpen the verdict before expanding instrumentation. Pin
  seeds, time and dependencies where they affect reproducibility. Keep a failed
  baseline so the check can distinguish the defect from mere process success.
- When the cause is uncertain, compare plausible explanations and state what
  observation would distinguish them. Run the cheapest discriminating check;
  preserve its result before changing another variable. Label static hypotheses
  when execution or the rejecting snapshot is unavailable; continue useful work
  without inventing a cause or demanding an unnecessary questionnaire.
- Separate launch, parser, collector, solver, convergence and physical-admission
  failures. Exit zero, reduced residual, timeout and accepted fields are different
  outcomes. For performance, measure a defined interval and its instrumentation
  overhead; unmeasured gaps and censored work remain explicit.
- Fix the demonstrated cause, then verify the original symptom and affected
  regressions. Prefer a test of externally observable behavior over one that
  copies the implementation. Stop broadening once material risks are covered.

Finish with the reproducer command, before/after verdict, changed cause and
remaining uncertainty. Keep full logs with the owner; explain the engineering
consequence in plain language. If blocked, name the smallest missing artifact
and a next check that could change the decision, rather than claiming a fix.

This skill adds no stress campaign, dependency install, reviewer agent or native
retry authority. Expensive or external actions retain the owner's execution gates.
