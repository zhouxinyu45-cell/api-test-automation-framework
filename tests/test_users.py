from utils.api_client import get

def test_get_users():

    response = get("/users")

    assert response.status_code == 200