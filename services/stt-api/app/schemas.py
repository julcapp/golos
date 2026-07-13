from pydantic import BaseModel, Field


class Segment(BaseModel):
    start: float
    end: float
    text: str


class TranscriptionResponse(BaseModel):
    text: str
    language: str
    duration_seconds: float | None = None
    engine: str
    segments: list[Segment] = Field(default_factory=list)


class HealthResponse(BaseModel):
    status: str
    engine: str
