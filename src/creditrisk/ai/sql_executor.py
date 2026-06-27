import duckdb

from pathlib import Path

from creditrisk.ai.config import (
    PARQUET_CACHE_DIR
)


DATASET_PATHS = {
    file.stem: str(file)
    for file in Path(PARQUET_CACHE_DIR).glob("*.parquet")
}


def execute_sql(
    sql,
    context
):

    conn = duckdb.connect()

    #
    # Register required datasets
    #

    for dataset in context:

        dataset_name = dataset["dataset"]

        parquet_path = DATASET_PATHS[
            dataset_name
        ]

        conn.execute(
            f"""
            CREATE OR REPLACE VIEW {dataset_name}
            AS
            SELECT *
            FROM read_parquet('{parquet_path}')
            """
        )

    result = conn.execute(
        sql
    ).fetchdf()

    conn.close()

    return result