from langchain_core.tools import tool

#cSpell:ignore rossum,dictonary
Local_Knowledge_Base = {
    "capital of india" : "capital of india is new delhi.",
    "python creator" : "python was created by guido van rossum.",
    "ai definition" : "artificial intelligence is the simulation of human intelligence processes by machines, especially computer systems."
}

@tool
def search_in_dictonary(user_query: str) -> str:
    """
    Searches for the answer in the local knowledge base dictonary.
    Args:
        user_query (str): The user's query.
    Returns:
        str: The answer from the dictonary or "No answer found in dictionary" if not present.
    """
    return Local_Knowledge_Base.get(user_query.lower().strip(), "No answer found in dictionary.")

tools = [search_in_dictonary]