from app.config import Settings
from app.transcribers.base import Transcriber
from app.transcribers.faster_whisper import FasterWhisperTranscriber
from app.transcribers.mock import MockTranscriber


def build_transcriber(settings: Settings) -> Transcriber:
    if settings.transcriber_engine == "mock":
        return MockTranscriber()
    if settings.transcriber_engine == "faster-whisper":
        return FasterWhisperTranscriber(
            model_name=settings.model_name,
            device=settings.model_device,
            compute_type=settings.model_compute_type,
            beam_size=settings.model_beam_size,
            vad_filter=settings.model_vad_filter,
        )
    raise ValueError(f"Неизвестный движок распознавания: {settings.transcriber_engine}")
