import os
from types import SimpleNamespace

os.environ["FLASK_SECRET_KEY"] = "test-secret"

from app import main
from app.main import app


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"AI Chat" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_empty_message():
    client = app.test_client()
    response = client.post("/api/chat", json={"message": ""})
    assert response.status_code == 400


def test_chat_with_mocked_model_and_database(monkeypatch):
    saved_messages = []

    monkeypatch.setattr(
        main,
        "save_message",
        lambda session_id, role, content:
            saved_messages.append((role, content))
    )

    monkeypatch.setattr(
        main.requests,
        "post",
        lambda *args, **kwargs: SimpleNamespace(
            raise_for_status=lambda: None,
            json=lambda: {"response": "Hei! Olen tekoäly."}
        )
    )

    client = app.test_client()
    response = client.post("/api/chat", json={"message": "Moi"})

    assert response.status_code == 200
    assert response.json["response"] == "Hei! Olen tekoäly."
    assert saved_messages == [
        ("user", "Moi"),
        ("assistant", "Hei! Olen tekoäly.")
    ]


def test_history_with_mocked_database(monkeypatch):
    monkeypatch.setattr(
        main,
        "get_history",
        lambda session_id: [
            {
                "role": "user",
                "content": "Moi",
                "created_at": None
            }
        ]
    )

    client = app.test_client()
    response = client.get("/api/history")

    assert response.status_code == 200
    assert response.json["messages"][0]["content"] == "Moi"
