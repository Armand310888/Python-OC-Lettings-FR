## Résumé

Site web d'Orange County Lettings

[Documentation technique](https://orange-county-lettings-apv.readthedocs.io/fr/latest/)

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce dépôt
- Git en ligne de commande
- SQLite en ligne de commande
- Interpréteur Python, version 3.6 ou supérieure

Dans le reste de la documentation sur le développement local, il est supposé que la commande `python` du terminal exécute l'interpréteur Python ci-dessus (à moins qu'un environnement virtuel ne soit activé).

### macOS / Linux

#### Cloner le dépôt

- `cd /path/to/put/project/in`
- `git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git`

#### Créer l'environnement virtuel

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (Si l'étape précédente comporte des erreurs avec un paquet non trouvé sur Ubuntu)
- Activer l'environnement `source venv/bin/activate`
- Confirmer que la commande `python` exécute l'interpréteur Python dans l'environnement virtuel
`which python`
- Confirmer que la version de l'interpréteur Python est la version 3.6 ou supérieure `python --version`
- Confirmer que la commande `pip` exécute l'exécutable pip dans l'environnement virtuel, `which pip`
- Pour désactiver l'environnement, `deactivate`

#### Exécuter le site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements.txt`
- À la première installation, copier `.env.example` dans `.env` à côté de `manage.py`, sans écraser un fichier existant.
- Générer une clé avec `python -c "import secrets; print(secrets.token_urlsafe(64))"` et la renseigner dans `SECRET_KEY` dans `.env`. Ne jamais versionner ce fichier.
- Consulter la section [Surveillance avec Sentry](#surveillance-avec-sentry) ou laisser `SENTRY_DSN` vide pour désactiver la surveillance.
- `python manage.py runserver`
- Aller sur `http://localhost:8000` dans un navigateur.
- Confirmer que le site fonctionne et qu'il est possible de naviguer (vous devriez voir plusieurs profils et locations).

#### Surveillance avec Sentry

Le SDK Sentry est installé avec les dépendances du projet.

##### Configuration

- Créer un compte sur [Sentry](https://sentry.io) et un projet Django.
- Dans `.env`, renseigner le DSN du projet dans `SENTRY_DSN` et définir `SENTRY_ENVIRONMENT=development`.

##### Contrôle des accès

- Limiter l’accès à l’organisation aux utilisateurs autorisés.
- Affecter le projet à une équipe dédiée et vérifier ses membres et leurs droits.
- Dans **Settings → Security & Privacy**, désactiver **Allow Shared Issues**.

##### Vérification

Démarrer ou redémarrer le serveur Django, puis effectuer les vérifications suivantes dans Sentry.

| Pages à ouvrir | Résultat attendu |
|---|---|
| `/lettings/` et `/profiles/` | Messages de niveau `INFO` dans **Logs** |
| `/lettings/9999/` (identifiant inexistant) | Message de niveau `WARNING` dans **Logs** |
| `/sentry-debug/` en local avec `DEBUG=True` | Exception `ZeroDivisionError` dans **Issues** |

#### Analyse du code avec Flake8

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Tests unitaires

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `SENTRY_DSN="" pytest` (désactiver Sentry pendant les tests)

#### Base de données

- `cd /path/to/Python-OC-Lettings-FR`
- Ouvrir une session `sqlite3`
- Se connecter à la base de données `.open oc-lettings-site.sqlite3`
- Afficher les tables dans la base de données `.tables`
- Afficher les colonnes dans le tableau des profils, `pragma table_info(Python-OC-Lettings-FR_profile);`
- Lancer une requête sur la table des profils, `select user_id, favorite_city from
  Python-OC-Lettings-FR_profile where favorite_city like 'B%';`
- `.quit` pour quitter

#### Interface d'administration

- Aller sur `http://localhost:8000/admin`
- Connectez-vous avec l'utilisateur `admin`, mot de passe `Abc1234!`

### Windows

Avec PowerShell, suivre les mêmes étapes en adaptant les commandes.

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1`
- Remplacer `which <commande>` par `(Get-Command <commande>).Path`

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
