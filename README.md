# Zenas BioPharma (NASDAQ: ZBIO) — Risk-Adjusted SOTP Valuation & Quantitative Execution

## Overview
This repository contains the fundamental valuation model and quantitative technical analysis prepared for a healthcare sector equity pitch at the **Lincoln Student Managed Investment Fund (LSMIF)**. 

Because Zenas BioPharma is a clinical-stage autoimmune biopharmaceutical company with minimal trailing revenue and negative near-term free cash flow, a conventional 5-year DCF is unsuitable. Instead, this project combines a **Risk-Adjusted Peak Sales Sum-of-the-Parts (SOTP)** valuation framework with a **Python-based technical and volatility risk analysis** to define entry zones and stop-loss parameters.

* **Current Share Price:** $26.35
* **Market Capitalisation:** ~$1,177.8M *(Sub-$5B Small/Mid-Cap Mandate)*
* **12-Month Implied Target Price:** **$70.81** (**+168.7% Upside**)
* **Balance Sheet Cushion:** $647.1M Cash & Investments (Q3 2026 10-Q) | Cash Runway into **Q2 2029**

---

## 1. Fundamental Valuation (Risk-Adjusted SOTP Model)
Data was sourced from Zenas BioPharma's Q3 2026 financial filings and the **Bloomberg Terminal** (`DES`, `FA`, `RV`, `EE`).

With **$647.1M in cash and investments** (~$14.44/share, representing ~55% of current market capitalisation), the market implies an Enterprise Value of roughly **$532M** for ZBIO's late-stage pipeline. To value the clinical assets, peak commercial sales estimates were weighted by clinical phase-transition **Probability of Success (PoS)** haircuts, multiplied by peer EV/Peak Sales multiples, and discounted back 3.5 years at a **12.0% Biotech WACC**:

| Drug & Indication | Clinical Stage & Catalyst | Est. Peak Sales ($M) | Prob. of Success (PoS) | Risk-Adj. Peak Sales ($M) | EV / Peak Sales Multiple | Implied Peak Value ($M) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Obexelimab (IgG4-RD)** | BLA Filed (FDA PDUFA: May 27, 2027) | $750.0M | 85.0% | $637.5M | 3.5x | $2,231.3M |
| **Orelabrutinib (Progressive MS)** | Phase 3 | $600.0M | 55.0% | $330.0M | 3.0x | $990.0M |
| **Obexelimab (SLE / Lupus)** | Phase 2 (Topline Readout: Q4 2026) | $500.0M | 35.0% | $175.0M | 3.0x | $525.0M |
| **Total Undiscounted Pipeline** | | | | **$1,142.5M** | | **$3,746.3M** |

### Valuation Bridge
* **Present Value of Pipeline (3.5 yrs @ 12.0% WACC):** $2,519.6M
* **(+) Q3 2026 Cash & Investments:** +$647.1M
* **(-) Total Debt:** -$1.5M
* **Implied Fair Market Capitalisation:** **$3,165.2M**
* **Diluted Shares Outstanding:** 44.7M
* **Implied Target Share Price:** **$70.81** (+168.7% upside)

*Note: The Excel workbook also includes a 2-way sensitivity matrix stress-testing the implied share price across WACC assumptions (10.0%–14.0%) and IgG4-RD peak sales scenarios ($550M–$950M).*

---

## 2. Quantitative Technical & Risk Analysis
To pair fundamental conviction with disciplined trade execution, a Python script (`yfinance`, `pandas`, `matplotlib`) was built to evaluate price structure, momentum, and volatility relative to the **SPDR S&P Biotech ETF (`XBI`)**:

![ZBIO Technical Setup and Trade Execution](ZBIO_Technical_Chart.png)

* **Trend & Support Structure:** ZBIO has established a clear consolidation channel between **$24.00–$25.50 support** (aligned with the rising 200-day SMA at ~$25.00) and **$28.75 resistance**.
* **Momentum:** A 14-day RSI reading near ~40 indicates neutral-to-oversold momentum ahead of Q4 2026 clinical catalysts (Phase 2 SunStone SLE and Phase 1 ZB021 readouts).
* **Trade Execution & Stop-Loss:** Accumulating on pullbacks into the **$24.00–$25.50 entry zone** with an ATR-adjusted hard stop-loss at **$21.50** (below structural multi-month support) provides an asymmetric reward-to-risk profile toward the **$70.81** fundamental target.

---

## Repository Structure
* `ZBIO_SOTP_Valuation_Model.xlsx` — Risk-adjusted Sum-of-the-Parts valuation workbook and 2-way sensitivity table.
* `ZBIO_Technical_and_Risk_Analysis.ipynb` — Python notebook computing 50/200-day SMAs, 14-day RSI, 14-day ATR stop-loss levels, and rolling beta vs. `XBI`.
* `ZBIO_Technical_Chart.png` — High-resolution chart visualising support/resistance zones, moving averages, and RSI.

---

*Disclaimer: This repository was created strictly for educational and equity research demonstration purposes. Nothing herein constitutes financial or investment advice.*
# Zenas BioPharma (NASDAQ: ZBIO) — Risk-Adjusted SOTP Valuation & Quantitative Execution

## Overview
This repository contains the fundamental valuation model and quantitative technical analysis prepared for a healthcare sector equity pitch at the **Lincoln Student Managed Investment Fund (LSMIF)**. 

Because Zenas BioPharma is a clinical-stage autoimmune biopharmaceutical company with minimal trailing revenue and negative near-term free cash flow, a conventional 5-year DCF is unsuitable. Instead, this project combines a **Risk-Adjusted Peak Sales Sum-of-the-Parts (SOTP)** valuation framework with a **Python-based technical and volatility risk analysis** to define entry zones and stop-loss parameters.

* **Current Share Price:** $26.35
* **Market Capitalisation:** ~$1,177.8M *(Sub-$5B Small/Mid-Cap Mandate)*
* **12-Month Implied Target Price:** **$70.81** (**+168.7% Upside**)
* **Balance Sheet Cushion:** $647.1M Cash & Investments (Q3 2026 10-Q) | Cash Runway into **Q2 2029**

---

## 1. Fundamental Valuation (Risk-Adjusted SOTP Model)
Data was sourced from Zenas BioPharma's Q3 2026 financial filings and the **Bloomberg Terminal** (`DES`, `FA`, `RV`, `EE`).

With **$647.1M in cash and investments** (~$14.44/share, representing ~55% of current market capitalisation), the market implies an Enterprise Value of roughly **$532M** for ZBIO's late-stage pipeline. To value the clinical assets, peak commercial sales estimates were weighted by clinical phase-transition **Probability of Success (PoS)** haircuts, multiplied by peer EV/Peak Sales multiples, and discounted back 3.5 years at a **12.0% Biotech WACC**:

| Drug & Indication | Clinical Stage & Catalyst | Est. Peak Sales ($M) | Prob. of Success (PoS) | Risk-Adj. Peak Sales ($M) | EV / Peak Sales Multiple | Implied Peak Value ($M) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Obexelimab (IgG4-RD)** | BLA Filed (FDA PDUFA: May 27, 2027) | $750.0M | 85.0% | $637.5M | 3.5x | $2,231.3M |
| **Orelabrutinib (Progressive MS)** | Phase 3 | $600.0M | 55.0% | $330.0M | 3.0x | $990.0M |
| **Obexelimab (SLE / Lupus)** | Phase 2 (Topline Readout: Q4 2026) | $500.0M | 35.0% | $175.0M | 3.0x | $525.0M |
| **Total Undiscounted Pipeline** | | | | **$1,142.5M** | | **$3,746.3M** |

### Valuation Bridge
* **Present Value of Pipeline (3.5 yrs @ 12.0% WACC):** $2,519.6M
* **(+) Q3 2026 Cash & Investments:** +$647.1M
* **(-) Total Debt:** -$1.5M
* **Implied Fair Market Capitalisation:** **$3,165.2M**
* **Diluted Shares Outstanding:** 44.7M
* **Implied Target Share Price:** **$70.81** (+168.7% upside)

*Note: The Excel workbook also includes a 2-way sensitivity matrix stress-testing the implied share price across WACC assumptions (10.0%–14.0%) and IgG4-RD peak sales scenarios ($550M–$950M).*

---

## 2. Quantitative Technical & Risk Analysis
To pair fundamental conviction with disciplined trade execution, a Python script (`yfinance`, `pandas`, `matplotlib`) was built to evaluate price structure, momentum, and volatility relative to the **SPDR S&P Biotech ETF (`XBI`)**:

![ZBIO Technical Setup and Trade Execution](ZBIO_Technical_Chart.png)

* **Trend & Support Structure:** ZBIO has established a clear consolidation channel between **$24.00–$25.50 support** (aligned with the rising 200-day SMA at ~$25.00) and **$28.75 resistance**.
* **Momentum:** A 14-day RSI reading near ~40 indicates neutral-to-oversold momentum ahead of Q4 2026 clinical catalysts (Phase 2 SunStone SLE and Phase 1 ZB021 readouts).
* **Trade Execution & Stop-Loss:** Accumulating on pullbacks into the **$24.00–$25.50 entry zone** with an ATR-adjusted hard stop-loss at **$21.50** (below structural multi-month support) provides an asymmetric reward-to-risk profile toward the **$70.81** fundamental target.

---

## Repository Structure
* `ZBIO_SOTP_Valuation_Model.xlsx` — Risk-adjusted Sum-of-the-Parts valuation workbook and 2-way sensitivity table.
* `ZBIO_Technical_and_Risk_Analysis.ipynb` — Python notebook computing 50/200-day SMAs, 14-day RSI, 14-day ATR stop-loss levels, and rolling beta vs. `XBI`.
* `ZBIO_Technical_Chart.png` — High-resolution chart visualising support/resistance zones, moving averages, and RSI.

---

*Disclaimer: This repository was created strictly for educational and equity research demonstration purposes. Nothing herein constitutes financial or investment advice.*
