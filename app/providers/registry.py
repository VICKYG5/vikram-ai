from app.config import get_settings
from app.services.provider_manager import provider_manager
from app.providers.dummy import DummyProvider

settings = get_settings()

# Dummy is always available
provider_manager.register(DummyProvider())

# Register Gemini only if API key exists
if settings.gemini_api_key.strip():
    from app.providers.gemini import GeminiProvider
    provider_manager.register(GeminiProvider())

# Register OpenAI only if API key exists
if settings.openai_api_key.strip():
    from app.providers.openai import OpenAIProvider
    provider_manager.register(OpenAIProvider())

# Activate selected provider, otherwise fall back to dummy
try:
    provider_manager.set_active(settings.active_provider)
except Exception:
    provider_manager.set_active("dummy")
