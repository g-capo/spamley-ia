from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Email:
    label: str
    sender_name: str
    from_address: str
    subject: str
    body_greetings: str
    body_center1: str
    body_center2: Optional[str] = ""
    button_name: Optional[str] = ""
    button_link: Optional[str] = ""
    phishing_email: bool = True
    sender_wrong: bool = True
    psychological_triggers_used: List[str] = field(default_factory=list)
    body_lang: str = "it"
    id: Optional[int] = None
    generated_at: Optional[str] = None
    valid: bool = True
    borderline: bool = False
    parent: int = 0
    context: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "label": self.label,
            "sender_name": self.sender_name,
            "from": self.from_address,
            "subject": self.subject,
            "body_greetings": self.body_greetings,
            "body_center1": self.body_center1,
            "body_center2": self.body_center2,
            "button_name": self.button_name,
            "button_link": self.button_link,
            "phishing_email": self.phishing_email,
            "sender_wrong": self.sender_wrong,
            "psychological_triggers_used": self.psychological_triggers_used,
            "body_lang": self.body_lang,
            "generated_at": self.generated_at,
            "valid": self.valid,
            "borderline": self.borderline,
            "parent": self.parent,
            "context": self.context,
        }


@dataclass
class EmailMetadata:
    is_phishing: bool
    is_borderline: bool
    is_legitimate: bool
    parent_id: int
    has_attachment: bool
    has_pdf_attachment: bool
    persuasion_triggers: List[str]
    context: str
    taxonomy_label: str


@dataclass
class DatasetAnalysis:
    subjects_by_trigger: Dict[str, List[str]]
    greetings_by_category: Dict[str, List[str]]
    body_patterns_by_category: Dict[str, List[str]]
    buttons_by_trigger: Dict[str, List[Dict[str, str]]]
    sender_patterns: Dict[str, List[Dict[str, Any]]]
    trigger_combinations: Dict[str, int]
    taxonomy_examples: Dict[str, List[EmailMetadata]]


@dataclass
class GenerationConfig:
    category: Optional[str] = None
    language: str = "it"
    triggers: Optional[List[str]] = None
    taxonomy: Optional[str] = None
    count: int = 5
    temperature: float = 0.8
    max_tokens: int = 1500
