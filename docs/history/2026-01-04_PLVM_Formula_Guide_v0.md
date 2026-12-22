> **Historical document (v0, 4 January 2026).** This is the first written specification of PLVM, preserved unedited to record the project's origin. It differs from the current model (v3) in:
> - P_lambda weights: v0 uses 0.25/0.15/0.15/0.15/0.10/0.20 with an H_m·H_s term; v3 uses 0.35/0.20/0.10/0.20/0.15/0.30, normalised by 1.30
> - M_network: v0 uses 1 + N[0.5(κ−1) + 0.3N]; v3 uses 1 + 0.4(N/N_base)^1.4
> - M_multiple: v0 uses full Π capture; v3 uses a conservative 0.3× capture
> - M_buyback: in v0, dropped in v3 for pre-profit platforms
> - DCF: v0 uses (1+g)^t constant growth; v3 uses sequential compounding with a declining growth path
>
> The Apple 2013 and NVIDIA 2015 examples were scored in 2026, with knowledge of the outcomes. They are illustrations, not out-of-sample tests. The "~$3,800 equivalent" Apple figure has not been verified against split-adjusted prices.

# Power Law Valuation Model (PLVM)
## A Mathematical Framework for Valuing Platform and Network Effect Businesses

---

## Master Equation

$$V = V_{DCF} \cdot \left[1 + P_\lambda \cdot (M_{total} - 1)\right]$$

Where:
- **V** = Intrinsic Value per Share
- **V_DCF** = Traditional DCF Value
- **P_λ** = Power Law Probability (likelihood of winner-take-most dynamics)
- **M_total** = Total Power Law Multiplier

---

## Component 1: Power Law Probability (P_λ)

$$P_\lambda = 0.25N + 0.15S' + 0.15(H_m \cdot H_s) + 0.15C' + 0.10K' + 0.20\Pi$$

| Variable | Name | Range | Description |
|----------|------|-------|-------------|
| **N** | Network Effect Score | [0, 1] | Strength of direct/indirect network effects |
| **S'** | Switching Cost Factor | [0, 1] | min(Switching_Cost_Growth × 10, 1) |
| **H_m** | Hidden Business Margin | [0, 1] | Margin of emerging/hidden business segment |
| **H_s** | Hidden Business Share | [0, 1] | Potential revenue share of hidden business |
| **C'** | Concentration Factor | [0, 1] | max(Market_Concentration_Trend, 0) |
| **K'** | Capital Return Factor | [0, 1] | min(FCF_Yield × 10, 1) |
| **Π** | Platform Position | [0, 1] | Product (0) vs Platform (1) classification |

### Interpretation:
- **P_λ > 0.6**: Strong power law dynamics expected
- **P_λ 0.4-0.6**: Mixed; use blended estimate
- **P_λ < 0.4**: Traditional DCF likely appropriate

---

## Component 2: Traditional DCF (V_DCF)

$$V_{DCF} = \frac{\sum_{t=1}^{T} \frac{E_0 \cdot (1+g)^t}{(1+r)^t} + \frac{E_0 \cdot (1+g)^T \cdot (1+g_\infty)}{(r-g_\infty) \cdot (1+r)^T}}{Shares}$$

| Variable | Description | Typical Range |
|----------|-------------|---------------|
| **E₀** | Base Earnings (Revenue × Margin) | - |
| **g** | Growth Rate | 5-15% |
| **g_∞** | Terminal Growth | 2-3% |
| **r** | WACC | 8-12% |
| **T** | Projection Period | 10 years |

---

## Component 3: Power Law Multipliers

$$M_{total} = M_{network} \times M_{mix} \times M_{multiple} \times M_{buyback}$$

### 3.1 Network Effect Multiplier

$$M_{network} = 1 + N \cdot \left[0.5(\kappa - 1) + 0.3N\right]$$

Where: $\kappa = 1 + 0.5N$ (Metcalfe exponent)

**Captures**: Value scales superlinearly with network size (Metcalfe's Law adjustment)

| N (Network Score) | κ | M_network |
|-------------------|---|-----------|
| 0.00 | 1.00 | 1.000 |
| 0.25 | 1.125 | 1.034 |
| 0.50 | 1.25 | 1.138 |
| 0.75 | 1.375 | 1.309 |
| 1.00 | 1.50 | 1.550 |

---

### 3.2 Business Mix Multiplier

$$M_{mix} = 1 + P_e \cdot H_s \cdot \left(\frac{H_m}{m} - 1\right)$$

Where: $P_e = 0.3 + 0.5 \cdot H_s$ (emergence probability)

**Captures**: Optionality from hidden high-margin business segments

| Example | H_m | H_s | m (base) | P_e | M_mix |
|---------|-----|-----|----------|-----|-------|
| Apple Services | 70% | 25% | 28% | 0.425 | 1.159 |
| AWS in Amazon | 65% | 40% | 8% | 0.50 | 2.425 |
| NVIDIA Data Center | 65% | 60% | 20% | 0.60 | 2.350 |

---

### 3.3 Multiple Re-Rating Multiplier

$$M_{multiple} = 1 + \Pi \cdot \left(\frac{\mu_p}{\mu_b} - 1\right)$$

| Variable | Description | Typical Value |
|----------|-------------|---------------|
| **Π** | Platform Position Score | [0, 1] |
| **μ_p** | Platform Multiple | 25-35x |
| **μ_b** | Base (Hardware) Multiple | 12-18x |

**Captures**: Multiple expansion from product → platform re-classification

| Π (Platform Score) | μ_p/μ_b = 2.0 | μ_p/μ_b = 2.5 |
|--------------------|---------------|---------------|
| 0.00 | 1.00 | 1.00 |
| 0.25 | 1.25 | 1.375 |
| 0.50 | 1.50 | 1.75 |
| 0.75 | 1.75 | 2.125 |
| 1.00 | 2.00 | 2.50 |

---

### 3.4 Buyback Multiplier

$$M_{buyback} = \frac{1}{(1-K)^T \cdot (1 - R \cdot K)}$$

| Variable | Description | Typical Value |
|----------|-------------|---------------|
| **K** | Annual Buyback Rate (FCF Yield) | 3-8% |
| **T** | Time Horizon | 10 years |
| **R** | Reflexivity Factor | 0.15 |

**Captures**: Share count reduction + reflexive feedback loop (outperformers buy back more)

| K (Buyback Rate) | T=10, R=0.15 | Effective Share Reduction |
|------------------|--------------|---------------------------|
| 2% | 1.249 | 18% |
| 5% | 1.683 | 40% |
| 8% | 2.351 | 58% |

---

## Complete Worked Example: Apple 2013

### Input Parameters

| Category | Parameter | Value |
|----------|-----------|-------|
| **Financials** | Revenue | $170B |
| | Operating Margin | 28% |
| | Shares Outstanding | 940M |
| | Current Price | $450 |
| **DCF Inputs** | Growth Rate (g) | 8% |
| | Terminal Growth (g_∞) | 2.5% |
| | WACC (r) | 10% |
| | Projection Years (T) | 10 |
| **Power Law Metrics** | Network Effect (N) | 0.75 |
| | Switching Cost Growth (S) | 8% |
| | Hidden Margin (H_m) | 70% |
| | Hidden Share (H_s) | 25% |
| | Concentration Trend (C) | 0.60 |
| | Capital Return (K) | 5% |
| | Platform Position (Π) | 0.65 |

### Step-by-Step Calculation

**Step 1: Power Law Probability**
```
P_λ = 0.25(0.75) + 0.15(0.80) + 0.15(0.70×0.25) + 0.15(0.60) + 0.10(0.50) + 0.20(0.65)
P_λ = 0.1875 + 0.12 + 0.02625 + 0.09 + 0.05 + 0.13
P_λ = 0.604 (60.4%)
```

**Step 2: Traditional DCF**
```
E₀ = $170B × 28% = $47.6B
V_DCF = $1,034 per share (standard DCF calculation)
```

**Step 3: Power Law Multipliers**
```
M_network = 1 + 0.75 × [0.5(1.375-1) + 0.3(0.75)] = 1.309
M_mix = 1 + (0.3+0.5×0.25) × 0.25 × (0.70/0.28 - 1) = 1.159
M_multiple = 1 + 0.65 × (30/15 - 1) = 1.650
M_buyback = 1 / [(0.95)^10 × (1 - 0.15×0.05)] = 1.683

M_total = 1.309 × 1.159 × 1.650 × 1.683 = 4.215
```

**Step 4: Final Valuation**
```
V = $1,034 × [1 + 0.604 × (4.215 - 1)]
V = $1,034 × [1 + 0.604 × 3.215]
V = $1,034 × 2.942
V = $3,042 per share
```

### Results Summary

| Metric | Value |
|--------|-------|
| Traditional DCF Value | $1,034 |
| Power Law Probability | 60.4% |
| Total Multiplier | 4.22x |
| **PLVM Intrinsic Value** | **$3,042** |
| Current Price (2013) | $450 |
| Implied Upside | +576% |
| **Actual 2025 Outcome** | **~$3,800 equivalent** |

The model predicted $3,042 vs actual ~$3,800 — capturing 80% of the actual appreciation that traditional DCF completely missed.

---

## Quick Reference: Typical Values by Company Type

| Company Type | P_λ | M_total | Premium over DCF |
|--------------|-----|---------|------------------|
| Traditional Manufacturing | 0.15 | 1.1-1.2 | 5-15% |
| Consumer Staples | 0.20 | 1.2-1.3 | 10-20% |
| SaaS (early stage) | 0.45 | 1.5-2.0 | 30-60% |
| Platform (mature) | 0.65 | 2.0-3.0 | 70-150% |
| Network Dominant | 0.80 | 3.0-5.0 | 150-350% |

---

## Metric Measurement Guide

### Network Effect Score (N)

| Score | Characteristics | Examples |
|-------|-----------------|----------|
| 0.0-0.2 | No/weak network effects | Commodity products |
| 0.2-0.4 | Mild indirect effects | Traditional retail |
| 0.4-0.6 | Moderate platform dynamics | Early-stage SaaS |
| 0.6-0.8 | Strong ecosystem lock-in | iOS, Windows, CUDA |
| 0.8-1.0 | Dominant network monopoly | Google Search, social networks |

**How to measure**: User growth elasticity, engagement curves, developer ecosystem size, API call growth

### Switching Cost Growth (S)

| Rate | Characteristics |
|------|-----------------|
| 0-2% | Static switching costs |
| 2-5% | Moderate accumulation |
| 5-10% | Strong lock-in building |
| 10-15% | Exceptional (data/workflow dependent) |

**How to measure**: Cohort retention curves over time, multi-product adoption rates, data accumulation

### Platform Position (Π)

| Score | Characteristics |
|-------|-----------------|
| 0.0-0.3 | Pure product company |
| 0.3-0.5 | Product with some platform elements |
| 0.5-0.7 | Hybrid (Apple in 2013) |
| 0.7-0.9 | Platform-first with products |
| 0.9-1.0 | Pure platform (no first-party products) |

**How to measure**: GMV/Revenue ratio, third-party developer count, API revenue share

---

## Limitations and Caveats

1. **Metric subjectivity**: The six input metrics require judgment to estimate
2. **Calibration period**: Multiplier formulas calibrated on 2010-2025 data
3. **Regime changes**: Power law dynamics can reverse (see: Craigslist, MySpace)
4. **Not for all companies**: Model adds noise for P_λ < 0.3 companies
5. **Terminal value sensitivity**: Still relies on DCF terminal assumptions

---

## Formula Summary Card

```
┌─────────────────────────────────────────────────────────────────┐
│                    PLVM QUICK FORMULA CARD                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  V = V_DCF × [1 + P_λ × (M_total - 1)]                         │
│                                                                 │
│  P_λ = 0.25N + 0.15S' + 0.15(H_m·H_s) + 0.15C' + 0.10K' + 0.20Π│
│                                                                 │
│  M_total = M_network × M_mix × M_multiple × M_buyback          │
│                                                                 │
│  M_network  = 1 + N·[0.5(κ-1) + 0.3N],  κ = 1 + 0.5N          │
│  M_mix      = 1 + (0.3+0.5H_s)·H_s·(H_m/m - 1)                 │
│  M_multiple = 1 + Π·(μ_p/μ_b - 1)                              │
│  M_buyback  = 1 / [(1-K)^T·(1-0.15K)]                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```
