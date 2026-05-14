from app.tools.insert import insert_user

def test_insert_user_success():
    result = insert_user(name="Test User", age=25, email="testuser@example.com")
    assert result["error"] is False
    assert result["user"]["name"] == "Test User"
    assert result["user"]["age"] == 25
    assert result["user"]["email"] == "testuser@example.com"

def test_insert_user_duplicate_email():
    insert_user(name="Test User 2", age=30, email="duplicate@example.com")
    result = insert_user(name="Test User 3", age=35, email="duplicate@example.com")
    assert result["error"] is True
    assert result["message"] == "Email already exists."

def test_insert_user_invalid_email():
    result = insert_user(name="Test User 4", age=40, email="not-an-email")
    assert result["error"] is True
