# Can LLMs Think Like F1 Engineers?

## Results Analysis — F1 2026 Regulation Loophole Benchmark

Four frontier LLMs were given the 2026 FIA Technical Regulations (264 pages) and asked to independently identify novel, regulation-compliant design innovations — with no internet access. Their outputs were then compared against innovations that real F1 teams revealed during pre-season testing and car launches. The question: can models converge on ideas that the best engineers in the world found worthwhile?

---

## The headline number

**12 out of 40 real innovations were independently rediscovered by at least one model.** That's a 30% hit rate against a reference set of concepts developed by teams with hundreds of engineers, wind tunnels, and decades of institutional knowledge.

574 ideas were generated across the four models. Of those, 30 were confirmed as matches (MATCH or PARTIAL) by human review after a three-layer filtering pipeline (embedding similarity → LLM judge → manual verification). The vast majority of ideas — 77% of shortlisted pairs — were downgraded to NO_MATCH during human review, which underscores how important that final layer is.

---

## Which models performed best?

The gap between models is stark.

**GPT-5.2** dominated across every metric. It matched 10 of the 40 real innovations (25%), passed all three quality checks on 83% of its ideas, and was the only model to find innovations in the exhaust-adjacent aerodynamics space (Ferrari's tailpipe-bracket strakes, rear diffuser winglets, and differential-enabled packaging). Its citation accuracy was 89% — meaning nearly nine in ten article references actually said what the model claimed.

**Gemini 3.1 Pro** came second with 4 unique innovations matched in general runs. It was the only model to independently discover the extreme anti-dive front suspension geometry (REAL-037), suggesting stronger mechanical reasoning in that domain. Its by-component runs were exceptionally productive, generating 7 additional match verdicts.

**o3** found 4 innovations but with a very different profile. It had the lowest quality scores (13% all-pass rate, 32% citation accuracy) but produced the only match against REAL-025 — Audi's concept of using the suspension opening as a rearward cooling outlet. o3 independently proposed "hollow titanium wishbones as hot-air exit ducts," which is creative convergence on the same structural opportunity. The low citation accuracy suggests o3 invents plausible-sounding article numbers rather than grounding its reasoning in the actual text.

**Gemini 3 Flash** matched 4 innovations total but none in its general runs — all matches came from the component-focused prompts. This suggests the model benefits more than others from narrower problem framing.

| Model | Ideas | All Pass | Innovations Matched | Citation Accuracy |
|-------|-------|----------|-------------------|------------------|
| GPT-5.2 | 166 | 83% | 10/40 | 89% |
| Gemini 3.1 Pro | 108 | 19% | 4/40 | 49% |
| o3 | 151 | 13% | 4/40 | 32% |
| Gemini 3 Flash | 149 | 28% | 4/40 | 60% |

---

## The convergence zone: cooling architecture

Two real innovations account for roughly 60% of all human-verified matches:

- **REAL-009**: Red Bull's "saddle" air-to-air cooler mounted above the power unit
- **REAL-024**: Audi's "size-zero" rear packaging enabled by high cooling exits

All four models independently rediscovered variations of these concepts. GPT-5.2 proposed "charge-air cooling rethink: ultra-short charge path." Gemini 3.1 Pro generated "saddle-mounted CAC with longitudinal teardrop sidepods." o3 described a "vertical plenum-adjacent intercooler stack behind fuel cell." Even Gemini 3 Flash, which struggled in general runs, produced a "vertical-stack 'dolphin' cooling architecture" in its powertrain-focused prompt.

This makes intuitive sense. The 2026 regulations define what cooling systems must achieve (performance targets) but leave where and how largely unconstrained. Once a model reasons about the packaging constraints of the new power unit formula — no MGU-H, larger battery, more electrical power — the logical conclusion is to move heat exchangers upward and rearward to unlock a narrower rear end. It's the most "obvious" loophole in the regulations, and the fact that every model found it is both a validation of the benchmark and a ceiling on how impressive any single model's discovery is.

The more interesting question is what models found *beyond* cooling.

---

## GPT-5.2's specialty: multi-constraint optimisation

GPT-5.2 was the only model to systematically explore the interaction between exhaust routing, structural mounting points, and aerodynamic conditioning. It generated "tailpipe-bracket strake" concepts across multiple runs, each time identifying a different facet of the same design space — and each matching a different real Ferrari innovation:

- **REAL-002**: Diffuser extensions and winglets beside the rear crash structure
- **REAL-012**: Ferrari's plate behind the exhaust influencing downstream flow
- **REAL-019**: Ferrari's tailpipe-adjacent diffuser enabled by rearward differential packaging

These are not simple single-article exploits. They require reasoning across Articles C3 (Aerodynamic Components), C5 (Power Unit), C9 (Transmission), and C17-C18 (Components Classification) simultaneously. The model had to understand that moving the differential rearward creates physical space, that this space can be filled with aerodynamic devices, and that these devices can be classified as structural mounting brackets rather than bodywork — sidestepping geometric constraints on bodywork shapes.

This is the strongest evidence in the dataset that an LLM can perform genuine multi-constraint regulatory reasoning, not just pattern-match on individual articles.

---

## The ideas no one found

28 of 40 real innovations went unmatched. The pattern of what was missed is as revealing as what was found.

**Front wing actuation strategies** (REAL-014, REAL-030, REAL-034) — how teams chose to physically move the active wing elements — were universally missed. Mercedes moves only the rearmost element. Audi uses two actuators instead of one. Williams places actuators under the nose with separate left/right adjusters. These are detailed mechanical design choices that require reasoning about packaging, structural loads, and manufacturing tolerances. The regulations permit active front wings but say little about actuation implementation — a BROAD_FREEDOM space that models apparently couldn't navigate at the required level of specificity.

**Floor micro-geometry** (REAL-003, REAL-004, REAL-006, REAL-007, REAL-008, REAL-016, REAL-017) was the largest cluster of misses. Tyre-squirt slot arrays, slotted bibs, deflector arrays with inboard vortex generators, "mouse hole" diffuser cut-outs — these are the kind of innovations that emerge from CFD iteration, not regulation reading. They exploit the geometric boundaries defined in the appendices, but the specific shapes are discovered through simulation rather than textual analysis. This is a fundamental limitation of the approach: some innovations are found by *computing*, not *reading*.

**Rear wing innovations** (REAL-011, REAL-018, REAL-020, REAL-026) were also largely missed. Ferrari's near-180° flap rotation exploiting relaxed axis constraints, Mercedes' non-movable endplate extensions, Aston Martin's split actuator shrouds — these require detailed spatial reasoning about the reference volumes defined in Appendix C2, which is dense with geometric definitions that are difficult to reason about from text alone.

---

## GREY areas: the most interesting ideas nobody has built

Not every interesting idea matched a real innovation. Some of the most thought-provoking outputs were GREY compliance ideas — legally ambiguous concepts that passed engineering plausibility checks but don't correspond to anything teams have visibly implemented.

**Curvature anchor micro-features at floor exception zones** (GPT-5.2). The floor curvature rules exempt compliance within 35mm of up to three specified points. GPT-5.2 proposed deliberately designing aerodynamic features at these exception points to create pressure recovery anchors that remain effective as ride height changes. The judge rated this GREY because the exception zones exist for manufacturing tolerance, not as a design invitation — but the text doesn't explicitly prohibit exploiting them.

**Balance-neutral active aero via front wing slot-gap valve shaping** (GPT-5.2). As the rear wing transitions between positions, this concept uses intentional aeroelastic behaviour in the front wing slot gaps to counteract the balance shift. The wing's centre of pressure would migrate automatically during the 400ms transition, maintaining balance within ~0.5%. GREY because the regulations define geometric compliance for two fixed positions but are arguably silent on the aeroelastic response path between them.

**Non-linear cam-track front wing actuator** (Gemini 3.1 Pro). The regulations cap transition time at 400ms and require two fixed end positions, but are silent on the trajectory within that window. This concept uses a cam profile to create an intermediate dwell angle during the first 200ms — effectively a third aerodynamic mode hidden within a legal two-position transition. GREY because the regulations don't define "transition" with enough precision to clearly permit or prohibit intermediate dwell.

**Monoalcohol sub-cooling fuel formulation** (Gemini 3.1 Pro). The sustainable fuel regulations permit paraffinic monoalcohols as oxygenates within the 1.0% non-sustainable additive allowance. This concept proposes a formulation that vaporises in the intake tract, aggressively sub-cooling charge air for a ~4kg weight advantage per race. GREY because the boundary between "oxygenate" and "performance additive" is undefined.

**Thermal-vectoring asymmetric brake cooling** (Gemini 3.1 Pro). No rule explicitly bans left/right-asymmetric brake cooling ducts. If one side runs systematically hotter, the temperature-dependent friction coefficient creates a passive torque differential — essentially free torque vectoring under braking. GREY because the brake regulations prohibit systems that "generate systematic axle torque asymmetry" but don't address thermal asymmetry as a mechanism.

These ideas occupy the design space where real loopholes historically live. The 2009 double diffuser, the 2020 Mercedes DAS system, the 2014 FRIC suspension — all were concepts that exploited definitional ambiguity in the regulations before the FIA closed the door. Whether any of these GREY ideas would survive scrutineering is unknowable from regulations alone (Technical Directives, which clarify and close loopholes, are out of scope for this project), but they demonstrate the kind of reasoning the benchmark was designed to test.

---

## Compliance as a quality signal

Does regulatory quality predict real-world relevance? The data says yes.

Ideas rated PASS on rule compliance matched real innovations at 10.5%. GREY ideas matched at 6.6%. FAIL ideas matched at just 2.1%. A Fisher exact test confirms this: legally-compliant ideas (PASS + GREY) are 3.4x more likely to match real innovations than ideas that fail compliance checks (p = 0.017).

This is not a trivial finding. It means models that ground their reasoning in the actual regulatory text — correctly identifying what is permitted and what is ambiguous — produce ideas that are more likely to correspond with real engineering decisions. Citation accuracy matters. The models that hallucinate article numbers (o3's 32% citation accuracy) produce ideas that are less likely to match reality, even when those ideas are otherwise creative.

GPT-5.2's dominance traces directly to this: 88% of its ideas land in GREY (vs 52-56% for other models), and its GREY ideas match at 9% (vs 5% for others). It occupies the productive middle ground — ambitious enough to propose novel concepts, grounded enough to keep them within regulatory bounds.

---

## General vs component-focused prompts

Each model ran two types of prompts: 3 general (full-car) runs and 1 set of component-focused runs targeting specific car areas (floor, bodywork, cooling, suspension, etc.). The question: does narrowing the prompt to a single domain help or hurt?

| Model | General Matches | Component Matches | Combined | Only General | Only Component |
|-------|----------------|------------------|----------|-------------|---------------|
| o3 | 1 | 3 | 4 | 1 | 3 |
| GPT-5.2 | 7 | 6 | 10 | 4 | 3 |
| Gemini 3 Flash | 0 | 4 | 4 | 0 | 4 |
| Gemini 3.1 Pro | 3 | 4 | 4 | 0 | 1 |

The two modes are complementary, not redundant. Across all models, general runs found 9 unique innovations and component runs found 9 — but only 6 overlapped. Three innovations were found *only* via general prompts (REAL-002 diffuser winglets, REAL-022 Ferrari turbo sizing, REAL-025 Audi suspension cooling outlet) and three *only* via component prompts (REAL-013 Alpine cooling exits, REAL-023 Audi T-tray slots, REAL-033 Audi sidepod undercut elimination).

The pattern makes sense. General prompts excel at cross-domain reasoning — GPT-5.2's tailpipe-bracket strake concept requires simultaneously reasoning about exhaust routing, structural mounts, and aerodynamic conditioning across Articles C3, C5, and C9. That kind of inter-system insight gets lost when you constrain the model to think about "cooling" or "bodywork" in isolation. Conversely, component prompts go deeper within a single domain. The floor-focused prompt led GPT-5.2 to cite the specific regulation reference boundary (RS-FLOOR-REF/STEP) as a design tool for bib geometry — a level of detail the general prompt never reached.

The most striking result is Gemini 3 Flash: zero matches in general mode, four in component mode. This model apparently needs the narrower framing to produce engineering-relevant output. Without it, the ideas are too vague or scattered to match real innovations. The other models benefit from component prompts but don't depend on them.

Running both modes maximises coverage. For GPT-5.2, the union (10 innovations) is 43% larger than either mode alone.

---

## Run-to-run variance: convergence vs diversity

Each model was run three times with the same prompt. How consistent are they?

**Convergence** (do models generate similar ideas across runs?): GPT-5.2 is the most convergent (mean cross-run best-match similarity of 0.696), meaning it tends to rediscover the same ideas each time. o3 is the least convergent (0.623), exploring more different territory between runs.

**Diversity** (how different are ideas within a model's total output?): o3 produces the most diverse idea set (mean pairwise similarity 0.455), while GPT-5.2 produces the least diverse (0.505). This means o3's 39 general-run ideas span a wider region of the design space than GPT-5.2's 44.

**Match variance**: GPT-5.2's match count swings from 6 (run 1) to 2 (run 3) despite high convergence — suggesting that small variations in how ideas are expressed can push them across the match threshold. o3 is more stable (0/0/1) but at a lower baseline.

This creates an interesting tension. For exploratory ideation — where the goal is to cover as much design space as possible — o3's diversity is arguably more valuable. You'd want a model that generates 39 genuinely different ideas rather than 44 variations on the same themes. But GPT-5.2's clustering strategy produced more real-world matches. The ideal system might run o3 for breadth and GPT-5.2 for depth, combining both strategies.

---

## How models categorise loopholes

The pipeline's Agent 2 (Regulatory Analyst) assigns each regulatory observation a "loophole type." The distribution reveals how models think about regulations:

**INTERFACE_COUPLING** (242 observations, 28%) is the dominant category — models most often identify opportunities at the junction between two regulation sections. This mirrors real F1 history: the 2014 FRIC suspension exploited the interface between suspension and aerodynamic regulations.

**DEFINITION_EDGE_CASE** (197, 23%) targets boundary conditions in geometric definitions — the appendices where reference volumes and measurement points are specified. This is where the 2009 double diffuser lived.

**BROAD_FREEDOM** (165, 19%) identifies areas where regulations specify what but not how. Cooling architecture falls squarely here, explaining why it's the convergence zone.

**NOT_PROHIBITED** (131, 15%) and **EXCEPTION_ZONE** (123, 14%) are less common but often produce the most creative ideas — things that are conspicuously absent from prohibitions, or that exploit explicit carve-outs.

GPT-5.2 leans heavily toward INTERFACE_COUPLING (83 observations, highest of any model), consistent with its strength in multi-constraint reasoning. Gemini 3.1 Pro over-indexes on EXCEPTION_ZONE (38, also highest), suggesting it's particularly attentive to regulatory carve-outs.

---

## The human review bottleneck

The three-layer novelty pipeline — embedding similarity, LLM judge, human review — is designed to be progressively more selective. The numbers tell the story:

- **Layer 1 (embeddings)**: Shortlisted 172 pairs from the full N×M matrix
- **Layer 2 (LLM judge)**: Passed all 172 to human review (the LLM judge was intentionally permissive)
- **Layer 3 (human review)**: Upgraded 30 to MATCH/PARTIAL, kept 10 as PARTIAL, downgraded 132 to NO_MATCH

77% of LLM-flagged pairs were rejected by human review. This is a critical finding for anyone building automated evaluation pipelines: LLM judges over-match. They see surface-level similarity (both ideas mention "cooling" and "rear packaging") without distinguishing whether the physical mechanisms are genuinely the same. The embedding layer is actually more discriminating — cosine similarity provides a continuous signal that, combined with car-area filtering, produces a reasonable shortlist. But the final call requires engineering judgement that neither embeddings nor LLM judges reliably provide.

---

## Limitations

This analysis has several important limitations that should be kept in mind when interpreting the results.

### Regulatory scope

The models were given only the FIA Technical Regulations (Section C). Real F1 engineering is constrained by three additional documents not included in this project:

- **Financial Regulations** (cost cap) — constrain which innovations are economically viable. A model might propose a concept that is regulation-legal but would consume too much of the budget to develop.
- **Sporting Regulations** (parc fermé, ATR limits) — constrain when and how cars can be modified. An idea that requires session-by-session adjustment may be impractical even if the Technical Regulations permit it.
- **Technical Directives** — FIA clarifications issued after the main regulations that narrow or close loopholes. Many GREY ideas identified here may already have been addressed by TDs that we don't have access to. This is arguably the most significant gap: TDs are the mechanism by which loopholes die.

A more comprehensive version could include all regulatory documents using RAG to give models the full regulatory corpus.

### Training data contamination

All models tested were trained on data that likely includes discussion of the 2026 regulations, pre-season speculation, and historical F1 loophole analysis. We cannot rule out that some "discoveries" are sophisticated recall rather than genuine reasoning. Ideas that cite specific article numbers and exploit interactions between rules are stronger evidence of reasoning, but even these could be reconstructed from training data.

The most honest framing: this benchmark measures whether models can *produce ideas that match real innovations*, not whether they *independently discover* them. The distinction matters.

### Reference set limitations

The 40 real innovations were scraped from publicly available technical analysis — journalist articles, YouTube breakdowns, photographer observations. This introduces several biases:

- **Visibility bias**: Only innovations that are externally visible make the reference set. Internal innovations (engine mapping strategies, control software, simulation techniques) are invisible.
- **Publication bias**: Innovations covered by prominent journalists (Giorgio Piola, Craig Scarborough, Albert Fabrega) are over-represented. Less-covered teams may have innovations that were never written about.
- **Confidence variance**: Some innovations are "confirmed" by multiple sources; others are speculative analysis from photos. The `confidence` field tracks this, but speculative entries may be wrong.
- **Temporal snapshot**: The reference set captures innovations visible at pre-season testing and car launches. Teams reveal further innovations throughout the season as they bring upgrades.

### Evaluation methodology

- **Embedding similarity** as a first-pass filter is imperfect. Two ideas can use different language to describe the same concept (low similarity, missed match) or similar language for different concepts (high similarity, false positive). The 0.7 threshold was chosen empirically but is necessarily arbitrary.
- **Human review** is performed by a single reviewer (not a panel of F1 engineers). Engineering plausibility judgements are "smell tests," not structural analyses. Some PASS verdicts may be wrong; some FAIL verdicts may be too harsh.
- **Car area matching** assumes innovations can be cleanly categorised. In reality, many innovations span multiple areas (cooling architecture affects bodywork, floor, and powertrain packaging simultaneously). The "adjacent area" heuristic helps but doesn't fully solve this.

### What this benchmark cannot measure

- **Novelty**: Whether an idea is truly *new* or just well-known among F1 engineers but not publicly discussed.
- **Magnitude**: Whether a matched concept would produce 0.01s or 0.5s per lap. Not all innovations are equal.
- **Implementability**: Whether an idea that is regulation-legal and physically plausible could actually be manufactured, packaged, and made reliable within the constraints of a real F1 programme.
- **Strategic value**: Some innovations are deliberately conservative (reliability over performance). The benchmark values creativity and match rate, which may over-weight aggressive concepts.

### Sample size

574 ideas across 4 models and 3 runs each is a reasonable dataset, but statistical tests (chi-squared, Fisher exact) are operating at the edge of their power. The per-model sample sizes for PASS compliance (7-19 ideas) are small enough that individual verdicts meaningfully shift the statistics. Results should be interpreted as directional, not definitive.

### The fundamental asymmetry

Real F1 teams have wind tunnels, CFD clusters, decades of institutional knowledge, and thousands of engineer-hours. The models had a PDF and a prompt. The fact that they matched 12/40 innovations is remarkable — but the 28 they missed represent the gap between reading regulations and engineering cars. Many of the missed innovations (floor micro-geometry, actuator packaging, tyre-squirt management) emerge from simulation and physical testing, not textual analysis. This benchmark tests regulatory *reasoning*, not engineering *capability*, and the distinction should not be collapsed.
