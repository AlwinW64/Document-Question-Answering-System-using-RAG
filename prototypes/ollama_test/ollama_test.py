# ollama_test.py

import requests

prompt = "What is Hive?"

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen3:8b",
        "prompt": prompt,
        "stream": False
    }
)

print(response.json()["response"])