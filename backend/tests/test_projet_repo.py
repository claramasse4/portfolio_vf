from unittest.mock import AsyncMock, MagicMock

import pytest

from portfolio_api.repositories.projet_repo import ProjetRepository


@pytest.mark.asyncio
async def test_similar_projects_are_ranked_by_shared_skills_then_date():
    source = {"slug": "source", "skills_slugs": ["python", "sql"]}
    candidates = [
        {
            "slug": "older-match",
            "titre": "Older match",
            "date_realisation": "2023",
            "skills_slugs": ["python", "sql"],
        },
        {
            "slug": "recent-match",
            "titre": "Recent match",
            "date_realisation": "2025",
            "skills_slugs": ["python", "sql"],
        },
        {
            "slug": "one-skill",
            "titre": "One skill",
            "date_realisation": "2026",
            "skills_slugs": ["python"],
        },
    ]
    cursor = MagicMock()
    cursor.to_list = AsyncMock(return_value=candidates)
    collection = MagicMock()
    collection.find_one = AsyncMock(return_value=source)
    collection.find.return_value = cursor
    mongo_db = MagicMock()
    mongo_db.__getitem__.side_effect = lambda name: collection
    repository = ProjetRepository(mongo_db)

    similar = await repository.get_similaires_mongo("source", limit=2)

    assert [project["slug"] for project in similar] == ["recent-match", "older-match"]
    assert [project["score"] for project in similar] == [2, 2]
