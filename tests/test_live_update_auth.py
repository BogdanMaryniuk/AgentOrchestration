from fastapi.testclient import TestClient

from src.api.server import create_app


def test_live_update_websocket_token_requires_bearer_auth():
    client = TestClient(create_app())

    response = client.post("/api/v2/live/ws-token")

    assert response.status_code == 401
    assert response.text == "Unauthorized"


def test_live_update_websocket_token_minted_for_authenticated_request():
    client = TestClient(create_app())

    response = client.post(
        "/api/v2/live/ws-token",
        headers={"Authorization": "Bearer existing-api-token"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["token_type"] == "websocket-live-update"
    assert isinstance(payload["token"], str)
    assert len(payload["token"]) >= 32
    assert isinstance(payload["expires_at"], int)
