from langchain_core.prompts import PromptTemplate

score_prompt = PromptTemplate.from_template("""
Generate a score (0-100).

Return ONLY JSON:
{{
  "score": 0
}}

Match Data:
{match_data}
""")