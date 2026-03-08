import json
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class DataLoader:
    REQUIRED_FIELDS = [
        "label",
        "sender_name",
        "from",
        "subject",
        "body_greetings",
        "body_center1",
    ]

    def __init__(self, dataset_path: str):
        self.dataset_path = dataset_path
        self.dataset: List[Dict[str, Any]] = []

    def load(self) -> List[Dict[str, Any]]:
        with open(self.dataset_path, "r", encoding="utf-8") as f:
            self.dataset = json.load(f)

        logger.info(f"✓ Dataset loaded: {len(self.dataset)} records")
        self._validate()
        return self.dataset

    def _validate(self) -> None:
        invalid = 0
        for record in self.dataset:
            missing = [k for k in self.REQUIRED_FIELDS if k not in record]
            if missing:
                invalid += 1
        if invalid:
            logger.warning(f"⚠ Invalid records: {invalid}")
        else:
            logger.info("✓ All records valid")
