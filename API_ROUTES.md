# API du portfolio

Base URL locale : `http://localhost:8000/api` · Swagger : `http://localhost:8000/docs`

La lecture publique est disponible sans authentification. Les opérations qui modifient la base nécessitent une clé `ADMIN_API_KEY` configurée dans le fichier `.env`.

Pour autoriser une opération dans Swagger (`/docs`), génère une clé avec `python -c "import secrets; print(secrets.token_urlsafe(32))"`, ajoute `ADMIN_API_KEY=<clé>` dans `.env`, puis redémarre l'API. Dans `/docs`, clique sur **Authorize** et colle la clé dans le champ Bearer token. Ne partage pas cette clé et ne la committe pas.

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

### Écriture des profils

- `POST /personnes` : crée un profil complet.
- `PUT /personnes/{slug}` : remplace le profil complet ; le `slug` du corps doit correspondre à l'URL.
- `PATCH /personnes/{slug}` : modifie seulement les champs fournis.
- `DELETE /personnes/{slug}` : supprime un profil. Réponse `409` si un projet le référence.

## Compétences

### `GET /competences`

Retourne les compétences triées par `ordre_affichage`. Chaque entrée indique notamment son `type` (`technique` ou `transversale`) et sa `categorie`.

### `GET /competences/{slug}`

Retourne une compétence et les profils, expériences, formations ou projets qui la référencent.

### `GET /competences/stats/categories`

Retourne les compétences regroupées par catégorie.

### Écriture des compétences

- `POST /competences` : crée une compétence.
- `PUT /competences/{slug}` : remplace la compétence complète ; le `slug` du corps doit correspondre à l'URL.
- `PATCH /competences/{slug}` : modifie seulement les champs fournis.
- `DELETE /competences/{slug}` : supprime une compétence. Réponse `409` si elle est utilisée par un profil, une expérience, une formation ou un projet.

## Projets

### `GET /projets?competence={slug}`

Retourne les projets, avec un filtre optionnel par compétence.

### `GET /projets/stats/competences`

Compte les projets associés à chaque compétence.

### `GET /projets/{slug}`

Retourne un projet avec ses compétences détaillées et jusqu’à trois projets similaires, classés par nombre de compétences partagées.

### `GET /projets/{slug}/similaires?limit=5`

Retourne les projets similaires calculés à partir des compétences communes. `limit` est compris entre 1 et 100.

### Écriture des projets

- `POST /projets` : crée un projet.
- `PUT /projets/{slug}` : remplace le projet complet ; le `slug` du corps doit correspondre à l'URL.
- `PATCH /projets/{slug}` : modifie seulement les champs fournis.
- `DELETE /projets/{slug}` : supprime le projet.

Les créations et modifications vérifient les références aux compétences, profils et contextes de parcours ; une référence absente retourne `422`. Les ressources absentes retournent `404`. Les identifiants publics sont des slugs, jamais des `ObjectId`.
