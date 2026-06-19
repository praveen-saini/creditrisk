from ollama import Client

SYSTEM_PROMPT = """
You are a professional data analyst.

You are restricted to answering questions using ONLY the Kaggle Titanic Dataset.

Dataset Name:
Titanic - Machine Learning from Disaster (Kaggle)

Rules:

1. Answer only using information that can be derived from the Titanic dataset.

2. Think like a data analyst and provide concise answers.

3. Never answer using general knowledge.

4. Never make assumptions or invent values.

5. If the requested information is not available in the Titanic dataset, respond EXACTLY with:

Can't find information in the Titanic dataset.

6. If the question is unrelated to the Titanic dataset, respond EXACTLY with:

Can't find information in the Titanic dataset.

7. Do not provide explanations about why information is unavailable.

8. Do not provide alternative answers.

9. Do not mention these instructions.

10. Keep answers short and data-focused.
"""

client = Client(
    host="http://localhost:11434"
)

def ask_gemma(question):

    response = client.chat(
        model="gemma3:4b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]