import os
from dotenv import load_dotenv

load_dotenv()

from chains.extract_chain import extract_chain
from chains.match_chain import match_chain
from chains.score_chain import score_chain
from chains.explain_chain import explain_chain
from utils.parser import parse_output


def run_pipeline(resume, jd, tag):
    print(f"\nRunning for: {tag}")

    # STEP 1: Extract
    extracted = extract_chain.invoke({"resume": resume})
    extracted_json = parse_output(extracted)
    print("\nExtracted:", extracted_json)

    # STEP 2: Match
    matched = match_chain.invoke({
        "jd": jd,
        "resume_data": extracted_json
    })
    matched_json = parse_output(matched)
    print("\nMatched:", matched_json)

    # STEP 3: Score
    score = score_chain.invoke({
        "match_data": matched_json
    })
    score_json = parse_output(score)
    print("\nScore:", score_json)

    # STEP 4: Explain
    explanation = explain_chain.invoke({
        "score": score_json,
        "match_data": matched_json
    })
    explanation_json = parse_output(explanation)
    print("\nExplanation:", explanation_json)

    return {
        "extracted": extracted_json,
        "matched": matched_json,
        "score": score_json,
        "explanation": explanation_json
    }


if __name__ == "__main__":

    job_description = """
    Looking for Data Scientist with:
    - Python
    - Machine Learning
    - Deep Learning
    - NLP
    - SQL
    """

    strong_resume = """
    4 years experience in Python, Machine Learning, Deep Learning.
    Worked on NLP and SQL projects.
    Tools: TensorFlow, Scikit-learn
    """

    average_resume = """
    2 years experience in Python and Machine Learning.
    Basic SQL knowledge.
    """

    weak_resume = """
    Knowledge of MS Excel and communication skills.
    """

    run_pipeline(strong_resume, job_description, "Strong Candidate")
    run_pipeline(average_resume, job_description, "Average Candidate")
    run_pipeline(weak_resume, job_description, "Weak Candidate")