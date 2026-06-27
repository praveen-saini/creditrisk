def classify_column(
    column_name,
    description,
    data_type
):

    text = (
        f"{column_name} {description}"
    ).lower()

    if (
        "date" in text
    ):
        return "date"

    if (
        column_name == "HHID"
    ):
        return "identifier"

    if data_type == "numeric":
        return "measure"

    return "categorical"