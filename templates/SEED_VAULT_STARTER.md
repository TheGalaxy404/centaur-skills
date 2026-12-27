# Starter Seed Vault (`SEED_VAULT_STARTER.md`)

Copy this file to `{{SEED_VAULT_PATH}}` (default `01_Master_State/SEED_VAULT_MASTER.md`) to provide
ready-to-run technical, systems, and governance seeds for `sandbox-brainstorm` (`/mode`, `/sandbox`,
`/wargame`, `/creative`, `/theory`, `/build`, `/philosophy`, `/random`).

All starter seeds below are 100% synthetic engineering and systems scenarios (`0` personal data).

---

## 1. `/sandbox` Seeds (High-Friction Crisis Simulations)
1. **`grid-island-blackstart`:** A regional microgrid loses upstream transmission sync during peak winter load while 40% of its generation comes from inverter-based storage with conflicting frequency-droop curves. Model cascading trip thresholds, load-shedding order, and a falsifiable black-start kill-switch.
2. **`airgap-firmware-deadlock`:** An isolated industrial sensor cluster requires a security patch, but the hardware signing key expires in 48 hours and any reboot clears unpersisted calibration registers. Map the staged rollover without breaking zero-downtime invariants.

## 2. `/wargame` Seeds (Institutional Red-Teaming & Incentive Mapping)
3. **`shared-ci-tragedy`:** Four engineering teams share one GPU test queue; each team adds nightly regression suites until queue wait time hits 9 hours and developers bypass CI. Map each team's KPI incentives, likely workarounds, and a self-enforcing quota off-ramp.
4. **`vendor-sla-ambiguity`:** A cloud storage vendor defines "99.9% availability" per 5-minute billing bucket while excluding cold-start throttling. Red-team contract renewal framing, counterparty pushback, and objective telemetry clauses.

## 3. `/creative` Seeds (Divergent Systems Synthesis)
5. **`passive-datacenter-cooling`:** Design three architecturally orthogonal cooling mechanisms for a 200 W compute module under strict acoustic (`<= 30 dBA`) and footprint ceilings without relying on high-RPM axial fans.
6. **`zero-trust-paper-trail`:** Invent three distinct offline provenance designs for verifying that a printed multi-page engineering log has not had a single page swapped or omitted between shifts.

## 4. `/theory` Seeds (First-Principles Hypothesis Lab)
7. **`compression-vs-drift`:** Formalize the trade-off between context-window compaction ratio and downstream reasoning drift: at what information-loss threshold does summary compression silently drop binding exception clauses?
8. **`thermal-phonon-bottleneck`:** Compare interfacial thermal resistance across silicon-to-spreader boundary materials (`Cu`, `SiC`, `CVD diamond`) under transient millisecond power spikes vs. steady-state loads, and state an experimental falsification test.

## 5. `/build` Seeds (Systems Architecture & Sacrificial Triage)
9. **`local-eval-harness`:** Architect a deterministic, crash-resumable evaluation runner for a single 16 GB consumer GPU that enforces RAM, OS commit, and VRAM preflight gates before launching model inference.
10. **`portable-skill-linter`:** Design a zero-dependency static validator that checks modular Markdown agent skills for schema parity, trigger collisions, accidental PII patterns, and encoding purity in under 1 second.

## 6. `/philosophy` Seeds (Dialectical Stress-Testing)
11. **`metric-vs-map`:** When an automated benchmark score rises from 80% to 98%, what structural tests distinguish genuine capability gains from prompt leakage, scorer overfitting, or Goodhart collapse?
12. **`warmth-vs-epistemic-spine`:** Stress-test whether conversational politeness and zero-sycophancy rigor are inherently opposed or orthogonal axes, and identify the sharpest edge cases where the two collide.

## 7. `/random` Seeds (Cross-Domain Isomorphism Leaps)
13. **`aviation-checklists-to-llm-ops`:** Translate commercial aviation challenge-response checklists and sterile-cockpit rules into concrete multi-agent handoff protocols and silent failure traps.
14. **`ant-pheromone-evaporation-to-cache`:** Map biological trail decay rates onto bounded agent working memory (`VentedScratchpad` / relational edge pruning) so stale assumptions evaporate unless reinforced by verified receipts.
