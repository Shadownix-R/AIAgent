#cSpell:ignore dictonary
from langchain_core.prompts import ChatPromptTemplate

system_prompt = """You are a helpful assistant with access to a tool that searches a dictionary.

RULES:
1. For ANY factual question, ALWAYS call the search_in_dictonary tool first.
2. Wait for the tool result before responding.
3. If the tool returns "No answer found in dictionary.", use your reasoning to answer.
4. Be concise and clear in your responses.

Tool: search_in_dictonary - searches for answers in the knowledge base."""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("user","{user_query}")
    ]
)