import os


def get_env_api_key(provider:str) -> str | None:
    if provider == "anthropic":
        return os.getenv("ANTHROPIC_API_KEY")
    if provider in {"openai","openai-standard"}:
        return os.getenv("OPENAI_API_KEY")
    return None