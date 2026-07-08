from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)

DEFAULT_MODEL = "qwen/qwen-2.5-7b-instruct"
DEFAULT_VLM = "qwen/qwen3-vl-8b-instruct"
PROMPT_DIR = "extractor/prompts"
TEMPERATURE = 0
MAX_TOKENS = 1024