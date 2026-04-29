import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_API_BASE = os.getenv("OLLAMA_API_BASE", "")
VLLM_API_BASE = os.getenv("VLLM_API_BASE", "")
ACTIVE_MODEL_PROVIDER = os.getenv("ACTIVE_MODEL_PROVIDER", "")
OLLAMA_MODEL_NAME = os.getenv("OLLAMA_MODEL_NAME", "")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ALLOWED_CHAT_ID = os.getenv("ALLOWED_CHAT_ID", "")
