import pytest

from API_pages_DELETE.API_users import LoginApiPage



@pytest.mark.api
def test_checkbox_login_success():
    login_api = LoginApiPage()
    response = login_api.login("test_otogjxzmq", "test_otogjxzmq")

    assert response.status_code == 200
    print(response.json())  # подивитися на токен або повідомлення


