
"""
Generative AI PR-1
Gemini Prompt Lab Utility File
"""

import os
import time
import json
import re
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


# -------------------- 1. Load API Settings --------------------

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


def get_secret(name, default=None):
    """Get value from Streamlit Secrets or local environment."""

    try:
        value = st.secrets.get(name)
        if value:
            return str(value)
    except Exception:
        pass

    return os.getenv(name, default)


API_KEY = get_secret("GEMINI_API_KEY")
MODEL_ID = get_secret(
    "MODEL_ID",
    "gemini-3.5-flash-lite"
)

client = genai.Client(api_key=API_KEY) if API_KEY else None


def get_settings():
    return API_KEY, MODEL_ID


# -------------------- 2. Build Prompt --------------------

def build_prompt(text, technique="Zero-shot"):

    text = str(text).strip()

    if technique == "Zero-shot":

        prompt = f"""
You are an airline sentiment analysis expert.

Classify the following tweet into:
Positive, Negative, or Neutral.

Tweet: {text}

Return the sentiment and a short explanation.
"""

    elif technique == "One-shot":

        prompt = f"""
You are an airline sentiment classifier.

Example:
Tweet: The flight service was excellent.
Sentiment: Positive

Now classify this tweet:

Tweet: {text}

Return Positive, Negative, or Neutral.
Give a short explanation.
"""

    elif technique == "Few-shot (6)":

        prompt = f"""
You are an airline sentiment classifier.

Examples:

1. Great flight and excellent service. - Positive
2. My flight was cancelled. - Negative
3. My flight is at 8 PM. - Neutral
4. Friendly and helpful staff. - Positive
5. Worst airline experience ever. - Negative
6. I booked my ticket yesterday. - Neutral

Classify this tweet:

Tweet: {text}

Return Positive, Negative, or Neutral
with a short explanation.
"""

    elif technique == "Role + JSON":

        prompt = f"""
You are an expert airline sentiment analyst.

Analyse this tweet:

{text}

Return only valid JSON:

{{
    "sentiment": "Positive, Negative, or Neutral",
    "reason": "Short explanation"
}}
"""

    elif technique == "Chain-of-thought":

        prompt = f"""
You are a professional airline sentiment analyst.

Carefully analyse the meaning and tone of this tweet.
Consider the emotions expressed in the text.
Do not reveal private reasoning.

Tweet: {text}

Return only:
Sentiment: Positive, Negative, or Neutral
Reason: Short explanation
"""

    else:
        prompt = f"""
Classify this airline tweet as Positive,
Negative, or Neutral.

Tweet: {text}

Give a short explanation.
"""

    return prompt


# -------------------- 3. Generate Gemini Response --------------------

def generate_text(
    prompt,
    temperature=0.2,
    top_p=0.9,
    top_k=None,
    max_output_tokens=256
):

    if not API_KEY or client is None:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. "
            "Add it to your local .env file "
            "or Streamlit Cloud Secrets."
        )

    if not str(prompt).strip():
        raise ValueError("Prompt cannot be empty.")

    config_args = {
        "temperature": float(temperature),
        "max_output_tokens": int(max_output_tokens)
    }

    if top_p is not None:
        config_args["top_p"] = float(top_p)

    if top_k is not None:
        config_args["top_k"] = int(top_k)

    start_time = time.perf_counter()

    try:

        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
            config=types.GenerateContentConfig(
                **config_args
            )
        )

        latency = round(
            time.perf_counter() - start_time, 3
        )

        usage = getattr(
            response, "usage_metadata", None
        )

        return {
            "text": response.text or "",

            "input_tokens": getattr(
                usage, "prompt_token_count", None
            ),

            "output_tokens": getattr(
                usage, "candidates_token_count", None
            ),

            "latency_sec": latency,

            "model_id": MODEL_ID
        }

    except Exception as e:

        raise RuntimeError(
            f"Gemini request failed: {e}"
        ) from e


# -------------------- 4. Extract Sentiment Label --------------------

def extract_label(text):

    text = str(text).strip()

    # Try JSON response first

    try:

        cleaned = (
            text.replace("```json", "")
            .replace("```", "")
            .strip()
        )

        data = json.loads(cleaned)

        if isinstance(data, dict):

            label = str(
                data.get("sentiment", "")
            ).strip().lower()

            if label in [
                "positive",
                "negative",
                "neutral"
            ]:
                return label.title()

    except (ValueError, TypeError):
        pass

    # Extract label from normal text

    match = re.search(
        r"\b(positive|negative|neutral)\b",
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).title()

    return "Unclear"
