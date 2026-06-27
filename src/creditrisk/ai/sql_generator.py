from creditrisk.ai.client import client
from creditrisk.ai.config import MODEL_NAME


def generate_sql(
    question,
    context
):

    dataset = context[0]

    prompt = []

    prompt.append(
        "You are an expert DuckDB SQL generator."
    )

    prompt.append("")

    prompt.append(
        f"User Question:\n{question}"
    )

    prompt.append("")

    prompt.append(
        f"Dataset:\n{dataset['dataset']}"
    )

    prompt.append("")

    prompt.append(
        "Available Columns:"
    )

    prompt.append("")

    for column in dataset["columns"]:

        prompt.append(
            f"Column: {column['column']}"
        )

        prompt.append(
            f"Description: {column['description']}"
        )

        if column["mappings"]:

            prompt.append("Mappings:")

            for code, meaning in column["mappings"].items():

                prompt.append(
                    f"{code} = {meaning}"
                )

        prompt.append("")

    prompt.append(
        "Relationships:"
    )

    for relation in dataset["relationships"]:

        prompt.append(
            f"{relation[0]} -> {relation[1]} "
            f"using {relation[2]}"
        )

    prompt.append("")

    prompt.append(
        """
Rules:

1. Generate ONLY DuckDB SQL.

2. Use ONLY the dataset provided.

3. Use ONLY the available columns.

4. Never invent column names.

5. Convert mapping values into coded values whenever needed.

6. Do NOT explain anything.

7. Return ONLY the SQL query.

Your response MUST start with SELECT.

Do NOT write:

duckdb

sql

```sql

markdown

or explanations.

Example:

SELECT AVG(b12q14)
FROM Level14
WHERE State='08';
"""
    )

    response = client.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": "\n".join(prompt)
            }
        ]
    )

    sql = response["message"]["content"].strip()
    #
    # Clean model output
    #

    if sql.startswith("```sql"):

        sql = (
            sql
            .replace("```sql", "")
            .replace("```", "")
            .strip()
        )

    elif sql.startswith("```"):

        sql = (
            sql
            .replace("```", "")
            .strip()
        )

    if sql.lower().startswith("duckdb"):

        sql = sql.split(
            "\n",
            1
        )[1].strip()

    if sql.lower().startswith("sql"):

        sql = sql.split(
            "\n",
            1
        )[1].strip()

    if sql.startswith("```sql"):
        sql = (
            sql
            .replace("```sql", "")
            .replace("```", "")
            .strip()
        )

    elif sql.startswith("```"):
        sql = (
            sql
            .replace("```", "")
            .strip()
        )

    return sql