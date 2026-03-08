import json
import logging
from typing import List
from data_models import Email

logger = logging.getLogger(__name__)


class EmailWriter:
    def __init__(self, output_path: str = "generated_emails.json"):
        self.output_path = output_path

    def save(self, emails: List[Email]) -> bool:
        
        # Salva una lista di Email in un file JSON.
        # Ritorna True se il salvataggio va a buon fine, False in caso di errore.
        
        try:
            email_dicts = [email.to_dict() for email in emails]

            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(
                    email_dicts,
                    f,
                    indent=2,
                    ensure_ascii=False,  # preserva caratteri italiani/Unicode [web:134][web:136]
                )

            logger.info(f"✓ Saved {len(emails)} emails to: {self.output_path}")
            return True

        except Exception as e:
            logger.error(f"Save failed: {e}")
            return False
