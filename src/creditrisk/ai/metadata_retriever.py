from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def retrieve_metadata(selected_datasets):

    conn = get_metadata_connection()

    enriched = []

    for dataset in selected_datasets:

        dataset_name = dataset["dataset"]

        columns = []

        for column in dataset["columns"]:

            column_name = column["column"]

            mappings = conn.execute(
                """
                SELECT
                    code,
                    meaning
                FROM mappings
                WHERE dataset_name = ?
                AND column_name = ?
                """,
                [
                    dataset_name,
                    column_name
                ]
            ).fetchall()

            mapping_dict = {}

            for code, meaning in mappings:

                mapping_dict[str(code)] = meaning

            statistics = conn.execute(
                """
                SELECT
                    row_count,
                    null_count,
                    unique_count,
                    minimum,
                    maximum,
                    average
                FROM statistics
                WHERE dataset_name = ?
                AND column_name = ?
                """,
                [
                    dataset_name,
                    column_name
                ]
            ).fetchone()

            statistics_dict = {}

            if statistics:

                statistics_dict = {
                    "row_count": statistics[0],
                    "null_count": statistics[1],
                    "unique_count": statistics[2],
                    "minimum": statistics[3],
                    "maximum": statistics[4],
                    "average": statistics[5]
                }

            columns.append(
                {
                    "column": column_name,
                    "description": column["description"],
                    "mappings": mapping_dict,
                    "statistics": statistics_dict
                }
            )

        relationships = conn.execute(
            """
            SELECT
                parent_table,
                child_table,
                join_key,
                cardinality
            FROM relationships
            WHERE parent_table = ?
               OR child_table = ?
            """,
            [
                dataset_name,
                dataset_name
            ]
        ).fetchall()

        enriched.append(
            {
                "dataset": dataset_name,
                "columns": columns,
                "relationships": relationships
            }
        )

    return enriched