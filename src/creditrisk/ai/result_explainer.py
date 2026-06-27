import pandas as pd


def explain_result(
    question,
    sql,
    result
):

    if result.empty:
        return "No matching records were found."

    if result.shape == (1, 1):

        column_name = result.columns[0]
        value = result.iloc[0, 0]

        if isinstance(value, float):
            value = round(value, 2)

        readable = column_name.replace("_", " ")

        return (
            f"{readable}: {value}"
        )

    return result.to_string(index=False)