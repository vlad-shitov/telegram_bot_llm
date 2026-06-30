# Двухсервисная система LLM-консультаций

Сервис предоставляет API для регистрации и аутентификации пользователей с выдачей JWT-токенов и Telegram-бот для общения с пользователем в виде отдельного сервиса.

## Оглавление

- [Описание](#описание)
- [Установка и настройка](#установка-и-настройка)
- [Демонстрация работы сервиса](#демонстрация-работы-сервиса)
  - [Регистрация пользователя](#регистрация-пользователя)
  - [Логин и получение JWT](#логин-и-получение-jwt)
  - [Авторизация через Swagger](#авторизация-через-swagger)
  - [GET /auth/me](#get-authme)
  - [GET /health](#get-health)
  - [Взаимодействие с ботом](#взаимодействие-с-ботом)
  - [Демонстрация RabbitMQ](#демонстрация-rabbitmq)
  - [Тесты](#тесты) 


---

## Описание

Проект реализует Telegram-бота в качестве GUI для общения с LLM, отдельный FastAPI-сервис для авторизации и брокер сообщений для связывания.
Основные возможности:

- Регистрация нового пользователя.
- Вход с выдачей JWT-токенов.
- Получение информации о текущем аутентифицированном пользователе.
- Авторизация в боте через JWT-токен.
- Отправка сообщения в чат Telegram и получение ответа от LLM(через OpenRouter).
- Эндпоинт для проверки работоспособности сервиса.

Сервисы:

- Auth API: http://localhost:8000/docs
- Bot health: http://localhost:8001/health
- RabbitMQ UI: http://localhost:15672 (guest/guest)


Архитектура проекта:

- **auth_service** - регистрация, логин, выпуск JWT(порт 8000)
- **bot_service** - Telegram-бот, Celery worker, health API(порт 8001)

```
./
├── auth_service/
│   ├── app/
│   │   ├── main.py
│   │   ├── __init__.py
│   │   ├── api/
│   │   │   ├── deps.py
│   │   │   ├── router.py
│   │   │   ├── routes_auth.py
│   │   │   ├── __init__.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── exceptions.py
│   │   │   ├── security.py
│   │   │   ├── __init__.py
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   ├── models.py
│   │   │   ├── session.py
│   │   │   ├── __init__.py
│   │   ├── repositories/
│   │   │   ├── users.py
│   │   │   ├── __init__.py
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── user.py
│   │   │   ├── __init__.py
│   │   ├── usecases/
│   │   │   ├── auth.py
│   │   │   ├── __init__.py
│   ├── tests/
│   │   ├── test_auth_integration.py
│   │   ├── test_security.py
├── bot_service/
│   ├── run_bot.py
│   ├── app/
│   │   ├── main.py
│   │   ├── bot/
│   │   │   ├── dispatcher.py
│   │   │   ├── handlers.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── jwt.py
│   │   ├── infra/
│   │   │   ├── celery_app.py
│   │   │   ├── redis.py
│   │   ├── services/
│   │   │   ├── openrouter_client.py
│   │   ├── tasks/
│   │   │   ├── llm_tasks.py
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── test_handlers.py
│   │   ├── test_jwt.py
│   │   ├── test_openrouter.py
```

---

## Установка и настройка

### 1. Регистрация на OpenRouter и получение API-ключа

1. Перейдите на [OpenRouter](https://openrouter.ai/) и зарегистрируйтесь.
2. В личном кабинете создайте API-ключ.
3. Обновите в `.env` строку:
   ```
   OPENROUTER_API_KEY=ваш_ключ_здесь
   ```

### 2. Регистрация Telegram-бота и получение токена

1. Перейдите в FatherBot в Telegram и получите токен для бота.
2. Обновите в `.env` строку:
   ```
   TELEGRAM_BOT_TOKEN=ваш_токен_здесь
   ```


### 3. Запуск(из папки `telegram_bot_llm`)

```
docker compose up --build -d
```

Остановка: `docker compose down`

---

## Демонстрация работы сервиса

### Регистрация пользователя

**Эндпоинт:** `POST /auth/register`  

![Регистрация пользователя](![alt text](image.png))

### Логин и получение JWT

**Эндпоинт:** `POST /auth/login`  

![Логин и получение JWT](![alt text](image-1.png))

### Авторизация через Swagger

![Учетные данные Swagger](![alt text](image-2.png))

### GET /auth/me

![GET /auth/me](![alt text](image-3.png))

### GET /health

![GET /health](![alt text](image-4.png))

### Взаимодействие с ботом

![Чат с ботом](![alt text](image-5.png))

### Демонстрация RabbitMQ

![Дашборд RabbitMQ](![alt text](image-6.png))

### Тесты

Auth Service(8 тестов):

```
cd auth_service
uv run pytest -v
```

![Тест Auth Service](![alt text](image-7.png))

Bot Service(6 тестов):

```
cd bot_service
uv run pytest -v
```

![Тест Bot Service](![alt text](image-8.png))

---