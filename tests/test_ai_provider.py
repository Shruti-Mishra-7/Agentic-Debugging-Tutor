import pytest
from unittest.mock import patch
from openai import APIConnectionError, RateLimitError, AuthenticationError, APIStatusError
from app.ai_provider import get_response
import httpx

def test_connection_error():

    with patch("app.ai_provider.client.chat.completions.create") as mock_api:

        mock_api.side_effect = APIConnectionError(
             request=httpx.Request("POST", "https://example.com")
        )

        result = get_response("Explain Python loops")

        assert result == "Connection problem. Please check your internet and try again."


def test_rate_limit_error():

    with patch("app.ai_provider.client.chat.completions.create") as mock_api:
        mock_api.side_effect = RateLimitError(
            "Rate limit exceeded",
            response=httpx.Response(429, request=httpx.Request("POST", "https://example.com")),
            body=None
        )

        result = get_response("Explain Python loops")

        assert result == "Tutor is temporarily busy. Please try again shortly."


def test_authentication_error():

    with patch("app.ai_provider.client.chat.completions.create") as mock_api:
        mock_api.side_effect = AuthenticationError(
            "Invalid API key",
            response=httpx.Response(
                401,
                request=httpx.Request("POST", "https://example.com")
            ),
            body=None
        )

        result = get_response("Explain Python loops")

        assert result == "Tutor is temporarily unavailable. Please try again later."


def test_api_status_error():
    with patch("app.ai_provider.client.chat.completions.create") as mock_api:
        mock_api.side_effect = APIStatusError(
            "Internal server error",
            response=httpx.Response(
                500,
                request=httpx.Request("POST", "https://example.com")
            ),
            body=None
        )

        result = get_response("Explain Python loops")

        assert result == "Something went wrong while generating your response."


def test_unexpected_error():
    with patch("app.ai_provider.client.chat.completions.create") as mock_api:
        mock_api.side_effect = RuntimeError("Unexpected failure")

        result = get_response("Explain Python loops")

        assert result == "Something unexpected happened. Please try again later."

def test_invalid_input_type():
    with pytest.raises(TypeError):
        get_response(123)


def test_empty_input():
    with pytest.raises(ValueError):
        get_response("   ")


def test_input_length_limit():
    with pytest.raises(ValueError):
        get_response("a" * 10001)