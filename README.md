# Complete-fibre extension of Xausa's endpoint minima (2026): OEIS A401248, Formulas, Conjectures 1 and 2 (October 28, 2026)

**Authors:** Haobo Ma, Wenlin Zhang

For Omar E. Pol's OEIS A401248 (Formulas, Conjectures 1 and 2, October 28, 2026), we extend the endpoint-minimum theorem of Xausa and Claude AI (October 28, 2026) to complete dense-factor fibres, strengthening Hriday Rungta's divisor-block identities (2026). For every real t >= 1 and positive integer n, let u be the largest divisor of n whose consecutive divisors have ratio at most t. Each maximal t-dense block of divisors of n is a disjoint union of complete copies of D(u), scaled by divisors of n/u. Thus every block length is a positive multiple of tau(u), and the first and last lengths equal tau(u). The proof uses the classical dense/rough divisor decomposition and an elementary argument that a dense copy cannot cross a block boundary.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24409071](https://doi.org/10.5281/zenodo.24409071)
- Concept DOI: [https://doi.org/10.5281/zenodo.24409070](https://doi.org/10.5281/zenodo.24409070)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [oeis-a401248-first-two-dense-divisor-block-minimum](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a401248-first-two-dense-divisor-block-minimum?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Complete-fibre extension of Xausa's endpoint minima (2026): OEIS A401248, Formulas, Conjectures 1 and 2 (October 28, 2026). Mathesis, version 3. https://doi.org/10.5281/zenodo.24409071

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Lemma (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
