#cSpell:ignore checkpointer
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

from agents.llm import State, chatbot_llm
from agents.tools import tools

def create_graph():
    
    memory = MemorySaver()
    graph_builder = StateGraph(State)
    
    graph_builder.add_node("chatbot", chatbot_llm)
    graph_builder.add_node("tool_node", ToolNode(tools))
    
    graph_builder.add_edge(START, "chatbot")
    
    graph_builder.add_conditional_edges(
        "chatbot",
        tools_condition,
        {
            "tools": "tool_node",
            "__end__": END
        }
    )
    
    graph_builder.add_edge("tool_node", "chatbot")
    
    return graph_builder.compile(checkpointer=memory)

graph = create_graph()
