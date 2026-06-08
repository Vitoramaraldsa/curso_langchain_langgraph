from typing import TypedDict

from langgraph.graph import START, StateGraph


class AgentState(TypedDict):
    pass


def call_llm(state: AgentState) -> AgentState:
    return state


builder = StateGraph(
    AgentState,
    context_schema=None,
    input_schema=AgentState,
    output_schema=AgentState,
)

builder.add_node("call_llm", call_llm)
builder.add_edge(START, "call_llm")
