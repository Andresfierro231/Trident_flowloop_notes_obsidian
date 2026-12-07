# Complete feedback request register

Source: ['26_dec_7_cole_Proposal_feedback.md](../../../../../Feedback_historic/'26_dec_7_cole_Proposal_feedback.md). Original note is preserved byte for byte. SHA-256: `dceaa8c4535ff33847a17244801b0eed975f5ea4ed5188f9018d07d0f2d89846`.

Received-draft source mapping before implementation: proposal commit `192a49da47e8badcbe6179adf9dea2adf88bca43`. Dr. Cole’s reviewed PDF/commit is unspecified; page references below remain historical locators, not current pagination. Exact current anchors are in [REQUESTS.json](REQUESTS.json). This register preserves the intake request map. Current implemented locations and dispositions are in [IMPLEMENTATION.md](IMPLEMENTATION.md).

| ID | Feedback line; original location | Request | Task; type | Current source anchor |
|---|---|---|---|---|
| C01 | 1; overall | Replace repeated intentions with named closures, locations, suspected mechanism and sufficient-treatment rule. | W03; decision | `sections/outline/03_methods.tex:141` |
| C02 | 3; technical organization | Organize conventional 1D balances → information lost → closure inventory; recommend SAM notation after symbol reconciliation; for each baseline give assumptions, loop applicability and proposed alternative. | W02; structure | `sections/outline/03_methods.tex:36` |
| C03 | 5; end-to-end study | Specify one complete wall–fluid comparison: named baseline, questionable heated-leg assumption, alternative, inputs and comparable predicted outputs. | W04; decision | `sections/outline/03_methods.tex:152` |
| C04 | 6; CFD development/assessment | Name CFD development cases and quantities, withheld complete conditions and the improvement criterion; record prior case use internally. | W05; decision | `sections/outline/02_evidence.tex:68` |
| C05 | 7; all proposed choices | Use concrete provisional choices with basis, applicability and evidence that would revise them. | W04; principle | `sections/outline/03_methods.tex:184` |
| C06 | 10; opening | Lead with accurate MSR thermal-hydraulic predictions fast enough for real-time feedback and support of control optimization. | W01; structure | `main.tex:32` |
| C07 | 11; opening | Explain natural-circulation relevance before introducing experimental loops as the study setting. | W01; structure | `sections/outline/01_motivation.tex:3` |
| C08 | 12; opening | Then motivate 1D speed/reduction and explain dependence on unresolved closure terms. | W01; structure | `sections/outline/01_motivation.tex:36` |
| C09 | 15; whole draft | Use all nine wording categories as explicit review questions after substantive revision; preserve each source example. | W15; principle | `sections/outline/01_motivation.tex:3` |
| C10 | 17; whole draft | Require plain, precise engineering prose; use technical terms when they improve precision; replace elaborate wording with the actual operation. | W00; principle | `sections/outline/03_methods.tex:252` |
| C11 | 20; abstract; p2 | Rebuild abstract and introduction in MSR objective → natural circulation → loops order, then closure-centered contribution. | W01; structure | `main.tex:32`; `sections/outline/01_motivation.tex:3` |
| C12 | 21; p2 | Explain which heat-transfer/circulation phenomena are represented by test-loop heating and cooling and how they motivate closure research. | W01; source | `sections/outline/01_motivation.tex:7` |
| C13 | 22; p2 | Keep circuit color identification in caption; body explains relevance of secondary circuit. | W01; local | `sections/outline/01_motivation.tex:7` |
| C14 | 23; pp12–13 | Connect expected CFD formulation and turbulence treatment to the reference heat/momentum/temperature quantities and their sensitivity. | W05; decision | `sections/outline/02_evidence.tex:4` |
| C15 | 25; p23 | Explain reconstruction: run the original model with fitted resistance, reproduce calibration case and heat budget, then test a separate condition. | W09; local | `sections/outline/03_methods.tex:252` |
| C16 | 26; p22 | Use descriptive parameter-estimation/held-out-testing heading; name estimated parameters and data in each step. | W09; local | `sections/outline/03_methods.tex:242` |
| C17 | 27; p28 | Explain applying the same modeling and testing procedure to both loops before testing transfer of coefficients. | W12; local | `sections/outline/04_aims_plan.tex:48` |
| C18 | 28; p25 | Call SAM a candidate system code and name required closure inputs, implementation and testing capabilities. | W12; local | `sections/outline/04_aims_plan.tex:24` |
| C19 | 29; p7 | Describe directly that the interface displays predictions; keep credit distinct from method explanation. | W12; local | `sections/outline/01_motivation.tex:132` |
| C20 | 31; throughout | Prefer predict transient response/prediction error for prescribed heater/cooler inputs; retain forecast only where its meaning is deliberate. | W15; pattern | `main.tex:32`; `sections/outline/03_methods.tex:265` |
| C21 | 32; p4; pp15–20 | Review buoyancy head, pressure difference and pressure loss by term/sign/reference planes; do not label gravity or momentum-flux change as irreversible loss. | W07; physics | `sections/outline/01_motivation.tex:22`; `sections/outline/03_methods.tex:50` |
| C22 | 33; p7 | State cooler calculation: predict primary outlet temperature from secondary inlet temperature/flow using finite heat transfer. | W08; local | `sections/outline/01_motivation.tex:140` |
| C23 | 34; pp12,22 | Replace heated records/measurements with measurements from heated runs; distinguish heated steady cases from heater-step transients. | W15; pattern | `sections/outline/02_evidence.tex:54`; `sections/outline/03_methods.tex:252` |
| C24 | 35; p36 | Explain analytical solution of steady secondary coolant energy balance for outlet temperature. | W14; local | `sections/appendix/02_continuum_reduction.tex:161` |
| C25 | 37; p4 | Use descriptive heading One-dimensional governing equations and closure terms. | W02; local | `sections/outline/01_motivation.tex:36` |
| C26 | 38; p6 | Use descriptive heading Predicted response to heater and cooler changes. | W12; local | `sections/outline/01_motivation.tex:99` |
| C27 | 39; p32 | Replace appendix maxim with actual section integration and identification of fluxes/forces requiring closure. | W14; local | `sections/appendix/02_continuum_reduction.tex:5` |
| C28 | 40; p28 | Name decision supported: compare peak pipe temperatures and settling times for candidate heater settings. | W12; local | `sections/outline/04_aims_plan.tex:53` |
| C29 | 42; p3 | Remove repeated buoyancy explanation; identify heated/cooled regions of loop figure. | W01; local | `sections/outline/01_motivation.tex:17` |
| C30 | 43; p5 | Lead sensor explanation with difference between local measurement and bulk state in energy balance, not tip definition. | W08; local | `sections/outline/01_motivation.tex:73` |
| C31 | 44; p10 | Specify model/CFD temperature profile and spatial sampling used for the fiber-profile comparison. | W08; decision | `sections/outline/02_evidence.tex:18` |
| C32 | 45; p13 | State first actual input change and primary predicted output. | W04; decision | `sections/outline/03_methods.tex:4` |
| C33 | 46; p25 §4.1 | Replace repeated aims/method crosswalk with actual first comparison and result-dependent next steps. | W13; structure | `sections/outline/04_aims_plan.tex:3` |
| C34 | 48; p18 | Name first internal heat-transfer correlation, region and applicability; identify assumption CFD may invalidate. | W03; source | `sections/outline/03_methods.tex:152` |
| C35 | 49; p19 | Supply numerical fit bounds with units/parameter definition, physical/source basis, uncertainty and conditions for revision before fitting. | W04; decision | `sections/outline/03_methods.tex:184` |
| C36 | 50; p23 | Choose initial transient circulation formulation and quantitative comparison for deciding whether to add flow inertia. | W10; decision | `sections/outline/03_methods.tex:265` |
| C37 | 51; pp20,24 | Choose one primary output, numerical tolerance and reference-uncertainty rule for retaining an improvement. | W06; decision | `sections/outline/03_methods.tex:204`; `sections/outline/03_methods.tex:273` |
| C38 | 52; p26 | Specify spatial/time/other refinement variable, monitored outputs and numerical acceptance threshold. | W06; decision | `sections/outline/04_aims_plan.tex:18`; `sections/outline/03_methods.tex:269` |
| C39 | 53; abstract; p6 | State physical prediction horizon and wall-time target for it; include/exclude initialization and state estimation explicitly. | W11; decision | `main.tex:32`; `sections/outline/01_motivation.tex:97` |
| C40 | 55; p6 caption | Inputs are prescribed heater/cooler changes; model predicts the resulting response. | W15; physics | `sections/outline/01_motivation.tex:126` |
| C41 | 56; p9 | Compare predictions from CFD-informed closures against predictions from conventional closures, not predictions against relations. | W15; physics | `sections/outline/01_motivation.tex:168` |
| C42 | 57; pp13,23 | Define inferred resistance by its two temperatures, area, units and retained layers; distinguish equivalent boundary conversion from identifying inner film, avoiding double counting. | W08; physics | `sections/outline/02_evidence.tex:74`; `sections/outline/03_methods.tex:254` |
| C43 | 58; p22 | Use mass-flux-weighted enthalpy; density participates; temperature equivalence needs stated constant-cp assumptions. | W08; physics | `sections/outline/03_methods.tex:230` |
| C44 | 59; p4 | Say every energy-balance term has units watts; distinguish enthalpy advection from heat exchange. | W07; physics | `sections/outline/01_motivation.tex:51` |
| C45 | 60; p24 | Increase sample count until prediction intervals stabilize; compare those intervals with local-sensitivity estimates using matching output/coverage conventions. | W06; physics | `sections/outline/03_methods.tex:284` |
| C46 | 62; p29 | Use technical HITEC property-correlation name, verified original citation and temperature range instead of Jin/code-branch label. | W14; source | `sections/appendix/01_technical_reference.tex:22` |
| C47 | 63; p30 | Explain physical/source rationale for lower temperature bound and identify extrapolation, keeping dated instruction history internally. | W14; source | `sections/appendix/01_technical_reference.tex:75` |
| C48 | 64; p31 | Name outstanding property selections and actual geometry revision defining heater coverage/sensor positions; replace pin/revision jargon. | W14; source | `sections/appendix/01_technical_reference.tex:1` |
| C49 | 65; p37 | Explain first axial mesh cell, multiplier floor of one and effects of first-cell length/floor on predicted pressure difference; keep inherited versus original law distinct. | W14; physics | `sections/appendix/02_continuum_reduction.tex:204` |
| C50 | 67; collaboration sections | Explain experimental protocol, supplied data and demonstration tests before people or internal tools. | W12; principle | `sections/outline/02_evidence.tex:4`; `sections/outline/04_aims_plan.tex:51` |
| C51 | 68; p9 | Describe comparable ACU/VCU tests selected by similitude; cite protocol if available; preserve planned status and accurate credit. | W12; source | `sections/outline/02_evidence.tex:4` |
| C52 | 69; p7 | Explain operator comparison of heating/cooling responses; consolidate collaborator/interface credit in an appropriate single location. | W12; local | `sections/outline/01_motivation.tex:132` |
| C53 | 70; p28 | State recorded-measurement demonstration first, live measurements after required inputs/runtime are ready. | W12; local | `sections/outline/04_aims_plan.tex:51` |
| C54 | 73; appendices | Substantially shorten compiled appendices; preserve detailed correlations, configuration history and existing-network derivations in owning model documentation. Keep only needed formulation, closure assumptions and comparisons. | W14; structure | `sections/appendix/01_technical_reference.tex:1`; `sections/appendix/02_continuum_reduction.tex:2` |
| C55 | 74; main text | Place property-law or derivation detail that affects a proposed choice beside that choice in main text. | W14; structure | `sections/outline/03_methods.tex:141` |
