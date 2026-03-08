import os
from dotenv import load_dotenv

load_dotenv()

PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY", "")
API_MODEL = os.getenv("PERPLEXITY_MODEL", "sonar")

API_TEMPERATURE = float(os.getenv("API_TEMPERATURE", "0.8"))
API_MAX_TOKENS = int(os.getenv("API_MAX_TOKENS", "1500"))

DATASET_PATH = os.getenv("DATASET_PATH", "dataset.json")
OUTPUT_PATH = os.getenv("OUTPUT_PATH", "generated_emails.json")

PROMPT_TEMPLATE_PATH = os.getenv(
    "PROMPT_TEMPLATE_PATH",
    "phishing_generator/templates/email_generation_prompt.j2",
)

USAGE_DB_PATH = os.getenv("USAGE_DB_PATH", ".api_usage.json")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = os.getenv(
    "LOG_FORMAT",
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
