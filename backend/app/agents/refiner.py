"""Refiner Agent - Improves and optimizes code based on validation feedback."""

import logging
from typing import Optional

from app.services.gemini_service import get_gemini_service
from app.utils.prompts import PromptTemplates

logger = logging.getLogger(__name__)


class RefinerAgent:
    """Agent responsible for refining and improving generated code."""

    def __init__(self):
        """Initialize the refiner agent."""
        self.gemini = get_gemini_service()
        logger.info("RefinerAgent initialized")

    def refine(self, code: str, feedback: str, request: str) -> str:
        """
        Refine the generated code based on validation feedback.

        Args:
            code: The original generated code
            feedback: Validation feedback indicating issues or improvements
            request: The original user request for context

        Returns:
            Refined and improved code as a string
        """
        logger.info("Refining code based on validation feedback...")

        prompt = PromptTemplates.get_refiner_prompt(code, feedback, request)

        try:
            refined_code = self.gemini.generate(prompt, temperature=0.4)
            logger.info(f"Code refined successfully ({len(refined_code)} characters)")
            return refined_code
        except Exception as e:
            logger.error(f"Error refining code: {str(e)}")
            raise
