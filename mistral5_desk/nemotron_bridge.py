"""Endpoint resolver across Le Chat API, OpenRouter, and local Ollama."""


def resolve_inference_endpoint(offline: bool = False, provider: str = "le-chat") -> str:
    if offline:
        return "http://127.0.0.1:11434/v1"
    if provider == "openrouter":
        return "https://openrouter.ai/api/v1"
    return "https://api.mistral.ai/v1"
