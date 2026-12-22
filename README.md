# PLVM: Power Law Valuation Model

A hybrid DCF for platform companies: a fixed consensus DCF anchor plus a probability-weighted power-law platform premium, with Monte Carlo over six platform inputs (N, S', H, C', K', Pi).

    V = V_DCF x [1 + P_lambda x (M_network x M_mix x M_multiple - 1)]

Case study: Zomato (IPO July 2021).

## Timeline

| When | Stage |
|---|---|
| 4 Jan 2026 | First written PLVM spec: master equation, six P_lambda inputs, four multipliers; Apple (2013) illustration (`docs/history/2026-01-04_PLVM_Formula_Guide_v0.md`) |
| May 2026 | Zomato pre-IPO case study: Monte Carlo over PLVM inputs only, MLE-calibrated priors, Bayesian H_s update, v2 write-up (notebooks 01, 02) |
| Sep 2026 | Paused building to study the underlying maths: probability and expected value, Taylor series, compounding, mixture models, stochastic calculus (for comparison with Black–Scholes) and calibration |
| Dec 2026 | v3: audited v2 for look-ahead bias, rebuilt the engine in C++/OpenMP, added a point-in-time walk-forward test (notebook 03) |

## Repository layout

- `notebooks/`: the three PLVM notebooks (v1, v2 run, v3 walk-forward) and their figures
- `src/`: the C++/OpenMP engine (`plvm.cpp`) and the three-moment re-run script
- `docs/history/`: early project documents, preserved unedited

## Notebooks

| Notebook | What it is | Status |
|---|---|---|
| `01_PLVM_v1_original.ipynb` | First complete version, single moment plus a three-moment extension | Historical |
| `02_PLVM_paper_v2_run.ipynb` | v1 plus the exact run behind the v2 write-up; reproduces its numbers with seed 42 | Historical, known issues below |
| `03_PLVM_v3_cpp_walkforward.ipynb` | C++/OpenMP engine, comparables and figures dated to each moment, walk-forward test | **Current** |

## What changed in v3, and why

1. **Look-ahead bias.** Comparables must have listed before each moment's date. v1 and v2 used Grab, Paytm, Nykaa, GoTo and Swiggy, which all listed after Zomato. The Aug 2022 moment also used FY23 revenue, which wasn't public yet.
2. **DCF.** Negative free-cash-flow years are now discounted, where earlier versions skipped them.
3. **One engine.** C++ and NumPy implementations produce matching results, with an automatic parity test and identical output for any thread count.
4. **Noise term.** Now a stated assumption (0.20), with a sensitivity table. It was previously derived from outcome-scored comparables, which is circular.
5. **Generated text.** All printed numbers and signals are generated from results, and Buy/Trim thresholds are fixed in advance.

## Results (Kaggle run, seed 42)

| Moment | Market cap | DCF alone | PLVM EV | P(intrinsic > mkt) | PLVM signal | What happened |
|---|---|---|---|---|---|---|
| IPO, Jul 2021 | $7.9B | $5.1B | $7.3B | 45% | Hold | +53% day 1, later fell |
| +1 month, Aug 2021 | $12.8B | $9.1B | $14.6B | 72% | Buy (miss) | fell to $4.5B |
| Trough, Jul 2022 | $4.5B | $10.3B | $16.1B | 92% | Buy | recovered |
| Post-Blinkit, Aug 2022 | $4.5B | $8.4B | $16.2B | 90% | Buy | recovered |

Engine: C++/OpenMP, 1.35x vectorised NumPy at 1e7 draws; matches NumPy within 0.02% at P50; bit-identical across thread counts.

## Honest assessment

- Single company, so this is a case study, not validation. Trough and Post-Blinkit are effectively one call.
- At the only moment where DCF and PLVM disagreed (+1 month), DCF alone (implying trim) was right and PLVM (buy) was wrong. On this case the platform premium did not add value.
- The +1 month result depends on Q1 FY22 revenue (₹844 Cr x 4), still marked VERIFY.
- Next: walk-forward over 8–10 platform IPOs, each scored from its own prospectus, ranked against a DCF-only baseline.

## Run

Run on Kaggle or Colab with no internet needed; notebook 03 compiles `src/plvm.cpp` with g++ -O3 -fopenmp. Input scores are judgement scores taken from filings, and figures marked VERIFY need checking against the source documents.

## Author

Sebin Shaiju, VIT Vellore

## License and citation

Code and notebooks are released under the MIT License (see LICENSE).

If you use or build on PLVM, please cite this repository (GitHub's "Cite this repository" button, or CITATION.cff).
