"""API Routes for the application."""

import logging
import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.models.schemas import GenerateRequest, GenerateResponse, HealthResponse
from app.orchestrator.agent_flow import AgentOrchestrator
from app.services.gemini_service import GeminiRateLimitError

logger = logging.getLogger(__name__)

router = APIRouter()
orchestrator = AgentOrchestrator()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(status="healthy", version="1.0.0")


@router.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    """
    Generate code using the autonomous agent pipeline.

    This endpoint triggers the full agent workflow:
    Planner → Executor → Validator → Refiner

    Args:
        request: The user's code generation request

    Returns:
        GenerateResponse with all agent steps and final output
    """
    logger.info(f"Received generation request: {request.prompt[:100]}...")

    try:
        request_id = str(uuid.uuid4())[:8]

        # Execute the orchestrator pipeline
        steps, final_output = orchestrator.execute(request.prompt, request.context)

        # Calculate total duration from steps
        if steps:
            first_step = datetime.fromisoformat(steps[0].timestamp)
            last_step = datetime.fromisoformat(steps[-1].timestamp)
            total_duration = (last_step - first_step).total_seconds()
        else:
            total_duration = 0.0

        response = GenerateResponse(
            request_id=request_id,
            steps=steps,
            final_output=final_output,
            total_duration=total_duration,
            success=True,
        )

        logger.info(f"Generation completed successfully [{request_id}]")
        print(
            f"Generated code:\n{final_output[:500]}..."
        )  # Log first 500 chars of code
        return response

    except GeminiRateLimitError as e:
        logger.error(f"Rate limit during generation: {str(e)}")
        raise HTTPException(status_code=429, detail=str(e))
    except Exception as e:
        logger.error(f"Error during generation: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")
