from creditrisk.ai.query_pipeline import (
    answer_question
)


def chat(question):

    try:

        response = answer_question(
            question
        )

        return response["answer"]

    except Exception as e:

        return (
            f"Error: {str(e)}"
        )