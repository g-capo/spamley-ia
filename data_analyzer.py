import logging
from typing import List, Dict, Any
from data_models import DatasetAnalysis, EmailMetadata

logger = logging.getLogger(__name__)


class DataAnalyzer:
    TRIGGER_MAPPING = {
        "body_sense_of_urgency": "urgency",
        "body_authority": "authority",
        "body_reciprocity": "reciprocity",
        "body_social_proof": "social_proof",
        "body_scarcity": "scarcity",
        "body_liking": "liking",
        "body_consistency": "consistency",
    }

    def __init__(self, dataset: List[Dict[str, Any]]):
        self.dataset = dataset

    def analyze(self) -> DatasetAnalysis:
        logger.info("📚 Starting semantic analysis...")

        analysis = DatasetAnalysis(
            subjects_by_trigger=self._extract_subjects_by_trigger(),
            greetings_by_category=self._extract_greetings_by_category(),
            body_patterns_by_category=self._extract_body_patterns(),
            buttons_by_trigger=self._extract_buttons_by_trigger(),
            sender_patterns=self._extract_sender_patterns(),
            trigger_combinations=self._find_trigger_combinations(),
            taxonomy_examples=self._build_taxonomy_examples(),
        )

        self._log_analysis_summary(analysis)
        return analysis

    def _extract_subjects_by_trigger(self) -> Dict[str, List[str]]:
        triggers = {name: [] for name in self.TRIGGER_MAPPING.values()}
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            subject = (email.get("subject") or "").strip()
            if not subject:
                continue
            for field_key, trigger_name in self.TRIGGER_MAPPING.items():
                if email.get(field_key):
                    triggers[trigger_name].append(subject)
        return {k: list(set(v)) for k, v in triggers.items() if v}

    def _extract_greetings_by_category(self) -> Dict[str, List[str]]:
        greetings: Dict[str, List[str]] = {}
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            category = email.get("label", "Other")
            greeting = (email.get("body_greetings") or "").strip()
            if greeting:
                greetings.setdefault(category, []).append(greeting)
        return {k: list(set(v))[:5] for k, v in greetings.items()}

    def _extract_body_patterns(self) -> Dict[str, List[str]]:
        patterns: Dict[str, List[str]] = {}
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            category = email.get("label", "Other")
            body = (email.get("body_center1") or "").strip()
            if body and len(body) > 20:
                patterns.setdefault(category, []).append(body)
        return {k: v[:3] for k, v in patterns.items()}

    def _extract_buttons_by_trigger(self) -> Dict[str, List[Dict[str, str]]]:
        buttons = {name: [] for name in self.TRIGGER_MAPPING.values()}
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            button_name = (email.get("button_name") or "").strip()
            button_link = (email.get("button_link") or "").strip()
            if not button_name:
                continue
            for field_key, trigger_name in self.TRIGGER_MAPPING.items():
                if email.get(field_key):
                    buttons[trigger_name].append({"name": button_name, "link": button_link})
        return {k: v[:3] for k, v in buttons.items() if v}

    def _extract_sender_patterns(self) -> Dict[str, List[Dict[str, Any]]]:
        senders = {"company": [], "person": []}
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            sender_type = (email.get("sender_type", "Company") or "Company").lower()
            sender_name = email.get("sender_name", "")
            sender_email = email.get("from", "")
            if sender_name and sender_email:
                key = "company" if sender_type == "company" else "person"
                senders[key].append(
                    {
                        "name": sender_name,
                        "email": sender_email,
                        "legitimate": not bool(email.get("sender_wrong", False)),
                    }
                )
        return senders

    def _find_trigger_combinations(self) -> Dict[str, int]:
        combos: Dict[str, int] = {}
        trigger_fields = list(self.TRIGGER_MAPPING.keys())
        for email in self.dataset:
            if not email.get("valid", True):
                continue
            active = tuple(sorted([self.TRIGGER_MAPPING[f] for f in trigger_fields if email.get(f)]))
            if active:
                key = " + ".join(active)
                combos[key] = combos.get(key, 0) + 1
        return dict(sorted(combos.items(), key=lambda x: x[1], reverse=True))

    def _taxonomy_label(self, is_borderline: bool, is_phishing: bool, is_legitimate: bool) -> str:
        if not is_phishing:
            return "clean_legit" if is_legitimate else "clean_illegit"
        if is_borderline and is_legitimate:
            return "borderline_legit"
        if is_borderline and not is_legitimate:
            return "borderline_illegit"
        if not is_borderline and is_legitimate:
            return "clear_phish_legit"
        return "clear_phish_illegit"

    def _build_taxonomy_examples(self) -> Dict[str, List[EmailMetadata]]:
        taxonomy: Dict[str, List[EmailMetadata]] = {
            "clean_legit": [],
            "clean_illegit": [],
            "borderline_legit": [],
            "borderline_illegit": [],
            "clear_phish_legit": [],
            "clear_phish_illegit": [],
        }

        for email in self.dataset:
            if not email.get("valid", True):
                continue

            is_borderline = bool(email.get("borderline", False))
            is_phishing = bool(email.get("phishing_email", False))
            sender_wrong = bool(email.get("sender_wrong", False))
            is_legitimate = not sender_wrong
            parent_id = int(email.get("parent", 0) or 0)
            context = (email.get("context") or "").strip()

            attachment_html = (email.get("body_attachment") or email.get("bodyattachment") or "")
            has_attachment = bool(attachment_html)
            has_pdf_attachment = "pdf" in attachment_html.lower()

            triggers: List[str] = []
            for field_key, trigger_name in self.TRIGGER_MAPPING.items():
                if email.get(field_key):
                    triggers.append(trigger_name)

            label = self._taxonomy_label(is_borderline, is_phishing, is_legitimate)

            meta = EmailMetadata(
                is_phishing=is_phishing,
                is_borderline=is_borderline,
                is_legitimate=is_legitimate,
                parent_id=parent_id,
                has_attachment=has_attachment,
                has_pdf_attachment=has_pdf_attachment,
                persuasion_triggers=triggers,
                context=context,
                taxonomy_label=label,
            )

            if len(taxonomy[label]) < 10:
                taxonomy[label].append(meta)

        return taxonomy

    def _log_analysis_summary(self, analysis: DatasetAnalysis) -> None:
        logger.info("✓ Analysis complete:")
        logger.info(f"  - Subject patterns: {sum(len(v) for v in analysis.subjects_by_trigger.values())}")
        logger.info(f"  - Greeting templates: {sum(len(v) for v in analysis.greetings_by_category.values())}")
        logger.info(f"  - Body patterns: {sum(len(v) for v in analysis.body_patterns_by_category.values())}")
        logger.info(f"  - Trigger combinations: {len(analysis.trigger_combinations)}")
        logger.info(f"  - Taxonomy buckets: {len(analysis.taxonomy_examples)}")
