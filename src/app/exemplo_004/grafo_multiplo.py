import operator
from dataclasses import dataclass
from typing import Annotated, Literal, TypedDict
from urllib import response

import rich
from langgraph.graph import END, START, StateGraph


# definir estado
@dataclass
class State(TypedDict):
    nodes_path: Annotated[list[str], operator.add]
    current_number: int


# definir node a
def node_a(state: State) -> State:
    output_state: State = State(
        nodes_path=["A"], current_number=state["current_number"]
    )
    rich.print("node_a", f"{state}", f"{output_state}")
    return output_state


# definir node b
def node_b(state: State) -> State:
    output_state: State = State(
        nodes_path=["B"], current_number=state["current_number"]
    )
    rich.print("node_b", f"{state}", f"{output_state}")
    return output_state


# definir node c
def node_c(state: State) -> State:
    output_state: State = State(
        nodes_path=["C"], current_number=state["current_number"]
    )
    rich.print("node_c", f"{state}", f"{output_state}")
    return output_state


# condicional
def condition_graph(state: State) -> Literal["node_b", "node_c"]:
    limit_current_number: int = 50
    if state["current_number"] > limit_current_number:
        return "node_c"
    return "node_b"


# builder do grafo (onde agrupa todas as informacoes do grafo.)
builder = StateGraph(State)

# adicionar os nodes no builder.
builder.add_node("node_a", node_a)
builder.add_node("node_b", node_b)
builder.add_node("node_c", node_c)

# adicionar os edges no builder ordenando o fluxo.
builder.add_edge(START, "node_a")
builder.add_conditional_edges("node_a", condition_graph, ["node_b", "node_c"])
builder.add_edge("node_b", END)
builder.add_edge("node_c", END)

# compilar o grafo
graph = builder.compile()


# instanciar estado inicial
my_state = State(nodes_path=[], current_number=51)
response = graph.invoke(my_state)
rich.print(f"{response=}")
