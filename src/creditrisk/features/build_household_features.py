"""
Build master household feature table.

Inputs:
    Level03.parquet

    land_features.parquet
    building_features.parquet
    transport_asset_features.parquet
    debt_features.parquet

Output:
    household_features.parquet
"""

import numpy as np
import pandas as pd

from creditrisk.config import (
    CLEANED_VISIT1_DIR,
    LAND_FEATURES_PATH,
    BUILDING_FEATURES_PATH,
    TRANSPORT_ASSET_FEATURES_PATH,
    DEBT_FEATURES_PATH,
    HOUSEHOLD_FEATURES_PATH
)


# =====================================================
# LOAD BASE HOUSEHOLDS
# =====================================================

def load_household_profile():

    df = pd.read_parquet(
        CLEANED_VISIT1_DIR / "Level03.parquet"
    )

    keep_cols = [

        "household_id",

        "state_code",
        "sector_code",

        "household_size",
        "religion",
        "social_group",
        "household_type",

        "owned_and_possessed_acres_0_00",

        "area_operated_by_the_household_acres_0_00",

        "pradhan_mantri_jeevan_jyoti_bima_yojana_pmjjby",

        "pradhan_mantri_suraksha_bima_yojana_pmsby",

        "atal_pension_yojana_apy"
    ]

    return df[keep_cols].copy()


# =====================================================
# MAIN
# =====================================================

def build_household_features():

    print("Loading household profile...")

    households = load_household_profile()

    print(
        f"Base households: {len(households):,}"
    )

    # -------------------------------------------------
    # LAND
    # -------------------------------------------------

    land = pd.read_parquet(
        LAND_FEATURES_PATH
    )

    households = households.merge(

        land,

        on="household_id",

        how="left"
    )

    # -------------------------------------------------
    # BUILDINGS
    # -------------------------------------------------

    buildings = pd.read_parquet(
        BUILDING_FEATURES_PATH
    )

    households = households.merge(

        buildings,

        on="household_id",

        how="left"
    )

    # -------------------------------------------------
    # TRANSPORT
    # -------------------------------------------------

    transport = pd.read_parquet(
        TRANSPORT_ASSET_FEATURES_PATH
    )

    households = households.merge(

        transport,

        on="household_id",

        how="left"
    )

    # -------------------------------------------------
    # DEBT
    # -------------------------------------------------

    debt = pd.read_parquet(
        DEBT_FEATURES_PATH
    )

    households = households.merge(

        debt,

        on="household_id",

        how="left"
    )

    # -------------------------------------------------
    # FILL NUMERIC NULLS
    # -------------------------------------------------

    numeric_cols = households.select_dtypes(
        include="number"
    ).columns

    households[numeric_cols] = (
        households[numeric_cols]
        .fillna(0)
    )

    # -------------------------------------------------
    # ASSET FEATURES
    # -------------------------------------------------

    households["gross_assets"] = (

        households["total_land_value"]

        +

        households["total_building_value"]

        +

        households["transport_asset_value"]

    )
    households["land_asset_share"] = np.where(

        households["gross_assets"] > 0,

        households["total_land_value"]
        /
        households["gross_assets"],

        np.nan
    )

    households["building_asset_share"] = np.where(

    households["gross_assets"] > 0,

    households["total_building_value"]
    /
    households["gross_assets"],

    np.nan
)

    households["transport_asset_share"] = np.where(

        households["gross_assets"] > 0,

        households["transport_asset_value"]
        /
        households["gross_assets"],

        np.nan
)

    # -------------------------------------------------
    # NET WORTH
    # -------------------------------------------------

    households["net_worth"] = (

        households["gross_assets"]

        -

        households["total_debt"]

    )

    # -------------------------------------------------
    # DEBT ASSET RATIO
    # -------------------------------------------------

    households["debt_asset_ratio"] = np.where(

        households["gross_assets"] > 0,

        households["total_debt"]
        /
        households["gross_assets"],

        np.nan

    )

    households["institutional_debt_share"] = np.where(

        households["total_debt"] > 0,

        households["institutional_debt"]
        /
        households["total_debt"],

        np.nan
    )

    households["informal_debt_share"] = np.where(

        households["total_debt"] > 0,

        households["informal_debt"]
        /
        households["total_debt"],

        np.nan
    )

    # -------------------------------------------------
    # DEBT FLAG
    # -------------------------------------------------

    households["has_debt"] = np.where(

        households["total_debt"] > 0,

        1,

        0

    )

    # -------------------------------------------------
    # LAND FLAG
    # -------------------------------------------------

    households["owns_land"] = np.where(

        households["total_land_value"] > 0,

        1,

        0

    )

    # -------------------------------------------------
    # BUILDING FLAG
    # -------------------------------------------------

    households["owns_building"] = np.where(

        households["total_building_value"] > 0,

        1,

        0

    )

    # -------------------------------------------------
    # SAVE
    # -------------------------------------------------

    households.to_parquet(

        HOUSEHOLD_FEATURES_PATH,

        index=False

    )

    print()

    print(
        f"Rows: {len(households):,}"
    )

    print(
        f"Columns: {households.shape[1]}"
    )

    print()

    print(
        f"Saved -> {HOUSEHOLD_FEATURES_PATH}"
    )

    return households


if __name__ == "__main__":

    build_household_features()