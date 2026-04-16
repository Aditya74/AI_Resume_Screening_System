from langchain_groq import ChatGroq
from prompts.match import match_prompt

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)
match_chain = match_prompt | llm