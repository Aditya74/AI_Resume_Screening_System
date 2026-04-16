from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import PromptTemplate

extract_prompt = PromptTemplate.from_template("""
Extract structured data from the resume.

Return ONLY JSON:
{{
  "skills": [],
  "tools": [],
  "experience": ""
}}

Rules:
- Do NOT assume anything
- Extract only from given text

Resume:
{resume}
""")