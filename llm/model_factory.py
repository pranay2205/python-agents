
from langchain.chat_models import init_chat_model

from config.settings import settings


PROVIDER_CONFIG = {

    "nvidia": {
        "model_provider": "nvidia",
        "api_key": settings.NVIDIA_API_KEY
    },

    "openai": {
        "model_provider": "openai",
        "api_key": settings.OPENAI_API_KEY
    },

    "google_genai": {
        "model_provider": "google_genai",
        "api_key": settings.GOOGLE_API_KEY
    },

    "anthropic": {
        "model_provider": "anthropic",
        "api_key": settings.ANTHROPIC_API_KEY
    }
}


def get_llm():

    provider = settings.ACTIVE_PROVIDER.lower()

    if provider not in PROVIDER_CONFIG:
        raise ValueError(
            f"Unsupported provider: {provider}"
        )

    if not settings.ACTIVE_MODEL:
        raise ValueError("ACTIVE_MODEL is missing")

    config = PROVIDER_CONFIG[provider].copy()

    api_key = config.pop("api_key")
    model_provider = config.pop("model_provider")

    if not api_key:
        raise ValueError(
            f"API key missing for {provider}"
        )

    return init_chat_model(
        model=settings.ACTIVE_MODEL,
        model_provider=model_provider,
        api_key=api_key,
        temperature=0.5
    )
