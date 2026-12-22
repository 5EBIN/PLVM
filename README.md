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

## Results

| Moment | v2 paper (P(intrinsic > market)) | v3 point-in-time |
|---|---|---|
| IPO, $7.9B | 43%, Hold | 45%, Hold |
| +1 month, $12.8B | 1%, Trim | 72%, Buy (miss) |
| Trough, $4.5B | 89%, Buy | 92%, Buy |
| Post-Blinkit, $4.5B | 90%, Buy (used FY23 data) | 90%, Buy |

This is one company, so the results are illustrative rather than validation. The walk-forward table in notebook 03 is where the real test happens once it's filled in.

## Run

Run on Kaggle or Colab with no internet needed; notebook 03 compiles `src/plvm.cpp` with g++ -O3 -fopenmp. Input scores are judgement scores taken from filings, and figures marked VERIFY need checking against the source documents.

## Author

Sebin Shaiju, VIT Vellore

## License and citation

Code and notebooks are released under the MIT License (see LICENSE).

If you use or build on PLVM, please cite this repository (GitHub's "Cite this repository" button, or CITATION.cff).
