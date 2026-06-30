import httpx
from app.core.config import settings

TELEGRAM_MAX_LENGTH = 4096


def call_openrouter(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {settings.openrouter_api_key}",
        "HTTP-Referer": settings.openrouter_site_url,
        "X-Title": settings.openrouter_app_name,
        "Content-Type": "application/json",
    }
    payload = {
        "model": settings.openrouter_model,
        "messages": [{"role": "user", "content": prompt}],
    }
    url = f"{settings.openrouter_base_url.rstrip('/')}/chat/completions"

    try:
        with httpx.Client(timeout=120.0) as client:
            response = client.post(url, headers=headers, json=payload)
    except httpx.RequestError as e:
        raise RuntimeError(f"Сетевая ошибка при обращении к OpenRouter: {e}") from e

    if response.status_code != 200:
        raise RuntimeError(
            f"OpenRouter API error {response.status_code}: {response.text}"
        )

    try:
        data = response.json()
        content = data["choices"][0]["message"].get("content")
        if not content:
            raise RuntimeError("OpenRouter вернул пустой ответ")
        return content.strip()[:TELEGRAM_MAX_LENGTH]
    except (KeyError, IndexError, TypeError, AttributeError) as e:
        raise RuntimeError(f"Неожиданный формат ответа OpenRouter: {e}") from e
