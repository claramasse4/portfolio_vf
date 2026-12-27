from fastapi import APIRouter, Depends
from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.models import Personne, PersonneDetail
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
