import ollama

from config import OLLAMA_MODEL


def ask_llm(system_prompt, context, question):

    response = ollama.chat(

        model=OLLAMA_MODEL,

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": f"""
Use ONLY the context below.

Context
-------
{context}

Question
--------
{question}
"""
            }

        ]

    )

    return response["message"]["content"]