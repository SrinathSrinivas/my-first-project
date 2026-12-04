"""Day 4 - playground tasks 1-4 from the LLM handout, run against local Ollama.

Usage:  python playground.py [tokens|temperature|refinement|grounding|all] [--offline]
"""
import sys

from llm_client import MODEL, get_client

client = get_client()


def ask(prompt, temperature=0.2, max_tokens=200, system=None):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    r = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return r.choices[0].message.content.strip(), r.usage


# Task 1 - tokens are not words
def task_tokens():
    samples = {
        "A) Hello": "Hello",
        "B) English sentence": "The quick brown fox jumps over the lazy dog near the river bank.",
        "C) Code snippet": "def add(a, b):\n    return a + b\n\nprint(add(2, 3))",
        "E) Random string": "xq7Zk9LpV2",
    }
    print(f"{'Sample':22} {'Words':>6} {'Chars':>6} {'Prompt tokens':>14}")
    for label, text in samples.items():
        # max_tokens=1 keeps the reply tiny; prompt_tokens includes a small chat-template overhead
        _, usage = ask(text, max_tokens=1)
        print(f"{label:22} {len(text.split()):>6} {len(text):>6} {usage.prompt_tokens:>14}")
    print("Note: prompt_tokens includes a few template tokens, so compare samples relatively.")


# Task 2 - temperature 0 vs 1.0
def task_temperature():
    prompts = {
        "A": "Write a one-sentence tagline for a new customer-service app.",
        "B": "What is the capital of Australia?",
    }
    for key, prompt in prompts.items():
        for temp in (0, 1.0):
            print(f"--- Prompt {key}, temperature {temp} ---")
            for run in range(1, 4):
                text, _ = ask(prompt, temperature=temp, max_tokens=60)
                print(f"  Run {run}: {text}")


# Task 3 - vague vs structured prompt
VAGUE = "Write about our new chat feature."
STRUCTURED = """Role: You are a product marketer for a B2B customer-experience software company.
Task: Write a launch announcement for a new AI chat summarisation feature.
Audience: Contact-centre managers (non-technical).
Context: The feature summarises a customer chat in 3 bullet points so agents spend less time on after-call notes.
Constraints: Max 120 words. Friendly, professional tone. No hype words such as 'revolutionary'. Do not invent statistics.
Format: A headline, then 2 short paragraphs, then one call-to-action line."""


def task_refinement():
    for label, prompt in (("Vague", VAGUE), ("Structured", STRUCTURED)):
        text, usage = ask(prompt, temperature=0.7, max_tokens=300)
        print(f"--- {label} ({usage.completion_tokens} output tokens) ---\n{text}\n")


# Task 4 - no context vs grounded context (fictional Acme policy)
CONTEXT = (
    "Acme Cloud Starter Plan policy: Customers may request a full refund within "
    "14 days of purchase. After 14 days, refunds are not available. Plans may be "
    "cancelled at any time; there is no cancellation fee. Support is available by "
    "email on weekdays."
)
RULE = (
    "Answer using ONLY the context below. If the answer is not in the context, "
    'reply exactly: "I don\'t know based on the provided context."'
)
QUESTIONS = [
    "What is the refund window and the cancellation fee?",
    "Does the Starter Plan include phone support?",
    "Can I get a refund after 20 days?",
]


def task_grounding():
    print("--- Step 1: no context ---")
    text, _ = ask(
        "What is the refund window and the cancellation fee under the Acme Cloud Starter Plan policy?",
        temperature=0,
    )
    print(text, "\n")
    print("--- Step 2: grounded context ---")
    for q in QUESTIONS:
        text, _ = ask(f'{RULE}\n\nContext:\n"{CONTEXT}"\n\nQuestion: {q}', temperature=0)
        print(f"Q: {q}\nA: {text}\n")


TASKS = {
    "tokens": task_tokens,
    "temperature": task_temperature,
    "refinement": task_refinement,
    "grounding": task_grounding,
}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--offline"]
    choice = args[0] if args else "all"
    if choice != "all" and choice not in TASKS:
        sys.exit(f"Unknown task '{choice}'. Choose from: {', '.join(TASKS)}, all")
    for name, fn in TASKS.items():
        if choice in ("all", name):
            print(f"\n===== {name.upper()} =====")
            fn()
