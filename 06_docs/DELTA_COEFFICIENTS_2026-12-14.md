# Two Δ masses and the coefficient b in Heim’s equation (14b)

14 December 2026 · Stage 76 · [German analysis and assumptions](DELTA_INTERVALL_2026-12-14.md) · [Source locations](../03_notes/ORDER_LIMIT_SOURCES_2026-12-14.md)

**An open question for anyone with access to an early listing.** Which
values of a, b and C were used for o⁺⁺ in the calculation behind the
Δ table? A single worked example with k=2, P=Q=3, κ=0 and q=2 would
help distinguish the formula in the typescripts from a later implementation.

## The two entries

The two largest mass residuals in our reconstruction had opposite signs.
Checking the page images revealed a transposition of the fractional parts
between versions. All values below are theoretical masses in MeV.

| Source | N=134, K_B=59 | N=137, K_B=38 |
|---|---:|---:|
| [J0033, V a, PDF p. 55](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=55) | 1949.3571 | 1965.2695 |
| [J0032, V a, PDF p. 46](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=46) | 1949.3571 | 1965.2695 |
| [IGW 2003, V b, PDF p. 7](https://heim-theory.com/wp-content/uploads/2026/03/G_Ausgewaehlte_Ergebnisse.pdf#page=7) | 1949.2695 | 1965.3571 |
| [Wessel, Python table, lines 287–288](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/g_tables.py#L287-L288) | 1949.2695 | 1965.3571 |
| Our calculation at the common midpoint | 1949.354497 | 1965.266820 |

The Python table accurately reflects the 2003 edition for these entries.
With the two typescript masses the residuals change from +85.00 and
−90.28 keV to −2.60 and −2.68 keV. Omitting both rows leaves the common
interval for b unchanged. Both occupations still violate (9b).

## The workbook gives a useful cross-check on a

In [J0033, PDF p. 20](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=20)
and [J0032, PDF p. 14](https://heim-theory.com/wp-content/uploads/2026/07/J0032-Heim_Ausgewaehlte-Ergebnisse-a.pdf#page=14),
we read η₁₁ multiplying the binomial coefficient for choosing two in (14a).
In [workbook 0.4](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/downloads/Heim_1989_Massenformel_0.4.xlsm),
sheet `Elementarteilchen`, cell D120 uses **η₁₁η₁₂** at this position.
We first inferred this candidate from the Δ rows in [stage 75](https://github.com/DASAElektronik/Heim_Theorie/blob/7f6ba16c1f9248ef5a6f5b4e129498ed34fc4bfb/06_docs/DELTA_INTERVALL_2026-12-14.md).
The workbook documents the choice in a later implementation. Its presence
there does not identify the program that produced the tables.

D120 also uses P²(4−k)/(4k), which follows by expanding (14a) with
3ω=4c. The [Python expression](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/python/anregung_ab_initio.py#L134-L140)
uses P²(1−(k−1)/4)/k. These differ by P²/(4k) before the common divisor.
The difference vanishes for P=0, including the Λ case.

For our Δ case D119 gives X=1. Setting k=q=2, P=3 and κ=0 in D120 yields

$$
a=\frac{9/4+\pi/4-3\eta_{11}\eta_{12}}{\eta_{22}^{5/2}}
  \simeq 0.179083851604874.
$$

D121 uses aN/(N+1)+bN. The named offset for q=2 occurs in D68 in the
calculation of N₃. It does not enter the formulas for C, b or a in D117:D120.

## Why a factor of ten falls short

We evaluated the formulas in D117 and D118 with the **J0033** value
1/α=137.03604095 and the printed W₀ and Nᵢ for the resonance calculation.
This is a substitution into the formulas. The workbook selects α separately
in D10. We did not execute its macros or use its cached output.

| Quantity | Value |
|---|---:|
| C, from D117 | 0.000135247632331 |
| b+C, before the final subtraction in D118 | 0.017884852048714 |
| b, after subtraction | 0.017749604416384 |
| b, inferred from all twelve resonances at the a above | (0.001653218208492, 0.001653219309314] |
| Trial value (b+C)/10−C | 0.001653237572541 |

The interval uses the z=0 assignment, the sequential sign changes in
(16), nonnegative shifted occupations, and tolerances of 0.1 MeV in
mass and 0.5 in K_B. We applied (9a–d) separately. Five of twelve
occupations pass all four bounds. The table supplied the constraints
on b, so the residuals measure internal consistency.

Consider a multiplier s applied to **b+C** before subtracting C.
The twelve rows require 0.09999891729 < s ≤ 0.09999897884, rounded.
Because P²+1=10 appears in (14b), we tested s=0.1 after seeing
these numbers. The trial misses the upper edge by 16.59 interval widths.
Only N=44 and 71 still meet both numerical tolerances in either edition.
This calculation supplies no evidence that a specific factor was dropped.

The independently tabulated upper orders in [J0033, Appendix B, PDF p. 60](https://heim-theory.com/wp-content/uploads/2026/07/J0033-Heim_Ausgewaehlte-Ergebnisse-b.pdf#page=60)
provide a second check. For each charge we kept the corresponding
workbook expression for a, the real bounds in (9) and the condition
L ≤ root of (15a) < L+1. The endpoints below are rounded.

| State | Printed L | Required s, lower end open | Required s, upper end closed |
|---|---:|---:|---:|
| o⁺⁺ | 35510 | 0.100012150 | 0.100014754 |
| o⁺ | 5115 | 1.000236718 | 1.000418894 |
| o⁻ | 5102 | 1.000054394 | 1.000236998 |
| o⁰ | 5551 | 1.000123078 | 1.000283603 |

For o⁺⁺ the two constraints are disjoint. The trial gives L≈35515.67,
whereas the midpoint inferred from the twelve rows gives L≈35516.07.
The other three charge states point to a multiplier near one.
A common rescaling of the whole P=3 sector fails this check.

## Reproduction

[Code](../scripts/audit_delta_slope.py) · [Numerical results](../05_analysis/delta_slope.json) ·
[Tests](../tests/test_delta_slope.py) · [Twelve individual rows](../05_analysis/eta_product_results.json)

From the repository root, with Python and NumPy installed, run

~~~text
python scripts/audit_eta_product.py --check
python scripts/audit_delta_slope.py --check
~~~

For an optional read-only check, append `--workbook PATH_TO_XLSM` to
the second command. The source copy matches Git blob
`a7b98398ecb7dd1cb6b9822087e82402f2afa170` in Wessel’s repository
at commit `887848b`. The check verifies the file hash, defined names
and selected formula terms. The numerical test evaluates the reduced
expressions in Python. The original workbook is unchanged.
