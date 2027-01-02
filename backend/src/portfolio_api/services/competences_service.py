from fastapi import HTTPException
from pydantic import ValidationError
from pymongo.errors import DuplicateKeyError

from portfolio_api.models import Competence, CompetencePatch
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

    async def create_competence(self, competence: Competence) -> Competence:
        if await self.repo.get_by_slug_mongo(competence.slug):
            raise HTTPException(
                status_code=409, detail=f"Compétence '{competence.slug}' déjà existante"
            )
        try:
            await self.repo.insert_mongo(competence.model_dump())
        except DuplicateKeyError as exc:
            raise HTTPException(
                status_code=409, detail=f"Compétence '{competence.slug}' déjà existante"
            ) from exc
        return competence

    async def replace_competence(self, slug: str, competence: Competence) -> Competence:
        if competence.slug != slug:
            raise HTTPException(status_code=422, detail="Le slug doit correspondre à l'URL.")
        if not await self.repo.replace_by_slug_mongo(slug, competence.model_dump()):
            raise HTTPException(status_code=404, detail=f"Compétence '{slug}' introuvable")
        return competence

    async def patch_competence(self, slug: str, patch: CompetencePatch) -> Competence:
        existing = await self.repo.get_by_slug_mongo(slug)
        if existing is None:
            raise HTTPException(status_code=404, detail=f"Compétence '{slug}' introuvable")
        changes = patch.model_dump(exclude_unset=True)
        try:
            updated = Competence(**{**existing, **changes})
        except ValidationError as exc:
            raise HTTPException(status_code=422, detail=exc.errors()) from exc
        if changes:
            await self.repo.update_by_slug_mongo(slug, changes)
        return updated

    async def delete_competence(self, slug: str) -> None:
        if await self.repo.get_by_slug_mongo(slug) is None:
            raise HTTPException(status_code=404, detail=f"Compétence '{slug}' introuvable")
        usages = await self.repo.get_usages_mongo(slug)
        if usages:
            raise HTTPException(
                status_code=409,
                detail="Cette compétence est utilisée dans le portfolio et ne peut pas être supprimée.",
            )
        await self.repo.delete_by_slug_mongo(slug)
