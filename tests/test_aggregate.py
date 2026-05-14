from app.tools.aggregate import aggregate_users
from app.tools.insert import insert_user

def test_aggregate_users():
    insert_user(name="Agg 1", age=20, email="agg1@example.com")
    insert_user(name="Agg 2", age=40, email="agg2@example.com")
    
    result = aggregate_users()
    assert result["error"] is False
    assert result["total_users"] == 2
    assert result["average_age"] == 30.0
    assert result["min_age"] == 20
    assert result["max_age"] == 40
