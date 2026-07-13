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

Текущий движок `mock` проверяет весь путь запроса без загрузки модели. Он будет
заменён производственным адаптером на следующем этапе.

## Тесты

```bash
pytest
```

## Docker

```bash
docker build -t golos-stt-api .
docker run --rm -p 8000:8000 golos-stt-api
```
