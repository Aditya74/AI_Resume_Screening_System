from langchain_core.prompts import PromptTemplate

match_prompt = PromptTemplate.from_template("""
Compare resume data with job description.

Return ONLY JSON:
{{
  "matched_skills": [],
  "missing_skills": [],
  "match_percentage": 0
}}

Job Description:
{jd}

Resume Data:
{resume_data}
""")