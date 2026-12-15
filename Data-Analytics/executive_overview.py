
from pathlib import Path

import pandas as pd
import streamlit as st


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "DataSets"

CSV_FILES = [
    DATA_DIR / "dubai_transactions_2026_part_1.csv",
    DATA_DIR / "dubai_transactions_2026_part_2.csv",
]


@st.cache_data
def load_data():
    """Load and combine both original transaction datasets."""
    frames = []

    for file_path in CSV_FILES:
        if not file_path.exists():
            raise FileNotFoundError(f"Dataset not found: {file_path}")

        frames.append(pd.read_csv(file_path))

    return pd.concat(frames, ignore_index=True)


def calculate_dashboard_kpis(df):
    """Calculate the four executive overview KPIs."""
    values = pd.to_numeric(df["TRANS_VALUE"], errors="coerce")
    areas = df["AREA_EN"].astype("string").str.strip()

    return {
        "transaction_count": len(df),
        "total_value": values.sum(),
        "median_value": values.median(),
        "distinct_areas": areas[areas.notna() & areas.ne("")].nunique(),
    }


def validate_kpis_independently(df, dashboard_kpis):
    """Recalculate KPIs independently using Pandas."""
    independent_values = pd.to_numeric(
        df["TRANS_VALUE"], errors="coerce"
    )

    independent_areas = df["AREA_EN"].astype("string").str.strip()

    independent_kpis = {
        "transaction_count": int(df.shape[0]),
        "total_value": float(independent_values.sum()),
        "median_value": float(independent_values.median()),
        "distinct_areas": int(
            independent_areas[
                independent_areas.notna() & independent_areas.ne("")
            ].nunique()
        ),
    }

    results = []

    for metric, independent_value in independent_kpis.items():
        dashboard_value = dashboard_kpis[metric]

        results.append({
            "KPI": metric,
            "Dashboard Value": dashboard_value,
            "Independent Pandas Value": independent_value,
            "Match": (
                abs(dashboard_value - independent_value) < 0.01
            ),
        })

    return pd.DataFrame(results)


# Streamlit dashboard
st.set_page_config(
    page_title="Dubai Real Estate Executive Overview",
    layout="wide"
)

st.title("Dubai Real Estate – Executive Overview")
st.caption("Transaction overview based on the two approved 2026 datasets.")

try:
    df = load_data()

    required_columns = ["TRANS_VALUE", "AREA_EN"]
    missing_columns = [
        column for column in required_columns if column not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing required columns: {missing_columns}")
        st.stop()

    kpis = calculate_dashboard_kpis(df)

    st.subheader("Executive KPI Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Transaction Count",
        f"{kpis['transaction_count']:,}"
    )

    col2.metric(
        "Total Transaction Value",
        f"{kpis['total_value']:,.2f}"
    )

    col3.metric(
        "Median Transaction Value",
        f"{kpis['median_value']:,.2f}"
    )

    col4.metric(
        "Distinct Areas",
        f"{kpis['distinct_areas']:,}"
    )

    st.caption(
        "Transaction values are displayed in source dataset units. "
        "Currency and area units have not been independently verified."
    )

    st.divider()

    st.subheader("Independent KPI Validation")

    validation = validate_kpis_independently(df, kpis)

    st.dataframe(validation, use_container_width=True)

    if validation["Match"].all():
        st.success("All four KPIs match the independent Pandas calculations.")
    else:
        st.error("One or more KPIs do not match. Review the validation table.")

    st.subheader("Dataset Information")

    info1, info2, info3 = st.columns(3)

    info1.metric("Total Rows", f"{len(df):,}")
    info2.metric("Total Columns", f"{len(df.columns):,}")
    info3.metric("Source Files", len(CSV_FILES))

except Exception as error:
    st.error(f"Unable to generate dashboard: {error}")
