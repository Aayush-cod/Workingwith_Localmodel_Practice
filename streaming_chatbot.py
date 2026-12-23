
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/chat"

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI programming tutor. "
            "Explain technical concepts clearly with examples."
        )
    }
]


def stream_chat_response(prompt: str):

    # Add the user's message to conversation history
    messages.append({
        "role": "user",
        "content": prompt
    })

    payload = {
        "model": "llama3:latest",
        "messages": messages,
        "stream": True
    }

    assistant_response = ""

    try:
        with requests.post(
            OLLAMA_URL,
            json=payload,
            stream=True,
            timeout=120
        ) as response:

            response.raise_for_status()

            # Read streamed JSON objects line by line
            for line in response.iter_lines():

                if line:
                    data = json.loads(line)

                    # Extract generated content from chat response
                    chunk = data.get("message", {}).get("content", "")

                    print(chunk, end="", flush=True)

                    assistant_response += chunk

                    if data.get("done"):
                        break

            # Save the complete assistant response
            messages.append({
                "role": "assistant",
                "content": assistant_response
            })

    except requests.exceptions.RequestException as error:
        print(f"\nConnection error: {error}")

        # Remove the user message if the request failed
        messages.pop()

    except json.JSONDecodeError:
        print("\nInvalid JSON received from Ollama.")
        messages.pop()


if __name__ == "__main__":

    while True:
        prompt = input("\nYou: ")

        if prompt.lower() in ["exit", "quit"]:
            break

        print("\nLlama 3: ", end="", flush=True)

        stream_chat_response(prompt)

        print()
