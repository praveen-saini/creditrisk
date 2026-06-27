from rapidfuzz import fuzz


def build_context(
    question,
    metadata,
    score_threshold=45
):

    question = question.lower()

    context = []

    for dataset in metadata:

        selected_columns = []

        for column in dataset["columns"]:

            searchable = " ".join(
                [
                    column["column"],
                    column["description"],
                    " ".join(
                        column["mappings"].values()
                    )
                ]
            ).lower()

            score = fuzz.token_set_ratio(
                question,
                searchable
            )

            if score >= score_threshold:

                column["score"] = score

                selected_columns.append(
                    column
                )

        #
        # Always keep State if present
        #

        for column in dataset["columns"]:

            if (
                column["column"] == "State"
                and column not in selected_columns
            ):

                selected_columns.append(
                    column
                )

        #
        # Always keep HHID if present
        #

        for column in dataset["columns"]:

            if (
                column["column"] == "HHID"
                and column not in selected_columns
            ):

                selected_columns.append(
                    column
                )

        selected_columns.sort(
            key=lambda x: x.get(
                "score",
                0
            ),
            reverse=True
        )

        context.append(
            {
                "dataset": dataset["dataset"],
                "columns": selected_columns,
                "relationships": dataset["relationships"]
            }
        )
        context.sort(
            key=lambda x: len(x["columns"]),
            reverse=True
        )

        return context[:1]

    return context