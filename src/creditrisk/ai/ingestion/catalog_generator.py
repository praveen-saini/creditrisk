from pathlib import Path

from creditrisk.ai.config import (
    KNOWLEDGE_BASE_DIR
)

from creditrisk.ai.metadata_builder import (
    discover_datasets
)

from creditrisk.ai.ingestion.metadata_snapshot import (
    build_metadata_snapshot
)


def generate_dataset_catalog():

    lines = []

    lines.append(
        "# Dataset Catalog"
    )

    lines.append("")

    for dataset in (
        discover_datasets()
    ):

        snapshot = (
            build_metadata_snapshot(
                dataset
            )
        )

        lines.append(
            f"## {snapshot['dataset']}"
        )

        lines.append("")

        lines.append(
            f"Rows: {snapshot['rows']}"
        )

        lines.append(
            f"Columns: {snapshot['columns']}"
        )

        lines.append("")

        lines.append(
            "Key Columns:"
        )

        for column in (
            snapshot["key_columns"]
        ):

            lines.append(
                f"- {column}"
            )

        lines.append("")

        lines.append(
            "Geographic Columns:"
        )

        for column in (
            snapshot["geographic_columns"]
        ):

            lines.append(
                f"- {column}"
            )

        lines.append("")

        lines.append(
            "Mapped Columns:"
        )

        for column in (
            snapshot["mapped_columns"]
        ):

            lines.append(
                f"- {column}"
            )

        lines.append("")

        lines.append("---")
        lines.append("")

    output_file = (
        Path(KNOWLEDGE_BASE_DIR)
        / "dataset_catalog.md"
    )

    output_file.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return output_file