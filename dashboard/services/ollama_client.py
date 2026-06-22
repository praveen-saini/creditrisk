from .ollama_connection import client

from .schema_registry import (
    get_schema_context
)

from .query_planner import (
    create_plan
)

from .query_executor import (
    execute_plan
)


def ask_gemma(question):

    schema_context = (
        get_schema_context()
    )

    plan = create_plan(
        question,
        schema_context
    )

    print("\nPLAN:")
    print(plan)

    result = execute_plan(
        plan
    )

    print("\nRESULT:")
    print(result)

    prompt = f"""
Question:

{question}

Dataset Result:

{result}

Answer using only the dataset result.

Be concise.

Do not invent values.

If there is an error,
explain the error.
"""

    response = client.chat(
        model="gemma3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return (
        response["message"]["content"]
    )