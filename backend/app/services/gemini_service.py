"""Gemini API service for LLM interactions."""

import logging
import time
from typing import Optional

import google.generativeai as genai

from app.config.settings import settings

logger = logging.getLogger(__name__)

# Rate limiting constants
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds
BACKOFF_MULTIPLIER = 2


class GeminiRateLimitError(Exception):
    """Raised when Gemini API rate limit is exceeded after retries."""


class GeminiService:
    """Service for interacting with Google's Gemini API."""

    def __init__(self):
        """Initialize Gemini service with API key."""
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY environment variable is not set")

        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.MODEL_NAME)
        logger.info(f"Initialized Gemini service with model {settings.MODEL_NAME}")

    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> str:
        """
        Generate text using Gemini API with retry logic for rate limiting.

        Args:
            prompt: The input prompt
            temperature: Sampling temperature (0-2). Higher = more creative
            max_tokens: Maximum tokens in response

        Returns:
            Generated text response

        Raises:
            Exception: If API call fails after retries
        """
        temperature = temperature or settings.TEMPERATURE
        max_tokens = max_tokens or settings.MAX_TOKENS

        retry_delay = RETRY_DELAY
        last_error = None

        for attempt in range(MAX_RETRIES + 1):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config={
                        "temperature": temperature,
                        "max_output_tokens": max_tokens,
                    },
                )

                if not response.text:
                    logger.warning("Empty response from Gemini API")
                    return ""

                logger.debug(f"Generated {len(response.text)} characters")
                return response.text

            except Exception as e:
                error_str = str(e)
                last_error = e

                # Check if it's a rate limit error (429)
                if "429" in error_str or "quota" in error_str.lower():
                    if attempt < MAX_RETRIES:
                        logger.warning(
                            f"Rate limited (attempt {attempt + 1}/{MAX_RETRIES + 1}). "
                            f"Retrying in {retry_delay}s..."
                        )
                        time.sleep(retry_delay)
                        retry_delay *= BACKOFF_MULTIPLIER
                        continue
                    else:
                        logger.error(
                            f"Rate limit exceeded after {MAX_RETRIES + 1} attempts"
                        )
                        raise GeminiRateLimitError(
                            "API rate limit exceeded. Please try again in a few minutes."
                        ) from e
                else:
                    # For non-rate-limit errors, fail immediately
                    logger.error(f"Error calling Gemini API: {error_str}")
                    raise

        # Should not reach here, but just in case
        raise last_error or Exception("Unknown error in API call")

    def generate_streaming(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ):
        """
        Generate text using Gemini API with streaming and retry logic.

        Args:
            prompt: The input prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response

        Yields:
            Text chunks as they arrive
        """
        temperature = temperature or settings.TEMPERATURE
        max_tokens = max_tokens or settings.MAX_TOKENS

        retry_delay = RETRY_DELAY
        last_error = None

        for attempt in range(MAX_RETRIES + 1):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config={
                        "temperature": temperature,
                        "max_output_tokens": max_tokens,
                    },
                    stream=True,
                )

                for chunk in response:
                    if chunk.text:
                        yield chunk.text
                return

            except Exception as e:
                error_str = str(e)
                last_error = e

                # Check if it's a rate limit error (429)
                if "429" in error_str or "quota" in error_str.lower():
                    if attempt < MAX_RETRIES:
                        logger.warning(
                            f"Rate limited in streaming (attempt {attempt + 1}/{MAX_RETRIES + 1}). "
                            f"Retrying in {retry_delay}s..."
                        )
                        time.sleep(retry_delay)
                        retry_delay *= BACKOFF_MULTIPLIER
                        continue
                    else:
                        logger.error(
                            f"Rate limit exceeded after {MAX_RETRIES + 1} attempts"
                        )
                        raise GeminiRateLimitError(
                            "API rate limit exceeded. Please try again in a few minutes."
                        ) from e
                else:
                    # For non-rate-limit errors, fail immediately
                    logger.error(f"Error in streaming generation: {error_str}")
                    raise

        raise last_error or Exception("Unknown error in streaming API call")


# Global instance
_gemini_service: Optional[GeminiService] = None


def get_gemini_service() -> GeminiService:
    """Get or create Gemini service singleton."""
    global _gemini_service
    if _gemini_service is None:
        _gemini_service = GeminiService()
    return _gemini_service
