from app.tools.search import search_users

def test_search_users_empty():
    result = search_users(name="NonExistent")
    assert result["error"] is False
    assert result["count"] == 0
    assert result["users"] == []

def test_search_users_validation_error():
    result = search_users(min_age=-5)
    assert result["error"] is True
    assert "validation" in result["message"].lower() or "ge" in result["message"].lower() or "0" in result["message"]
