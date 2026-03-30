# 📦 Supply Chain Demand–Supply Gap Analysis

> **FMCG Supply Chain Analytics | Python · Pandas · Excel · What-If Scenario Modelling**  
> *Jan 2026 — Full end-to-end analysis pipeline with automated KPI dashboard*

---

## 📋 Project Overview

This project conducts a comprehensive **demand vs. supply gap assessment** on a simulated FMCG (Fast-Moving Consumer Goods) dataset. It covers the full supply chain analytics lifecycle — from raw data generation and gap quantification to scenario stress-testing, reorder-point modelling, and an automated HTML KPI dashboard.

The project replicates real-world supply chain analyst workflows, demonstrating proficiency in:
- **Python / Pandas** for data wrangling and analytical modelling
- **Excel-compatible outputs** (multi-sheet `.xlsx` workbooks)
- **What-If Scenario Planning** (Optimistic / Base / Pessimistic)
- **KPI Dashboard** generation (Power BI-style, runs in any browser)
- **Statistical inventory modelling** (safety stock, reorder points, service levels)

---

## 🎯 Key Findings

| KPI | Value |
|---|---|
| Average Service Level | ~92% |
| Parts Below 90% SL | 3–4 SKUs |
| Total Excess Holding Cost | ~₹2.4M |
| 20% Reduction Target | ~₹480K savings |
| Avg On-Time Delivery | ~87% |
| Chronic Stockout SKUs | 4 parts |

---

## 🗂️ Project Structure

```
supply-chain-gap-analysis/
│
├── main.py                         ← Master pipeline (run this)
│
├── src/
│   ├── generate_data.py            ← Synthetic FMCG dataset generator
│   ├── gap_analysis.py             ← Core gap computation & ROP model
│   ├── visualise.py                ← Matplotlib charts (7 visuals)
│   └── build_dashboard.py          ← HTML KPI dashboard builder
│
├── notebooks/
│   └── supply_chain_analysis.ipynb ← Interactive Jupyter walkthrough
│
├── data/                           ← Generated CSV datasets (auto-created)
│   ├── inventory_gap_data.csv
│   ├── supplier_metrics.csv
│   └── reverse_logistics.csv
│
├── reports/                        ← Charts + Excel workbook (auto-created)
│   ├── 01_weekly_gap_trend.png
│   ├── 02_category_heatmap.png
│   ├── 03_scenario_comparison.png
│   ├── 04_reorder_points.png
│   ├── 05_supplier_performance.png
│   ├── 06_excess_inventory.png
│   ├── 07_reverse_logistics.png
│   └── supply_chain_analysis.xlsx
│
└── dashboard/
    └── index.html                  ← Self-contained KPI dashboard
```

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/supply-chain-gap-analysis.git
cd supply-chain-gap-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the full pipeline
```bash
python main.py
```

### 4. View the dashboard
Open `dashboard/index.html` in any browser — no server required.

### 5. Explore the notebook
```bash
jupyter notebook notebooks/supply_chain_analysis.ipynb
```

---

## 🔬 Methodology

### Demand–Supply Gap
```
Gap = Forecasted Demand − (Opening Stock + Supply Received)
```
Positive gap → **Stockout risk**  
Negative gap → **Excess inventory**

### Safety Stock & Reorder Point
```
Safety Stock  = Z × σ_demand × √Lead Time
Reorder Point = (Avg Daily Demand × Lead Time) + Safety Stock
```

| Scenario | Service Level | Z-Score |
|---|---|---|
| Pessimistic | 85% | 1.04 |
| Base | 95% | 1.645 |
| Optimistic | 99% | 2.326 |

### What-If Scenario Parameters

| Parameter | Optimistic | Base | Pessimistic |
|---|---|---|---|
| Demand Multiplier | 0.85× | 1.00× | 1.20× |
| Supply Multiplier | 1.10× | 1.00× | 0.85× |
| Lead Time Factor | 0.90× | 1.00× | 1.25× |

---

## 📊 Dashboard Features

The auto-generated HTML dashboard (`dashboard/index.html`) includes:

- **6 KPI Cards** — Service level, stockout weeks, excess cost, OTD rate
- **7 Operational Charts** — Gap trends, heatmaps, scenario comparisons, ROP bars, supplier lines
- **Top-10 Gap Parts Table** — Sortable, colour-coded by severity
- **Process Improvement Recommendations** — Actionable cards with targets

---

## 📈 Process Improvement Recommendations

1. **Reorder Point Recalibration** — Align reorder triggers to 95% service-level targets using the modelled ROP values
2. **Excess Inventory Reduction** — Improve replenishment cadence to cut excess holding by 20% (~₹480K)
3. **Supplier Scorecard** — Enforce ≥90% OTD SLAs; introduce performance penalties for chronic underperformers
4. **Demand Sensing** — Replace static forecasts with 4-week rolling averages to reduce forecast bias
5. **Reverse Logistics** — Investigate "Expired" and "Damaged" return categories to fix procurement timing

---

## 🛠️ Tech Stack

| Tool | Usage |
|---|---|
| Python 3.9+ | Core analysis & pipeline |
| Pandas | Data wrangling & aggregation |
| NumPy | Statistical modelling |
| Matplotlib | Chart generation |
| OpenPyXL | Excel workbook export |
| HTML/CSS/JS | Self-contained KPI dashboard |
| Jupyter | Interactive exploration |

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

*Built as part of supply chain analytics portfolio — Jan 2026*
