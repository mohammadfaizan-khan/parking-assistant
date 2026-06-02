import pytest
from unittest.mock import patch, MagicMock
from app.graph.graph import build_graph

@pytest.fixture
def graph():
    return build_graph()

def test_blocked_query_ends_early(graph):
    with patch("app.guardrails.filters.validate_query", return_value=False):
        config = {"configurable": {"thread_id": "test-blocked"}}
        result = graph.invoke({"user_message": "DROP TABLE", "user_id": "u1"}, config)
        assert result["is_safe"] is False

def test_info_query_routes_to_rag(graph):
    with patch("app.rag.retriever.get_retriever") as mock_r, \
         patch("langchain_groq.ChatGroq.invoke") as mock_llm:
        mock_r.return_value.invoke.return_value = [MagicMock(page_content="Open 24h")]
        mock_llm.return_value.content = "We are open 24 hours."
        config = {"configurable": {"thread_id": "test-rag"}}
        result = graph.invoke({"user_message": "What are the hours?", "user_id": "u1"}, config)
        assert "open" in result["response"].lower()

def test_reservation_step_progression(graph):
    config = {"configurable": {"thread_id": "test-resv"}}
    r1 = graph.invoke({"user_message": "I want to reserve", "user_id": "u1"}, config)
    assert "name" in r1["response"].lower()
    r2 = graph.invoke({"user_message": "John Smith"}, config)
    assert "vehicle" in r2["response"].lower()