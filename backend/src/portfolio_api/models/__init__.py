"""Pydantic models for the personal portfolio API."""

from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field


class HealthResponse(BaseModel):
    status: str = "ok"


# ── Contact ──────────────────────────────────────────────────────
class Contact(BaseModel):
    email: Optional[str] = Field(None, examples=["bruce.wayne@wayne-ent.com"])
    github: Optional[str] = Field(None, examples=["https://github.com/bwayne"])
    linkedin: Optional[str] = Field(None, examples=["https://linkedin.com/in/bruce-wayne"])


# ── Compétences ──────────────────────────────────────────────────
class CompetenceTranslation(BaseModel):
    nom: str
    categorie: str


class Competence(BaseModel):
    slug: str = Field(..., examples=["python"])
    nom: str = Field(..., examples=["Python"])
    categorie: str = Field(..., examples=["Langages", "Data / IA", "DevOps", "Bases de données"])
    type: Literal["technique", "transversale"] = "technique"
    niveau: Literal["Débutant", "Intermédiaire", "Avancé", "Expert"] | None = None
    mots_cles: list[str] = Field(default_factory=list)
    ordre_affichage: int = 0
    translations: dict[str, CompetenceTranslation] = Field(default_factory=dict)


class CompetencePatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nom: str | None = None
    categorie: str | None = None
    type: Literal["technique", "transversale"] | None = None
    niveau: Literal["Débutant", "Intermédiaire", "Avancé", "Expert"] | None = None
    mots_cles: list[str] | None = None
    ordre_affichage: int | None = None
    translations: dict[str, CompetenceTranslation] | None = None


# ── Parcours ─────────────────────────────────────────────────────
class Langue(BaseModel):
    nom: str
    niveau: str


class FormationTranslation(BaseModel):
    ecole: str | None = None
    lieu: str | None = None
    diplome: str | None = None
    description: str | None = None
    modules: list[str] | None = None


class Formation(BaseModel):
    id: str = Field(..., examples=["form-esigelec-2024"])
    ecole: str = Field(..., examples=["ESIGELEC Rouen"])
    lieu: str | None = None
    diplome: str = Field(..., examples=["Diplôme d'Ingénieur - Big Data & IA"])
    debut: str = Field(..., examples=["2024-09"])
    fin: str | None = Field(None, examples=["2027-04"])
    description: str | None = None
    modules: list[str] = Field(default_factory=list)
    competences: list[str] = Field(default_factory=list, examples=[["python", "sql"]])
    translations: dict[str, FormationTranslation] = Field(default_factory=dict)


# ── Expériences ─────────────────────────────────────────────────
class ExperienceTranslation(BaseModel):
    poste: str | None = None
    structure: str | None = None
    lieu: str | None = None
    contrat: str | None = None
    modalite_travail: str | None = None
    missions: list[str] | None = None


class Experience(BaseModel):
    id: str = Field(..., examples=["exp-wayne-2026"])
    poste: str = Field(..., examples=["Data Engineer"])
    structure: str = Field(..., examples=["Wayne Enterprises"])
    type: Literal["emploi", "stage", "benevolat", "alternance"]
    debut: str = Field(..., examples=["2026-04"])
    fin: str | None = Field(None, examples=["2026-09"])
    lieu: str | None = None
    contrat: str | None = None
    modalite_travail: str | None = None
    missions: list[str] = Field(default_factory=list)
    competences: list[str] = Field(default_factory=list, examples=[["python", "mongodb"]])
    translations: dict[str, ExperienceTranslation] = Field(default_factory=dict)


# ── Profil ───────────────────────────────────────────────────────
class PersonneTranslation(BaseModel):
    titre: str | None = None
    accroche: str | None = None
    bio: str | None = None
    disponibilite: str | None = None
    localisation: str | None = None
    preferences_travail: list[str] | None = None
    langues: list[Langue] | None = None
    centres_interet: list[str] | None = None


class Personne(BaseModel):
    slug: str = Field(..., examples=["bruce-wayne"])
    prenom: str = Field(..., examples=["Bruce"])
    nom: str = Field(..., examples=["Wayne"])
    titre: str = Field(..., examples=["Ingénieur Big Data & IA"])
    accroche: str | None = None
    bio: str = Field(..., examples=["Motivé, recherche..."])
    disponibilite: str | None = None
    localisation: str | None = None
    preferences_travail: list[str] = Field(default_factory=list)
    contacts: Contact = Field(default_factory=Contact)
    formations: list[Formation] = Field(default_factory=list)
    experiences: list[Experience] = Field(default_factory=list)
    competences: list[str] = Field(default_factory=list, examples=[["python", "docker"]])
    competences_transversales: list[str] = Field(default_factory=list)
    langues: list[Langue] = Field(default_factory=list)
    centres_interet: list[str] = Field(default_factory=list)
    informations_complementaires: list[str] = Field(default_factory=list)
    translations: dict[str, PersonneTranslation] = Field(default_factory=dict)


class PersonnePatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    prenom: str | None = None
    nom: str | None = None
    titre: str | None = None
    accroche: str | None = None
    bio: str | None = None
    disponibilite: str | None = None
    localisation: str | None = None
    preferences_travail: list[str] | None = None
    contacts: Contact | None = None
    formations: list[Formation] | None = None
    experiences: list[Experience] | None = None
    competences: list[str] | None = None
    competences_transversales: list[str] | None = None
    langues: list[Langue] | None = None
    centres_interet: list[str] | None = None
    informations_complementaires: list[str] | None = None
    translations: dict[str, PersonneTranslation] | None = None


class PersonneDetail(BaseModel):
    profil: Personne


# ── Projets ──────────────────────────────────────────────────────
class ProjetTranslation(BaseModel):
    titre: str | None = None
    description: str | None = None
    resume: str | None = None
    contenu_md: str | None = None


class Projet(BaseModel):
    slug: str = Field(..., examples=["rouen-portfolio"])
    titre: str = Field(..., examples=["Portfolio data"])
    description: Optional[str] = None
    resume: str | None = None
    contenu_md: str | None = None
    date_realisation: str = Field(..., examples=["2026"])
    contexte_id: str | None = Field(None, examples=["form-esigelec-2024"])
    personne_slugs: list[str] = Field(default_factory=list, examples=[["bruce-wayne"]])
    skills_slugs: list[str] = Field(default_factory=list, examples=[["python", "mongodb"]])
    liens: dict[str, str | None] = Field(default_factory=dict)
    metriques: dict[str, str | int | float] = Field(default_factory=dict)
    images: list[str] = Field(default_factory=list)
    translations: dict[str, ProjetTranslation] = Field(default_factory=dict)


class ProjetPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titre: str | None = None
    description: str | None = None
    resume: str | None = None
    contenu_md: str | None = None
    date_realisation: str | None = None
    contexte_id: str | None = None
    personne_slugs: list[str] | None = None
    skills_slugs: list[str] | None = None
    liens: dict[str, str | None] | None = None
    metriques: dict[str, str | int | float] | None = None
    images: list[str] | None = None
    translations: dict[str, ProjetTranslation] | None = None


# ── Réponses enrichies ───────────────────────────────────────────
class CompetenceUsage(BaseModel):
    type: str
    ref: str
    titre: str


class CompetenceDetail(Competence):
    usages: list[CompetenceUsage] = Field(default_factory=list)


class ProjetSimilaire(BaseModel):
    slug: str
    titre: str
    annee: str | None = None
    score: float | int


class CompetenceLight(BaseModel):
    slug: str
    nom: str
    categorie: Optional[str] = None


class ProjetDetail(Projet):
    competences_detaillees: list[CompetenceLight] = Field(default_factory=list)
    projets_similaires: list[ProjetSimilaire] = Field(default_factory=list)


# ── Schémas pour les agrégations & statistiques ──────────────────
class StatCompetenceProjet(BaseModel):
    competence_slug: str
    nb_projets: int


class StatCategorieCompetence(BaseModel):
    categorie: str
    total: int
    competences: list[CompetenceLight] = Field(default_factory=list)
