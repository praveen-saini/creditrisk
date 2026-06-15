"""
Aggregate transport asset features.

Input:
    cleaned/visit1/Level09.parquet

Output:
    aggregated/visit1/transport_asset_features.parquet
"""

import pandas as pd

from creditrisk.config import (
    CLEANED_VISIT1_DIR,
    TRANSPORT_ASSET_FEATURES_PATH,
)


FARM_CODES = {"1", "01"}
NONFARM_CODES = {"2", "02"}
HOUSEHOLD_CODES = {"3", "03"}


def build_transport_asset_features():

    print("Loading Level09...")

    df = pd.read_parquet(
        CLEANED_VISIT1_DIR / "Level09.parquet"
    )

    # ------------------------------------------------
    # Numeric Conversion
    # ------------------------------------------------

    df["owned_value_rs"] = pd.to_numeric(
        df["owned_value_rs"],
        errors="coerce"
    ).fillna(0)

    # ------------------------------------------------
    # Category Splits
    # ------------------------------------------------

    use_col = (
        df["main_use_of_the_equipment_owned"]
        .astype(str)
        .str.strip()
    )

    df["farm_transport_asset_value"] = (
        df["owned_value_rs"]
        .where(use_col.isin(FARM_CODES), 0)
    )

    df["nonfarm_transport_asset_value"] = (
        df["owned_value_rs"]
        .where(use_col.isin(NONFARM_CODES), 0)
    )

    df["household_transport_asset_value"] = (
        df["owned_value_rs"]
        .where(use_col.isin(HOUSEHOLD_CODES), 0)
    )

    # ------------------------------------------------
    # Household Aggregation
    # ------------------------------------------------

    transport_features = (

        df

        .groupby(
            "household_id",
            as_index=False
        )

        .agg(

            transport_asset_count=(
                "serial_no",
                "count"
            ),

            transport_asset_value=(
                "owned_value_rs",
                "sum"
            ),

            farm_transport_asset_value=(
                "farm_transport_asset_value",
                "sum"
            ),

            nonfarm_transport_asset_value=(
                "nonfarm_transport_asset_value",
                "sum"
            ),

            household_transport_asset_value=(
                "household_transport_asset_value",
                "sum"
            )
        )
    )

    print(
        f"Households aggregated: "
        f"{len(transport_features):,}"
    )

    transport_features.to_parquet(
        TRANSPORT_ASSET_FEATURES_PATH,
        index=False
    )

    print(
        f"Saved -> {TRANSPORT_ASSET_FEATURES_PATH}"
    )

    return transport_features


if __name__ == "__main__":

    build_transport_asset_features()