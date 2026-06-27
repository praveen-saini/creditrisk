from rapidfuzz import fuzz

from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def select_columns(
    question,
    dataset_name,
    top_k=8
):

    conn = get_metadata_connection()

    columns = conn.execute(
        """
        SELECT
            column_name,
            description
        FROM columns_metadata
        WHERE dataset_name = ?
        """,
        [dataset_name]
    ).fetchall()

    mappings = conn.execute(
        """
        SELECT
            column_name,
            code,
            meaning
        FROM mappings
        WHERE dataset_name = ?
        """,
        [dataset_name]
    ).fetchall()

    statistics = conn.execute(
        """
        SELECT
            column_name,
            row_count,
            null_count,
            unique_count,
            minimum,
            maximum,
            average
        FROM statistics
        WHERE dataset_name = ?
        """,
        [dataset_name]
    ).fetchall()

    mapping_lookup = {}

    for column, code, meaning in mappings:

        mapping_lookup.setdefault(
            column,
            {}
        )[str(code)] = meaning

    stats_lookup = {}

    for row in statistics:

        stats_lookup[
            row[0]
        ] = {
            "row_count": row[1],
            "null_count": row[2],
            "unique_count": row[3],
            "minimum": row[4],
            "maximum": row[5],
            "average": row[6]
        }

    question = question.lower()

    results = []

    for column_name, description in columns:

        description = description or ""

        score = 0

        score += fuzz.token_set_ratio(
            question,
            column_name.lower()
        ) * 0.35

        score += fuzz.token_set_ratio(
            question,
            description.lower()
        ) * 0.65

        mappings_dict = mapping_lookup.get(
            column_name,
            {}
        )

        for meaning in mappings_dict.values():

            score = max(
                score,
                fuzz.token_set_ratio(
                    question,
                    str(meaning).lower()
                ) + 15
            )

        if score < 30:
            continue

        results.append(
            {
                "column": column_name,
                "description": description,
                "mappings": mappings_dict,
                "statistics": stats_lookup.get(
                    column_name,
                    {}
                ),
                "score": round(
                    score,
                    2
                )
            }
        )

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:top_k]