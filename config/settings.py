
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    ACTIVE_PROVIDER = os.getenv(
        "ACTIVE_PROVIDER", "nvidia"
    )

    ACTIVE_MODEL = os.getenv(
        "ACTIVE_MODEL", ""
    )

    NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")


settings = Settings()
