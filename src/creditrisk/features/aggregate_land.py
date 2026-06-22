"""
Aggregate land-related household features.

Input:
    cleaned/visit1/Level05.parquet

Output:
    aggregated/visit1/land_features.parquet
"""

import pandas as pd

from creditrisk.config import (
    CLEANED_VISIT1_DIR,
    LAND_FEATURES_PATH,
)


def build_land_features():

    print("Loading Level05...")

    df = pd.read_parquet(
        CLEANED_VISIT1_DIR / "Level05.parquet"
    )

    # ---------------------------------------------
    # Numeric Conversion
    # ---------------------------------------------

    df["land_owned_area_acres_0_00"] = pd.to_numeric(
        df["land_owned_area_acres_0_00"],
        errors="coerce"
    ).fillna(0)

    df["land_owned_value_rs"] = pd.to_numeric(
        df["land_owned_value_rs"],
        errors="coerce"
    ).fillna(0)

    df["area_owned_by_female_member_acres_0_00"] = pd.to_numeric(
        df["area_owned_by_female_member_acres_0_00"],
        errors="coerce"
    ).fillna(0)

    # ---------------------------------------------
    # Household Aggregation
    # ---------------------------------------------

    land_features = (

        df

        .groupby(
            "household_id",
            as_index=False
        )

        .agg(

            land_plot_count=(
                "serial_no_of_plot",
                "count"
            ),

            total_land_area=(
                "land_owned_area_acres_0_00",
                "sum"
            ),

            total_land_value=(
                "land_owned_value_rs",
                "sum"
            ),

            female_owned_land_area=(
                "area_owned_by_female_member_acres_0_00",
                "sum"
            )
        )
    )

    print(
        f"Households aggregated: "
        f"{len(land_features):,}"
    )

    land_features.to_parquet(
        LAND_FEATURES_PATH,
        index=False
    )

    print(
        f"Saved -> {LAND_FEATURES_PATH}"
    )

    return land_features


if __name__ == "__main__":

    build_land_features()