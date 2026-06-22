from .metadata_registry import (
    load_metadata
)


def build_value_mappings():

    metadata = load_metadata()

    value_df = metadata[
        "variable_value_dictionary.csv"
    ]

    mappings = {}

    for _, row in (
        value_df.iterrows()
    ):

        column = str(
            row["variable_label"]
        ).strip()

        meaning = str(
            row["meaning"]
        ).strip()

        code = row["code"]

        if column not in mappings:

            mappings[column] = {}

        mappings[column][
            meaning.lower()
        ] = code

    return mappings


def resolve_value(
    variable_label,
    user_value
):

    mappings = (
        build_value_mappings()
    )

    column_map = (
        mappings.get(
            variable_label,
            {}
        )
    )

    return column_map.get(
        str(user_value)
        .lower()
        .strip()
    )