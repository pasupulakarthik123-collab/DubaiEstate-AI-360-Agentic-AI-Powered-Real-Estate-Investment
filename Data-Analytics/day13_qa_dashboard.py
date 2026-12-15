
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
    page_title="DubaiEstate AI 360 | Day 13 QA Dashboard",
    page_icon="🏙️",
    layout="wide",
)

st.title("DubaiEstate AI 360")
st.subheader("Interactive Executive Dashboard")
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
    raw = raw.dropna(subset=[KEY]).drop_duplicates(KEY)

    values = pd.to_numeric(raw["TRANS_VALUE"], errors="coerce")
    areas_sqm = pd.to_numeric(raw["ACTUAL_AREA"], errors="coerce")

    valid_values = values[values > 0]
    valid_price = (values > 0) & (areas_sqm > 0)

    area_names = raw["AREA_EN"].astype("string").str.strip()
    valid_areas = area_names[
        area_names.notna() & (area_names != "")
    ]

    return {
        "Total Transactions": int(raw[KEY].nunique()),
        "Total Transaction Value": float(valid_values.sum()),
        "Median Transaction Value": float(valid_values.median()),
        "Distinct Areas": int(valid_areas.nunique()),
        "Median Price per Sq Metre": float(
            (values[valid_price] / areas_sqm[valid_price]).median()
        ),
    }


try:
    with st.spinner("Loading and validating transaction data..."):
        model = prepare_dashboard_data()
        independent_results = independently_validate()

    model["INSTANCE_DATE"] = pd.to_datetime(
        model["INSTANCE_DATE"], errors="coerce"
    )

    min_date = model["INSTANCE_DATE"].min().date()
    max_date = model["INSTANCE_DATE"].max().date()

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    if st.sidebar.button("Reset all filters", use_container_width=True):
        for key in [
            "filter_areas",
            "filter_types",
            "filter_status",
            "filter_usage",
            "filter_dates",
        ]:
            st.session_state.pop(key, None)
        st.rerun()

    areas = sorted(model["AREA_EN"].dropna().unique().tolist())
    property_types = sorted(
        model["PROP_TYPE_EN"].dropna().unique().tolist()
    )
    statuses = sorted(
        model["IS_OFFPLAN_EN"].dropna().unique().tolist()
    )
    usages = sorted(model["USAGE_EN"].dropna().unique().tolist())

    selected_areas = st.sidebar.multiselect(
        "Property Area",
        areas,
        key="filter_areas",
    )

    selected_types = st.sidebar.multiselect(
        "Property Type",
        property_types,
        key="filter_types",
    )

    selected_status = st.sidebar.multiselect(
        "Property Status",
        statuses,
        key="filter_status",
    )

    selected_usage = st.sidebar.multiselect(
        "Property Usage",
        usages,
        key="filter_usage",
    )

    selected_dates = st.sidebar.date_input(
        "Transaction Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="filter_dates",
    )

    st.sidebar.caption(
        "To reset, click Reset all filters. "
        "You can also clear individual selections."
    )

    # Apply filters
    filtered = model.copy()

    if selected_areas:
        filtered = filtered[filtered["AREA_EN"].isin(selected_areas)]

    if selected_types:
        filtered = filtered[
            filtered["PROP_TYPE_EN"].isin(selected_types)
        ]

    if selected_status:
        filtered = filtered[
            filtered["IS_OFFPLAN_EN"].isin(selected_status)
        ]

    if selected_usage:
        filtered = filtered[
            filtered["USAGE_EN"].isin(selected_usage)
        ]

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates
    elif len(selected_dates) == 1:
        start_date = end_date = selected_dates[0]
    else:
        start_date, end_date = min_date, max_date

    filtered = filtered[
        filtered["INSTANCE_DATE"].dt.date.between(
            start_date, end_date
        )
    ]

    # Filtered KPI calculations
    valid_values = filtered.loc[
        filtered["IS_VALID_TRANSACTION_VALUE"], "TRANS_VALUE"
    ]

    valid_prices = filtered.loc[
        filtered["IS_VALID_PRICE_PER_SQM"], "PRICE_PER_SQM"
    ]

    total_transactions = int(filtered[KEY].nunique())
    total_value = float(valid_values.sum())
    median_value = float(valid_values.median()) if not valid_values.empty else 0
    median_price_sqm = (
        float(valid_prices.median()) if not valid_prices.empty else 0
    )

    valid_areas = filtered.loc[
        filtered["AREA_EN"].notna()
        & (filtered["AREA_EN"] != "Missing")
        & (filtered["AREA_EN"] != ""),
        "AREA_EN",
    ]

    distinct_areas = int(valid_areas.nunique())

    # KPI cards
    st.markdown("### Key Performance Indicators")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Transactions", f"{total_transactions:,}")
    col2.metric(
        "Transaction Value",
        f"AED {total_value / 1_000_000_000:,.2f} B",
    )
    col3.metric("Median Transaction Value", f"AED {median_value:,.2f}")
    col4.metric("Distinct Areas", f"{distinct_areas:,}")
    col5.metric("Median Price per Sq Metre", f"AED {median_price_sqm:,.2f}")

    st.caption(
        f"Showing {total_transactions:,} transactions "
        f"from {start_date} to {end_date}."
    )

    st.divider()

    # Charts
    st.markdown("### Transaction Analysis")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("#### Transactions by Property Type")
        type_summary = (
            filtered.groupby("PROP_TYPE_EN")
            .size()
            .reset_index(name="Transactions")
            .sort_values("Transactions", ascending=False)
        )

        if not type_summary.empty:
            st.bar_chart(
                type_summary,
                x="PROP_TYPE_EN",
                y="Transactions",
            )
        else:
            st.info("No property type data for the selected filters.")

    with chart_col2:
        st.markdown("#### Monthly Transaction Count")
        monthly = (
            filtered.dropna(subset=["INSTANCE_DATE"])
            .assign(
                Month=lambda x: x["INSTANCE_DATE"].dt.to_period("M").astype(str)
            )
            .groupby("Month")
            .size()
            .reset_index(name="Transactions")
            .sort_values("Month")
        )

        if not monthly.empty:
            st.bar_chart(monthly, x="Month", y="Transactions")
        else:
            st.info("No monthly data for the selected filters.")

    st.divider()

    # Independent full-dataset validation
    st.markdown("### Independent KPI Validation")
    st.caption(
        "This validation compares the complete dataset against an "
        "independent calculation from the original CSV files. "
        "It is not affected by dashboard filters."
    )

    dashboard_results = {
        "Total Transactions": int(model[KEY].nunique()),
        "Total Transaction Value": float(
            model.loc[
                model["IS_VALID_TRANSACTION_VALUE"], "TRANS_VALUE"
            ].sum()
        ),
        "Median Transaction Value": float(
            model.loc[
                model["IS_VALID_TRANSACTION_VALUE"], "TRANS_VALUE"
            ].median()
        ),
        "Distinct Areas": int(
            model.loc[
                model["AREA_EN"].notna()
                & (model["AREA_EN"] != "Missing")
                & (model["AREA_EN"] != ""),
                "AREA_EN",
            ].nunique()
        ),
        "Median Price per Sq Metre": float(
            model.loc[
                model["IS_VALID_PRICE_PER_SQM"], "PRICE_PER_SQM"
            ].median()
        ),
    }

    validation_rows = []

    for name, dashboard_value in dashboard_results.items():
        independent_value = independent_results[name]

        matched = abs(dashboard_value - independent_value) < 0.01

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
        st.success("All five KPIs passed independent validation.")
    else:
        st.error("KPI validation mismatch detected. Please investigate.")

    st.divider()

    # Transaction details
    st.markdown("### Filtered Transaction Data")

    display_columns = [
        "TRANSACTION_NUMBER",
        "INSTANCE_DATE",
        "AREA_EN",
        "PROP_TYPE_EN",
        "IS_OFFPLAN_EN",
        "USAGE_EN",
        "TRANS_VALUE",
        "ACTUAL_AREA",
        "PRICE_PER_SQM",
    ]

    st.dataframe(
        filtered[display_columns],
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "Source: Dubai real estate transaction CSV files. "
        "Monetary values are in AED; price per square metre is in AED/m²."
    )
    st.caption(
        "Dataset contains Sales transactions only and covers "
        "01 January 2026 to 29 October 2026. October is a partial month."
    )
    st.caption(
        "Recorded transaction prices are historical records, "
        "not guaranteed valuations or investment returns."
    )

except Exception as error:
    st.error(f"Dashboard could not be loaded: {error}")
    st.exception(error)
