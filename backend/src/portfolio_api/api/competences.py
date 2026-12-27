from fastapi import APIRouter, Depends

from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.repositories.competences_repo import CompetenceRepository
from portfolio_api.models import (
    Competence,
    CompetenceDetail,
    StatCategorieCompetence,
)
from portfolio_api.services.competences_service import CompetenceService

router = APIRouter(prefix="/competences", tags=["Compétences"])


def get_competence_service() -> CompetenceService:
    """Construit le service de compétences MongoDB."""
    repo = CompetenceRepository(mongo_db=get_mongo_db())
    return CompetenceService(repo=repo)


# ── Lecture & Agrégations ────────────────────────────────────────
@router.get("", response_model=list[Competence])
async def read_competences(
    service: CompetenceService = Depends(get_competence_service),
):
    """Retourne toutes les compétences triées par ordre d'affichage."""
    return await service.list_competences()


@router.get("/stats/categories", response_model=list[StatCategorieCompetence])
async def read_competences_stats_categories(
    service: CompetenceService = Depends(get_competence_service),
):
    """Agrégation MongoDB : regroupe et compte les compétences par catégorie."""
    return await service.get_stats_categories()


@router.get("/{slug}", response_model=CompetenceDetail)
async def read_competence(
    slug: str,
    service: CompetenceService = Depends(get_competence_service),
):
    """Retourne le détail d'une compétence avec ses références MongoDB."""
    return await service.get_competence_detail(slug)
