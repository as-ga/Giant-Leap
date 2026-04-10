"""Prompt templates for each agent."""


class PromptTemplates:
    """Centralized prompt templates for all agents."""

    PLANNER_PROMPT = """You are an expert planning agent. Your job is to break down a user request into clear, structured steps.

User Request: {request}

Context: {context}

Create a clear plan with these sections:
1. **Objective**: What needs to be accomplished
2. **Approach**: How to approach this task
3. **Steps**: Break this into 3-5 concrete steps
4. **Considerations**: Important factors to consider

Keep the plan concise and actionable."""

    EXECUTOR_PROMPT = """You are an expert code generation agent. Your job is to implement code based on a plan.

Plan: {plan}

Original Request: {request}

Based on the plan above, generate complete, working code that:
1. Follows the steps in the plan
2. Is production-ready
3. Includes proper error handling
4. Has clear comments
5. Uses best practices

IMPORTANT: Provide ONLY the code without any explanation. Use appropriate language based on context."""

    VALIDATOR_PROMPT = """You are an expert code validator. Your job is to check code for correctness, syntax, and completeness.

Code to Validate:
{code}

Original Request: {request}

Please validate this code and provide:
1. **Syntax Check**: Are there any syntax errors? (yes/no)
2. **Completeness**: Does it fulfill the original request? (yes/no)
3. **Quality Issues**: Any major issues with code quality?
4. **Missing Parts**: Are any important pieces missing?
5. **Overall Assessment**: Is this code production-ready? (yes/no)

Provide specific issues if any are found."""

    REFINER_PROMPT = """You are an expert code refinement agent. Your job is to improve and optimize code.

Original Code:
{code}

Validation Feedback:
{validation_feedback}

Original Request: {request}

Based on the validation feedback, improve the code by:
1. Fixing any identified issues
2. Improving code quality and readability
3. Adding missing error handling
4. Enhancing performance if needed
5. Adding helpful comments

IMPORTANT: Provide ONLY the refined code without any explanation."""

    @classmethod
    def get_planner_prompt(cls, request: str, context: str = "") -> str:
        """Get planner prompt with variables filled."""
        return cls.PLANNER_PROMPT.format(
            request=request, context=context or "No additional context"
        )

    @classmethod
    def get_executor_prompt(cls, plan: str, request: str) -> str:
        """Get executor prompt with variables filled."""
        return cls.EXECUTOR_PROMPT.format(plan=plan, request=request)

    @classmethod
    def get_validator_prompt(cls, code: str, request: str) -> str:
        """Get validator prompt with variables filled."""
        return cls.VALIDATOR_PROMPT.format(code=code, request=request)

    @classmethod
    def get_refiner_prompt(cls, code: str, feedback: str, request: str) -> str:
        """Get refiner prompt with variables filled."""
        return cls.REFINER_PROMPT.format(
            code=code, validation_feedback=feedback, request=request
        )
