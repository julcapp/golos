from fastapi.testclient import TestClient

from app.main import create_app


client = TestClient(create_app())


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "engine": "mock"}


def test_transcription_contract() -> None:
    response = client.post(
        "/v1/transcriptions",
        files={"file": ("sample.wav", b"RIFF-test", "audio/wav")},
        data={"language": "ru"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["language"] == "ru"
    assert payload["engine"] == "mock"
    assert payload["text"] == "Тестовое распознавание файла sample.wav"
    assert payload["segments"] == []


def test_rejects_unsupported_extension() -> None:
    response = client.post(
        "/v1/transcriptions",
        files={"file": ("notes.txt", b"not audio", "text/plain")},
    )

    assert response.status_code == 415


def test_rejects_empty_audio() -> None:
    response = client.post(
        "/v1/transcriptions",
        files={"file": ("empty.wav", b"", "audio/wav")},
    )

    assert response.status_code == 400
