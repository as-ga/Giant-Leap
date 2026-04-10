"""Executor Agent - Generates code based on plans."""

import logging
from typing import Optional

from app.services.gemini_service import get_gemini_service
from app.utils.prompts import PromptTemplates

logger = logging.getLogger(__name__)


class ExecutorAgent:
    """Agent responsible for generating code based on a plan."""

    def __init__(self):
        """Initialize the executor agent."""
        self.gemini = get_gemini_service()
        logger.info("ExecutorAgent initialized")

    def execute_plan(self, plan: str, request: str) -> str:
        """
        Generate code based on the provided plan.

        Args:
            plan: The structured plan from the planner
            request: The original user request for context

        Returns:
            Generated code as a string
        """
        logger.info("Executing plan to generate code...")

        prompt = PromptTemplates.get_executor_prompt(plan, request)

        try:
            code = self.gemini.generate(prompt, temperature=0.5)
            logger.info(f"Code generated successfully ({len(code)} characters)")
            return code
        except Exception as e:
            logger.error(f"Error executing plan: {str(e)}")
            raise
