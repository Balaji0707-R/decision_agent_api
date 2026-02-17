import re
from logger import log_step


def extract_options(problem: str):
    """
    Extract two technical options from decision question.

    Supports patterns like:
    - Should we use FastAPI or Django for scalable AI backend?
    - Should we choose MySQL or PostgreSQL?
    - Should we self-host LLM or use OpenAI API?
    """

    log_step("PLANNING - RAW PROBLEM", problem)

    problem_lower = problem.lower()

    # Pattern 1: "use X or Y for"
    match = re.search(r"use (.+?) or (.+?) for", problem_lower)
    if match:
        option1 = match.group(1).strip()
        option2 = match.group(2).strip()
        options = [option1.title(), option2.title()]
        log_step("PLANNING - EXTRACTED OPTIONS", str(options))
        return options

    # Pattern 2: "choose X or Y"
    match = re.search(r"choose (.+?) or (.+?)(\?|$)", problem_lower)
    if match:
        option1 = match.group(1).strip()
        option2 = match.group(2).strip()
        options = [option1.title(), option2.title()]
        log_step("PLANNING - EXTRACTED OPTIONS", str(options))
        return options

    # Pattern 3: generic split fallback
    if " or " in problem_lower:
        parts = problem.split(" or ")
        option1 = parts[0].split()[-1].strip()
        option2 = parts[1].replace("?", "").strip()
        options = [option1.title(), option2.title()]
        log_step("PLANNING - EXTRACTED OPTIONS (Fallback)", str(options))
        return options

    log_step("PLANNING ERROR", "Could not extract two options.")
    return []


def generate_criteria():
    """
    Deterministic evaluation criteria with fixed weights.
    Weights must sum to 1.0
    """

    criteria = [
        {"name": "performance", "weight": 0.25},
        {"name": "scalability", "weight": 0.25},
        {"name": "development_speed", "weight": 0.15},
        {"name": "ecosystem", "weight": 0.15},
        {"name": "operational_complexity", "weight": 0.10},
        {"name": "community_support", "weight": 0.10}
    ]

    log_step("PLANNING - GENERATED CRITERIA", str(criteria))

    return criteria
