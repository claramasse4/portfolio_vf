from fastapi import HTTPException
from pydantic import ValidationError
from pymongo.errors import DuplicateKeyError

from portfolio_api.models import Projet, ProjetPatch
from portfolio_api.repositories.projet_repo import ProjetRepository


class ProjetService:
    def __init__(self, repo: ProjetRepository):
        self.repo = repo

    async def _validate_references(self, projet: Projet) -> None:
        missing = await self.repo.get_missing_references_mongo(projet.model_dump())
        if any(missing.values()):
            raise HTTPException(
                status_code=422,
                detail={
                    "references_introuvables": {
                        key: values for key, values in missing.items() if values
                    }
                },
            )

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

    async def create_projet(self, projet: Projet) -> Projet:
        await self._validate_references(projet)
        if await self.repo.get_by_slug_mongo(projet.slug):
            raise HTTPException(status_code=409, detail=f"Projet '{projet.slug}' déjà existant")
        try:
            await self.repo.insert_mongo(projet.model_dump())
        except DuplicateKeyError as exc:
            raise HTTPException(status_code=409, detail=f"Projet '{projet.slug}' déjà existant") from exc
        return projet

    async def replace_projet(self, slug: str, projet: Projet) -> Projet:
        if projet.slug != slug:
            raise HTTPException(status_code=422, detail="Le slug du projet doit correspondre à l'URL.")
        await self._validate_references(projet)
        if not await self.repo.replace_by_slug_mongo(slug, projet.model_dump()):
            raise HTTPException(status_code=404, detail=f"Projet '{slug}' introuvable")
        return projet

    async def patch_projet(self, slug: str, patch: ProjetPatch) -> Projet:
        existing = await self.repo.get_by_slug_mongo(slug)
        if existing is None:
            raise HTTPException(status_code=404, detail=f"Projet '{slug}' introuvable")
        changes = patch.model_dump(exclude_unset=True)
        try:
            updated = Projet(**{**existing, **changes})
        except ValidationError as exc:
            raise HTTPException(status_code=422, detail=exc.errors()) from exc
        await self._validate_references(updated)
        if changes:
            await self.repo.update_by_slug_mongo(slug, changes)
        return updated

    async def delete_projet(self, slug: str) -> None:
        if not await self.repo.delete_by_slug_mongo(slug):
            raise HTTPException(status_code=404, detail=f"Projet '{slug}' introuvable")
