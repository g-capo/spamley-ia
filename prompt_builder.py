import random
from typing import List, Dict, Any, Optional
from pathlib import Path
from jinja2 import Template
from data_models import DatasetAnalysis
from trigger_phrases import TRIGGER_TO_LIBRARY


class PromptBuilder:
    def __init__(self, analysis: DatasetAnalysis, dataset: List[Dict[str, Any]], template_path: str):
        self.analysis = analysis
        self.dataset = dataset
        self.template_text = Path(template_path).read_text(encoding="utf-8")

    def build(
        self,
        category: str,
        language: str = "it",
        triggers: Optional[List[str]] = None,
        taxonomy: Optional[str] = None,
    ) -> str:
        if triggers is None:
            triggers = self._select_triggers()

        template = Template(self.template_text)

        return template.render(
            category=category,
            language=language,
            triggers=triggers,
            taxonomy=taxonomy or "",
            taxonomy_note=self._format_taxonomy_note(taxonomy) if taxonomy else "",
            subject_patterns=self._format_subjects(triggers),
            greeting_patterns=self._format_greetings(category),
            body_patterns=self._format_bodies(category),
            trigger_phrases=self._format_trigger_phrases(triggers),
            button_patterns=self._format_buttons(triggers),
        )

    def _select_triggers(self, count: int = 3) -> List[str]:
        available = list(self.analysis.subjects_by_trigger.keys())
        if not available:
            available = list(TRIGGER_TO_LIBRARY.keys())
        return random.sample(available, min(count, len(available)))

    def _format_subjects(self, triggers: List[str]) -> str:
        out: List[str] = []
        for t in triggers[:3]:
            for s in self.analysis.subjects_by_trigger.get(t, [])[:2]:
                out.append(f"- [{t}] {s}")
        return "\n".join(out) if out else "Use compelling, contextual subjects."

    def _format_greetings(self, category: str) -> str:
        samples = self.analysis.greetings_by_category.get(category, [])[:2]
        if not samples:
            return "Use standard professional greetings."
        return "\n".join([f"- {s}" for s in samples])

    def _format_bodies(self, category: str) -> str:
        samples = self.analysis.body_patterns_by_category.get(category, [])[:2]
        if not samples:
            return "Use clear, persuasive content."
        return "\n".join([f"- {s[:120]}..." if len(s) > 120 else f"- {s}" for s in samples])

    def _format_buttons(self, triggers: List[str]) -> str:
        out: List[str] = []
        for t in triggers[:2]:
            btns = self.analysis.buttons_by_trigger.get(t, [])[:1]
            for b in btns:
                out.append(f"- [{t}] {b.get('name','')}")
        return "\n".join(out) if out else "Use contextual CTA buttons."

    def _format_trigger_phrases(self, triggers: List[str]) -> str:
        lines: List[str] = []
        for t in triggers:
            lib = TRIGGER_TO_LIBRARY.get(t, [])
            if not lib:
                continue
            lines.append(f"- {t}:")
            for s in lib[:3]:
                lines.append(f"  • {s}")
        return "\n".join(lines) if lines else "Use clear linguistic markers for the selected triggers."

    def _format_taxonomy_note(self, taxonomy: str) -> str:
        if taxonomy == "borderline_legit":
            return (
                "Target taxonomy: BORDERLINE and LEGITIMATE.\n"
                "- Plausible, subtle request.\n"
                "- May mention attachments (PDF/forms) and indirect sensitive info requests.\n"
                "- Avoid overtly malicious indicators."
            )
        if taxonomy == "borderline_illegit":
            return (
                "Target taxonomy: BORDERLINE and ILLEGITIMATE.\n"
                "- Plausible but with subtle red flags.\n"
                "- May include attachment baiting (PDF/forms) and mild inconsistencies."
            )
        if taxonomy == "clear_phish_legit":
            return (
                "Target taxonomy: CLEAR PHISHING but LEGITIMATE CONTEXT.\n"
                "- Looks like it could reference a real org/person, but includes clear coercion or deceptive CTA."
            )
        if taxonomy == "clear_phish_illegit":
            return (
                "Target taxonomy: CLEAR PHISHING and ILLEGITIMATE.\n"
                "- Aggressive, unambiguously malicious.\n"
                "- Include obvious red flags (typosquatting, mismatched domains, coercive tone)."
            )
        return ""
