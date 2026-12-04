"""Builds the client for the Day 4 scripts.

Real by default (Ollama). Set LLM_MOCK=1 or pass --mock to use the fake client instead.
Optional overrides for a hosted provider: LLM_BASE_URL, LLM_API_KEY, LLM_MODEL.
"""
import os
import sys

MOCK = os.getenv("LLM_MOCK") == "1" or "--mock" in sys.argv
MODEL = os.getenv("LLM_MODEL", "llama3.2")


def get_client():
    if MOCK:
        print("[mock mode: simulated replies, estimated tokens]\n")
        from mock_client import MockOpenAI
        return MockOpenAI()
    from openai import OpenAI
    return OpenAI(
        base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        api_key=os.getenv("LLM_API_KEY", "ollama"),
    )
