from fastapi import FastAPI, File, Form, HTTPException, UploadFile, status
from starlette.concurrency import run_in_threadpool

from app.config import settings
from app.schemas import HealthResponse, TranscriptionResponse
from app.transcribers import Transcriber, build_transcriber

ALLOWED_EXTENSIONS = {".flac", ".m4a", ".mp3", ".ogg", ".opus", ".wav"}


def create_app(transcriber: Transcriber | None = None) -> FastAPI:
    active_transcriber = transcriber or build_transcriber(settings)
    app = FastAPI(title=settings.service_name, version="0.2.0")

    @app.get("/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(status="ok", engine=active_transcriber.name)

    @app.post("/v1/transcriptions", response_model=TranscriptionResponse)
    async def transcribe(
        file: UploadFile = File(...),
        language: str = Form(settings.default_language),
    ) -> TranscriptionResponse:
        filename = file.filename or "audio"
        suffix = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
        if suffix not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                detail="Поддерживаются WAV, MP3, OGG, OPUS, FLAC и M4A",
            )

        audio = await file.read(settings.max_upload_mb * 1024 * 1024 + 1)
        if not audio:
            raise HTTPException(status_code=400, detail="Аудиофайл пуст")
        if len(audio) > settings.max_upload_mb * 1024 * 1024:
            raise HTTPException(status_code=413, detail="Аудиофайл превышает допустимый размер")

        return await run_in_threadpool(active_transcriber.transcribe, audio, filename, language)

    return app


app = create_app()
