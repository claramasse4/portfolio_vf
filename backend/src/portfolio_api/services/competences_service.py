from fastapi import HTTPException

from portfolio_api.repositories.competences_repo import CompetenceRepository


class CompetenceService:
    def __init__(self, repo: CompetenceRepository):
        self.repo = repo

    async def list_competences(self) -> list[dict]:
        return await self.repo.get_all_mongo()

    async def get_competence_detail(self, slug: str) -> dict:
        competence = await self.repo.get_by_slug_mongo(slug)
        if competence is None:
            raise HTTPException(status_code=404, detail=f"Compétence '{slug}' introuvable")
        competence["usages"] = await self.repo.get_usages_mongo(slug)
        return competence

    async def get_stats_categories(self) -> list[dict]:
        return await self.repo.get_stats_par_categorie_mongo()
