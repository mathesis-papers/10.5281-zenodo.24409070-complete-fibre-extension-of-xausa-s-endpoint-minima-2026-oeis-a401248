# Complete-fibre extension of Xausa's endpoint minima (2026)

OEIS A401248, Formulas, Conjectures 1 and 2 (October 28, 2026).

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

For every positive integer, the first and last maximal 2-dense divisor blocks
attain the minimum block length. More generally, for every real threshold
`t >= 1`, every maximal block is a disjoint union of complete scaled divisor
sets of the largest `t`-dense divisor `u`. All block lengths are positive
multiples of `tau(u)`, and the endpoint lengths equal `tau(u)`.

The note extends the endpoint-minimum theorem of Paolo Xausa and Claude AI
(October 28, 2026, Theorem 2 and Corollary 7 of
[Minimal 2-dense sublists of divisors: A401248 and A401249](https://oeis.org/A401248/a401248.pdf))
to complete dense-factor fibre partitions and block-length divisibility for
all real thresholds `t >= 1`. Their theorem already gives the endpoint minima
for thresholds at least two, including the odd-divisor counterpart.
The [OEIS edit history](https://oeis.org/history?seq=A401248) preserves the
original attribution and link. The note also credits
Rungta's binary-fibre proofs, Hartmut F. W. Höft's 2025 geometric correspondence
(linked in OEIS in 2026), and Google DeepMind's 2026 divisor-pair block-count
theorem. A237271 is identified using those existing characterizations;
a new geometric derivation is not part of the claim.

Further written corollaries give weighted divisor sums, the greatest common
divisor of block lengths, block-start descriptions in A379288, its strict-close
divisor criterion, and the general complementary-pair parity criterion.
The square and hexagonal specializations credit Kenta Kitamura (August 13,
2026). The initial block start is 1; formulas counting only actual adjacent
predecessor pairs need an additional 1.

## Files and build

- `note.tex`: self-contained LaTeX, with its bibliography included.
- `note.pdf`: readable mathematical note.
- `verify.py`: Python 3 standard-library finite checks, using integer comparisons.
- `checks.json`: expected output for the default finite range.
- `metadata.json`: authors, license and covered problem identifiers.
- `coverage.json`: exact statement scopes and source attribution.

Build with **Tectonic 0.17.0**:

```sh
tectonic note.tex
```

Alternatively, use a standard TeX distribution with the packages named in the
source, and run:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

The bibliography is inline, so no BibTeX step or external `.bib` file is needed.

## Finite checks

```sh
python3 verify.py --limit 10000 > checks-reproduced.json
cmp checks.json checks-reproduced.json
```

The default checks enumerate every `n` from 1 through 10000 for thresholds
`1, 3/2, 2, 5/2, 3, 5`. They compare the complete divisor partition with
the independent largest-dense-divisor construction, test the whole-fibre
partition and its divisibility consequence, and test the binary-fibre
count and sum identities and divisor-pair block count when `t = 2`.
They also check weighted sums for powers 0, 1 and 2, the gcd and block-count
bounds, the parity criterion at every threshold, and the block-start and
strict-close-divisor characterizations at threshold two.

## Mathematical coverage

The unbounded real-threshold theorem and divisibility statement have complete
written proofs in the note. The pinned
[TwoDenseDivisorBlockMinimum.lean](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMinimum.lean)
contains `result` (first-block minimum for all positive integers),
`block_card_ge_of_dense_factor` (dense-copy lower bound), and
`first_block_min_of_dense_factor` (first-block bound under dense/rough hypotheses).
[TwoDenseDivisorBlocksPalindrome.lean](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlocksPalindrome.lean)
contains `row_palindrome` and `row_sum`.
[TwoDenseDivisorBlockMaximum.lean](https://github.com/the-omega-institute/trureturing/blob/b0f7c01b01511ea00428c1b6edad5dd2b372eaf8/D5/S3/Factorization/TwoDenseDivisorBlockMaximum.lean)
contains `result`, the maximum binary-count formula.
[Google DeepMind's count file](https://github.com/google-deepmind/alphaproof-nexus-results/blob/42f344cfa9d57154f36e6b9bef1f71760a438c54/APNOutputs/OEIS/oeis_a237271_conjecture_2.lean)
contains `target_theorem_0`, equality of the arithmetic pair and block counts.
[Kitamura's standalone file](https://github.com/KitaKen1/oeis-a237271-square-hexagonal-parity/blob/430c09114d4ad3a3a2654b9816c8bfdc3cdf38de/lean4web/OeisA237271ParityLean4Web.lean)
contains `OeisA237271.conjecture_4` and `OeisA237271.conjecture_5`, arithmetic
parity for positive squares and hexagonal numbers. Neither of these external
arithmetic files defines the geometric symmetric representation.
The finite range in `checks.json` is supplementary evidence, not a substitute
for the written proof of the universal assertions.

## License

Copyright 2026 Haobo Ma and Wenlin Zhang. This note and its accompanying
original code and metadata are licensed under **CC BY 4.0** (`cc-by-4.0`).
The cited OEIS entries and attributed mathematical comments retain their
source attribution and applicable terms. No OEIS source file is redistributed
in this package.
