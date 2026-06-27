import duckdb

from creditrisk.ai.config import (
    METADATA_DB_PATH
)

from creditrisk.ai.metadata_builder import (
    discover_datasets,
    load_dataset
)

from creditrisk.ai.ingestion.metadata_snapshot import (
    build_metadata_snapshot
)

from creditrisk.ai.ingestion.spss_metadata import (
    load_spss_metadata
)


def get_metadata_connection():

    return duckdb.connect(
        str(METADATA_DB_PATH)
    )


def initialize_metadata_database():

    conn = get_metadata_connection()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS datasets (

            dataset_name TEXT PRIMARY KEY,

            rows_count BIGINT,

            columns_count BIGINT

        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS columns_metadata (

            dataset_name TEXT,

            column_name TEXT,

            description TEXT,

            data_type TEXT,

            semantic_type TEXT,

            is_key BOOLEAN,

            is_geographic BOOLEAN,

            is_mapped BOOLEAN

        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS mappings (

            dataset_name TEXT,

            column_name TEXT,

            code TEXT,

            meaning TEXT

        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS relationships (

            parent_table TEXT,

            child_table TEXT,

            join_key TEXT,

            cardinality TEXT

        )
        """
    )

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS statistics (

            dataset_name TEXT,

            column_name TEXT,

            row_count BIGINT,

            null_count BIGINT,

            unique_count BIGINT,

            minimum DOUBLE,

            maximum DOUBLE,

            average DOUBLE

        )
        """
    )

    return conn

def populate_datasets():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM datasets"
    )

    for dataset in discover_datasets():

        snapshot = build_metadata_snapshot(
            dataset
        )

        conn.execute(
            """
            INSERT INTO datasets
            VALUES (?, ?, ?)
            """,
            [
                snapshot["dataset"],
                snapshot["rows"],
                snapshot["columns"]
            ]
        )

def populate_columns_metadata():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM columns_metadata"
    )

    for dataset in discover_datasets():

        snapshot = build_metadata_snapshot(
            dataset
        )

        for column in snapshot["column_names"]:

            if column in snapshot["key_columns"]:

                semantic_type = "key"

            elif column in snapshot["geographic_columns"]:

                semantic_type = "geography"

            elif column in snapshot["numeric_columns"]:

                semantic_type = "measure"

            elif column in snapshot["mapped_columns"]:

                semantic_type = "coded_category"

            else:

                semantic_type = "attribute"

            conn.execute(
                """
                INSERT INTO columns_metadata
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    snapshot["dataset"],
                    column,
                    snapshot["column_labels"].get(
                        column,
                        ""
                    ),
                    (
                        "numeric"
                        if column in snapshot["numeric_columns"]
                        else "categorical"
                    ),
                    semantic_type,
                    column in snapshot["key_columns"],
                    column in snapshot["geographic_columns"],
                    column in snapshot["mapped_columns"]
                ]
            )

def populate_mappings():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM mappings"
    )

    for dataset in discover_datasets():

        meta = load_spss_metadata(
            dataset
        )

        for column, values in meta.variable_value_labels.items():

            for code, meaning in values.items():

                conn.execute(
                    """
                    INSERT INTO mappings
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        dataset.stem,
                        column,
                        str(code),
                        str(meaning)
                    ]
                )

def populate_relationships():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM relationships"
    )

    parent_tables = []
    child_tables = []

    for dataset in discover_datasets():

        df = load_dataset(
            dataset
        )

        if "HHID" not in df.columns:
            continue

        if df.height == df["HHID"].n_unique():

            parent_tables.append(
                dataset.stem
            )

        else:

            child_tables.append(
                dataset.stem
            )

    for parent in parent_tables:

        for child in child_tables:

            conn.execute(
                """
                INSERT INTO relationships
                VALUES (?, ?, ?, ?)
                """,
                [
                    parent,
                    child,
                    "HHID",
                    "one_to_many"
                ]
            )

def populate_statistics():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM statistics"
    )

    for dataset in discover_datasets():

        df = load_dataset(
            dataset
        )

        dataset_name = dataset.stem

        for column in df.columns:

            series = df[column]

            row_count = df.height

            null_count = series.null_count()

            unique_count = series.n_unique()

            minimum = None
            maximum = None
            average = None

            if series.dtype.is_numeric():

                minimum = float(
                    series.min()
                )

                maximum = float(
                    series.max()
                )

                average = float(
                    series.mean()
                )

            conn.execute(
                """
                INSERT INTO statistics
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    dataset_name,
                    column,
                    row_count,
                    null_count,
                    unique_count,
                    minimum,
                    maximum,
                    average
                ]
            )
def get_schema_context():

    conn = get_metadata_connection()

    return conn.execute(
        """
        SELECT
            dataset_name,
            column_name,
            description,
            data_type,
            semantic_type
        FROM columns_metadata
        ORDER BY
            dataset_name,
            column_name
        """
    ).fetchdf()
def search_metadata(keyword):

    conn = get_metadata_connection()

    keyword = keyword.strip()

    columns = conn.execute(
        """
        SELECT *
        FROM columns_metadata
        WHERE LOWER(column_name) LIKE LOWER(?)
           OR LOWER(description) LIKE LOWER(?)
        """,
        [
            f"%{keyword}%",
            f"%{keyword}%"
        ]
    ).fetchdf()

    mappings = conn.execute(
        """
        SELECT *
        FROM mappings
        WHERE LOWER(column_name) LIKE LOWER(?)
           OR LOWER(meaning) LIKE LOWER(?)
        """,
        [
            f"%{keyword}%",
            f"%{keyword}%"
        ]
    ).fetchdf()

    return {
        "columns": columns,
        "mappings": mappings
    }


def search_all_metadata(keyword):

    conn = get_metadata_connection()

    keyword = keyword.strip()

    return {

        "columns":
            conn.execute(
                """
                SELECT *
                FROM columns_metadata
                WHERE LOWER(column_name) LIKE LOWER(?)
                   OR LOWER(description) LIKE LOWER(?)
                """,
                [
                    f"%{keyword}%",
                    f"%{keyword}%"
                ]
            ).fetchdf(),

        "mappings":
            conn.execute(
                """
                SELECT *
                FROM mappings
                WHERE LOWER(column_name) LIKE LOWER(?)
                   OR LOWER(meaning) LIKE LOWER(?)
                """,
                [
                    f"%{keyword}%",
                    f"%{keyword}%"
                ]
            ).fetchdf(),

        "datasets":
            conn.execute(
                """
                SELECT *
                FROM datasets
                WHERE LOWER(dataset_name) LIKE LOWER(?)
                """,
                [
                    f"%{keyword}%"
                ]
            ).fetchdf()
    }