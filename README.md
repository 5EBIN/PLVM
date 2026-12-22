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
| Dec 2026 | v3: audited v2 for look-ahead bias, rebuilt the engine in C++/OpenMP (notebook 03) |
| Dec 2026 | v4: live walk-forward on 14 US platform IPOs from SEC filings, prospectus facts and daily prices, against a DCF-only baseline (notebook 04) |

## Repository layout

- `notebooks/`: the PLVM notebooks (v1, v2 run, v3 engine and Zomato case, v4 multi-IPO walk-forward) and their figures
- `results/v4_1/`, `results/v4_2/`: walk-forward results, extracted prospectus facts (with quotes) and charts for each run
- `data/plvm_v4_cache.zip`: frozen copy of every fetched filing, prospectus and price series used by v4, for exact reproduction
- `src/`: the C++/OpenMP engine (`plvm.cpp`) and the three-moment re-run script
- `docs/history/`: early project documents, preserved unedited

## Notebooks

| Notebook | What it is | Status |
|---|---|---|
| `01_PLVM_v1_original.ipynb` | First complete version, single moment plus a three-moment extension | Historical |
| `02_PLVM_paper_v2_run.ipynb` | v1 plus the exact run behind the v2 write-up; reproduces its numbers with seed 42 | Historical, known issues below |
| `03_PLVM_v3_cpp_walkforward.ipynb` | C++/OpenMP engine, point-in-time Zomato case study, thread-scaling benchmark | **Current** (engine, case study) |
| `04_PLVM_v4_live_walkforward.ipynb` | Live, mechanical walk-forward on 14 US platform IPOs vs a DCF-only baseline | **Current** (test) |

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

Engine (Kaggle, 4 threads): multi-threaded C++/OpenMP, 5.0M draws/s at 1e7 draws, 3.4x vectorised NumPy; scales 2.5x from 1 to 4 threads; matches NumPy within 0.02% at P50; bit-identical across thread counts.

## Honest assessment

- Single company, so this is a case study, not validation. Trough and Post-Blinkit are effectively one call.
- At the only moment where DCF and PLVM disagreed (+1 month), DCF alone (implying trim) was right and PLVM (buy) was wrong. On this case the platform premium did not add value.
- The +1 month result depends on Q1 FY22 revenue: ₹844 Cr (reported 10 Aug 2021) x 4 = ₹3,376 Cr, so the miss stands.

## v4: walk-forward on 14 US platform IPOs

Universe (fixed before fetching): ETSY, SNAP, UBER, LYFT, PINS, ABNB, DASH, BMBL, RBLX, CPNG, TDUP, HOOD, RENT, CART, RDDT. ABNB was skipped (only one pre-IPO fiscal year in XBRL).

- **Financials:** SEC XBRL `companyfacts`, fiscal years ending before the IPO, earliest filing only.
- **Prospectus facts:** the final 424B4 from EDGAR; fixed rules extract GMV / gross bookings (take rate → Pi), stated market share (→ C') and segment count (→ H, Hs). Every value is logged with its quoted sentence.
- **Prices:** yfinance; 1y and 2y returns from the first close.
- **Scores and DCF:** pre-specified formulas and one DCF template for every company.

| Signal | 1y Spearman ρ (p) | 2y Spearman ρ (p) |
|---|---|---|
| DCF only | −0.01 (0.97) | +0.36 (0.21) |
| PLVM, reduced (no prospectus facts) | +0.00 (0.99) | +0.39 (0.17) |
| PLVM, full | +0.10 (0.72) | +0.42 (0.14) |

n = 14; significance at p < 0.05 needs |ρ| ≥ ~0.53. **No signal shows a significant edge.** Full PLVM ranks slightly best, but the difference is within noise.

**Run log (all runs reported):**
- v4.0: a 120-day filing window built only 1 company (S-1s aren't XBRL-tagged). Discarded.
- v4.1: window widened to the first 10-K; share counts fixed. Extraction audit found errors: SNAP's "government" matched as GOV, UBER picked a 2016 figure, DASH picked a sub-market share (`results/v4_1/`).
- v4.2: acronyms case-sensitive, amounts for the last pre-IPO year preferred, smallest stated share used (`results/v4_2/`). These fixes were made after v4.1 results were seen; both are kept.

**Limitations:** prospectus facts were found for only 4 companies (take rate) and 1 (market share), so most full-model inputs remain neutral constants; PLVM's probability saturates near 1 − p_fail for many companies; the single DCF template overstates very fast growers (e.g. CPNG). Indian and UK IPOs need PDF extraction (next phase).

## Run

Notebook 03 runs on Kaggle or Colab with no internet and compiles `src/plvm.cpp` with g++ -O3 -fopenmp. Notebook 04 needs internet (SEC and yfinance) on the first run; to reproduce exactly, unzip `data/plvm_v4_cache.zip` into `cache/` next to the notebook. Input scores are judgement scores taken from filings, and figures marked VERIFY need checking against the source documents.

## Author

Sebin Shaiju, VIT Vellore

## License and citation

Code and notebooks are released under the MIT License (see LICENSE).

If you use or build on PLVM, please cite this repository (GitHub's "Cite this repository" button, or CITATION.cff).
