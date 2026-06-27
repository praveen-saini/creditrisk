import json

from creditrisk.ai.client import client
from creditrisk.ai.config import MODEL_NAME


def create_execution_plan(
    question,
    metadata_objects
):

    response = client.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": f"""
You are an expert data analyst.

You are NOT generating SQL.

Your task is to understand the user's question using ONLY the metadata objects.

Metadata objects already contain:

- dataset
- column
- display_name
- description
- mappings
- statistics
- relationships

Rules:

1. Never invent datasets.
2. Never invent columns.
3. Only use metadata provided.
4. If multiple datasets exist, choose the most appropriate.
5. If mappings are required, use the coded column.
6. Never generate SQL.
7. Return ONLY valid JSON.

Return EXACTLY:

{{
    "intent":"analytics|metadata|mapping|invalid",

    "requires_sql":true,

    "dataset":"",

    "columns":[
        {{
            "column":"",
            "display_name":""
        }}
    ],

    "aggregation":null,

    "filters":[
        {{
            "column":"",
            "value":""
        }}
    ],

    "reason":null
}}

Metadata:

{json.dumps(metadata_objects, indent=2)}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    content = response["message"]["content"].strip()

    if content.startswith("```json"):
        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

    print("\n===== RAW PLANNER RESPONSE =====\n")
    print(repr(content))
    print("\n===============================\n")

    return json.loads(content)