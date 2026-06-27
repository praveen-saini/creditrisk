from creditrisk.ai.dataset_selector import (
    select_datasets
)

from creditrisk.ai.metadata_retriever import (
    retrieve_metadata
)

from creditrisk.ai.context_builder import (
    build_context
)

from creditrisk.ai.sql_generator import (
    generate_sql
)

from creditrisk.ai.sql_executor import (
    execute_sql
)

from creditrisk.ai.result_explainer import (
    explain_result
)


def ask(question):

    #
    # Step 1
    #

    datasets = select_datasets(
        question
    )

    #
    # Step 2
    #

    metadata = retrieve_metadata(
        datasets
    )

    #
    # Step 3
    #

    context = build_context(
        question,
        metadata
    )

    #
    # Step 4
    #

    sql = generate_sql(
        question,
        context
    )

    #
    # Step 5
    #

    result = execute_sql(
        sql,
        context
    )

    #
    # Step 6
    #

    answer = explain_result(
        question,
        sql,
        result
    )

    return {

        "question": question,

        "dataset": context[0]["dataset"],

        "sql": sql,

        "result": result,

        "answer": answer

    }