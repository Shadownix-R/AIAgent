#cSpell:ignore dotenv,Agentic,dictonary
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
load_dotenv()

from graph import graph

app = FastAPI(title="Agentic AI — Simple Q/A Helper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    message: str
    thread_id: str | None = None


@app.get("/")
def root():
    return {"message": "Agentic AI — Simple Q/A Helper"}


@app.post("/chat")
def chat(request: MessageRequest):
    
    config = {"configurable": {}}
    if request.thread_id:
        config["configurable"]["thread_id"] = request.thread_id
        
    response = graph.invoke({"messages": request.message}, config=config)
    
    final_messages = response.get("messages", [])
    final = final_messages[-1] if final_messages else None
    final_answer = final.content if final else str(final)
    
    tool_called = None
    tool_args = None
    tool_result = None
    
    for msg in final_messages:
        try:
            if msg.tool_calls:
                tc = msg.tool_calls[0]
                tool_called = tc["name"]
                tool_args = tc["args"]
        except:
            pass
        
        try:
            if msg.name == "search_in_dictonary":
                tool_result = msg.content
        except:
            pass
    
    return {
        "tool_called": tool_called,
        "tool_args": tool_args,
        "tool_result": tool_result,
        "final_answer": final_answer
    }



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
