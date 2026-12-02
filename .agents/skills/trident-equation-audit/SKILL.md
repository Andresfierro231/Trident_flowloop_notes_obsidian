---
name: trident-equation-audit
description: "Check model equations against implementation, units, signs and conservation when reviewing or changing mathematical balances."
---

# Equation audit

Resolve the owner from the active project map. Read the relevant row of its
`reports/IMPORTANT_REPORTS.md`, then only the named theory and implementation.

- Identify selected states, equations, units, signs, boundaries and configuration
  switches. Separate implemented terms, proposed approximations and fixed inputs.
- Define each compared observable: location/support, averaging weights, sign,
  datum, time window and units. A shared name such as temperature or pressure
  does not establish the same quantity. Distinguish a state, a derived observation
  and a closure; do not equate additional mesh resolution with new physical states.
- Check each internal transfer enters connected cells with opposite signs. Sum
  actual discrete balances: internal transfers cancel; external power and storage
  remain. Bind source magnitude and allocation to the executed input/export,
  rather than assuming a reference formula is the implemented weak load.
- Distinguish axial conduction, advected enthalpy and radial exchange. Zero bulk
  flow removes advection, not conduction. Check flow reversal, zero denominators,
  enthalpy reference and temperature-dependent properties where relevant.
- Use limiting cases and bounded independent residual calculations to test the
  consequence of an assumption. Reuse the owner's verification script when it
  answers the question. A constructed algebraic example illustrates a mechanism;
  it is not a CFD or experimental result.

Finish with the source revision, checked equation-to-code correspondence, actual
checks, unresolved terms and engineering implication. An algebraic match or small
residual does not establish physical applicability or parameter identifiability.
Preserve selected assumptions; record consequential changes in the existing
owner theory/decision/index workflow, without creating another task system.
