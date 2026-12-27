from fastapi import HTTPException
from portfolio_api.models import Personne
from portfolio_api.repositories.personne_repo import PersonneRepository


class PersonneService:
    def __init__(self, repo: PersonneRepository):
        self.repo = repo

    async def list_personnes(self) -> list[Personne]:
        docs = await self.repo.get_all_mongo()
        return [Personne(**doc) for doc in docs]

    async def get_personne_detail(self, slug: str) -> dict:
        doc = await self.repo.get_by_slug_mongo(slug)
        if not doc:
            raise HTTPException(status_code=404, detail=f"Personne '{slug}' introuvable")

        return {"profil": Personne(**doc)}
