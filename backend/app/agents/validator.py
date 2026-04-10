"""Validator Agent - Validates code for correctness and completeness."""

import logging
from typing import Optional

from app.services.gemini_service import get_gemini_service
from app.utils.prompts import PromptTemplates

logger = logging.getLogger(__name__)


class ValidatorAgent:
    """Agent responsible for validating generated code."""

    def __init__(self):
        """Initialize the validator agent."""
        self.gemini = get_gemini_service()
        logger.info("ValidatorAgent initialized")

    def validate(self, code: str, request: str) -> str:
        """
        Validate the generated code for syntax, completeness, and quality.

        Args:
            code: The generated code to validate
            request: The original user request for context

        Returns:
            Validation feedback as a string
        """
        logger.info("Validating generated code...")

        prompt = PromptTemplates.get_validator_prompt(code, request)

        try:
            feedback = self.gemini.generate(prompt, temperature=0.3)
            logger.info("Validation completed")
            return feedback
        except Exception as e:
            logger.error(f"Error validating code: {str(e)}")
            raise

    def has_issues(self, feedback: str) -> bool:
        """
        Check if validation feedback indicates issues.

        Args:
            feedback: Validation feedback text

        Returns:
            True if issues were found
        """
        # Simple heuristic: check for negative indicators in feedback
        issues_keywords = [
            "error",
            "issue",
            "problem",
            "missing",
            "incomplete",
            "syntax error",
            "no/no",
        ]

        feedback_lower = feedback.lower()
        return any(keyword in feedback_lower for keyword in issues_keywords)
