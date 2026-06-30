import logging
import httpx
from app.core.config import settings
from app.infra.celery_app import celery_app
from app.services.openrouter_client import call_openrouter

logger = logging.getLogger(__name__)


def _send_telegram(tg_chat_id: int, text: str) -> None:
    url = f"https://api.telegram.org/bot{settings.bot_token}/sendMessage"
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(url, json={"chat_id": tg_chat_id, "text": text})
        resp.raise_for_status()


@celery_app.task(name="app.tasks.llm_tasks.llm_request", bind=True)
def llm_request(self, tg_chat_id: int, prompt: str) -> str:
    try:
        response_text = call_openrouter(prompt)
        if not response_text:
            response_text = "Модель не вернула ответ. Попробуйте другой запрос."
        _send_telegram(tg_chat_id, response_text)
        return response_text
    except httpx.HTTPStatusError as e:
        logger.error("Telegram API error: %s", e)
        msg = f"Ошибка отправки ответа в Telegram: {e.response.status_code}"
        _send_telegram(tg_chat_id, msg)
        raise
    except Exception as e:
        logger.error("LLM request failed: %s", e)
        msg = f"Произошла ошибка при обработке запроса: {e}"
        try:
            _send_telegram(tg_chat_id, msg)
        except Exception:
            logger.error("Failed to send error message to Telegram")
        raise
