from pathlib import Path

import pandas as pd

from .metadata_registry import load_metadata

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT /
    "data" /
    "processed" /
    "master_household_v2.parquet"
)


def get_schema_context():

    df = pd.read_parquet(
        DATA_PATH
    )

    metadata = load_metadata()

    context = []

    context.append(
        "Dataset: AIDIS Household Dataset"
    )

    context.append(
        f"Rows: {len(df)}"
    )

    context.append(
        f"Columns: {', '.join(df.columns)}"
    )

    if "data_dictionary.csv" in metadata:

        dictionary_df = metadata[
            "data_dictionary.csv"
        ]

        context.append(
            "\nColumn Definitions:"
        )

        for _, row in (
            dictionary_df
            .head(100)
            .iterrows()
        ):

            context.append(
                f"{row['column_name']} : "
                f"{row['variable_label']}"
            )

    if "value_dictionary.csv" in metadata:

        value_df = metadata[
            "value_dictionary.csv"
        ]

        context.append(
            "\nValue Mappings:"
        )

        for _, row in (
            value_df
            .head(200)
            .iterrows()
        ):

            context.append(
                f"{row['column_name']} "
                f"{row['code']} = "
                f"{row['meaning']}"
            )

    return "\n".join(context)