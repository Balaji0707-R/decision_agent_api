import json
import re
from ollama_client import query_mistral
from logger import log_step


def evaluate_option(option_name: str, criteria: list, problem: str):

    criteria_names = [c["name"] for c in criteria]

    prompt = f"""
You are evaluating a technical decision.

Decision Problem:
{problem}

Option:
{option_name}

Evaluation Criteria:
{criteria_names}

Return ONLY valid JSON in this format:

{{
  "pros": ["point1", "point2"],
  "cons": ["point1", "point2"],
  "scores": {{
    "performance": 0,
    "scalability": 0,
    "development_speed": 0,
    "ecosystem": 0,
    "operational_complexity": 0,
    "community_support": 0
  }}
}}

Rules:
- Scores must be integers between 1 and 10.
- No explanation.
- No text outside JSON.
"""

    raw_response = query_mistral(prompt)

    log_step(f"EVALUATION RAW OUTPUT - {option_name}", raw_response)

    try:
        # Extract JSON block safely
        json_match = re.search(r"\{.*\}", raw_response, re.DOTALL)

        if not json_match:
            raise ValueError("No JSON object found")

        json_str = json_match.group()

        # Fix common LLM issue (single quotes)
        json_str = json_str.replace("'", '"')

        parsed = json.loads(json_str)

        # Validate structure
        if "pros" not in parsed or "cons" not in parsed or "scores" not in parsed:
            raise ValueError("Invalid JSON structure")

        return parsed

    except Exception as e:
        log_step(f"JSON PARSE ERROR - {option_name}", raw_response)

        # SAFE FALLBACK (prevents crash)
        fallback_scores = {c["name"]: 5 for c in criteria}

        return {
            "pros": ["Evaluation fallback used"],
            "cons": ["Model returned invalid JSON"],
            "scores": fallback_scores
        }
