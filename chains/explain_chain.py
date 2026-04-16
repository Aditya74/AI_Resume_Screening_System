from langchain_groq import ChatGroq
from prompts.explain import explain_prompt

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

explain_chain = explain_prompt | llm
