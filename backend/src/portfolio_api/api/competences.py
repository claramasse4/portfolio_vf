from fastapi import APIRouter, Depends, Response, status

from portfolio_api.api.admin_auth import require_admin
from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.repositories.competences_repo import CompetenceRepository
from portfolio_api.models import (
    Competence,
    CompetenceDetail,
    CompetencePatch,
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


@router.post(
    "",
    response_model=Competence,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
async def create_competence(
    competence: Competence,
    service: CompetenceService = Depends(get_competence_service),
):
    """Ajoute une compétence. Requiert une clé d'administration."""
    return await service.create_competence(competence)


@router.put(
    "/{slug}",
    response_model=Competence,
    dependencies=[Depends(require_admin)],
)
async def replace_competence(
    slug: str,
    competence: Competence,
    service: CompetenceService = Depends(get_competence_service),
):
    """Remplace une compétence complète. Le slug doit correspondre à l'URL."""
    return await service.replace_competence(slug, competence)


@router.patch(
    "/{slug}",
    response_model=Competence,
    dependencies=[Depends(require_admin)],
)
async def patch_competence(
    slug: str,
    patch: CompetencePatch,
    service: CompetenceService = Depends(get_competence_service),
):
    """Modifie seulement les champs fournis. Requiert une clé d'administration."""
    return await service.patch_competence(slug, patch)


@router.delete(
    "/{slug}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
async def delete_competence(
    slug: str,
    service: CompetenceService = Depends(get_competence_service),
) -> Response:
    """Supprime une compétence non utilisée dans le portfolio."""
    await service.delete_competence(slug)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
