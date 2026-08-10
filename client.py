import ollama

def ask_nexa(question):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": "You are nexa, a friendly and helpful virtual assistant."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]

