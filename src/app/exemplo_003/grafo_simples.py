from typing import Annotated, TypedDict
from urllib import response

from langgraph.graph import StateGraph


def reducer(a: list[str], b: list[str]):
    return a + b


# definir estado
class State(TypedDict):
    nodes_path: Annotated[list[str], reducer]


# definir node a
def node_a(state: State):
    nodes_path = state["nodes_path"]
    output_state: State = {"nodes_path": ["A"]}
    print("node_a", f"{state}", f"{output_state}")
    return output_state


# definir node b
def node_b(state: State):
    output_state: State = {"nodes_path": ["B"]}
    print("node_b", f"{state}", f"{output_state}")
    return output_state


# builder do grafo (onde agrupa todas as informacoes do grafo.)
builder = StateGraph(State)

# adicionar os nodes no builder.
builder.add_node("node_a", node_a)
builder.add_node("node_b", node_b)

# adicionar os edges no builder ordenando o fluxo.
builder.add_edge("__start__", "node_a")
builder.add_edge("node_a", "node_b")
builder.add_edge("node_b", "__end__")


graph = builder.compile()

response = graph.invoke({"nodes_path": []})

print(response)
