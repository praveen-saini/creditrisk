from pathlib import Path

import pyreadstat

from creditrisk.ai.config import (
    RAW_DATA_DIR,
    PROJECT_ROOT
)
PARQUET_DIR = (
    PROJECT_ROOT
    / "data"
    / "parquet_cache"
)
def convert_sav_to_parquet(path):

    PARQUET_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        PARQUET_DIR /
        f"{path.stem}.parquet"
    )

    if output_path.exists():
        return output_path

    df, _ = pyreadstat.read_sav(
        str(path)
    )

    df.to_parquet(
        output_path
    )

    return output_path
def get_parquet_path(path):

    return (
        PARQUET_DIR /
        f"{path.stem}.parquet"
    )
from creditrisk.ai.metadata_builder import (
    discover_datasets
)
def build_parquet_cache():

    converted = []

    for dataset in discover_datasets():

        if dataset.suffix.lower() != ".sav":
            continue

        output = convert_sav_to_parquet(
            dataset
        )

        converted.append(
            output
        )

    return converted