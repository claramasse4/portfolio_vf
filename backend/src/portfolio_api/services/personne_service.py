from fastapi import HTTPException
from pydantic import ValidationError
from pymongo.errors import DuplicateKeyError

from portfolio_api.models import Personne, PersonnePatch
from portfolio_api.repositories.personne_repo import PersonneRepository


class PersonneService:
    def __init__(self, repo: PersonneRepository):
        self.repo = repo

    async def _validate_competence_references(self, personne: Personne) -> None:
        missing = await self.repo.get_missing_competences_mongo(personne.model_dump())
        if missing:
            raise HTTPException(
                status_code=422,
                detail={"competences_introuvables": missing},
            )

    async def list_personnes(self) -> list[Personne]:
        docs = await self.repo.get_all_mongo()
        return [Personne(**doc) for doc in docs]

    async def get_personne_detail(self, slug: str) -> dict:
        doc = await self.repo.get_by_slug_mongo(slug)
        if not doc:
            raise HTTPException(status_code=404, detail=f"Personne '{slug}' introuvable")

        return {"profil": Personne(**doc)}

    async def create_personne(self, personne: Personne) -> Personne:
        await self._validate_competence_references(personne)
        if await self.repo.get_by_slug_mongo(personne.slug):
            raise HTTPException(status_code=409, detail=f"Personne '{personne.slug}' déjà existante")
        try:
            await self.repo.insert_mongo(personne.model_dump())
        except DuplicateKeyError as exc:
            raise HTTPException(status_code=409, detail=f"Personne '{personne.slug}' déjà existante") from exc
        return personne

    async def replace_personne(self, slug: str, personne: Personne) -> Personne:
        if personne.slug != slug:
            raise HTTPException(status_code=422, detail="Le slug du profil doit correspondre à l'URL.")
        await self._validate_competence_references(personne)
        if not await self.repo.replace_by_slug_mongo(slug, personne.model_dump()):
            raise HTTPException(status_code=404, detail=f"Personne '{slug}' introuvable")
        return personne

    async def patch_personne(self, slug: str, patch: PersonnePatch) -> Personne:
        existing = await self.repo.get_by_slug_mongo(slug)
        if existing is None:
            raise HTTPException(status_code=404, detail=f"Personne '{slug}' introuvable")
        changes = patch.model_dump(exclude_unset=True)
        try:
            updated = Personne(**{**existing, **changes})
        except ValidationError as exc:
            raise HTTPException(status_code=422, detail=exc.errors()) from exc
        await self._validate_competence_references(updated)
        if changes:
            await self.repo.update_by_slug_mongo(slug, changes)
        return updated

    async def delete_personne(self, slug: str) -> None:
        if await self.repo.get_by_slug_mongo(slug) is None:
            raise HTTPException(status_code=404, detail=f"Personne '{slug}' introuvable")
        if await self.repo.has_project_references_mongo(slug):
            raise HTTPException(
                status_code=409,
                detail="Ce profil est référencé par un ou plusieurs projets.",
            )
        await self.repo.delete_by_slug_mongo(slug)
