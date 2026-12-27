"""Validate and load portfolio JSON files into MongoDB."""

from __future__ import annotations

import asyncio
import json
from collections import Counter
from pathlib import Path

from portfolio_api.db.mongo import get_mongo_db
from portfolio_api.models import Competence, Personne, Projet

DATA_DIR = Path(__file__).resolve().parents[4] / "data"


def load_member_files(kind: str) -> list[dict]:
    """Load data/<kind>/*.json, excluding example files."""
    documents: list[dict] = []
    for path in sorted((DATA_DIR / kind).glob("*.json")):
        if path.name.startswith("_"):
            continue
        content = json.loads(path.read_text(encoding="utf-8"))
        documents.extend(content if isinstance(content, list) else [content])
    return documents


def check_references(
    competences: list[dict], personnes: list[dict], projets: list[dict]
) -> None:
    errors: list[str] = []
    skills = {item["slug"] for item in competences}
    person_slugs = {item["slug"] for item in personnes}

    for collection, items in (
        ("competences", competences),
        ("personne", personnes),
        ("projets", projets),
    ):
        duplicates = [
            slug for slug, count in Counter(item["slug"] for item in items).items()
            if count > 1
        ]
        errors.extend(f"{collection} : slug en double « {slug} »" for slug in duplicates)

    contexts = [
        context
        for person in personnes
        for context in person.get("formations", []) + person.get("experiences", [])
    ]
    context_ids = [context["id"] for context in contexts]
    duplicates = [item for item, count in Counter(context_ids).items() if count > 1]
    errors.extend(f"id de parcours en double « {item} »" for item in duplicates)

    for person in personnes:
        references = (
            list(person.get("competences", []))
            + list(person.get("competences_transversales", []))
        )
        for context in person.get("formations", []) + person.get("experiences", []):
            references.extend(context.get("competences", []))
        errors.extend(
            f"{person['slug']} : compétence inconnue « {slug} »"
            for slug in references
            if slug not in skills
        )

    for project in projets:
        errors.extend(
            f"{project['slug']} : compétence inconnue « {slug} »"
            for slug in project.get("skills_slugs", [])
            if slug not in skills
        )
        errors.extend(
            f"{project['slug']} : personne inconnue « {slug} »"
            for slug in project.get("personne_slugs", [])
            if slug not in person_slugs
        )
        context_id = project.get("contexte_id")
        if context_id is not None and context_id not in context_ids:
            errors.append(f"{project['slug']} : contexte_id « {context_id} » introuvable")

    if errors:
        raise ValueError("Données incohérentes :\n  - " + "\n  - ".join(errors))


async def seed_mongo(
    competences: list[dict], personnes: list[dict], projets: list[dict]
) -> None:
    """Replace the seeded collections and ensure unique public slugs."""
    db = get_mongo_db()
    for name, documents in (
        ("competences", competences),
        ("personne", personnes),
        ("projets", projets),
    ):
        await db[name].delete_many({})
        if documents:
            await db[name].insert_many(documents)
        await db[name].create_index("slug", unique=True)
    print("[seed] MongoDB — OK")


async def main() -> None:
    competences = [Competence(**item).model_dump() for item in load_member_files("competences")]
    personnes = [Personne(**item).model_dump() for item in load_member_files("personne")]
    projets = [Projet(**item).model_dump() for item in load_member_files("projets")]
    check_references(competences, personnes, projets)
    print(
        f"[seed] {len(competences)} compétence(s), {len(personnes)} profil(s), "
        f"{len(projets)} projet(s) trouvés dans {DATA_DIR}"
    )
    await seed_mongo(competences, personnes, projets)
    print("[seed] OK")


if __name__ == "__main__":
    asyncio.run(main())
