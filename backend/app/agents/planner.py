"""Planner Agent - Breaks down user requests into structured steps."""

import logging
from typing import Optional

from app.services.gemini_service import get_gemini_service
from app.utils.prompts import PromptTemplates

logger = logging.getLogger(__name__)


class PlannerAgent:
    """Agent responsible for creating structured plans from user requests."""

    def __init__(self):
        """Initialize the planner agent."""
        self.gemini = get_gemini_service()
        logger.info("PlannerAgent initialized")

    def create_plan(self, request: str, context: Optional[str] = None) -> str:
        """
        Create a structured plan for the user request.

        Args:
            request: The user's request/task
            context: Optional additional context

        Returns:
            Structured plan as a string
        """
        logger.info(f"Creating plan for request: {request[:100]}...")

        prompt = PromptTemplates.get_planner_prompt(request, context)

        try:
            plan = self.gemini.generate(prompt, temperature=0.7)
            logger.info("Plan created successfully")
            return plan
        except Exception as e:
            logger.error(f"Error creating plan: {str(e)}")
            raise
