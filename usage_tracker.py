import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional


class UsageTracker:
    def __init__(
        self,
        path: str,
        monthly_credits_usd: float = 5.0,
        cost_per_1k_tokens_usd: float = 0.02,
    ):
        self.path = Path(path)
        self.monthly_credits_usd = monthly_credits_usd
        self.cost_per_1k_tokens_usd = cost_per_1k_tokens_usd
        self.stats: Dict = self._load()

    def _load(self) -> Dict:
        if self.path.exists():
            try:
                return json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                pass
        return {
            "month_start": datetime.now().strftime("%Y-%m-01"),
            "calls": 0,
            "tokens": 0,
            "estimated_spent_usd": 0.0,
            "credit_left_usd": self.monthly_credits_usd,
        }

    def _save(self) -> None:
        self.path.write_text(json.dumps(self.stats, indent=2), encoding="utf-8")

    def _maybe_reset_month(self) -> None:
        m = datetime.now().strftime("%Y-%m-01")
        if self.stats.get("month_start") != m:
            self.stats = {
                "month_start": m,
                "calls": 0,
                "tokens": 0,
                "estimated_spent_usd": 0.0,
                "credit_left_usd": self.monthly_credits_usd,
            }

    def log_call(self, total_tokens: Optional[int]) -> None:
        self._maybe_reset_month()
        self.stats["calls"] += 1

        if total_tokens is not None:
            self.stats["tokens"] += int(total_tokens)

        spent = (self.stats["tokens"] / 1000.0) * self.cost_per_1k_tokens_usd
        spent = min(spent, self.monthly_credits_usd)

        self.stats["estimated_spent_usd"] = round(spent, 4)
        self.stats["credit_left_usd"] = round(self.monthly_credits_usd - spent, 4)
        self._save()

    def print_status(self) -> None:
        self._maybe_reset_month()
        print(
            "\nAPI usage (stima locale)\n"
            f"  Chiamate mese: {self.stats['calls']}\n"
            f"  Token: {self.stats['tokens']}\n"
            f"  Speso stimato: ${self.stats['estimated_spent_usd']}\n"
            f"  Credito residuo stimato: ${self.stats['credit_left_usd']}\n"
        )
