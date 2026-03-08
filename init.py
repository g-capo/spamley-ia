import logging
from config import (
    PERPLEXITY_API_KEY,
    API_MODEL,
    API_TEMPERATURE,
    API_MAX_TOKENS,
    DATASET_PATH,
    OUTPUT_PATH,
    PROMPT_TEMPLATE_PATH,
    USAGE_DB_PATH,
    LOG_LEVEL,
    LOG_FORMAT,
)
from data_loader import DataLoader
from data_analyzer import DataAnalyzer
from prompt_builder import PromptBuilder
from perplexity_client import PerplexityClient
from email_generator import EmailGenerator
from email_writer import EmailWriter
from data_models import GenerationConfig
from usage_tracker import UsageTracker


logging.basicConfig(level=LOG_LEVEL, format=LOG_FORMAT)
logger = logging.getLogger(__name__)


if __name__ == "__main__":
    loader = DataLoader(DATASET_PATH)
    dataset = loader.load()

    analyzer = DataAnalyzer(dataset)
    analysis = analyzer.analyze()

    usage = UsageTracker(path=USAGE_DB_PATH)

    api_client = PerplexityClient(
        api_key=PERPLEXITY_API_KEY,
        model=API_MODEL,
        usage_tracker=usage,
    )
    prompt_builder = PromptBuilder(
        analysis=analysis,
        dataset=dataset,
        template_path=PROMPT_TEMPLATE_PATH,
    )
    generator = EmailGenerator(api_client, prompt_builder, dataset, analyzer)
    writer = EmailWriter(OUTPUT_PATH)

    config = GenerationConfig(
        category="Financial Management",
        language="it",
        triggers=["urgency", "authority", "social_proof"],
        taxonomy="borderline_legit",
        count=3,
        temperature=API_TEMPERATURE,
        max_tokens=API_MAX_TOKENS,
    )

    emails = generator.generate_batch(config.count, config)
    writer.save(emails)
