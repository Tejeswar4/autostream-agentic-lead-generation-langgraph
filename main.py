from agent_graph import build_graph

graph = build_graph()

print("LangGraph AutoStream Agent Running (type exit to stop)")

# persistent memory state
state = {
    "user_input": "",
    "intent": "",
    "name": "",
    "email": "",
    "platform": "",
    "collecting": False
}

while True:

    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

    state["user_input"] = user_input

    state = graph.invoke(state)