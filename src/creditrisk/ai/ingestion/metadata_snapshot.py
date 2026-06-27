from creditrisk.ai.metadata_builder import (
    profile_dataset
)

from creditrisk.ai.ingestion.spss_metadata import (
    load_spss_metadata
)


def build_metadata_snapshot(
    dataset_path
):

    profile = profile_dataset(
        dataset_path
    )

    meta = load_spss_metadata(
        dataset_path
    )

    column_labels = {}

    for column, label in zip(
        meta.column_names,
        meta.column_labels
    ):

        column_labels[column] = label

    mapped_columns = list(
        meta.variable_value_labels.keys()
    )

    key_columns = []

    for column in (
        profile["column_names"]
    ):

        if column.upper() in [
            "HHID",
            "PID",
            "ID"
        ]:

            key_columns.append(
                column
            )

    geographic_columns = []

    for column in (
        profile["column_names"]
    ):

        name = column.lower()

        if any(
            x in name
            for x in [
                "state",
                "district",
                "region"
            ]
        ):

            geographic_columns.append(
                column
            )

    return {

        "dataset":
            profile["dataset"],

        "rows":
            profile["rows"],

        "columns":
            profile["columns"],

        "column_names":
            profile["column_names"],

        "column_labels":
            column_labels,

        "value_labels":
            meta.variable_value_labels,

        "numeric_columns":
            profile["numeric_columns"],

        "categorical_columns":
            profile["categorical_columns"],

        "mapped_columns":
            mapped_columns,

        "key_columns":
            key_columns,

        "geographic_columns":
            geographic_columns
    }