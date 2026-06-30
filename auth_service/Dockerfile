FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir \
    "fastapi>=0.112.0" "uvicorn[standard]>=0.30.0" \
    "sqlalchemy>=2.0.30" "aiosqlite>=0.20.0" \
    "pydantic[email]>=2.7.0" "pydantic-settings>=2.3.0" \
    "python-jose[cryptography]>=3.3.0" "passlib[bcrypt]>=1.7.4" \
    "python-multipart>=0.0.9" "bcrypt==4.3.0" "greenlet>=3.3.1"

COPY . .

ENV SQLITE_PATH=/app/data/auth.db
RUN mkdir -p /app/data

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
