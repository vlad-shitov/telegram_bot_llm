import pytest
from fakeredis import FakeAsyncRedis
from unittest.mock import patch


@pytest.fixture(autouse=True)
def mock_redis():
    fake_redis = FakeAsyncRedis(decode_responses=True)
    with patch("app.bot.handlers.get_redis", return_value=fake_redis):
        yield fake_redis
