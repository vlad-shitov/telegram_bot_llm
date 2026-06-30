FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir \
    "fastapi>=0.112.0" "uvicorn[standard]>=0.30.0" \
    "aiogram>=3.10.0" "celery>=5.4.0" "redis>=5.0.0" \
    "httpx>=0.27.0" "pydantic-settings>=2.3.0" \
    "python-jose[cryptography]>=3.3.0"

COPY . .

EXPOSE 8001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
