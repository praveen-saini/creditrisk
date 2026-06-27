from rapidfuzz import fuzz

from creditrisk.ai.metadata_store import (
    get_metadata_connection
)

from creditrisk.ai.metadata_object import (
    build_metadata_object
)


def retrieve_context(
    semantic_query,
    top_k=25
):

    conn = get_metadata_connection()

    rows = conn.execute(
        """
        SELECT
            dataset_name,
            column_name,
            description
        FROM columns_metadata
        """
    ).fetchall()

    search_terms = []

    search_terms.extend(
        semantic_query.get(
            "concepts",
            []
        )
    )

    search_terms.extend(
        semantic_query.get(
            "filters",
            []
        )
    )

    candidates = []

    seen = set()

    for dataset, column, description in rows:

        searchable = " ".join(
            [
                dataset,
                column,
                description or ""
            ]
        ).lower()

        score = 0

        for concept in semantic_query.get("concepts", []):

            score += (
                fuzz.token_set_ratio(
                    concept.lower(),
                    searchable
                ) * 3
            )

        for flt in semantic_query.get("filters", []):

            score += (
                fuzz.token_set_ratio(
                    flt.lower(),
                    searchable
                )
            )

        if score < 40:
            continue

        key = (
            dataset,
            column
        )

        if key in seen:
            continue

        seen.add(
            key
        )

        metadata = build_metadata_object(
            dataset,
            column
        )

        if metadata is None:
            continue

        metadata["score"] = score

        candidates.append(
            metadata
        )

    #
    # Search mappings separately
    #

    mappings = conn.execute(
        """
        SELECT
            dataset_name,
            column_name,
            code,
            meaning
        FROM mappings
        """
    ).fetchall()

    for dataset, column, code, meaning in mappings:

        searchable = " ".join(
            [
                dataset,
                column,
                code,
                meaning
            ]
        ).lower()

        score = 0

        for term in search_terms:

            score = max(
                score,
                fuzz.token_set_ratio(
                    term.lower(),
                    searchable
                )
            )

        if score < 55:
            continue

        key = (
            dataset,
            column
        )

        if key in seen:
            continue

        seen.add(
            key
        )

        metadata = build_metadata_object(
            dataset,
            column
        )

        if metadata is None:
            continue

        metadata["score"] = score

        candidates.append(
            metadata
        )

    candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return candidates[:top_k]