from langchain_groq import ChatGroq
from prompts.extract import extract_prompt
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)
extract_chain = extract_prompt | llm