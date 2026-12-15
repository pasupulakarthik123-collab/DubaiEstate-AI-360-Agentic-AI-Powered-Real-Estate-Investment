
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Dubai Real Estate - Market Segments",
    page_icon="🏙️",
    layout="wide"
)

st.title("Dubai Real Estate – Market Segmentation")
st.caption(
    "Property type, Off-Plan vs Ready, and area-wise "
    "transaction comparisons."
)


# --------------------------------------------------
# 2. LOAD DATASETS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_ROOT / "DataSets"

CSV_FILES = [
    DATA_FOLDER / "dubai_transactions_2026_part_1.csv",
    DATA_FOLDER / "dubai_transactions_2026_part_2.csv"
]

@st.cache_data
def load_data():
    frames = []

    for file_path in CSV_FILES:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        frames.append(pd.read_csv(file_path))

    # Append both datasets without modifying originals
    df = pd.concat(frames, ignore_index=True)

    return df


try:
    df = load_data()

except Exception as error:
    st.error(f"Unable to load datasets: {error}")
    st.stop()


# --------------------------------------------------
# 3. VALIDATE REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "AREA_EN",
    "PROP_TYPE_EN",
    "IS_OFFPLAN_EN"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        f"Required columns are missing: {missing_columns}"
    )
    st.stop()


# --------------------------------------------------
# 4. CLEAN SEGMENT LABELS
# --------------------------------------------------

for column in required_columns:
    df[column] = (
        df[column]
        .fillna("Not Specified")
        .astype(str)
        .str.strip()
        .replace("", "Not Specified")
    )


# --------------------------------------------------
# 5. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

property_options = sorted(
    df["PROP_TYPE_EN"].unique().tolist()
)

selected_properties = st.sidebar.multiselect(
    "Select Property Types",
    options=property_options,
    default=property_options
)

area_options = sorted(
    df["AREA_EN"].unique().tolist()
)

selected_areas = st.sidebar.multiselect(
    "Select Areas",
    options=area_options
)

min_area_count = st.sidebar.slider(
    "Minimum transactions per area",
    min_value=1,
    max_value=200,
    value=30,
    help="Areas below this count are excluded from the area comparison chart."
)


# --------------------------------------------------
# 6. APPLY FILTERS
# --------------------------------------------------

filtered_df = df[
    df["PROP_TYPE_EN"].isin(selected_properties)
].copy()

if selected_areas:
    filtered_df = filtered_df[
        filtered_df["AREA_EN"].isin(selected_areas)
    ]


if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# --------------------------------------------------
# 7. SUMMARY METRICS
# --------------------------------------------------

st.header("Market Segment Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Transactions",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Property Types",
    filtered_df["PROP_TYPE_EN"].nunique()
)

col3.metric(
    "Areas",
    filtered_df["AREA_EN"].nunique()
)


# --------------------------------------------------
# 8. PROPERTY TYPE COMPARISON
# --------------------------------------------------

st.divider()
st.header("1. Property Type Comparison")

property_counts = (
    filtered_df["PROP_TYPE_EN"]
    .value_counts()
    .reset_index()
)

property_counts.columns = [
    "Property Type",
    "Transaction Count"
]

property_counts["Percentage"] = (
    property_counts["Transaction Count"]
    / property_counts["Transaction Count"].sum()
    * 100
)

fig_property = px.bar(
    property_counts,
    x="Property Type",
    y="Transaction Count",
    text="Transaction Count",
    color="Property Type",
    title="Transactions by Property Type"
)

fig_property.update_layout(
    xaxis_title="Property Type",
    yaxis_title="Number of Transactions",
    showlegend=False
)

st.plotly_chart(fig_property, use_container_width=True)

st.dataframe(
    property_counts.round(2),
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# 9. OFF-PLAN VS READY COMPARISON
# --------------------------------------------------

st.divider()
st.header("2. Off-Plan vs Ready Comparison")

offplan_counts = (
    filtered_df["IS_OFFPLAN_EN"]
    .value_counts()
    .reset_index()
)

offplan_counts.columns = [
    "Property Status",
    "Transaction Count"
]

offplan_counts["Percentage"] = (
    offplan_counts["Transaction Count"]
    / offplan_counts["Transaction Count"].sum()
    * 100
)

fig_offplan = px.bar(
    offplan_counts,
    x="Property Status",
    y="Transaction Count",
    text="Transaction Count",
    color="Property Status",
    title="Off-Plan and Ready Property Transactions"
)

fig_offplan.update_layout(
    xaxis_title="Property Status",
    yaxis_title="Number of Transactions",
    showlegend=False
)

st.plotly_chart(fig_offplan, use_container_width=True)

st.dataframe(
    offplan_counts.round(2),
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# 10. AREA-WISE TRANSACTION COMPARISON
# --------------------------------------------------

st.divider()
st.header("3. Area-wise Transaction Comparison")

area_counts = (
    filtered_df["AREA_EN"]
    .value_counts()
    .reset_index()
)

area_counts.columns = [
    "Area",
    "Transaction Count"
]

# Exclude small sample groups from the comparison chart
eligible_areas = area_counts[
    area_counts["Transaction Count"] >= min_area_count
].copy()

top_areas = (
    eligible_areas
    .sort_values("Transaction Count", ascending=False)
    .head(20)
)

if top_areas.empty:
    st.warning(
        "No areas meet the selected minimum transaction count. "
        "Reduce the minimum count to view the chart."
    )
else:
    fig_area = px.bar(
        top_areas.sort_values(
            "Transaction Count",
            ascending=True
        ),
        x="Transaction Count",
        y="Area",
        orientation="h",
        text="Transaction Count",
        title="Top 20 Areas by Transaction Count",
        color="Transaction Count"
    )

    fig_area.update_layout(
        xaxis_title="Number of Transactions",
        yaxis_title="Area"
    )

    st.plotly_chart(
        fig_area,
        use_container_width=True
    )


# --------------------------------------------------
# 11. SMALL SAMPLE GROUPS
# --------------------------------------------------

st.subheader("Small Sample Area Groups")

small_areas = area_counts[
    area_counts["Transaction Count"] < min_area_count
]

st.write(
    f"Areas excluded from the area chart due to the "
    f"minimum-count threshold: {len(small_areas)}"
)

with st.expander("View excluded areas"):
    st.dataframe(
        small_areas,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# 12. DOWNLOAD RESULTS
# --------------------------------------------------

st.divider()
st.header("Download Segment Analysis")

csv_data = property_counts.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Property Type Analysis",
    data=csv_data,
    file_name="property_type_segments.csv",
    mime="text/csv"
)

area_csv = area_counts.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Area Transaction Counts",
    data=area_csv,
    file_name="area_transaction_counts.csv",
    mime="text/csv"
)


# --------------------------------------------------
# 13. DATASET INFORMATION
# --------------------------------------------------

st.divider()
st.header("Dataset Information")

info1, info2, info3 = st.columns(3)

info1.metric("Total Records", f"{len(df):,}")
info2.metric("Total Columns", len(df.columns))
info3.metric("Source CSV Files", len(CSV_FILES))

st.caption(
    "Analysis uses both approved 2026 transaction datasets. "
    "Original source files remain unchanged. "
    "Transaction counts represent records, not confirmed unique transactions."
)

st.success("Market segmentation dashboard generated successfully.")
