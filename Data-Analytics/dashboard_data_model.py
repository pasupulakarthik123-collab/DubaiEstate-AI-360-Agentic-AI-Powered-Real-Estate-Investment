
from pathlib import Path
import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_FOLDER = PROJECT_ROOT / "DataSets"

PART_1 = DATASET_FOLDER / "dubai_transactions_2026_part_1.csv"
PART_2 = DATASET_FOLDER / "dubai_transactions_2026_part_2.csv"


def load_and_combine_data():
    """Load both transaction files and append their records."""

    df1 = pd.read_csv(PART_1)
    df2 = pd.read_csv(PART_2)

    # Check whether both files have the same columns
    if list(df1.columns) != list(df2.columns):
        raise ValueError("The two CSV files have different schemas.")

    # Append both datasets
    df = pd.concat([df1, df2], ignore_index=True)

    return df


def create_calendar_fields(df):
    """Create calendar fields using INSTANCE_DATE."""

    df["INSTANCE_DATE"] = pd.to_datetime(
        df["INSTANCE_DATE"], errors="coerce"
    )

    df["YEAR"] = df["INSTANCE_DATE"].dt.year
    df["MONTH"] = df["INSTANCE_DATE"].dt.month
    df["MONTH_NAME"] = df["INSTANCE_DATE"].dt.strftime("%B")
    df["QUARTER"] = df["INSTANCE_DATE"].dt.to_period("Q").astype("string")

    return df


def main():
    df = load_and_combine_data()
    df = create_calendar_fields(df)

    # Categorical fields for dashboard filters
    filter_columns = [
        "AREA_EN",
        "PROP_TYPE_EN",
        "PROP_SB_TYPE_EN",
        "USAGE_EN",
        "IS_OFFPLAN_EN",
        "IS_FREE_HOLD_EN"
    ]

    print("\n========== DASHBOARD DATA MODEL ==========")

    print("\nDataset row count:", len(df))
    print("Number of columns:", len(df.columns))

    print("\nSchema:")
    print(df.dtypes.to_string())

    print("\nCalendar fields created:")
    print(["YEAR", "MONTH", "MONTH_NAME", "QUARTER"])

    print("\nCategorical filter fields:")
    for column in filter_columns:
        if column in df.columns:
            print(f"{column}: {df[column].nunique(dropna=True)} categories")
        else:
            print(f"{column}: Column not found")

    print("\nDate range:")
    print("Start:", df["INSTANCE_DATE"].min())
    print("End:", df["INSTANCE_DATE"].max())

    # Save the prepared dashboard data model
    output_folder = Path(__file__).resolve().parent / "outputs"
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "dashboard_data_model.csv"
    df.to_csv(output_file, index=False)

    print("\nCombined data model saved to:", output_file)
    print("\nData model creation completed successfully.")


if __name__ == "__main__":
    main()
