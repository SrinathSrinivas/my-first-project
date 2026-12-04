"""Builds the client for the Day 4 scripts.

Real by default (Ollama). Set LLM_OFFLINE=1 or pass --offline to use the simulated
offline client instead (canned replies, estimated token counts).
Optional overrides for a hosted provider: LLM_BASE_URL, LLM_API_KEY, LLM_MODEL.
"""
import os
import sys

OFFLINE = os.getenv("LLM_OFFLINE") == "1" or "--offline" in sys.argv
MODEL = os.getenv("LLM_MODEL", "llama3.2")


def get_client():
    if OFFLINE:
        from offline_client import OfflineClient
        return OfflineClient()
    from openai import OpenAI
    return OpenAI(
        base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
        api_key=os.getenv("LLM_API_KEY", "ollama"),
    )
