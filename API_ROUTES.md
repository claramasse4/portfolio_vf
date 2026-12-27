# API du portfolio

Base URL locale : `http://localhost:8000/api` · Swagger : `http://localhost:8000/docs`

L’API est en lecture seule. Les contenus sont modifiés dans `data/`, puis importés avec `just seed`.

## Santé

### `GET /health`

```json
{ "status": "ok" }
```

## Profil

### `GET /personnes/{slug}`

Retourne `{ "profil": ... }`. Le profil contient notamment `titre`, `accroche`, `bio`, `disponibilite`, `localisation`, `preferences_travail`, `contacts`, `formations`, `experiences`, `competences`, `competences_transversales`, `langues`, `informations_complementaires` et `centres_interet`. Chaque expérience peut préciser `contrat` et `modalite_travail`.

Exemple de parcours :

```json
{
  "id": "clara-masse-ayvens-2026",
  "type": "stage",
  "structure": "Ayvens Global",
  "lieu": "Amsterdam, Pays-Bas",
  "contrat": "Stage",
  "modalite_travail": "Sur site",
  "poste": "Stagiaire en Data Engineering",
  "debut": "2026-06",
  "fin": "2026-08",
  "missions": ["Inventaire des tables et cartographie des dépendances."],
  "competences": ["snowflake", "databricks", "python"]
}
```

### `GET /personnes`

Retourne la liste des profils.

## Compétences

### `GET /competences`

Retourne les compétences triées par `ordre_affichage`. Chaque entrée indique notamment son `type` (`technique` ou `transversale`) et sa `categorie`.

### `GET /competences/{slug}`

Retourne une compétence et les profils, expériences, formations ou projets qui la référencent.

### `GET /competences/stats/categories`

Retourne les compétences regroupées par catégorie.

## Projets

### `GET /projets?competence={slug}`

Retourne les projets, avec un filtre optionnel par compétence.

### `GET /projets/stats/competences`

Compte les projets associés à chaque compétence.

### `GET /projets/{slug}`

Retourne un projet avec ses compétences détaillées et jusqu’à trois projets similaires, classés par nombre de compétences partagées.

### `GET /projets/{slug}/similaires?limit=5`

Retourne les projets similaires calculés à partir des compétences communes. `limit` est compris entre 1 et 100.

Les ressources absentes retournent `404`. Les identifiants publics sont des slugs, jamais des `ObjectId`.
