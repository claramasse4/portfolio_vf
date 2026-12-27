from fastapi import HTTPException

from portfolio_api.repositories.projet_repo import ProjetRepository


class ProjetService:
    def __init__(self, repo: ProjetRepository):
        self.repo = repo

    async def list_projets(self, competence_slug: str | None = None) -> list[dict]:
        return await self.repo.get_all_mongo(competence_slug)

    async def get_projet_detail(self, slug: str) -> dict:
        projet = await self.repo.get_by_slug_mongo(slug)
        if projet is None:
            raise HTTPException(status_code=404, detail=f"Projet '{slug}' introuvable")
        projet["competences_detaillees"] = await self.repo.get_competences_mongo(
            projet.get("skills_slugs", [])
        )
        projet["projets_similaires"] = await self.repo.get_similaires_mongo(slug, limit=3)
        return projet

    async def get_projets_similaires(self, slug: str, limit: int = 5) -> list[dict]:
        if await self.repo.get_by_slug_mongo(slug) is None:
            raise HTTPException(status_code=404, detail=f"Projet '{slug}' introuvable")
        return await self.repo.get_similaires_mongo(slug, limit)

    async def get_stats_competences(self) -> list[dict]:
        return await self.repo.get_stats_par_competence_mongo()
