"""Day 4 - first Python call to a local LLM served by Ollama."""
from llm_client import MODEL, get_client

# Real mode: Ollama's OpenAI-compatible endpoint at http://localhost:11434/v1
# Offline (simulated) mode: python hello_llm.py --offline
client = get_client()

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Explain what a token is in one sentence."},
    ],
    temperature=0.2,
    max_tokens=100,
)

print(response.choices[0].message.content)
print(response.usage)  # prompt, completion and total tokens
