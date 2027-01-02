from unittest.mock import AsyncMock

import pytest
from fastapi import HTTPException

from portfolio_api.models import ProjetPatch
from portfolio_api.services.projet_service import ProjetService
from portfolio_api.services.competences_service import CompetenceService


@pytest.mark.asyncio
async def test_project_patch_preserves_fields_not_sent_by_client():
    existing = {
        "slug": "portfolio-data",
        "titre": "Portfolio",
        "date_realisation": "2026",
        "description": "Ancienne description",
    }
    repository = AsyncMock()
    repository.get_by_slug_mongo.return_value = existing
    repository.get_missing_references_mongo.return_value = {
        "competences": [],
        "personnes": [],
        "contextes": [],
    }
    service = ProjetService(repository)

    updated = await service.patch_projet(
        "portfolio-data", ProjetPatch(description="Nouvelle description")
    )

    assert updated.titre == "Portfolio"
    assert updated.description == "Nouvelle description"
    repository.update_by_slug_mongo.assert_awaited_once_with(
        "portfolio-data", {"description": "Nouvelle description"}
    )


@pytest.mark.asyncio
async def test_used_competence_cannot_be_deleted():
    repository = AsyncMock()
    repository.get_by_slug_mongo.return_value = {"slug": "python", "nom": "Python"}
    repository.get_usages_mongo.return_value = [
        {"type": "Projet", "ref": "portfolio-data", "titre": "Portfolio"}
    ]
    service = CompetenceService(repository)

    with pytest.raises(HTTPException) as error:
        await service.delete_competence("python")

    assert error.value.status_code == 409
    repository.delete_by_slug_mongo.assert_not_awaited()
