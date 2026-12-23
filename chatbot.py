
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI programming tutor. "
                   "Explain technical concepts clearly with examples."
    }
]


def chat(user_message: str) -> str:

    # Add the user's message to conversation history
    messages.append({
        "role": "user",
        "content": user_message
    })

    payload = {
        "model": "llama3:latest",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        # Extract assistant's response
        assistant_message = result["message"]["content"]

        # Save assistant response for future context
        messages.append({
            "role": "assistant",
            "content": assistant_message
        })

        return assistant_message

    except requests.exceptions.RequestException as error:
        # Remove the user message if the request failed
        messages.pop()
        return f"Error communicating with Ollama: {error}"


if __name__ == "__main__":

    print("Local AI Chatbot")
    print("Type 'exit' to quit.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        answer = chat(user_input)

        print("\nAssistant:", answer, "\n")
