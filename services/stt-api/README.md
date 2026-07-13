# Golos STT API

Минимальный HTTP API будущего сервиса распознавания русской речи.

## Локальный запуск

```bash
cd services/stt-api
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
uvicorn app.main:app --reload
```

После запуска:

- API: <http://127.0.0.1:8000>
- документация Swagger: <http://127.0.0.1:8000/docs>
- проверка состояния: <http://127.0.0.1:8000/health>

По умолчанию используется движок `mock`, чтобы API запускался без загрузки модели.

## Реальное распознавание на CPU

Установите поддержку `faster-whisper`:

```powershell
python -m pip install -e ".[dev,faster-whisper]"
```

Перед запуском в PowerShell задайте настройки:

```powershell
$env:GOLOS_STT_TRANSCRIBER_ENGINE="faster-whisper"
$env:GOLOS_STT_MODEL_NAME="small"
$env:GOLOS_STT_MODEL_DEVICE="cpu"
$env:GOLOS_STT_MODEL_COMPUTE_TYPE="int8"
uvicorn app.main:app --reload
```

При первом запуске модель автоматически загрузится и сохранится в локальном кэше.
Веса моделей исключены из Git и не должны добавляться в репозиторий.

Проверить файл можно через Swagger по адресу <http://127.0.0.1:8000/docs> или командой:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/v1/transcriptions" `
  -F "file=@..\..\golos\examples\data\001ce26c07c20eaa0d666b824c6c6924.wav" `
  -F "language=ru"
```

Для NVIDIA GPU задайте `GOLOS_STT_MODEL_DEVICE=cuda` и
`GOLOS_STT_MODEL_COMPUTE_TYPE=float16`. GPU-режим требует совместимых CUDA 12,
cuBLAS и cuDNN 9.

## Тесты

```bash
pytest
```

## Docker

```bash
docker build -t golos-stt-api .
docker run --rm -p 8000:8000 \
  -e GOLOS_STT_TRANSCRIBER_ENGINE=faster-whisper \
  golos-stt-api
```
