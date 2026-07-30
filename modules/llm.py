history = []

def ask_llm(prompt):

    history.append({
        "role":"USER",
        "message":prompt
    })

    response = co.chat(
        model="command-a-03-2025",
        chat_history=history,
        message=prompt
    )

    history.append({
        "role":"CHATBOT",
        "message":response.text
    })

    return response.text