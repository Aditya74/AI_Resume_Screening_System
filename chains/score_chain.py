from langchain_groq import ChatGroq
from prompts.score import score_prompt

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)
score_chain = score_prompt | llm