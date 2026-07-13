import os
import tempfile
from collections.abc import Callable
from typing import Any

from app.schemas import Segment, TranscriptionResponse
from app.transcribers.base import Transcriber


class FasterWhisperTranscriber(Transcriber):
    name = "faster-whisper"

    def __init__(
        self,
        model_name: str,
        device: str,
        compute_type: str,
        beam_size: int = 5,
        vad_filter: bool = True,
        model_factory: Callable[..., Any] | None = None,
    ) -> None:
        if model_factory is None:
            try:
                from faster_whisper import WhisperModel
            except ImportError as exc:
                raise RuntimeError(
                    "Установите поддержку модели: pip install -e '.[faster-whisper]'"
                ) from exc
            model_factory = WhisperModel

        self._model = model_factory(model_name, device=device, compute_type=compute_type)
        self._beam_size = beam_size
        self._vad_filter = vad_filter

    def transcribe(self, audio: bytes, filename: str, language: str) -> TranscriptionResponse:
        suffix = os.path.splitext(filename)[1]
        temporary_path = ""
        try:
            with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temporary_file:
                temporary_file.write(audio)
                temporary_path = temporary_file.name

            raw_segments, info = self._model.transcribe(
                temporary_path,
                language=language,
                task="transcribe",
                beam_size=self._beam_size,
                vad_filter=self._vad_filter,
            )
            segments = [
                Segment(start=item.start, end=item.end, text=item.text.strip())
                for item in raw_segments
            ]
            text = " ".join(segment.text for segment in segments).strip()
            detected_language = getattr(info, "language", None) or language
            duration = getattr(info, "duration", None)

            return TranscriptionResponse(
                text=text,
                language=detected_language,
                duration_seconds=duration,
                engine=self.name,
                segments=segments,
            )
        finally:
            if temporary_path:
                os.unlink(temporary_path)
