
from pathlib import Path


import matplotlib.pyplot as plt
import pandas as pd

from data_model import load_source_data, build_data_model


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "day12_time_trends"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def create_monthly_summary(df):
    valid_dates = df.dropna(subset=["MONTH_START"]).copy()

    monthly = (
        valid_dates.groupby("MONTH_START")
        .agg(
            transaction_count=("TRANSACTION_NUMBER", "nunique"),
            total_transaction_value=("TRANS_VALUE", "sum"),
        )
        .reset_index()
        .sort_values("MONTH_START")
    )

    monthly["YEAR_MONTH"] = monthly["MONTH_START"].dt.strftime("%Y-%m")

    return monthly


def save_chart(df, column, title, ylabel, filename):
    plt.figure(figsize=(12, 6))

    plt.plot(
        df["YEAR_MONTH"],
        df[column],
        marker="o",
        linewidth=2,
    )

    plt.title(title)
    plt.xlabel("Month")
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()


def main():
    source_data = load_source_data()
    model = build_data_model(source_data)

    monthly = create_monthly_summary(model)

    monthly.to_csv(
        OUTPUT_DIR / "monthly_transaction_trends.csv",
        index=False,
    )

    monthly[["YEAR_MONTH", "transaction_count"]].to_csv(
        OUTPUT_DIR / "monthly_transaction_count.csv",
        index=False,
    )

    monthly[["YEAR_MONTH", "total_transaction_value"]].to_csv(
        OUTPUT_DIR / "monthly_transaction_value.csv",
        index=False,
    )

    save_chart(
        monthly,
        "transaction_count",
        "Monthly Dubai Real Estate Transaction Count",
        "Number of Transactions",
        "monthly_transaction_count.png",
    )

    save_chart(
        monthly,
        "total_transaction_value",
        "Monthly Dubai Real Estate Transaction Value",
        "Transaction Value (AED)",
        "monthly_transaction_value.png",
    )

    first_date = model["INSTANCE_DATE"].min()
    last_date = model["INSTANCE_DATE"].max()

    report = [
        "# Day 12 – Monthly Time Trends Analysis",
        "",
        "## Dataset Coverage",
        f"- First transaction date: {first_date.date()}",
        f"- Last transaction date: {last_date.date()}",
        f"- Unique transaction records: {len(model):,}",
        f"- Months represented: {len(monthly)}",
        "",
        "## Monthly Summary",
        "",
        "| Month | Transactions | Total Value (AED) |",
        "|---|---:|---:|",
    ]

    for _, row in monthly.iterrows():
        report.append(
            f"| {row['YEAR_MONTH']} | "
            f"{row['transaction_count']:,} | "
            f"{row['total_transaction_value']:,.2f} |"
        )

    report.extend([
        "",
        "## Data Limitations",
        "- The dataset covers January 1 to October 29, 2026.",
        "- October 2026 is a partial month and is not directly "
        "comparable with complete months.",
        "- Months without records are not automatically interpreted "
        "as zero-activity months.",
        "- Transaction value represents recorded transaction values, "
        "not guaranteed market valuations.",
    ])

    (OUTPUT_DIR / "day12_analysis_report.md").write_text(
        "\n".join(report),
        encoding="utf-8",
    )

    print("\n--- DAY 12 MONTHLY SUMMARY ---")
    print(monthly.to_string(index=False))

    print(f"\nOutput directory: {OUTPUT_DIR}")
    print("Day 12 time trends analysis completed successfully.")


if __name__ == "__main__":
    main()

import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Dubai Real Estate - Time Trends",
    page_icon="📈",
    layout="wide"
)

st.title("Dubai Real Estate – Time Trends Dashboard")
st.caption(
    "Monthly transaction counts and transaction value trends "
    "for Dubai real-estate transactions."
)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "DataSets"

FILES = [
    DATA_DIR / "dubai_transactions_2026_part_1.csv",
    DATA_DIR / "dubai_transactions_2026_part_2.csv"
]

REQUIRED_COLUMNS = ["INSTANCE_DATE", "TRANS_VALUE"]


@st.cache_data
def load_data():
    frames = []

    for file_path in FILES:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        df = pd.read_csv(file_path, low_memory=False)

        missing_columns = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"{file_path.name} is missing columns: "
                f"{missing_columns}"
            )

        frames.append(df)

    # Combine both original datasets without modifying them
    data = pd.concat(frames, ignore_index=True)

    # Convert dates and transaction values safely
    data["INSTANCE_DATE"] = pd.to_datetime(
        data["INSTANCE_DATE"],
        errors="coerce"
    )

    data["TRANS_VALUE"] = pd.to_numeric(
        data["TRANS_VALUE"],
        errors="coerce"
    )

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load the datasets: {error}")
    st.stop()


# --------------------------------------------------
# 3. DATA PREPARATION
# --------------------------------------------------

total_records = len(df)

invalid_dates = int(df["INSTANCE_DATE"].isna().sum())

valid_data = df.dropna(
    subset=["INSTANCE_DATE"]
).copy()

if valid_data.empty:
    st.error("No valid transaction dates are available.")
    st.stop()

valid_data["MONTH"] = (
    valid_data["INSTANCE_DATE"].dt.to_period("M")
)


# --------------------------------------------------
# 4. DATE FILTER
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

min_date = valid_data["INSTANCE_DATE"].min().date()
max_date = valid_data["INSTANCE_DATE"].max().date()

selected_dates = st.sidebar.date_input(
    "Select transaction date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if not isinstance(selected_dates, (tuple, list)) or len(selected_dates) != 2:
    st.info("Please select both a start date and an end date.")
    st.stop()

start_date, end_date = selected_dates

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

filtered_data = valid_data[
    (valid_data["INSTANCE_DATE"].dt.date >= start_date)
    & (valid_data["INSTANCE_DATE"].dt.date <= end_date)
].copy()


# --------------------------------------------------
# 5. MONTHLY AGGREGATION
# --------------------------------------------------

if filtered_data.empty:
    st.warning("No transactions found for the selected date range.")
    st.stop()

monthly = (
    filtered_data
    .groupby("MONTH")
    .agg(
        transaction_count=("INSTANCE_DATE", "size"),
        transaction_value=("TRANS_VALUE", "sum")
    )
    .sort_index()
)

# Add calendar months with no records.
# These are displayed as zero and identified separately.
full_month_range = pd.period_range(
    start=monthly.index.min(),
    end=monthly.index.max(),
    freq="M"
)

monthly = monthly.reindex(full_month_range)

monthly["transaction_count"] = (
    monthly["transaction_count"].fillna(0).astype(int)
)

monthly["transaction_value"] = (
    monthly["transaction_value"].fillna(0)
)

monthly["month_label"] = monthly.index.strftime("%b %Y")

monthly["period_status"] = monthly[
    "transaction_count"
].apply(
    lambda count: "No records" if count == 0 else "Records available"
)

monthly = monthly.reset_index(drop=True)


# --------------------------------------------------
# 6. KPI SUMMARY
# --------------------------------------------------

st.subheader("Time Trend Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Transactions",
    f"{len(filtered_data):,}"
)

col2.metric(
    "Total Transaction Value",
    f"{filtered_data['TRANS_VALUE'].sum():,.2f}"
)

col3.metric(
    "Months Displayed",
    f"{len(monthly)}"
)


# --------------------------------------------------
# 7. MONTHLY TRANSACTION COUNT
# --------------------------------------------------

st.divider()

st.subheader("1. Monthly Transaction Count")

fig_count = px.bar(
    monthly,
    x="month_label",
    y="transaction_count",
    text="transaction_count",
    labels={
        "month_label": "Month",
        "transaction_count": "Number of Transactions"
    },
    title="Monthly Transaction Count"
)

fig_count.update_traces(
    textposition="outside"
)

fig_count.update_layout(
    xaxis_title="Month",
    yaxis_title="Transaction Count",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig_count,
    width="stretch"
)


# --------------------------------------------------
# 8. MONTHLY TRANSACTION VALUE
# --------------------------------------------------

st.subheader("2. Monthly Transaction Value")

fig_value = px.line(
    monthly,
    x="month_label",
    y="transaction_value",
    markers=True,
    labels={
        "month_label": "Month",
        "transaction_value": "Total Transaction Value"
    },
    title="Monthly Transaction Value Trend"
)

fig_value.update_layout(
    xaxis_title="Month",
    yaxis_title="Transaction Value (source units)",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig_value,
    width="stretch"
)


# --------------------------------------------------
# 9. MONTHLY DATA TABLE
# --------------------------------------------------

st.subheader("3. Monthly Transaction Details")

display_table = monthly[
    [
        "month_label",
        "transaction_count",
        "transaction_value",
        "period_status"
    ]
].rename(
    columns={
        "month_label": "Month",
        "transaction_count": "Transaction Count",
        "transaction_value": "Transaction Value",
        "period_status": "Period Status"
    }
)

st.dataframe(
    display_table,
    hide_index=True,
    width="stretch"
)


# --------------------------------------------------
# 10. DATA COVERAGE AND LIMITATIONS
# --------------------------------------------------

st.divider()

st.subheader("4. Data Coverage and Limitations")

st.info(
    f"""
    **Dataset coverage:** {min_date} to {max_date}

    **Total source records:** {total_records:,}

    **Records with valid transaction dates:** {len(valid_data):,}

    **Records with invalid or missing dates:** {invalid_dates:,}

    **Partial-month coverage:** October 2026 contains data only
    through October 29, 2026. It is not a complete calendar month.

    **Missing periods:** Months with no records in the selected
    date range are displayed as zero and marked as "No records".
    This does not establish that no market activity occurred.

    **Transaction value units:** Displayed in source dataset units.
    Currency has not been independently verified.

    **Record-count limitation:** Counts represent dataset records,
    not confirmed unique transactions. Repeated transaction IDs
    have not been automatically removed.
    """
)

st.caption(
    "Original source CSV files remain unchanged. "
    "Monthly totals are calculated from records with valid dates."
)

st.success("Time trends dashboard generated successfully.")

