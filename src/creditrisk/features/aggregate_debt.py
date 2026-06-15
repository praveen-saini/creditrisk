"""
Aggregate debt-related household features.

Input:
    cleaned/visit1/Level14.parquet

Output:
    aggregated/visit1/debt_features.parquet
"""

import pandas as pd

from creditrisk.config import (
    CLEANED_VISIT1_DIR,
    DEBT_FEATURES_PATH,
)


# =====================================================
# CATEGORY DEFINITIONS
# =====================================================

INSTITUTIONAL_CODES = {
    "01", "02", "03", "04", "05", "06",
    "07", "08", "10", "11", "12", "13"
}

INFORMAL_CODES = {
    "14", "15", "16", "17", "18", "19", "20"
}


# =====================================================
# MAIN
# =====================================================

def build_debt_features():

    print("Loading Level14...")

    df = pd.read_parquet(
        CLEANED_VISIT1_DIR / "Level14.parquet"
    )

    debt_col = (
        "amount_rs_outstanding_including_interest_"
        "as_on_date_of_survey"
    )

    # -------------------------------------------------
    # Clean amount column
    # -------------------------------------------------

    df[debt_col] = pd.to_numeric(
        df[debt_col],
        errors="coerce"
    ).fillna(0)

    # -------------------------------------------------
    # Debt Source Flags
    # -------------------------------------------------

    df["institutional_debt_amt"] = (
        df[debt_col]
        .where(
            df["credit_agency"]
            .astype(str)
            .str.zfill(2)
            .isin(INSTITUTIONAL_CODES),
            0
        )
    )

    df["informal_debt_amt"] = (
        df[debt_col]
        .where(
            df["credit_agency"]
            .astype(str)
            .str.zfill(2)
            .isin(INFORMAL_CODES),
            0
        )
    )

    # -------------------------------------------------
    # Tenure
    # -------------------------------------------------

    df["short_term_debt"] = (
        df[debt_col]
        .where(
            df["tenure_of_loan"]
            .astype(str)
            == "1",
            0
        )
    )

    df["medium_term_debt"] = (
        df[debt_col]
        .where(
            df["tenure_of_loan"]
            .astype(str)
            == "2",
            0
        )
    )

    df["long_term_debt"] = (
        df[debt_col]
        .where(
            df["tenure_of_loan"]
            .astype(str)
            == "3",
            0
        )
    )

    # -------------------------------------------------
    # Interest Type
    # -------------------------------------------------

    df["simple_interest_debt"] = (
        df[debt_col]
        .where(
            df["nature_of_interest"]
            .astype(str)
            == "2",
            0
        )
    )

    df["compound_interest_debt"] = (
        df[debt_col]
        .where(
            df["nature_of_interest"]
            .astype(str)
            == "3",
            0
        )
    )

    # -------------------------------------------------
    # Security
    # -------------------------------------------------

    df["secured_debt"] = (
        df[debt_col]
        .where(
            df["whether_the_loan_is_secured"]
            .astype(str)
            == "1",
            0
        )
    )

    df["unsecured_debt"] = (
        df[debt_col]
        .where(
            df["whether_the_loan_is_secured"]
            .astype(str)
            == "2",
            0
        )
    )

    # -------------------------------------------------
    # Household Aggregation
    # -------------------------------------------------

    debt_features = (

        df

        .groupby(
            "household_id",
            as_index=False
        )

        .agg(

            loan_count=(
                "serial_no",
                "count"
            ),

            total_debt=(
                debt_col,
                "sum"
            ),

            institutional_debt=(
                "institutional_debt_amt",
                "sum"
            ),

            informal_debt=(
                "informal_debt_amt",
                "sum"
            ),

            short_term_debt=(
                "short_term_debt",
                "sum"
            ),

            medium_term_debt=(
                "medium_term_debt",
                "sum"
            ),

            long_term_debt=(
                "long_term_debt",
                "sum"
            ),

            simple_interest_debt=(
                "simple_interest_debt",
                "sum"
            ),

            compound_interest_debt=(
                "compound_interest_debt",
                "sum"
            ),

            secured_debt=(
                "secured_debt",
                "sum"
            ),

            unsecured_debt=(
                "unsecured_debt",
                "sum"
            )
        )
    )

    print(
        f"Households aggregated: "
        f"{len(debt_features):,}"
    )

    debt_features.to_parquet(
        DEBT_FEATURES_PATH,
        index=False
    )

    print(
        f"Saved -> {DEBT_FEATURES_PATH}"
    )

    return debt_features


if __name__ == "__main__":

    build_debt_features()