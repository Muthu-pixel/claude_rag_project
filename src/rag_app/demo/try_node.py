from rag_app.agent.graph import agent_node, tool_node
from rag_app.schemas.session import Session

state = {
    "history": ["Customer: I want to return my earbuds"],
    "session": Session(),
    "next": None,
    "steps": 0,
}
print("11111",agent_node(state))

state = {
    "history": ["Customer: I want to return my earbuds"],
    "session": Session(),
    "next": None,
    "steps": 5,
}
print("22222",agent_node(state))


state = {
    "history": ["Customer: I want to return my earbuds","Customer: aarav.sharma@example.com, ORD1001", "Tool verify_customer returned: [true, \"Verified.\"]"],
    "session": Session(),
    "next": None,
    "steps": 0,
}
print("33333",agent_node(state))
print("---------------------------------")


state = {
"history": ["Customer: aarav.sharma@example.com, ORD1001. Where is my order?"],
"session": Session(),
"next": None,
"steps": 0,
}
for turn in range(5):
    print("###########################")
    state.update(agent_node(state))
    print("\n next state::",turn, state["next"])
    if state["next"].action == "reply":
        break
    state.update(tool_node(state))
    print("\nhistory::",state["history"][-1])
    print("\nsession::","session:", state["session"])