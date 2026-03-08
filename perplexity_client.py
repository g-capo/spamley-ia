import logging
from typing import Optional
from perplexity import Perplexity
from usage_tracker import UsageTracker

logger = logging.getLogger(__name__)


class PerplexityClient:
    def __init__(self, api_key: str, model: str, usage_tracker: UsageTracker):
        if not api_key:
            raise ValueError("PERPLEXITY_API_KEY is empty")
        self.client = Perplexity(api_key=api_key)
        self.model = model
        self.usage_tracker = usage_tracker

    def generate(self, prompt: str, temperature: float = 0.8, max_tokens: int = 1500) -> str:
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )

        total_tokens: Optional[int] = None
        usage = getattr(completion, "usage", None)
        if usage is not None:
            total_tokens = getattr(usage, "total_tokens", None)

        self.usage_tracker.log_call(total_tokens=total_tokens)
        self.usage_tracker.print_status()

        return completion.choices[0].message.content.strip()
