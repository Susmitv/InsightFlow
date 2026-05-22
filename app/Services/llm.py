import ollama


def airesponse(prompt):

    try:

        response = ollama.chat(
            model="phi",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as error:

        return f"Local model error: {str(error)}"