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
            plan = self.planner.create_plan(request, context)
            steps.append(
                AgentStepResponse(
                    agent=AgentType.PLANNER,
                    input=request,
                    output=plan,
                    timestamp=datetime.now().isoformat(),
                )
            )

            # Step 2: Executor
            logger.info("[2/4] Executor Agent - Generating code...")
            code = self.executor.execute_plan(plan, request)
            steps.append(
                AgentStepResponse(
                    agent=AgentType.EXECUTOR,
                    input=plan,
                    output=code,
                    timestamp=datetime.now().isoformat(),
                )
            )

            # Step 3: Validator
            logger.info("[3/4] Validator Agent - Validating code...")
            feedback = self.validator.validate(code, request)
            steps.append(
                AgentStepResponse(
                    agent=AgentType.VALIDATOR,
                    input=code,
                    output=feedback,
                    timestamp=datetime.now().isoformat(),
                )
            )

            # Step 4: Refiner (conditional based on validation)
            logger.info("[4/4] Refiner Agent - Refining code...")
            if self.validator.has_issues(feedback):
                logger.info("Issues found, refining code...")
                final_output = self.refiner.refine(code, feedback, request)
            else:
                logger.info("No issues found, returning original code")
                final_output = code

            steps.append(
                AgentStepResponse(
                    agent=AgentType.REFINER,
                    input=feedback,
                    output=final_output,
                    timestamp=datetime.now().isoformat(),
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
