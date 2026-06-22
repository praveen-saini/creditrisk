"""
Aggregate building-related household features.

Input:
    cleaned/visit1/Level07.parquet

Output:
    aggregated/visit1/building_features.parquet
"""

import pandas as pd

from creditrisk.config import (
    CLEANED_VISIT1_DIR,
    BUILDING_FEATURES_PATH,
)


def build_building_features():

    print("Loading Level07...")

    df = pd.read_parquet(
        CLEANED_VISIT1_DIR / "Level07.parquet"
    )

    # ---------------------------------------------
    # Numeric Conversion
    # ---------------------------------------------

    df["owned_area_in_sq_m_0_00"] = pd.to_numeric(
        df["owned_area_in_sq_m_0_00"],
        errors="coerce"
    ).fillna(0)

    df["owned_value_rs_in_whole_no"] = pd.to_numeric(
        df["owned_value_rs_in_whole_no"],
        errors="coerce"
    ).fillna(0)

    # ---------------------------------------------
    # Household Aggregation
    # ---------------------------------------------

    building_features = (

        df

        .groupby(
            "household_id",
            as_index=False
        )

        .agg(

            building_count=(
                "serial_no",
                "count"
            ),

            total_building_area_sq_m=(
                "owned_area_in_sq_m_0_00",
                "sum"
            ),

            total_building_value=(
                "owned_value_rs_in_whole_no",
                "sum"
            )
        )
    )

    print(
        f"Households aggregated: "
        f"{len(building_features):,}"
    )

    building_features.to_parquet(
        BUILDING_FEATURES_PATH,
        index=False
    )

    print(
        f"Saved -> {BUILDING_FEATURES_PATH}"
    )

    return building_features


if __name__ == "__main__":

    build_building_features()