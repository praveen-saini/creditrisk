from pathlib import Path

from creditrisk.ai.config import (
    KNOWLEDGE_BASE_DIR
)


def generate_dataset_markdown(
    profile,
    column_dictionary
):

    lines = []

    lines.append(
        f"# {profile['dataset']}"
    )

    lines.append("")

    lines.append(
        "## Dataset Information"
    )

    lines.append("")

    lines.append(
        f"Rows: {profile['rows']}"
    )

    lines.append(
        f"Columns: {profile['columns']}"
    )

    lines.append("")

    lines.append(
        "## Columns"
    )

    lines.append("")

    for row in column_dictionary:

        lines.append(
            f"### {row['column_name']}"
        )

        lines.append(
            row["description"]
        )

        lines.append("")

    output_dir = (
        Path(KNOWLEDGE_BASE_DIR)
        / "datasets"
    )

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_dir
        /
        f"{profile['dataset']}.md"
    )

    output_file.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return output_file