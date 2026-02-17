from fastapi import FastAPI
from schemas import DecisionInput, DecisionOutput, OptionEvaluation
from planner import extract_options, generate_criteria
from evaluator import evaluate_option
from scoring_engine import calculate_weighted_score, determine_confidence
from logger import log_step

app = FastAPI()

@app.post("/analyze", response_model=DecisionOutput)
def analyze_decision(data: DecisionInput):

    problem = data.problem

    log_step("INPUT", problem)

    # ----------------------------
    # STEP 1: PLANNING
    # ----------------------------

    options = extract_options(problem)
    criteria = generate_criteria()

    log_step("PLANNING - OPTIONS", str(options))
    log_step("PLANNING - CRITERIA", str(criteria))

    if len(options) < 2:
        raise ValueError("Could not detect two options.")

    # ----------------------------
    # STEP 2: EVALUATION
    # ----------------------------

    evaluated_options = []

    for option in options:
        evaluation = evaluate_option(option, criteria, problem)

        pros = evaluation["pros"]
        cons = evaluation["cons"]
        scores = evaluation["scores"]

        # ----------------------------
        # STEP 3: DETERMINISTIC SCORING
        # ----------------------------

        total_score = calculate_weighted_score(criteria, scores)

        log_step(f"SCORING - {option}", f"Scores: {scores}, Total: {total_score}")

        evaluated_options.append({
            "name": option,
            "pros": pros,
            "cons": cons,
            "score": total_score,
            "raw_scores": scores
        })

    # ----------------------------
    # STEP 4: DECISION SELECTION
    # ----------------------------

    sorted_options = sorted(evaluated_options, key=lambda x: x["score"], reverse=True)

    best = sorted_options[0]
    second = sorted_options[1]

    confidence = determine_confidence(best["score"], second["score"])

    log_step("FINAL DECISION", f"Selected: {best['name']} with score {best['score']}")

    # ----------------------------
    # STEP 5: JUSTIFICATION
    # ----------------------------

    justification_text = (
    f"{best['name']} achieved the highest weighted score "
    f"({best['score']}) compared to {second['name']} "
    f"({second['score']}). "
    f"This indicates stronger alignment with the weighted decision criteria "
    f"such as performance and scalability."
)


    # ----------------------------
    # FORMAT OUTPUT
    # ----------------------------

    final_options = []

    for opt in sorted_options:
        final_options.append(
            OptionEvaluation(
                name=opt["name"],
                pros=opt["pros"],
                cons=opt["cons"],
                score=opt["score"],
                justification=justification_text if opt["name"] == best["name"] else
                f"{opt['name']} scored lower in weighted evaluation."
            )
        )

    return DecisionOutput(
        decision_problem=problem,
        evaluation_criteria=[c["name"] for c in criteria],
        options=final_options,
        final_recommendation=best["name"],
        confidence_level=confidence
    )
