from app.schemas import TranscriptionResponse
from app.transcribers.base import Transcriber


class MockTranscriber(Transcriber):
    name = "mock"

    def transcribe(self, audio: bytes, filename: str, language: str) -> TranscriptionResponse:
        return TranscriptionResponse(
            text=f"Тестовое распознавание файла {filename}",
            language=language,
            engine=self.name,
        )
