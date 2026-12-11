from typing import Literal, Optional

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

load_dotenv()


class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.7,
)


def chatbot(state: State):
    print("chatbot node")
    response = llm.invoke(state["user_query"])
    return {"llm_output": response.content}


def eval_response(state: State) -> Literal["chatbot_retry", "endnode"]:
    print("eval_response conditional edge")
    eval_prompt = (
        f"User query: {state['user_query']}\n"
        f"Assistant answer: {state['llm_output']}\n\n"
        "Is the answer accurate and helpful? Reply with only YES or NO."
    )
    verdict = llm.invoke(eval_prompt).content.strip().upper()
    if verdict.startswith("YES"):
        return "endnode"
    return "chatbot_retry"


def chatbot_retry(state: State):
    print("chatbot_retry node")
    retry_prompt = (
        f"The previous answer was not good enough.\n"
        f"User query: {state['user_query']}\n"
        f"Previous answer: {state['llm_output']}\n\n"
        "Please provide a clearer, more accurate answer."
    )
    response = llm.invoke(retry_prompt)
    return {"llm_output": response.content, "is_good": True}


def endnode(state: State):
    print("endnode")
    return {"is_good": True}


graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_retry", chatbot_retry)
graph_builder.add_node("endnode", endnode)

# START -> chatbot --(eval_response)--> endnode -> END
#                  \--(if not good)---> chatbot_retry -> endnode -> END
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges(
    "chatbot",
    eval_response,
    {
        "endnode": "endnode",
        "chatbot_retry": "chatbot_retry",
    },
)
graph_builder.add_edge("chatbot_retry", "endnode")
graph_builder.add_edge("endnode", END)

graph = graph_builder.compile()

if __name__ == "__main__":
    updated_state = graph.invoke({"user_query": "Hey, what is 2 + 2?"})
    print("updated_state:", updated_state)
