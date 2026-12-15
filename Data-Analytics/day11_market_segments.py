
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from data_model import load_source_data, build_data_model


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "day11_market_segments"

MIN_TRANSACTIONS = 30


def save_bar_chart(data, category_column, value_column, title,
                   x_label, y_label, filename, top_n=15):
    chart_data = data.head(top_n).sort_values(value_column)

    if chart_data.empty:
        print(f"Skipping empty chart: {filename}")
        return

    plt.figure(figsize=(11, 7))
    plt.barh(
        chart_data[category_column].astype(str),
        chart_data[value_column],
    )
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("--- LOADING DATA ---")
    source_data = load_source_data()
    df = build_data_model(source_data)

    # 1. Property type analysis
    property_data = (
        df.groupby("PROP_TYPE_EN", dropna=False)
        .agg(
            TRANSACTION_COUNT=("TRANSACTION_NUMBER", "nunique"),
            TOTAL_VALUE=("TRANS_VALUE", "sum"),
            MEDIAN_VALUE=("TRANS_VALUE", "median"),
        )
        .reset_index()
        .sort_values("TRANSACTION_COUNT", ascending=False)
    )

    property_data["SAMPLE_STATUS"] = property_data[
        "TRANSACTION_COUNT"
    ].apply(
        lambda count: "Sufficient sample"
        if count >= MIN_TRANSACTIONS
        else "Low sample"
    )

    property_data.to_csv(
        OUTPUT_DIR / "property_type_summary.csv", index=False
    )

    # 2. Off-plan vs Ready analysis
    offplan_data = (
        df.groupby("IS_OFFPLAN_EN", dropna=False)
        .agg(
            TRANSACTION_COUNT=("TRANSACTION_NUMBER", "nunique"),
            TOTAL_VALUE=("TRANS_VALUE", "sum"),
            MEDIAN_VALUE=("TRANS_VALUE", "median"),
            MEDIAN_PRICE_PER_SQM=("PRICE_PER_SQM", "median"),
        )
        .reset_index()
        .sort_values("TRANSACTION_COUNT", ascending=False)
    )

    offplan_data["SAMPLE_STATUS"] = offplan_data[
        "TRANSACTION_COUNT"
    ].apply(
        lambda count: "Sufficient sample"
        if count >= MIN_TRANSACTIONS
        else "Low sample"
    )

    offplan_data.to_csv(
        OUTPUT_DIR / "offplan_vs_ready_summary.csv", index=False
    )

    # 3. Area-wise analysis
    area_data = (
        df.groupby("AREA_EN", dropna=False)
        .agg(
            TRANSACTION_COUNT=("TRANSACTION_NUMBER", "nunique"),
            TOTAL_VALUE=("TRANS_VALUE", "sum"),
            MEDIAN_VALUE=("TRANS_VALUE", "median"),
            MEDIAN_PRICE_PER_SQM=("PRICE_PER_SQM", "median"),
        )
        .reset_index()
        .sort_values("TRANSACTION_COUNT", ascending=False)
    )

    area_data["SAMPLE_STATUS"] = area_data[
        "TRANSACTION_COUNT"
    ].apply(
        lambda count: "Sufficient sample"
        if count >= MIN_TRANSACTIONS
        else "Low sample"
    )

    area_data.to_csv(
        OUTPUT_DIR / "area_segment_summary.csv", index=False
    )

    # 4. Charts
    save_bar_chart(
        property_data,
        "PROP_TYPE_EN",
        "TRANSACTION_COUNT",
        "Transactions by Property Type",
        "Number of Transactions",
        "Property Type",
        "property_type_transactions.png",
    )

    save_bar_chart(
        offplan_data,
        "IS_OFFPLAN_EN",
        "TRANSACTION_COUNT",
        "Off-plan vs Ready Transactions",
        "Number of Transactions",
        "Property Status",
        "offplan_vs_ready_transactions.png",
    )

    save_bar_chart(
        area_data,
        "AREA_EN",
        "TRANSACTION_COUNT",
        "Top Areas by Transaction Count",
        "Number of Transactions",
        "Area",
        "top_areas_by_transactions.png",
    )

    # 5. Validation report
    validation = {
        "Total unique transactions": len(df),
        "Property types analysed": len(property_data),
        "Off-plan categories analysed": len(offplan_data),
        "Areas analysed": len(area_data),
        "Areas with sufficient sample": int(
            (area_data["TRANSACTION_COUNT"] >= MIN_TRANSACTIONS).sum()
        ),
        "Low-sample areas": int(
            (area_data["TRANSACTION_COUNT"] < MIN_TRANSACTIONS).sum()
        ),
        "Minimum sample threshold": MIN_TRANSACTIONS,
    }

    
    report_lines = [
        "# Day 11 – Market Segments Analysis",
        "",
        "## Scope",
        "- Property type comparison",
        "- Off-plan versus Ready comparison",
        "- Area-wise transaction analysis",
        f"- Minimum sample threshold: {MIN_TRANSACTIONS} transactions",
        "- Source data is not modified.",
        "",
        "## Validation",
    ]

    for label, value in validation.items():
        report_lines.append(f"- **{label}:** {value:,}")

    report_lines.extend([
        "",
        "## Interpretation Notes",
        "- Transaction count represents distinct transaction IDs.",
        "- Transaction values are summed from recorded TRANS_VALUE.",
        "- Median price per sqm uses the validated PRICE_PER_SQM field.",
        "- Categories with fewer than 30 transactions are flagged as 'Low sample' and should be interpreted cautiously.",
        "- Results describe the supplied transaction dataset, not guaranteed market valuations.",
        "- Dataset coverage is limited to the dates available in the source files.",
        "",
    ])


    (OUTPUT_DIR / "day11_analysis_report.md").write_text(
        "\n".join(report_lines), encoding="utf-8"
    )

    print("\n--- DAY 11 VALIDATION ---")
    for label, value in validation.items():
        print(f"{label}: {value:,}")

    print("\n--- TOP PROPERTY TYPES ---")
    print(property_data.head(10).to_string(index=False))

    print("\n--- OFF-PLAN VS READY ---")
    print(offplan_data.to_string(index=False))

    print("\n--- TOP 10 AREAS ---")
    print(area_data.head(10).to_string(index=False))

    print(f"\nDay 11 outputs saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
