from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

METADATA_DIR = (
    PROJECT_ROOT /
    "metadata"
)

METADATA_FILES = [
    "data_dictionary.csv",
    "column_dictionary.csv",
    "variable_value_dictionary.csv",
    "dataset_catalog.csv"
]


def load_metadata():

    metadata = {}

    for file_name in METADATA_FILES:

        file_path = (
            METADATA_DIR /
            file_name
        )

        if file_path.exists():

            metadata[file_name] = (
                pd.read_csv(
                    file_path
                )
            )

    return metadata