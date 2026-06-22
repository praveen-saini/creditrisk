from .ollama_connection import client

def create_plan(
    question,
    schema_context
):

    system_prompt = f"""
You are a dataset query planner.

Dataset Context:

{schema_context}

Your task is to convert
user questions into JSON.

Return VALID JSON ONLY.

Never explain.

Never use markdown.

Never use code blocks.

Allowed actions:

1. metadata_lookup
2. aggregation
3. comparison
4. ranking
5. distribution

Output format:

{{
    "action": "",
    "target_column": "",
    "aggregation": "",
    "filters": {{}},
    "group_by": "",
    "sort": "",
    "limit": null
}}

Examples:

Question:
What does debt_to_asset_ratio mean?

Output:

{{
    "action":"metadata_lookup",
    "target_column":"debt_to_asset_ratio"
}}

Question:
Average debt in Rajasthan

Output:

{{
    "action":"aggregation",
    "target_column":"total_outstanding_debt",
    "aggregation":"mean",
    "filters": {{
        "state":"Rajasthan"
    }}
}}

Question:
Top 10 states by net worth

Output:

{{
    "action":"ranking",
    "target_column":"net_worth",
    "aggregation":"mean",
    "group_by":"state",
    "sort":"desc",
    "limit":10
}}
"""

    response = client.chat(
        model="gemma3:4b",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return (
        response["message"]["content"]
    )