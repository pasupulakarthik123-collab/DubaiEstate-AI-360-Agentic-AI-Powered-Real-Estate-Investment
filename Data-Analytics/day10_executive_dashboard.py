
from pathlib import Path
import pandas as pd
import streamlit as st

from data_model import load_source_data, build_data_model

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "DataSets"

SOURCE_FILES = [
    DATA_DIR / "dubai_transactions_2026_part_1.csv",
    DATA_DIR / "dubai_transactions_2026_part_2.csv",
]

KEY = "TRANSACTION_NUMBER"


st.set_page_config(
    page_title="DubaiEstate AI 360 | Executive Overview",
    page_icon="🏙️",
    layout="wide",
)

st.title("DubaiEstate AI 360")
st.subheader("Executive Overview Dashboard")
st.caption("Dubai Real Estate Transactions | 2026")


@st.cache_data
def prepare_dashboard_data():
    source = load_source_data()
    return build_data_model(source)


@st.cache_data
def independently_validate():
    frames = []

    for file_path in SOURCE_FILES:
        if not file_path.exists():
            raise FileNotFoundError(file_path)

        frames.append(pd.read_csv(file_path, low_memory=False))

    raw = pd.concat(frames, ignore_index=True)

    # Independent transaction-level preparation
    raw = raw.dropna(subset=[KEY]).copy()
    raw = raw.drop_duplicates(subset=[KEY], keep="first")

    values = pd.to_numeric(raw["TRANS_VALUE"], errors="coerce")
    valid_values = values[values > 0]

    areas = raw["AREA_EN"].astype("string").str.strip()
    valid_areas = areas[
        areas.notna() & (areas != "")
    ]

    return {
        "Total Transactions": int(raw[KEY].nunique()),
        "Total Transaction Value": float(valid_values.sum()),
        "Median Transaction Value": float(valid_values.median()),
        "Distinct Areas": int(valid_areas.nunique()),
    }


try:
    with st.spinner("Loading and validating transaction data..."):
        model = prepare_dashboard_data()
        independent_results = independently_validate()

    # Dashboard KPI calculations
    valid_values = model.loc[
        model["IS_VALID_TRANSACTION_VALUE"], "TRANS_VALUE"
    ]

    total_transactions = int(model[KEY].nunique())
    total_value = float(valid_values.sum())
    median_value = float(valid_values.median())

    valid_areas = model.loc[
        model["AREA_EN"].notna()
        & (model["AREA_EN"] != "Missing")
        & (model["AREA_EN"] != ""),
        "AREA_EN",
    ]

    distinct_areas = int(valid_areas.nunique())

    dashboard_results = {
        "Total Transactions": total_transactions,
        "Total Transaction Value": total_value,
        "Median Transaction Value": median_value,
        "Distinct Areas": distinct_areas,
    }

    # Executive KPI cards
    st.markdown("### Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Transactions",
            f"{total_transactions:,}",
        )

    with col2:
        st.metric(
            "Total Transaction Value",
            f"AED {total_value / 1_000_000_000:,.2f} Billion",
        )

    with col3:
        st.metric(
            "Median Transaction Value",
            f"AED {median_value:,.2f}",
        )

    with col4:
        st.metric(
            "Distinct Areas",
            f"{distinct_areas:,}",
        )

    st.divider()

    # Independent Pandas validation
    st.markdown("### Independent KPI Validation")

    validation_rows = []

    for name, dashboard_value in dashboard_results.items():
        independent_value = independent_results[name]

        if isinstance(dashboard_value, float):
            matched = abs(
                dashboard_value - independent_value
            ) < 0.01
        else:
            matched = dashboard_value == independent_value

        validation_rows.append({
            "KPI": name,
            "Dashboard Result": dashboard_value,
            "Independent Pandas Result": independent_value,
            "Status": "PASS" if matched else "FAIL",
        })

    validation_df = pd.DataFrame(validation_rows)

    st.dataframe(
        validation_df,
        width="stretch",
        hide_index=True,
    )

    if (validation_df["Status"] == "PASS").all():
        st.success(
            "All four dashboard KPIs independently validated successfully."
        )
    else:
        st.error(
            "KPI validation mismatch detected. Please investigate before submission."
        )

    st.divider()

    st.markdown("### Dataset Information")

    info1, info2, info3 = st.columns(3)

    info1.metric("Source Records", f"{134185:,}")
    info2.metric("Unique Transactions", f"{total_transactions:,}")
    info3.metric("Dashboard Areas", f"{distinct_areas:,}")

    st.caption(
        "Source: Dubai real estate transaction CSV files. "
        "All monetary values are expressed in AED."
    )

    st.caption(
        "Note: The available dataset contains Sales transactions only "
        "and covers 01 January 2026 to 29 October 2026."
    )

except Exception as error:
    st.error(f"Dashboard could not be loaded: {error}")
    st.exception(error)
