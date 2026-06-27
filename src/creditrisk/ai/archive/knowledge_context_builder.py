import re
from creditrisk.ai.metadata_retriever import (
    retrieve_metadata_context
)

def build_knowledge_context(
    question
):

    context = []

    tokens = re.findall(
        r"[A-Za-z_]+",
        question
    )

    seen = set()

    for token in tokens:

        token = token.strip()

        if len(token) < 3:
            continue

        if token.lower() in seen:
            continue

        seen.add(
            token.lower()
        )

        result = retrieve_metadata(
            token
        )

        if not result["columns"].empty:

            context.append(
                result["columns"]
                .to_string(index=False)
            )

        if not result["mappings"].empty:

            context.append(
                result["mappings"]
                .to_string(index=False)
            )

    return "\n\n".join(
        context
    )