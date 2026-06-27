from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def retrieve_schema(
    question
):

    conn = get_metadata_connection()

    tokens = [
        token.lower()
        for token in question.split()
        if len(token) > 2
    ]

    columns = []

    mappings = []

    seen_columns = set()

    for token in tokens:

        column_rows = conn.execute(
            """
            SELECT
                dataset_name,
                column_name,
                description
            FROM columns_metadata
            WHERE LOWER(column_name)
            LIKE ?

            OR LOWER(description)
            LIKE ?
            """,
            [
                f"%{token}%",
                f"%{token}%"
            ]
        ).fetchall()

        for row in column_rows:

            key = (
                row[0],
                row[1]
            )

            if key not in seen_columns:

                columns.append(row)

                seen_columns.add(
                    key
                )

        mapping_rows = conn.execute(
            """
            SELECT
                dataset_name,
                column_name,
                code,
                meaning
            FROM mappings
            WHERE LOWER(meaning)
            LIKE ?
            """,
            [
                f"%{token}%"
            ]
        ).fetchall()

        mappings.extend(
            mapping_rows
        )

    return {
        "columns": columns,
        "mappings": mappings
    }
def find_candidate_datasets(
    columns
):

    scores = {}

    for dataset, column, description in columns:

        scores[dataset] = (
            scores.get(
                dataset,
                0
            ) + 1
        )

    return sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )