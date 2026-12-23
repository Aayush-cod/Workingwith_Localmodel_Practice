import requests

URL = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3:latest",
    "prompt": "Explain Python functions in 100 words.",
    "stream": False
}

response = requests.post(
    URL,
    json=payload,
    timeout=120
)

response.raise_for_status()

data = response.json()

print("Response:")
print(data["response"])

print("\nPerformance Metrics:")
print("Total duration:", data["total_duration"] / 1e9, "seconds")
print("Load duration:", data["load_duration"] / 1e9, "seconds")
print("Prompt tokens:", data["prompt_eval_count"])
print("Generated tokens:", data["eval_count"])

generation_time = data["eval_duration"] / 1e9

if generation_time > 0:
    tokens_per_second = data["eval_count"] / generation_time
    print("Tokens per second:", round(tokens_per_second, 2))