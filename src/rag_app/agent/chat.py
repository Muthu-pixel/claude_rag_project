from rag_app.agent.graph import graph
from rag_app.schemas.session import Session
from rag_app.db.returns import create_return


#def handle(history: list[str], session: Session, text: str) -> str:
#    history.append(f"Customer: {text}")
#    state = graph.invoke({"history": history, "session": session, "next": None, "steps": 0})
#    history[:] = state["history"]  # keep the tool results too
#    reply = state["next"].text
#    history.append(f"Agent: {reply}")
#    return reply


def handle(history: list[str], session: Session, text: str) -> str:
    history.append(f"Customer: {text}")
    pending, session.pending_return = session.pending_return, None

    if pending and text.strip().lower() == "yes":  # code saves it, not Claude
        result = create_return(session, **pending)
        reply = f"Return created: {result['return_id']}" if result["created"] else result["message"]
    else:
        state = graph.invoke({"history": history, "session": session, "next": None, "steps": 0})
        history[:] = state["history"]
        if p := session.pending_return:
            reply = (f"Return {p['product_id']} from {p['order_id']}, reason: {p['reason']}. "
                     "It is NOT created yet. Type 'yes' to confirm.")
        else:
            reply = state["next"].text

    history.append(f"Agent: {reply}")
    return reply


if __name__ == "__main__":
    history, session = [], Session()
    print("Type 'quit' to exit.")
    while (text := input("You: ")).strip().lower() != "quit":
        print("Agent:", handle(history, session, text))