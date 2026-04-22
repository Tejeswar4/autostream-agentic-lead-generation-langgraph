from langgraph.graph import StateGraph, END
from typing import TypedDict
from intent import detect_intent
from rag import retrieve_pricing
from tools import mock_lead_capture


class AgentState(TypedDict):
    user_input: str
    intent: str
    name: str
    email: str
    platform: str
    collecting: bool


def detect_intent_node(state):

    if state["collecting"]:
        return state

    state["intent"] = detect_intent(state["user_input"])
    return state


def greeting_node(state):

    print("Agent: Hello! How can I help you with AutoStream today?")
    return state


def pricing_node(state):

    print("Agent:", retrieve_pricing())
    return state


def lead_collection_node(state):

    if not state["collecting"]:
        state["collecting"] = True
        print("Agent: What is your name?")
        return state

    if not state["name"]:
        state["name"] = state["user_input"]
        print("Agent: Please provide your email.")
        return state

    if not state["email"]:
        state["email"] = state["user_input"]
        print("Agent: Which platform do you create content on?")
        return state

    if not state["platform"]:
        state["platform"] = state["user_input"]

        mock_lead_capture(
            state["name"],
            state["email"],
            state["platform"]
        )

        state["collecting"] = False

        return state

    return state


def route_intent(state):

    if state["collecting"]:
        return "lead"

    if state["intent"] == "greeting":
        return "greeting"

    if state["intent"] == "pricing":
        return "pricing"

    if state["intent"] == "high_intent":
        return "lead"

    return END


def build_graph():

    workflow = StateGraph(AgentState)

    workflow.add_node("intent", detect_intent_node)
    workflow.add_node("greeting", greeting_node)
    workflow.add_node("pricing", pricing_node)
    workflow.add_node("lead", lead_collection_node)

    workflow.set_entry_point("intent")

    workflow.add_conditional_edges(
        "intent",
        route_intent,
        {
            "greeting": "greeting",
            "pricing": "pricing",
            "lead": "lead",
            END: END
        }
    )

    workflow.add_edge("greeting", END)
    workflow.add_edge("pricing", END)
    workflow.add_edge("lead", END)

    return workflow.compile()