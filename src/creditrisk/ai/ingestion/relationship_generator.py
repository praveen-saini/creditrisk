from pathlib import Path

from creditrisk.ai.config import (
    KNOWLEDGE_BASE_DIR
)

from creditrisk.ai.metadata_builder import (
    discover_datasets,
    load_dataset
)


def generate_relationships():

    parent_tables = []

    child_tables = []

    for dataset in discover_datasets():

        df = load_dataset(
            dataset
        )

        if "HHID" not in df.columns:
            continue

        rows = df.height

        unique_hhid = (
            df["HHID"]
            .n_unique()
        )

        if rows == unique_hhid:

            parent_tables.append(
                dataset.stem
            )

        else:

            child_tables.append(
                dataset.stem
            )

    lines = []

    lines.append(
        "# Dataset Relationships"
    )

    lines.append("")

    for parent in parent_tables:

        for child in child_tables:

            lines.append(
                f"{parent} -> {child}"
            )

            lines.append(
                "Join Key: HHID"
            )

            lines.append(
                "Relationship: One Household -> Many Records"
            )

            lines.append("")

    output_file = (
        Path(KNOWLEDGE_BASE_DIR)
        / "relationships.md"
    )

    output_file.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return output_file