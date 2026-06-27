from creditrisk.ai.metadata_builder import (
    discover_datasets,
    build_value_labels
)
def build_mapping_cache():

    mappings = {}

    for dataset in discover_datasets():

        labels = build_value_labels(
            dataset
        )

        for column, values in labels.items():

            mappings[column] = values

    return mappings