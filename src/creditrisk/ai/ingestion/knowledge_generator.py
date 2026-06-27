from pathlib import Path

from creditrisk.ai.config import (
    KNOWLEDGE_BASE_DIR
)
def generate_dataset_markdown(
    snapshot
):
        lines = []

        lines.append(
            f"# {snapshot['dataset']}"
        )

        lines.append("")

        lines.append(
            "## Dataset Information"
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
            "## Columns"
        )

        lines.append("")

        for column in (
            snapshot["column_names"]
        ):

            label = (
                snapshot["column_labels"]
                .get(
                    column,
                    ""
                )
            )

            lines.append(
                f"### {column}"
            )

            lines.append(
                label
            )

            lines.append("")

        if snapshot["value_labels"]:

            lines.append(
                "## Value Mappings"
            )

            lines.append("")

            for column, values in (
                snapshot["value_labels"]
                .items()
            ):

                lines.append(
                    f"### {column}"
                )

                lines.append("")

                for code, meaning in (
                    values.items()
                ):

                    lines.append(
                        f"{code} = {meaning}"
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
            f"{snapshot['dataset']}.md"
        )

        output_file.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

        return output_file