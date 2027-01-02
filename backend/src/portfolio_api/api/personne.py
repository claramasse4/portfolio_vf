from fastapi import APIRouter, Depends, Response, status
from portfolio_api.api.admin_auth import require_admin
from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.models import Personne, PersonneDetail, PersonnePatch
from portfolio_api.repositories.personne_repo import PersonneRepository
from portfolio_api.services.personne_service import PersonneService

router = APIRouter(prefix="/personnes", tags=["Personnes"])


def get_personne_service() -> PersonneService:
    """Construit le service de profil MongoDB."""
    repo = PersonneRepository(mongo_db=get_mongo_db())
    return PersonneService(repo=repo)


@router.get("", response_model=list[Personne])
async def read_personnes(service: PersonneService = Depends(get_personne_service)):
    """Retourne la liste de toutes les personnes enregistrées dans MongoDB."""
    return await service.list_personnes()


@router.get("/{slug}", response_model=PersonneDetail)
async def read_personne(slug: str, service: PersonneService = Depends(get_personne_service)):
    """Retourne le profil complet enregistré dans MongoDB."""
    return await service.get_personne_detail(slug)


@router.post(
    "",
    response_model=Personne,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
async def create_personne(
    personne: Personne,
    service: PersonneService = Depends(get_personne_service),
):
    """Ajoute un profil complet. Requiert une clé d'administration."""
    return await service.create_personne(personne)


@router.put(
    "/{slug}",
    response_model=Personne,
    dependencies=[Depends(require_admin)],
)
async def replace_personne(
    slug: str,
    personne: Personne,
    service: PersonneService = Depends(get_personne_service),
):
    """Remplace un profil complet. Le slug du corps doit correspondre à l'URL."""
    return await service.replace_personne(slug, personne)


@router.patch(
    "/{slug}",
    response_model=Personne,
    dependencies=[Depends(require_admin)],
)
async def patch_personne(
    slug: str,
    patch: PersonnePatch,
    service: PersonneService = Depends(get_personne_service),
):
    """Modifie seulement les champs fournis. Requiert une clé d'administration."""
    return await service.patch_personne(slug, patch)


@router.delete(
    "/{slug}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
async def delete_personne(
    slug: str,
    service: PersonneService = Depends(get_personne_service),
) -> Response:
    """Supprime un profil non référencé par des projets."""
    await service.delete_personne(slug)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
