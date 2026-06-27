import json
from rapidfuzz import fuzz

from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def select_datasets(
    question,
    top_k=3
):

    conn = get_metadata_connection()

    datasets = conn.execute(
        """
        SELECT
            dataset_name,
            search_text,
            columns_json
        FROM dataset_index
        """
    ).fetchall()

    candidates = []

    question = question.lower()

    for dataset, search_text, columns_json in datasets:

        score = fuzz.token_set_ratio(
            question,
            search_text.lower()
        )

        candidates.append(
            {
                "dataset": dataset,
                "score": score,
                "columns": json.loads(columns_json)
            }
        )

    candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return candidates[:top_k]