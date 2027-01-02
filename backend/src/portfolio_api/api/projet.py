from fastapi import APIRouter, Depends, Query, Response, status

from portfolio_api.api.admin_auth import require_admin
from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.repositories.projet_repo import ProjetRepository
from portfolio_api.models import (
    Projet,
    ProjetDetail,
    ProjetPatch,
    ProjetSimilaire,
    StatCompetenceProjet,
)
from portfolio_api.services.projet_service import ProjetService

router = APIRouter(tags=["Projets"])


def get_projet_service() -> ProjetService:
    """Construit le service de projets MongoDB."""
    repo = ProjetRepository(mongo_db=get_mongo_db())
    return ProjetService(repo=repo)


# ── Lecture & Agrégations ────────────────────────────────────────
@router.get("/projets", response_model=list[Projet])
async def read_projets(
    competence: str | None = Query(default=None, description="Filtrer par slug de compétence"),
    service: ProjetService = Depends(get_projet_service),
):
    """Retourne les projets, éventuellement filtrés par slug de compétence."""
    return await service.list_projets(competence)


@router.get("/projets/stats/competences", response_model=list[StatCompetenceProjet])
async def read_projets_stats_competences(
    service: ProjetService = Depends(get_projet_service),
):
    """Agrégation MongoDB : compte le nombre de projets par compétence."""
    return await service.get_stats_competences()


@router.get("/projets/{slug}/similaires", response_model=list[ProjetSimilaire])
async def read_projets_similaires(
    slug: str,
    limit: int = Query(default=5, ge=1, le=100, description="Nombre maximum de projets similaires"),
    service: ProjetService = Depends(get_projet_service),
):
    """Retourne les projets partageant le plus de compétences dans MongoDB."""
    return await service.get_projets_similaires(slug, limit)


@router.get("/projets/{slug}", response_model=ProjetDetail)
async def read_projet(slug: str, service: ProjetService = Depends(get_projet_service)):
    """Retourne le détail complet d'un projet avec ses compétences MongoDB."""
    return await service.get_projet_detail(slug)


@router.post(
    "/projets",
    response_model=Projet,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
async def create_projet(
    projet: Projet,
    service: ProjetService = Depends(get_projet_service),
):
    """Ajoute un projet. Requiert une clé d'administration."""
    return await service.create_projet(projet)


@router.put(
    "/projets/{slug}",
    response_model=Projet,
    dependencies=[Depends(require_admin)],
)
async def replace_projet(
    slug: str,
    projet: Projet,
    service: ProjetService = Depends(get_projet_service),
):
    """Remplace un projet complet. Le slug doit correspondre à l'URL."""
    return await service.replace_projet(slug, projet)


@router.patch(
    "/projets/{slug}",
    response_model=Projet,
    dependencies=[Depends(require_admin)],
)
async def patch_projet(
    slug: str,
    patch: ProjetPatch,
    service: ProjetService = Depends(get_projet_service),
):
    """Modifie seulement les champs fournis. Requiert une clé d'administration."""
    return await service.patch_projet(slug, patch)


@router.delete(
    "/projets/{slug}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
async def delete_projet(
    slug: str,
    service: ProjetService = Depends(get_projet_service),
) -> Response:
    """Supprime un projet. Requiert une clé d'administration."""
    await service.delete_projet(slug)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
