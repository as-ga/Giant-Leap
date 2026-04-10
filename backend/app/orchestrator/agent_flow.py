"""Agent Flow Orchestrator - Manages the pipeline of all agents."""

import logging
import time
import uuid
from datetime import datetime
from typing import Optional

from app.agents.executor import ExecutorAgent
from app.agents.planner import PlannerAgent
from app.agents.refiner import RefinerAgent
from app.agents.validator import ValidatorAgent
from app.models.schemas import AgentStepResponse, AgentType
from app.services.gemini_service import GeminiRateLimitError

logger = logging.getLogger(__name__)


class AgentOrchestrator:
    """Orchestrates the workflow of all agents in sequence."""

    def __init__(self):
        """Initialize all agents."""
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.validator = ValidatorAgent()
        self.refiner = RefinerAgent()
        logger.info("AgentOrchestrator initialized with all agents")

    @staticmethod
    def _fallback_plan(request: str, context: Optional[str]) -> str:
        """Create a minimal plan when planner call is rate-limited."""
        context_note = f"\nContext: {context}" if context else ""
        return (
            "Planner fallback activated due to API rate limit.\n"
            "1. Interpret the user request and required output format.\n"
            "2. Generate a simple, correct implementation.\n"
            "3. Add brief usage notes or examples if helpful.\n"
            f"Request: {request}{context_note}"
        )

    @staticmethod
    def _fallback_code(request: str) -> str:
        """Create a basic code output when executor call is rate-limited."""
        request_lower = request.lower()
        if "add" in request_lower and ("2" in request_lower or "two" in request_lower):
            return (
                "def add_numbers(a: float, b: float) -> float:\n"
                '    """Return the sum of two numbers."""\n'
                "    return a + b\n"
            )

        return (
            "# Fallback output generated because the LLM API is rate-limited.\n"
            "# Please retry in a few minutes for a fully tailored response.\n"
            "\n"
            f"# Original request: {request}\n"
        )

    def execute(
        self, request: str, context: Optional[str] = None
    ) -> tuple[list[AgentStepResponse], str]:
        """
        Execute the complete agent pipeline.

        Flow: Input → Planner → Executor → Validator → Refiner → Output

        Args:
            request: The user's request
            context: Optional additional context

        Returns:
            Tuple of (list of agent steps, final output)
        """
        request_id = str(uuid.uuid4())[:8]
        logger.info(f"Starting pipeline execution [{request_id}]")

        steps: list[AgentStepResponse] = []
        start_time = time.time()

        try:
            # Step 1: Planner
            logger.info("[1/4] Planner Agent - Creating plan...")
            planner_status = "completed"
            try:
                plan = self.planner.create_plan(request, context)
            except GeminiRateLimitError as e:
                logger.warning(
                    "Planner skipped due to rate limit. Using fallback plan. "
                    f"Reason: {str(e)}"
                )
                plan = self._fallback_plan(request, context)
                planner_status = "failed"

            steps.append(
                AgentStepResponse(
                    agent=AgentType.PLANNER,
                    input=request,
                    output=plan,
                    timestamp=datetime.now().isoformat(),
                    status=planner_status,
                )
            )

            # Step 2: Executor
            logger.info("[2/4] Executor Agent - Generating code...")
            executor_status = "completed"
            try:
                code = self.executor.execute_plan(plan, request)
            except GeminiRateLimitError as e:
                logger.warning(
                    "Executor skipped due to rate limit. Using fallback code. "
                    f"Reason: {str(e)}"
                )
                code = self._fallback_code(request)
                executor_status = "failed"

            steps.append(
                AgentStepResponse(
                    agent=AgentType.EXECUTOR,
                    input=plan,
                    output=code,
                    timestamp=datetime.now().isoformat(),
                    status=executor_status,
                )
            )

            # Step 3: Validator
            logger.info("[3/4] Validator Agent - Validating code...")
            validator_status = "completed"
            try:
                feedback = self.validator.validate(code, request)
            except GeminiRateLimitError as e:
                logger.warning(
                    "Validator skipped due to rate limit. Using fallback feedback. "
                    f"Reason: {str(e)}"
                )
                feedback = (
                    "Validation skipped due to API rate limit. "
                    "Returning executor output without validator feedback."
                )
                validator_status = "failed"

            steps.append(
                AgentStepResponse(
                    agent=AgentType.VALIDATOR,
                    input=code,
                    output=feedback,
                    timestamp=datetime.now().isoformat(),
                    status=validator_status,
                )
            )

            # Step 4: Refiner (conditional based on validation)
            logger.info("[4/4] Refiner Agent - Refining code...")
            refiner_status = "skipped"
            refiner_output = ""
            should_refine = (
                validator_status == "completed" and self.validator.has_issues(feedback)
            )

            if should_refine:
                logger.info("Issues found, refining code...")
                try:
                    final_output = self.refiner.refine(code, feedback, request)
                    refiner_status = "completed"
                    refiner_output = final_output
                except GeminiRateLimitError as e:
                    # Graceful fallback: keep validated executor output when refinement is rate-limited.
                    logger.warning(
                        "Refiner skipped due to rate limit. Returning unrefined code. "
                        f"Reason: {str(e)}"
                    )
                    final_output = code
                    refiner_status = "failed"
                    refiner_output = (
                        "Refinement skipped due to API rate limit. "
                        "Returning validated executor output."
                    )
            elif validator_status != "completed":
                logger.info("Skipping refiner because validator output is unavailable")
                final_output = code
                refiner_output = (
                    "Refinement skipped because validator step was unavailable due to "
                    "API rate limit."
                )
            else:
                logger.info("No issues found, returning original code")
                final_output = code
                refiner_status = "completed"
                refiner_output = final_output

            steps.append(
                AgentStepResponse(
                    agent=AgentType.REFINER,
                    input=feedback,
                    output=refiner_output,
                    timestamp=datetime.now().isoformat(),
                    status=refiner_status,
                )
            )

            duration = time.time() - start_time
            logger.info(
                f"Pipeline completed successfully in {duration:.2f}s [{request_id}]"
            )

            return steps, final_output

        except Exception as e:
            logger.error(f"Error in pipeline execution: {str(e)}")
            raise
