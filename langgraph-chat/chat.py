from urllib3 import response
import os
from typing import Annotated

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.7,
    max_tokens=None,
    timeout=None,
    max_retries=2
)

# state passed to the agent
class State(TypedDict):
    #
    messages: Annotated[list,add_messages]

def chatbot(state: State):
    response=llm.invoke(state.get("messages"))
    return {"messages": [response]}

# fn to build graph
graphbuilder = StateGraph(State)

graphbuilder.add_node("chatbot", chatbot)

# start->chatbot->end
graphbuilder.add_edge(START,"chatbot")
graphbuilder.add_edge("chatbot",END)

graph = graphbuilder.compile()

updated_state = graph.invoke(State({"messages": ["hi, my name is harshil sharma"]}))
print("updated state", updated_state)

