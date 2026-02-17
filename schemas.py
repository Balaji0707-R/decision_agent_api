from pydantic import BaseModel
from typing import List

class DecisionInput(BaseModel):
    problem: str

class OptionEvaluation(BaseModel):
    name: str
    pros: List[str]
    cons: List[str]
    score: float
    justification: str

class DecisionOutput(BaseModel):
    decision_problem: str
    evaluation_criteria: List[str]
    options: List[OptionEvaluation]
    final_recommendation: str
    confidence_level: str
