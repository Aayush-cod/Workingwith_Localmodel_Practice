
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"


def stream_response(prompt: str):

    payload = {
        "model": "llama3:latest",
        "prompt": prompt,
        "stream": True
    }

    try:
        with requests.post(
            OLLAMA_URL,
            json=payload,
            stream=True,
            timeout=120
        ) as response:

            response.raise_for_status()

            # Read the response line by line
            # This reads the incoming response line by line.

            # Each line represents an individual JSON object.
            for line in response.iter_lines():

                if line:
                    data = json.loads(line)

                    # Extract generated text
                    text = data.get("response", "")

                    print(text, end="", flush=True)

                    if data.get("done"):
                        break

    except requests.exceptions.RequestException as error:
        print(f"\nConnection error: {error}")

    except json.JSONDecodeError:
        print("\nInvalid JSON received from Ollama.")


if __name__ == "__main__":

    prompt = input("Enter your prompt: ")

    print("\nLlama 3: ", end="")

    stream_response(prompt)

    print("\n")
