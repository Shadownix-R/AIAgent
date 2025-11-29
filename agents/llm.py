#cSpell:ignore groq,dotenv,dictonary
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

from agents.tools import tools
from agents.prompt import system_prompt

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("groq_api_key")
)

llm_with_tools = llm.bind_tools(tools)

class State(TypedDict):
    messages: Annotated[list, add_messages]
    tool_call: dict | None
    tool_result: str | None

def chatbot_llm(state: State):
    if not state.get("messages"):
        return {"messages": [], "tool_call": None, "tool_result": None}
    
    messages_for_llm = [
        {"role": "system", "content": system_prompt},
        *state["messages"]
    ]
    
    output = llm_with_tools.invoke(messages_for_llm)
    
    tool_call = None
    tool_result = None
    
    for msg in state["messages"]:
        try:
            if msg.name == "search_in_dictonary":
                tool_result = msg.content
                break
        except:
            pass
    
    try:
        if output.tool_calls:
            tc = output.tool_calls[0]
            tool_call = {"name": tc["name"], "args": tc["args"]}
    except:
        pass
        
    return {
        "messages": [output],
        "tool_call": tool_call,
        "tool_result": tool_result
    }
