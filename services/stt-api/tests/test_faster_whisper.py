from types import SimpleNamespace

from app.transcribers.faster_whisper import FasterWhisperTranscriber


class FakeModel:
    def __init__(self, model_name: str, *, device: str, compute_type: str) -> None:
        assert model_name == "small"
        assert device == "cpu"
        assert compute_type == "int8"

    def transcribe(self, path: str, **options: object):
        with open(path, "rb") as audio_file:
            assert audio_file.read() == b"RIFF-test"
        assert options == {
            "language": "ru",
            "task": "transcribe",
            "beam_size": 5,
            "vad_filter": True,
        }
        segments = iter(
            [
                SimpleNamespace(start=0.0, end=1.25, text=" Привет "),
                SimpleNamespace(start=1.25, end=2.0, text="мир"),
            ]
        )
        return segments, SimpleNamespace(language="ru", duration=2.0)


def test_faster_whisper_adapter_contract() -> None:
    transcriber = FasterWhisperTranscriber(
        model_name="small",
        device="cpu",
        compute_type="int8",
        model_factory=FakeModel,
    )

    result = transcriber.transcribe(b"RIFF-test", "sample.wav", "ru")

    assert result.text == "Привет мир"
    assert result.language == "ru"
    assert result.duration_seconds == 2.0
    assert result.engine == "faster-whisper"
    assert len(result.segments) == 2
