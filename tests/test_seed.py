# tests/test_seed_integration.py
import pytest
from portfolio_api.db.mongo import get_mongo_db

pytestmark = pytest.mark.integration


async def test_mongo_contient_le_profil():
    db = get_mongo_db()
    assert await db["personne"].count_documents({"slug": "clara-masse"}) == 1


async def test_seed_is_idempotent():
    from portfolio_api.scripts.seed import main

    await main()
    await main()
    db = get_mongo_db()
    assert await db["personne"].count_documents({}) == 1
