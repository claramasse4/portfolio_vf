"""MongoDB connection singleton."""

from __future__ import annotations

import asyncio

from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase
from portfolio_api.core.config import get_settings

_client: AsyncMongoClient | None = None
_client_loop: asyncio.AbstractEventLoop | None = None


def get_mongo_db() -> AsyncDatabase:
    """Return the configured MongoDB database."""
    global _client, _client_loop
    try:
        current_loop = asyncio.get_running_loop()
    except RuntimeError:
        current_loop = None

    if _client is not None and _client_loop is not None and (
        _client_loop.is_closed()
        or (current_loop is not None and current_loop is not _client_loop)
    ):
        _client = None

    if _client is None:
        _client = AsyncMongoClient(get_settings().mongo_url)
        _client_loop = current_loop
    return _client[get_settings().mongo_db]


async def close_mongo() -> None:
    """Ferme la connexion (appelé à l'arrêt de l'API)."""
    global _client, _client_loop
    if _client is not None:
        await _client.close()
        _client = None
        _client_loop = None
