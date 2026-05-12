from ai.types import Model

_MODELS:dict[str,dict[str,Model]] = {
    "authropic":{
        "claude-sonnet-4-5": Model(
            id="claude-sonnet-4-5",
            name="Claude Sonnet 4.5",
            api="anthropic-messages",
            provider="anthropic",
            base_url="https://api.anthropic.com",
            reasoning = True,
            input = ["text","image"],
            context_window = 200_000,
            max_tokens = 8192,
        ),
        "glm-4.7":Model(
            id="glm-4.7",
            name="Glm 4.7",
            api="anthropic-messages",
            provider="authropic",
            base_url="https://open.bigmodel.cn/api/anthropic",
            reasoning = True,
            input=["text","image"],
            context_window = 200_000,
            max_tokens = 8192,
        ),

    },
    "openai-standard":{
        "gpt-4o-mini":Model(
            id="gpt-4o-mini",
            name="GPT 4.5 Mini",
            api="openai-standard",
            provider="openai-standard",
            base_url="https://api.openai.com/v1",
            reasoning = False,
            input = ["text","image"],
            context_window = 128_000,
            max_tokens = 16_384,
        ),
        "deepseek-v4-pro":Model(
            id="deepseek-v4-pro",
            name="DeepSeek 4.5 Pro",
            api="openai-standard",
            provider="openai-standard",
            base_url="https://api.deepseek.com/v1",
            reasoning = True,
            input = ["text","image"],
            context_window = 200_000,
            max_tokens = 8192,
        ),
    },
}

def get_model(provider:str,model_id:str) -> Model:
    try:
        return _MODELS[provider][model_id]
    except KeyError as exc:
        raise KeyError(f"unknown model: {provider}/{model_id}") from exc

def get_models(provider:str) -> list[Model]:
    return list(_MODELS.get(provider,{}).values())

def get_providers() -> list[str]:
    return list(_MODELS.keys())