import json

from creditrisk.ai.client import client
from creditrisk.ai.config import (
    MODEL_NAME
)


def analyze_question(
    question
):

    response = client.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": """
You are an expert analytics planner.

Your ONLY job is to understand the user's question.

Do NOT think about SQL.
Do NOT think about datasets.
Do NOT think about column names.

Extract the meaning of the question.

Return ONLY valid JSON.

JSON format:

{
    "intent":"",
    "task":"",
    "aggregation":null,
    "concepts":[],
    "filters":[],
    "group_by":[],
    "sort":null,
    "limit":null,
    "time_scope":null
}

Rules:

intent:
- analytics
- metadata
- mapping
- insight

task:
- aggregate
- lookup
- explain
- compare
- summarize

Aggregation can be:
AVG
SUM
COUNT
MIN
MAX
or null.

Extract concepts using natural language.

Example:

Question:
Average outstanding loan in Rajasthan

Output:

{
    "intent":"analytics",
    "task":"aggregate",
    "aggregation":"AVG",
    "concepts":[
        "outstanding loan"
    ],
    "filters":[
        "Rajasthan"
    ],
    "group_by":[],
    "sort":null,
    "limit":null,
    "time_scope":null
}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    content = (
        response["message"]["content"]
        .strip()
    )

    if content.startswith("```json"):

        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

    return json.loads(content)
