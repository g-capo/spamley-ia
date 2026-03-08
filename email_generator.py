import json
import random
from datetime import datetime
from typing import List, Optional, Dict, Any
import logging
from data_models import Email, GenerationConfig
from perplexity_client import PerplexityClient
from prompt_builder import PromptBuilder
from data_analyzer import DataAnalyzer

logger = logging.getLogger(__name__)


class EmailGenerator:
    def __init__(
        self,
        api_client: PerplexityClient,
        prompt_builder: PromptBuilder,
        dataset: List[Dict[str, Any]],
        analyzer: DataAnalyzer,
    ):
        self.api_client = api_client
        self.prompt_builder = prompt_builder
        self.dataset = dataset
        self.analyzer = analyzer
        self.max_id = max((e.get("id", 0) for e in dataset), default=0)

    def generate(self, config: GenerationConfig) -> Optional[Email]:
        category = config.category or self._random_category()
        triggers = config.triggers or self.prompt_builder._select_triggers()

        try:
            prompt = self.prompt_builder.build(
                category=category,
                language=config.language,
                triggers=triggers,
                taxonomy=config.taxonomy,
            )
            response = self.api_client.generate(prompt, config.temperature, config.max_tokens)
            email_dict = self._parse_response(response)
            return self._create_email_object(email_dict, category, triggers)

        except Exception as e:
            logger.error(f"Generation failed: {e}")
            return None

    def generate_batch(self, count: int, config: GenerationConfig) -> List[Email]:
        out: List[Email] = []
        for _ in range(count):
            e = self.generate(config)
            if e:
                out.append(e)
        return out

    def _random_category(self) -> str:
        categories = sorted({e.get("label") for e in self.dataset if e.get("valid", True)})
        return random.choice(categories) if categories else "Other"

    def _parse_response(self, content: str) -> dict:
        c = content.strip()
        if "```json" in c:
            c = c.split("```json").split("```").strip()[1]
        elif "```" in c:
            c = c.split("```")[16].split("```")[0].strip()
        return json.loads(c)

    def _create_email_object(self, email_dict: dict, category: str, triggers: List[str]) -> Email:
        self.max_id += 1
        return Email(
            id=self.max_id,
            label=email_dict.get("label", category),
            sender_name=email_dict.get("sender_name", ""),
            from_address=email_dict.get("from", ""),
            subject=email_dict.get("subject", ""),
            body_greetings=email_dict.get("body_greetings", ""),
            body_center1=email_dict.get("body_center1", ""),
            body_center2=email_dict.get("body_center2", ""),
            button_name=email_dict.get("button_name", ""),
            button_link=email_dict.get("button_link", ""),
            phishing_email=bool(email_dict.get("phishing_email", True)),
            sender_wrong=bool(email_dict.get("sender_wrong", True)),
            psychological_triggers_used=email_dict.get("psychological_triggers_used", triggers),
            body_lang=email_dict.get("body_lang", "it"),
            generated_at=datetime.now().isoformat(),
            valid=True,
            borderline=bool(email_dict.get("borderline", False)),
            parent=int(email_dict.get("parent", 0) or 0),
            context=email_dict.get("context", ""),
        )
