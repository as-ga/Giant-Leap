"""Pydantic schemas for request/response validation."""

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class AgentType(str, Enum):
    """Types of agents in the pipeline."""

    PLANNER = "planner"
    EXECUTOR = "executor"
    VALIDATOR = "validator"
    REFINER = "refiner"


class AgentStepResponse(BaseModel):
    """Response from an individual agent step."""

    agent: AgentType
    input: str
    output: str
    timestamp: str = Field(default_factory=lambda: "")
    status: str = "completed"


class GenerateRequest(BaseModel):
    """Request to generate code."""

    prompt: str = Field(..., min_length=1, max_length=5000)
    context: Optional[str] = None


class GenerateResponse(BaseModel):
    """Final response with all agent steps."""

    request_id: str
    steps: list[AgentStepResponse]
    final_output: str
    total_duration: float = 0.0
    success: bool = True


class HealthResponse(BaseModel):
    """Health check response."""

    status: str
    version: str
