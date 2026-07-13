from abc import ABC, abstractmethod

from app.schemas import TranscriptionResponse


class Transcriber(ABC):
    name: str

    @abstractmethod
    def transcribe(self, audio: bytes, filename: str, language: str) -> TranscriptionResponse:
        """Convert one audio file to text."""
