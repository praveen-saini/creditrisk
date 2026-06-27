import duckdb
from pathlib import Path

from creditrisk.ai.config import (
    PROJECT_ROOT
)
PARQUET_DIR = (
    PROJECT_ROOT
    / "data"
    / "parquet_cache"
)

from creditrisk.ai.config import (
    DUCKDB_PATH
)

def get_connection():

    return duckdb.connect(
        str(DUCKDB_PATH)
    )
def register_parquet(
    parquet_path
):

    conn = get_connection()

    table_name = (
        Path(parquet_path)
        .stem
    )

    conn.execute(
        f"""
        CREATE OR REPLACE VIEW
        {table_name}
        AS
        SELECT *
        FROM read_parquet(
            '{parquet_path}'
        )
        """
    )

    return table_name
def register_all_datasets():

    conn = get_connection()

    for file in (
        PARQUET_DIR.glob(
            "*.parquet"
        )
    ):

        table_name = (
            file.stem
        )

        conn.execute(
            f"""
            CREATE OR REPLACE VIEW
            {table_name}
            AS
            SELECT *
            FROM read_parquet(
                '{file}'
            )
            """
        )

    return conn