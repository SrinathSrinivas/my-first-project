"""A fake OpenAI-style client so the Day 4 scripts can run without Ollama.

Everything it returns is SIMULATED: replies are canned (llm_client.py prints a
mock-mode banner when it is used), token counts are rough estimates, and "temperature" just switches between a fixed
reply (0) and a random pick (> 0). Never present this output as real model results.
"""
import random
import re
from types import SimpleNamespace

TAGLINES = [
    "Support that feels like a conversation.",
    "Answers in seconds, help that lasts.",
    "Every customer heard, every time.",
    "Smarter service, happier customers.",
    "Your customers' questions, solved.",
]


def estimate_tokens(text):
    """Very rough tokenizer: words and punctuation, long words split into 4-char pieces."""
    total = 0
    for piece in re.findall(r"\w+|[^\w\s]", text):
        total += max(1, -(-len(piece) // 4)) if piece[0].isalnum() or piece[0] == "_" else 1
    return total


def _reply(prompt, temperature):
    p = prompt.lower()
    if "capital of australia" in p:
        return "Canberra."
    if "tagline" in p:
        return TAGLINES[0] if temperature == 0 else random.choice(TAGLINES)
    if "what a token is" in p or "tokens in one sentence" in p:
        return "A token is a small chunk of text, such as a word or part of a word, that a model reads and writes."
    if "haiku" in p:
        return "Words cut into bits / small pieces the model can read / meaning, one by one"
    if "refund window" in p and "context" not in p:
        return "I don't have information about that policy."
    if "only the context" in p or "context below" in p:
        if "phone support" in p:
            return "I don't know based on the provided context."
        if "20 days" in p:
            return "No. Refunds are only available within 14 days of purchase."
        return "The refund window is 14 days and there is no cancellation fee."
    if "role:" in p and "audience:" in p:
        return "Spend Less Time on After-Call Notes\n\n(simulated structured reply)"
    return "(simulated reply)"


class _Completions:
    def create(self, model, messages, temperature=1.0, max_tokens=None, stream=False, **_):
        prompt = "\n".join(m["content"] for m in messages)
        text = _reply(prompt, temperature)
        prompt_tokens = estimate_tokens(prompt)
        completion_tokens = estimate_tokens(text)
        usage = SimpleNamespace(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
        )
        message = SimpleNamespace(content=text)
        if stream:
            return iter(
                SimpleNamespace(choices=[SimpleNamespace(delta=SimpleNamespace(content=w + " "))])
                for w in text.split()
            )
        return SimpleNamespace(choices=[SimpleNamespace(message=message)], usage=usage)


class MockOpenAI:
    def __init__(self, *_, **__):
        self.chat = SimpleNamespace(completions=_Completions())
