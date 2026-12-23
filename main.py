
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_response(prompt: str) -> str:
    payload = {
        "model": "llama3:latest",
        "prompt": prompt,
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

        return result["response"]

    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama."

    except requests.exceptions.Timeout:
        return "Error: Model request timed out."

    except requests.exceptions.RequestException as error:
        return f"API request failed: {error}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")

    answer = generate_response(user_prompt)

    print("\nLlama 3 Response:")
    print(answer)
