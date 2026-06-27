from pathlib import Path
import pyreadstat
import polars as pl
import pandas as pd

from creditrisk.ai.config import (
    RAW_DATA_DIR,
)
SUPPORTED_FILES = {
    ".csv",
    ".parquet",
    ".sav",
    ".xlsx",
    ".xlsm"
}
def discover_datasets():

    raw_dir = Path(
        RAW_DATA_DIR
    )

    datasets = []

    for file in (
        raw_dir.rglob("*")
    ):

        if (
            file.suffix.lower()
            in SUPPORTED_FILES
        ):

            datasets.append(file)

    return datasets
def load_dataset(path):

    suffix = (
        path.suffix.lower()
    )

    if suffix == ".parquet":

        return pl.read_parquet(path)

    if suffix == ".csv":

        return pl.read_csv(path)

    if suffix == ".sav":

        df, _ = pyreadstat.read_sav(
            str(path)
        )

        return pl.from_pandas(df)
    if suffix in {
        ".xlsx",
        ".xlsm"
    }:

        return pl.from_pandas(
            pd.read_excel(path)
        )

    raise ValueError(
        f"Unsupported file: {path}"
    )
def profile_dataset(path):

    df = load_dataset(path)

    numeric_columns, categorical_columns = (
        classify_columns(df)
    )

    return {

        "dataset":
            path.stem,

        "file_type":
            path.suffix,

        "rows":
            df.height,

        "columns":
            df.width,

        "column_names":
            df.columns,

        "dtypes":
            {
                col: str(dtype)
                for col, dtype
                in zip(
                    df.columns,
                    df.dtypes
                )
            },

        "numeric_columns":
            numeric_columns,

        "categorical_columns":
            categorical_columns,

        "sample_rows":
            df.head(5)
            .to_dicts()
    }
def classify_columns(df):

    numeric_columns = []

    categorical_columns = []

    for col in df.columns:

        dtype = str(
            df[col].dtype
        )

        if any(
            x in dtype.lower()
            for x in [
                "int",
                "float",
                "decimal"
            ]
        ):

            numeric_columns.append(col)

        else:

            categorical_columns.append(col)

    return (
        numeric_columns,
        categorical_columns
    )
def load_dataset_with_metadata(path):

    suffix = path.suffix.lower()

    if suffix == ".sav":

        df, meta = pyreadstat.read_sav(
            str(path)
        )

        return (
            pl.from_pandas(df),
            meta
        )

    raise ValueError(
        f"Metadata loading not supported for {suffix}"
    )
def build_column_dictionary(path):

    _, meta = load_dataset_with_metadata(
        path
    )

    rows = []

    for name, label in zip(
        meta.column_names,
        meta.column_labels
    ):

        rows.append(
            {
                "column_name": name,
                "description": label
            }
        )

    return rows
def build_value_labels(path):

    _, meta = load_dataset_with_metadata(
        path
    )

    return meta.variable_value_labels