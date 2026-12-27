from pymongo.asynchronous.database import AsyncDatabase


class ProjetRepository:
    def __init__(self, mongo_db: AsyncDatabase):
        self.collection = mongo_db["projets"]
        self.competences = mongo_db["competences"]

    async def get_all_mongo(self, competence_slug: str | None = None) -> list[dict]:
        filtre = {"skills_slugs": competence_slug} if competence_slug is not None else {}
        cursor = self.collection.find(filtre, {"_id": 0}).sort("date_realisation", -1)
        return await cursor.to_list(length=None)

    async def get_by_slug_mongo(self, slug: str) -> dict | None:
        return await self.collection.find_one({"slug": slug}, {"_id": 0})

    async def get_competences_mongo(self, slugs: list[str]) -> list[dict]:
        cursor = self.competences.find(
            {"slug": {"$in": slugs}}, {"_id": 0, "slug": 1, "nom": 1, "categorie": 1}
        ).sort("ordre_affichage", 1)
        return await cursor.to_list(length=None)

    async def get_similaires_mongo(self, slug: str, limit: int = 5) -> list[dict]:
        projet = await self.get_by_slug_mongo(slug)
        if projet is None:
            return []

        skills = set(projet.get("skills_slugs", []))
        if not skills:
            return []

        cursor = self.collection.find(
            {"slug": {"$ne": slug}, "skills_slugs": {"$in": list(skills)}},
            {"_id": 0, "slug": 1, "titre": 1, "date_realisation": 1, "skills_slugs": 1},
        )
        candidates = await cursor.to_list(length=None)
        ranked = sorted(candidates, key=lambda candidate: candidate.get("titre", ""))
        ranked.sort(
            key=lambda candidate: candidate.get("date_realisation", ""),
            reverse=True,
        )
        ranked.sort(
            key=lambda candidate: len(
                skills.intersection(candidate.get("skills_slugs", []))
            ),
            reverse=True,
        )
        return [
            {
                "slug": candidate["slug"],
                "titre": candidate["titre"],
                "annee": candidate.get("date_realisation"),
                "score": len(skills.intersection(candidate.get("skills_slugs", []))),
            }
            for candidate in ranked[:limit]
        ]

    async def get_stats_par_competence_mongo(self) -> list[dict]:
        pipeline = [
            {"$unwind": "$skills_slugs"},
            {"$group": {"_id": "$skills_slugs", "nb_projets": {"$sum": 1}}},
            {"$project": {"_id": 0, "competence_slug": "$_id", "nb_projets": 1}},
            {"$sort": {"nb_projets": -1, "competence_slug": 1}},
        ]
        cursor = await self.collection.aggregate(pipeline)
        return await cursor.to_list(length=None)
