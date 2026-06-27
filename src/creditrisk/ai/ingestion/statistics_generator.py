from creditrisk.ai.metadata_builder import (
    discover_datasets,
    load_dataset
)

from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def generate_statistics():

    conn = get_metadata_connection()

    conn.execute(
        "DELETE FROM statistics"
    )

    for dataset in discover_datasets():

        dataset_name = dataset.stem

        df = load_dataset(
            dataset
        )

        for column in df.columns:

            series = df[column]

            conn.execute(
                """
                INSERT INTO statistics
                VALUES (?, ?, ?, ?)
                """,
                [
                    dataset_name,
                    column,
                    "row_count",
                    str(len(df))
                ]
            )

            conn.execute(
                """
                INSERT INTO statistics
                VALUES (?, ?, ?, ?)
                """,
                [
                    dataset_name,
                    column,
                    "null_count",
                    str(series.null_count())
                ]
            )

            conn.execute(
                """
                INSERT INTO statistics
                VALUES (?, ?, ?, ?)
                """,
                [
                    dataset_name,
                    column,
                    "unique_count",
                    str(series.n_unique())
                ]
            )

            if series.dtype.is_numeric():

                conn.execute(
                    """
                    INSERT INTO statistics
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        dataset_name,
                        column,
                        "minimum",
                        str(series.min())
                    ]
                )

                conn.execute(
                    """
                    INSERT INTO statistics
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        dataset_name,
                        column,
                        "maximum",
                        str(series.max())
                    ]
                )

                conn.execute(
                    """
                    INSERT INTO statistics
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        dataset_name,
                        column,
                        "average",
                        str(series.mean())
                    ]
                )