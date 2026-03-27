"""Shared LLM API abstraction for all project scripts."""

import argparse
import base64
import concurrent.futures
import json
import os
import re
import time
from datetime import datetime
from pathlib import Path

# Auto-load .env from project root
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent.parent / ".env")


def add_api_args(parser: argparse.ArgumentParser, default_model: str = None, default_api: str = "openai") -> None:
    """Add --api and --model flags to an argparse parser."""
    parser.add_argument(
        "--api",
        choices=["anthropic", "gemini", "openai"],
        default=default_api,
        help=f"API provider (default: {default_api})",
    )
    parser.add_argument(
        "--model",
        default=default_model,
        help=f"Model identifier (default: {default_model})",
    )


def get_client(args: argparse.Namespace):
    """Return an initialized API client based on args.

    Returns (client, api_name, model_name) tuple.
    """
    api = args.api
    model = args.model

    if api == "anthropic":
        import anthropic

        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise RuntimeError("ANTHROPIC_API_KEY environment variable not set")
        client = anthropic.Anthropic()
        model = model or "claude-sonnet-4-6"
    elif api == "gemini":
        from google import genai

        if not os.environ.get("GEMINI_API_KEY"):
            raise RuntimeError("GEMINI_API_KEY environment variable not set")
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        model = model or "gemini-2.5-pro"
    elif api == "openai":
        import openai

        if not os.environ.get("OPENAI_API_KEY"):
            raise RuntimeError("OPENAI_API_KEY environment variable not set")
        client = openai.OpenAI()
        model = model or "gpt-5.2"
    else:
        raise ValueError(f"Unknown API provider: {api}")

    return client, api, model


def call_llm(
    client,
    api: str,
    model: str,
    system_prompt: str,
    user_message: str,
    max_tokens: int = 4096,
    temperature: float = None,
    reasoning: bool = False,
) -> tuple:
    """Call an LLM and return (response_text, usage_metadata).

    usage_metadata has keys: input_tokens, output_tokens.
    If reasoning=True, enables extended thinking (Anthropic/Gemini) or reasoning_effort high (OpenAI).
    """
    return _retry(lambda: _call_llm_inner(
        client, api, model, system_prompt, user_message, max_tokens, temperature, reasoning
    ))


def _call_llm_inner(client, api, model, system_prompt, user_message, max_tokens, temperature, reasoning=False):
    if api == "anthropic":
        kwargs = {
            "model": model,
            "max_tokens": max_tokens,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_message}],
        }
        if reasoning:
            thinking_budget = min(max_tokens // 2, 10000)
            kwargs["thinking"] = {"type": "enabled", "budget_tokens": thinking_budget}
        elif temperature is not None:
            kwargs["temperature"] = temperature
        response = client.messages.create(**kwargs)
        text = ""
        for block in response.content:
            if hasattr(block, "text"):
                text = block.text
                break
        usage = {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
        }
        return text, usage

    elif api == "gemini":
        from google.genai import types

        config_kwargs = {"max_output_tokens": max_tokens}
        if reasoning:
            config_kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=-1)
        elif temperature is not None:
            config_kwargs["temperature"] = temperature
        response = client.models.generate_content(
            model=model,
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                **config_kwargs,
            ),
        )
        text = response.text
        usage = {
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
        }
        return text, usage

    elif api == "openai":
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ]
        kwargs = {
            "model": model,
            "messages": messages,
            "max_completion_tokens": max_tokens,
        }
        if reasoning:
            kwargs["reasoning_effort"] = "high"
        elif temperature is not None:
            kwargs["temperature"] = temperature
        response = client.chat.completions.create(**kwargs)
        text = response.choices[0].message.content
        usage = {
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
        }
        return text, usage


def call_llm_with_pdf(
    client,
    api: str,
    model: str,
    system_prompt: str,
    user_message: str,
    pdf_path: str,
    max_tokens: int = 16384,
    temperature: float = None,
    reasoning: bool = False,
) -> tuple:
    """Call an LLM with a PDF attachment. Returns (response_text, usage_metadata).

    If reasoning=True, enables extended thinking (Anthropic) or reasoning effort (OpenAI).
    """
    return _retry(lambda: _call_llm_with_pdf_inner(
        client, api, model, system_prompt, user_message, pdf_path, max_tokens, temperature, reasoning
    ))


def _call_llm_with_pdf_inner(
    client, api, model, system_prompt, user_message, pdf_path, max_tokens, temperature, reasoning=False
):
    with open(pdf_path, "rb") as f:
        pdf_data = base64.standard_b64encode(f.read()).decode("utf-8")

    if api == "anthropic":
        content = [
            {
                "type": "document",
                "source": {
                    "type": "base64",
                    "media_type": "application/pdf",
                    "data": pdf_data,
                },
            },
            {"type": "text", "text": user_message},
        ]
        kwargs = {
            "model": model,
            "max_tokens": max_tokens,
            "system": system_prompt,
            "messages": [{"role": "user", "content": content}],
        }
        if reasoning:
            # Anthropic extended thinking — allocate budget from max_tokens
            thinking_budget = min(max_tokens // 2, 10000)
            kwargs["thinking"] = {"type": "enabled", "budget_tokens": thinking_budget}
            # Extended thinking doesn't support temperature
        elif temperature is not None:
            kwargs["temperature"] = temperature
        response = client.messages.create(**kwargs)
        # With extended thinking, response may contain thinking blocks — extract text
        text = ""
        for block in response.content:
            if hasattr(block, "text"):
                text = block.text
                break
        usage = {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
        }
        return text, usage

    elif api == "gemini":
        from google.genai import types

        pdf_bytes = base64.b64decode(pdf_data)
        config_kwargs = {"max_output_tokens": max_tokens}
        if reasoning:
            # Gemini 2.5 thinking — dynamic budget
            config_kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=-1)
        elif temperature is not None:
            config_kwargs["temperature"] = temperature
        response = client.models.generate_content(
            model=model,
            contents=[
                types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
                types.Part.from_text(text=user_message),
            ],
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                **config_kwargs,
            ),
        )
        text = response.text
        usage = {
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
        }
        return text, usage

    elif api == "openai":
        # OpenAI: use file content as base64 in a message with detail
        # For models that support PDF, use the file attachment approach
        # Fall back to text extraction if needed
        messages = [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": [
                    {
                        "type": "file",
                        "file": {
                            "filename": os.path.basename(pdf_path),
                            "file_data": f"data:application/pdf;base64,{pdf_data}",
                        },
                    },
                    {"type": "text", "text": user_message},
                ],
            },
        ]
        kwargs = {
            "model": model,
            "messages": messages,
            "max_completion_tokens": max_tokens,
        }
        if reasoning:
            kwargs["reasoning_effort"] = "high"
            # Don't set temperature with reasoning
        elif temperature is not None:
            kwargs["temperature"] = temperature
        response = client.chat.completions.create(**kwargs)
        text = response.choices[0].message.content
        usage = {
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
        }
        return text, usage


def call_llm_with_search(
    client,
    api: str,
    model: str,
    system_prompt: str,
    user_message: str,
    max_tokens: int = 8192,
) -> tuple:
    """Call an LLM with web search enabled. Returns (response_text, usage_metadata).

    OpenAI: Uses the Responses API with web_search tool.
    Anthropic: Uses the Messages API with web_search tool (if available).
    """
    return _retry(lambda: _call_llm_with_search_inner(
        client, api, model, system_prompt, user_message, max_tokens
    ))


def _call_llm_with_search_inner(client, api, model, system_prompt, user_message, max_tokens):
    if api == "openai":
        # Use the Responses API with web_search tool
        full_input = f"{system_prompt}\n\n{user_message}" if system_prompt else user_message
        response = client.responses.create(
            model=model,
            tools=[{"type": "web_search"}],
            input=full_input,
        )
        text = response.output_text
        usage = {
            "input_tokens": getattr(response.usage, "input_tokens", 0),
            "output_tokens": getattr(response.usage, "output_tokens", 0),
        }
        return text, usage

    elif api == "gemini":
        from google.genai import types

        full_input = f"{system_prompt}\n\n{user_message}" if system_prompt else user_message
        response = client.models.generate_content(
            model=model,
            contents=full_input,
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearch())],
                max_output_tokens=max_tokens,
            ),
        )
        text = response.text
        usage = {
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
        }
        return text, usage

    elif api == "anthropic":
        # Anthropic: try with web search tool if supported
        kwargs = {
            "model": model,
            "max_completion_tokens": max_tokens,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_message}],
        }
        # Try with web search tool
        try:
            kwargs["tools"] = [{"type": "web_search_20250305", "name": "web_search", "max_uses": 10}]
            response = client.messages.create(**kwargs)
            # Extract text from response content blocks
            text_parts = []
            for block in response.content:
                if hasattr(block, "text"):
                    text_parts.append(block.text)
            text = "\n".join(text_parts)
            usage = {
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
            }
            return text, usage
        except Exception:
            # Fallback to regular call without search
            del kwargs["tools"]
            response = client.messages.create(**kwargs)
            text = response.content[0].text
            usage = {
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
            }
            return text, usage


def get_embeddings(
    texts: list,
    model: str = "text-embedding-3-small",
) -> list:
    """Get embeddings using OpenAI's API. Returns list of float vectors.

    Always uses OpenAI regardless of --api flag (Anthropic has no embedding API).
    """
    import openai

    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY required for embeddings (Anthropic has no embedding API)"
        )
    client = openai.OpenAI()
    response = client.embeddings.create(model=model, input=texts)
    return [item.embedding for item in response.data]


def parse_json_response(text: str) -> dict:
    """Parse JSON from an LLM response, stripping markdown fences if present."""
    cleaned = text.strip()

    # Strip markdown code fences
    if cleaned.startswith("```"):
        lines = cleaned.split("\n")
        # Remove first line (```json or ```)
        lines = lines[1:]
        # Remove last line if it's ```
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()

    # Try direct parse
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Try extracting JSON object or array from surrounding text
    for start_char, end_char in [("{", "}"), ("[", "]")]:
        start = cleaned.find(start_char)
        end = cleaned.rfind(end_char)
        if start != -1 and end > start:
            try:
                return json.loads(cleaned[start : end + 1])
            except json.JSONDecodeError:
                continue

    raise json.JSONDecodeError(
        "Could not extract valid JSON from response", cleaned, 0
    )


def backup_if_exists(path: Path) -> Path | None:
    """If path exists, rename it to a timestamped backup before overwriting.

    Example: similarity_matrix.json → similarity_matrix_20260222_143022.json
    Returns the backup path if a backup was made, else None.
    """
    path = Path(path)
    if not path.exists():
        return None
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    stem = path.stem
    suffix = path.suffix
    backup = path.with_name(f"{stem}_{ts}{suffix}")
    path.rename(backup)
    return backup


def _call_with_timeout(fn, timeout: float):
    """Run fn in a thread with a timeout. Raises TimeoutError if exceeded."""
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(fn)
        return future.result(timeout=timeout)


def _retry(fn, max_retries: int = 3, base_delay: float = 60.0, timeout: float = 300.0):
    """Retry a function with exponential backoff on rate limit or timeout errors.

    timeout: max seconds per attempt (default 5 minutes).
    base_delay: 60s so the first retry waits 1 minute — long enough for
    most providers' rolling token windows to partially replenish.
    """
    for attempt in range(max_retries):
        try:
            return _call_with_timeout(fn, timeout)
        except (concurrent.futures.TimeoutError, TimeoutError) as e:
            if attempt == max_retries - 1:
                raise TimeoutError(f"API call timed out after {timeout}s on all {max_retries} attempts")
            print(f"API call timed out after {timeout:.0f}s, retrying (attempt {attempt + 1}/{max_retries})...")
            time.sleep(5)
        except Exception as e:
            error_name = type(e).__name__
            if "RateLimit" in error_name or "rate_limit" in str(e).lower():
                if attempt == max_retries - 1:
                    raise
                delay = base_delay * (2**attempt)
                print(f"Rate limited, waiting {delay:.0f}s (attempt {attempt + 1}/{max_retries})...")
                time.sleep(delay)
            else:
                raise
