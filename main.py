"""
main.py
-------
Master pipeline — run this single script to execute the
entire Supply Chain Demand–Supply Gap Analysis project.

Usage:
    python main.py

Outputs:
    data/           → CSV datasets (inventory, supplier, reverse logistics)
    reports/        → 7 analysis charts (PNG)
    reports/        → Excel workbook with all analysis tabs
    dashboard/      → Self-contained HTML KPI dashboard
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + "/src")

import pandas as pd
import numpy as np

from src.generate_data import main as generate_data
from src.gap_analysis import (
    compute_gap_summary,
    flag_inefficiencies,
    compute_reorder_points,
    run_what_if_scenarios,
    compute_improvement_metrics,
)
from src.visualise import generate_all_charts
from src.build_dashboard import build_dashboard

REPORTS = "reports"
DATA    = "data"
os.makedirs(REPORTS, exist_ok=True)
os.makedirs(DATA, exist_ok=True)


def save_excel(inventory_df, gap_summary, scenario_df, rop_df,
               supplier_df, reverse_df, improvement_metrics):
    """Export every analysis table to a multi-sheet Excel workbook."""
    path = f"{REPORTS}/supply_chain_analysis.xlsx"
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        inventory_df.drop(columns=["week_date"], errors="ignore").to_excel(
            writer, sheet_name="Inventory & Gap Data", index=False)
        gap_summary.to_excel(writer, sheet_name="Gap Summary", index=False)
        scenario_df.to_excel(writer, sheet_name="Scenario Analysis", index=False)
        rop_df.to_excel(writer, sheet_name="Reorder Points", index=False)
        supplier_df.drop(columns=["week_date"], errors="ignore").to_excel(
            writer, sheet_name="Supplier Metrics", index=False)
        reverse_df.drop(columns=["week_date"], errors="ignore").to_excel(
            writer, sheet_name="Reverse Logistics", index=False)
        pd.DataFrame([improvement_metrics]).to_excel(
            writer, sheet_name="Improvement Metrics", index=False)
    print(f"  ✅ Excel workbook saved → {path}")


def print_summary(improvement_metrics, gap_summary, rop_df):
    print("\n" + "=" * 65)
    print("  SUPPLY CHAIN GAP ANALYSIS — EXECUTIVE SUMMARY")
    print("=" * 65)
    print(f"  Average Service Level      : {improvement_metrics['avg_service_level']}%")
    print(f"  Parts Below 90% SL         : {improvement_metrics['parts_below_90pct_sl']}")
    print(f"  Total Excess Holding Cost  : ₹{improvement_metrics['total_excess_inventory_cost']:,.0f}")
    print(f"  20% Reduction Target       : ₹{improvement_metrics['target_reduction_20pct']:,.0f}")
    print(f"  Chronic Stockout SKUs      : {', '.join(improvement_metrics['chronic_stockout_parts'][:5])}")
    print(f"  Highest Gap Categories     : {', '.join(improvement_metrics['high_gap_categories'])}")
    print()
    # ROP snippet
    base_rop = rop_df[rop_df["scenario"] == "base"].nlargest(5, "reorder_point")[
        ["part_id", "reorder_point", "safety_stock", "service_level_target"]
    ]
    print("  Top 5 Reorder Points (Base Scenario):")
    print(base_rop.to_string(index=False))
    print("=" * 65)


def main():
    print("\n🚀  Starting Supply Chain Gap Analysis Pipeline...")

    # 1. Generate data
    print("\n[1/6] Generating FMCG simulation data...")
    inventory_df, supplier_df, reverse_df = generate_data()

    # 2. Gap analysis
    print("\n[2/6] Computing demand–supply gaps & flagging inefficiencies...")
    inventory_df = flag_inefficiencies(inventory_df)
    gap_summary  = compute_gap_summary(inventory_df)

    # 3. Reorder points
    print("\n[3/6] Modelling reorder points across service-level scenarios...")
    rop_df = compute_reorder_points(inventory_df)

    # 4. What-if scenarios
    print("\n[4/6] Running optimistic / base / pessimistic what-if scenarios...")
    scenario_df = run_what_if_scenarios(inventory_df)

    # 5. Improvement metrics
    improvement_metrics = compute_improvement_metrics(inventory_df, gap_summary)

    # 6. Save Excel
    print("\n[5/6] Exporting to Excel workbook...")
    save_excel(inventory_df, gap_summary, scenario_df, rop_df,
               supplier_df, reverse_df, improvement_metrics)

    # 7. Charts + Dashboard
    print("\n[6/6] Rendering charts and building HTML dashboard...")
    chart_paths = generate_all_charts(
        inventory_df, gap_summary, scenario_df, rop_df, supplier_df, reverse_df
    )
    build_dashboard(gap_summary, supplier_df, improvement_metrics, chart_paths)

    # 8. Console summary
    print_summary(improvement_metrics, gap_summary, rop_df)

    print("\n✅  Pipeline complete!")
    print("   Open  dashboard/index.html  in your browser for the full dashboard.")
    print("   Open  reports/supply_chain_analysis.xlsx  for the data workbook.\n")


if __name__ == "__main__":
    main()
