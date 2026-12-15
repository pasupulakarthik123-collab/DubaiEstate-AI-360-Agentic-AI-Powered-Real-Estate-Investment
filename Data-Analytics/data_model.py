from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "DataSets"

SOURCE_FILES = [
    DATA_DIR / "dubai_transactions_2026_part_1.csv",
    DATA_DIR / "dubai_transactions_2026_part_2.csv",
]

KEY = "TRANSACTION_NUMBER"

DUPLICATE_CHECK_COLUMNS = [
    "TRANS_VALUE",
    "ACTUAL_AREA",
    "INSTANCE_DATE",
    "GROUP_EN",
]

NUMERIC_COLUMNS = [
    "TRANS_VALUE",
    "ACTUAL_AREA",
    "PROCEDURE_AREA",
    "PARKING",
]

CATEGORY_COLUMNS = [
    "GROUP_EN",
    "PROCEDURE_EN",
    "IS_OFFPLAN_EN",
    "IS_FREE_HOLD_EN",
    "USAGE_EN",
    "AREA_EN",
    "PROP_TYPE_EN",
    "PROP_SB_TYPE_EN",
    "ROOMS_EN",
    "NEAREST_METRO_EN",
    "NEAREST_MALL_EN",
    "NEAREST_LANDMARK_EN",
    "MASTER_PROJECT_EN",
    "PROJECT_EN",
]


def load_source_data():
    frames = []
    expected_columns = None

    for file_path in SOURCE_FILES:
        if not file_path.exists():
            raise FileNotFoundError(f"Dataset not found: {file_path}")

        frame = pd.read_csv(file_path, low_memory=False)

        if expected_columns is None:
            expected_columns = list(frame.columns)
        elif list(frame.columns) != expected_columns:
            raise ValueError(
                f"Column mismatch detected in {file_path.name}"
            )

        frames.append(frame)
        print(f"Loaded {file_path.name}: {len(frame):,} rows")

    combined = pd.concat(frames, ignore_index=True)

    print(f"\nCombined source rows: {len(combined):,}")
    print(f"Columns: {len(combined.columns)}")

    return combined


def validate_duplicates(df):
    duplicate_rows = df[df.duplicated(KEY, keep=False)]

    if duplicate_rows.empty:
        return

    for column in DUPLICATE_CHECK_COLUMNS:
        variations = (
            duplicate_rows.groupby(KEY, dropna=False)[column]
            .nunique(dropna=False)
        )

        if (variations > 1).any():
            raise ValueError(
                f"Conflicting duplicate transaction values found in {column}"
            )

    print(
        f"Duplicate transaction IDs checked: "
        f"{duplicate_rows[KEY].nunique():,}"
    )
    print("No conflicts found in the checked transaction fields.")


def build_data_model(df):
    validate_duplicates(df)

    source_rows = len(df)
    duplicate_ids = int(df.loc[df.duplicated(KEY, keep=False), KEY].nunique())

    df = df.dropna(subset=[KEY]).copy()
    df = df.drop_duplicates(subset=[KEY], keep="first").copy()

    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    df["INSTANCE_DATE"] = pd.to_datetime(
        df["INSTANCE_DATE"],
        format="mixed",
        dayfirst=True,
        errors="coerce",
    )

    for column in CATEGORY_COLUMNS:
        if column in df.columns:
            df[column] = (
                df[column]
                .fillna("Missing")
                .astype(str)
                .str.strip()
                .replace("", "Missing")
            )

    df["YEAR"] = df["INSTANCE_DATE"].dt.year
    df["QUARTER"] = df["INSTANCE_DATE"].dt.quarter
    df["MONTH_NUMBER"] = df["INSTANCE_DATE"].dt.month
    df["MONTH_NAME"] = df["INSTANCE_DATE"].dt.month_name()
    df["MONTH_START"] = df["INSTANCE_DATE"].dt.to_period("M").dt.to_timestamp()
    df["YEAR_MONTH"] = df["INSTANCE_DATE"].dt.strftime("%Y-%m")

    df["IS_VALID_TRANSACTION_VALUE"] = (
        df["TRANS_VALUE"].notna() & (df["TRANS_VALUE"] > 0)
    )

    df["IS_VALID_ACTUAL_AREA"] = (
        df["ACTUAL_AREA"].notna() & (df["ACTUAL_AREA"] > 0)
    )

    df["IS_VALID_PRICE_PER_SQM"] = (
        df["IS_VALID_TRANSACTION_VALUE"] & df["IS_VALID_ACTUAL_AREA"]
    )

    df["PRICE_PER_SQM"] = (
        df["TRANS_VALUE"] / df["ACTUAL_AREA"]
    ).where(df["IS_VALID_PRICE_PER_SQM"])

    summary = {
        "Source rows": source_rows,
        "Duplicate transaction IDs": duplicate_ids,
        "Unique transaction records": len(df),
        "Model columns": len(df.columns),
        "Valid transaction values": int(df["IS_VALID_TRANSACTION_VALUE"].sum()),
        "Valid actual areas": int(df["IS_VALID_ACTUAL_AREA"].sum()),
        "Valid price per sqm records": int(df["IS_VALID_PRICE_PER_SQM"].sum()),
        "Missing transaction dates": int(df["INSTANCE_DATE"].isna().sum()),
        "Distinct areas": int(df["AREA_EN"].nunique()),
        "Date range": (
            f"{df['INSTANCE_DATE'].min().date()} to "
            f"{df['INSTANCE_DATE'].max().date()}"
        ),
    }

    print("\n--- DATA MODEL VALIDATION ---")
    for label, value in summary.items():
        print(f"{label}: {value:,}" if isinstance(value, int) else f"{label}: {value}")

    print("\n--- CALENDAR FIELDS ---")
    print(df[[
        "INSTANCE_DATE",
        "YEAR",
        "QUARTER",
        "MONTH_NUMBER",
        "MONTH_NAME",
        "MONTH_START",
        "YEAR_MONTH",
    ]].head(5).to_string(index=False))

    print("\n--- DATA MODEL COLUMN TYPES ---")
    print(df.dtypes.to_string())

    return df


if __name__ == "__main__":
    source_data = load_source_data()
    data_model = build_data_model(source_data)
    print("\nDay 9 data model build completed successfully.")
