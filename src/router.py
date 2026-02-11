from tools import get_leave_balance
from rag_pipeline import retrieve_answer

def route_query(db, query):

    query_lower = query.lower()

    # Simple rule-based router (simulates MCP tool routing)
    if "remaining leave" in query_lower or "my balance" in query_lower:
        return get_leave_balance()

    # Default to RAG
    return retrieve_answer(db, query)
