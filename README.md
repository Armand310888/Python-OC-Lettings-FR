## Résumé

Site web d'Orange County Lettings

[Documentation technique](https://orange-county-lettings-apv.readthedocs.io/fr/latest/)

## Développement local

### Prérequis

- Git et Python 3.12 avec pip et venv.
- SQLite en ligne de commande pour explorer la base (facultatif).

### Cloner le dépôt

```bash
git clone https://github.com/Armand310888/Python-OC-Lettings-FR.git
cd Python-OC-Lettings-FR
```

### Créer et activer l’environnement virtuel

**Linux, macOS et WSL (Ubuntu)**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Exécuter le site

Depuis la racine du dépôt, avec l’environnement virtuel actif, installer les dépendances avec `python -m pip install -r requirements.txt`.

- À la première installation, copier `.env.example` dans `.env` à côté de `manage.py`, sans écraser un fichier existant.
- Générer une clé avec `python -c "import secrets; print(secrets.token_urlsafe(64))"` et la renseigner dans `SECRET_KEY` dans `.env`. Ne jamais versionner ce fichier.
- Consulter la section [Surveillance avec Sentry](#surveillance-avec-sentry) ou laisser `SENTRY_DSN` vide pour désactiver la surveillance.

Appliquer les migrations en attente à la base SQLite fournie, puis démarrer le serveur.

```bash
python manage.py migrate
python manage.py runserver
```

Ouvrir [localhost:8000](http://localhost:8000/) et vérifier les listes de profils et de locations. Utiliser **Ctrl+C** pour arrêter le serveur.

### Surveillance avec Sentry

Le SDK Sentry est installé avec les dépendances du projet.

#### Configuration

- Créer un compte sur [Sentry](https://sentry.io) et un projet Django.
- Dans `.env`, renseigner le DSN du projet dans `SENTRY_DSN` et définir `SENTRY_ENVIRONMENT=development`.

#### Contrôle des accès

- Limiter l’accès à l’organisation aux utilisateurs autorisés.
- Affecter le projet à une équipe dédiée et vérifier ses membres et leurs droits.
- Dans **Settings → Security & Privacy**, désactiver **Allow Shared Issues**.

#### Vérification

Démarrer ou redémarrer le serveur Django, puis effectuer les vérifications suivantes dans Sentry.

| Pages à ouvrir | Résultat attendu |
|---|---|
| `/lettings/` et `/profiles/` | Messages de niveau `INFO` dans **Logs** |
| `/lettings/9999/` (identifiant inexistant) | Message de niveau `WARNING` dans **Logs** |
| `/sentry-debug/` en local avec `DEBUG=True` | Exception `ZeroDivisionError` dans **Issues** |

### Qualité du code et tests

Depuis la racine du dépôt, exécuter `flake8` pour analyser le code et `pytest` pour lancer les tests.
Laisser `SENTRY_DSN` vide pendant les tests. Sous Linux, macOS et WSL, `SENTRY_DSN="" pytest` désactive Sentry pour cette commande uniquement.

### Base de données

Ouvrir la base avec `sqlite3 oc-lettings-site.sqlite3`, puis exécuter les commandes suivantes.

```sql
.tables
PRAGMA table_info(profiles_profile);
SELECT user_id, favorite_city FROM profiles_profile WHERE favorite_city LIKE 'B%';
.quit
```

### Interface d'administration

Pour le serveur Django local uniquement, ouvrir [l’administration](http://localhost:8000/admin/). Se connecter avec l'utilisateur `admin`, mot de passe `Abc1234!`

## Déploiement

### Pipeline CI/CD

Dans [GitHub Actions](.github/workflows/ci-cd.yml), chaque tâche doit réussir pour que la suivante démarre.

| Tâche | Déclenchement | Action |
|---|---|---|
| `test` | Chaque envoi sur une branche | Exécuter Flake8 et pytest, puis vérifier que la couverture dépasse 80 % |
| `build` | Envoi sur `master` | Publier l’image sur Docker Hub avec deux étiquettes, le SHA du commit et `latest` |
| `deploy` | Envoi sur `master` | Demander à Render de déployer l’image correspondant au SHA du commit |

### Configuration requise

Utiliser un dépôt public Docker Hub nommé `oc-lettings`. Dans GitHub, renseigner les paramètres suivants sous **Settings → Secrets and variables → Actions**.

| Nom | Type | Valeur |
|---|---|---|
| `DOCKERHUB_USERNAME` | Variable | Nom d’utilisateur Docker Hub |
| `DOCKERHUB_TOKEN` | Secret | Jeton Docker Hub avec droits de lecture et d’écriture |
| `RENDER_DEPLOY_HOOK` | Secret | URL de déploiement du service Render (**Deploy Hook**) |

Sur Render, créer un service web à partir de l’image `docker.io/<DOCKERHUB_USERNAME>/oc-lettings:<commit-sha>` (**Existing Image**).
Monter un disque persistant sur `/app/data` pour SQLite et définir **Health Check Path** sur `/`.
Laisser GitHub Actions seul déclencher les déploiements automatiques.

| Variable Render | Valeur |
|---|---|
| `SECRET_KEY` | Clé unique à générer pour la production |
| `DEBUG` | `False` |
| `USE_HTTPS` | `True` |
| `ALLOWED_HOSTS` | `oc-lettings-y58n.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | `https://oc-lettings-y58n.onrender.com` |
| `DJANGO_SUPERUSER_PASSWORD` | Mot de passe initial du compte `admin`, propre à la production |
| `SENTRY_DSN` | DSN du projet Sentry |
| `SENTRY_ENVIRONMENT` | `production` |

### Déployer une mise à jour

1. Envoyer les modifications avec `git push origin master`.
2. Vérifier les trois tâches dans GitHub Actions. Le succès de `deploy` confirme que Render a accepté la demande.
3. Attendre le statut **Live** sur Render, puis vérifier le [site](https://oc-lettings-y58n.onrender.com/) et l’[administration](https://oc-lettings-y58n.onrender.com/admin/).

### Exécution locale avec Docker Compose

À la racine du dépôt, copier `.env.example` dans `.env` si nécessaire. Renseigner les valeurs locales de `SECRET_KEY` et `DJANGO_SUPERUSER_PASSWORD`.
Exécuter `docker compose up` pour télécharger et démarrer la dernière image, puis ouvrir [localhost:8000](http://localhost:8000/).

Le volume local conserve la base SQLite. Après l’initialisation, modifier `.env` ne change plus le mot de passe du compte `admin`.
Pour le réinitialiser, exécuter cette commande dans un autre terminal pendant que le conteneur fonctionne.

```bash
docker compose exec web python manage.py changepassword admin
```
