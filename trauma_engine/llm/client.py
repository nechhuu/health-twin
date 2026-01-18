"""LLM client for trauma analysis using Claude or OpenAI."""
import json
from typing import Dict, Any, Optional
from app.config import settings


class LLMClient:
    """Client for interacting with Claude or OpenAI APIs."""

    def __init__(self, provider: Optional[str] = None):
        """
        Initialize LLM client.

        Args:
            provider: "claude" or "openai". If None, uses settings.AI_PROVIDER
        """
        self.provider = provider or settings.AI_PROVIDER

        if self.provider == "claude":
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
                self.model = settings.CLAUDE_MODEL
            except ImportError:
                raise ImportError("anthropic package not installed. Run: pip install anthropic")
        elif self.provider == "openai":
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
                self.model = settings.OPENAI_MODEL
            except ImportError:
                raise ImportError("openai package not installed. Run: pip install openai")
        else:
            raise ValueError(f"Unsupported AI provider: {self.provider}")

    async def analyze_trauma(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Send trauma analysis prompt to LLM and get structured response.

        Args:
            prompt: The analysis prompt
            temperature: Temperature for generation (default from settings)
            max_tokens: Max tokens for response (default from settings)

        Returns:
            Parsed JSON response from LLM
        """
        temp = temperature if temperature is not None else settings.TEMPERATURE
        max_tok = max_tokens if max_tokens is not None else settings.MAX_TOKENS

        try:
            if self.provider == "claude":
                response = await self._call_claude(prompt, temp, max_tok)
            else:
                response = await self._call_openai(prompt, temp, max_tok)

            # Parse JSON response
            return self._parse_response(response)

        except Exception as e:
            raise Exception(f"LLM API call failed: {str(e)}")

    async def _call_claude(self, prompt: str, temperature: float, max_tokens: int) -> str:
        """Call Claude API."""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            raise Exception(f"Claude API error: {str(e)}")

    async def _call_openai(self, prompt: str, temperature: float, max_tokens: int) -> str:
        """Call OpenAI API."""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a trauma medicine specialist AI assistant. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def _parse_response(self, response: str) -> Dict[str, Any]:
        """
        Parse LLM response to JSON.

        Args:
            response: Raw text response from LLM

        Returns:
            Parsed JSON object
        """
        try:
            # Try to find JSON in the response
            # Some models might wrap JSON in markdown code blocks
            if "```json" in response:
                start = response.find("```json") + 7
                end = response.find("```", start)
                response = response[start:end].strip()
            elif "```" in response:
                start = response.find("```") + 3
                end = response.find("```", start)
                response = response[start:end].strip()

            return json.loads(response)
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse LLM response as JSON: {str(e)}\nResponse: {response[:500]}")
