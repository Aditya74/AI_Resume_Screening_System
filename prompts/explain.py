from langchain_core.prompts import PromptTemplate

explain_prompt = PromptTemplate.from_template("""
Explain the score clearly.

Return ONLY JSON:
{{
  "strengths": [],
  "weaknesses": [],
  "reason": ""
}}

Score:
{score}

Match Data:
{match_data}
""")