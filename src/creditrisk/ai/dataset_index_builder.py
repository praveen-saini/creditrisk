import json
from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def build_dataset_index():

    conn = get_metadata_connection()

    conn.execute(
        """
        DROP TABLE IF EXISTS dataset_index
        """
    )

    conn.execute(
        """
        CREATE TABLE dataset_index (

            dataset_name TEXT,

            columns_text TEXT,

            descriptions_text TEXT,

            search_text TEXT,

            columns_json TEXT

        )
        """
    )

    datasets = conn.execute(
        """
        SELECT DISTINCT dataset_name
        FROM columns_metadata
        ORDER BY dataset_name
        """
    ).fetchall()

    for (dataset,) in datasets:

        rows = conn.execute(
            """
            SELECT
                column_name,
                description
            FROM columns_metadata
            WHERE dataset_name = ?
            ORDER BY column_name
            """,
            [
                dataset
            ]
        ).fetchall()

        column_names = []
        descriptions = []
        columns_json = []

        for column, description in rows:

            column_names.append(
                column
            )
            columns_json.append(
                {
                    "column": column,
                    "description": description or ""
                }
            )

            if description is not None:

                descriptions.append(
                    description
                )
        search_text = " ".join([
            dataset,
            " ".join(column_names),
            " ".join(descriptions)
        ])

        conn.execute(
            """
            INSERT INTO dataset_index
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                dataset,
                " ".join(column_names),
                " ".join(descriptions),
                search_text,
                json.dumps(columns_json)
            ]
        )

    conn.close()

    print(
        "Dataset index created successfully."
    )