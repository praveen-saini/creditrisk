from creditrisk.ai.metadata_store import (
    get_metadata_connection
)


def build_metadata_object(
    dataset_name,
    column_name
):

    conn = get_metadata_connection()

    column = conn.execute(
        """
        SELECT
            dataset_name,
            column_name,
            description,
            data_type,
            semantic_type
        FROM columns_metadata
        WHERE dataset_name = ?
        AND column_name = ?
        """,
        [
            dataset_name,
            column_name
        ]
    ).fetchone()

    if column is None:
        return None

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

    mapping_dict = {}

    for code, meaning in mappings:
        mapping_dict[str(code)] = meaning

    relationship_list = []

    for relation in relationships:

        relationship_list.append(
            {
                "parent": relation[0],
                "child": relation[1],
                "join_key": relation[2],
                "cardinality": relation[3]
            }
        )

    statistics_dict = {}

    if statistics is not None:

        statistics_dict = {
            "row_count": statistics[0],
            "null_count": statistics[1],
            "unique_count": statistics[2],
            "minimum": statistics[3],
            "maximum": statistics[4],
            "average": statistics[5]
        }

    return {

        "dataset": column[0],

        "column": column[1],

        "display_name": column[2],

        "description": column[2],

        "data_type": column[3],

        "semantic_type": column[4],

        "mappings": mapping_dict,

        "statistics": statistics_dict,

        "relationships": relationship_list
    }