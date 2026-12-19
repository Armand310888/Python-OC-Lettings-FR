Technologies et architecture
============================

Technologies
------------

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Technologie
     - Rôle
   * - Python 3.12 et Django 5.2
     - Logique applicative, routage et administration
   * - SQLite
     - Stockage relationnel des données
   * - HTML, CSS, JavaScript et Bootstrap
     - Structure, présentation et interactions des pages
   * - Gunicorn et WhiteNoise
     - Serveur WSGI et distribution des fichiers statiques
   * - pytest et pytest-django
     - Tests automatisés avec une base isolée
   * - Coverage.py et Flake8
     - Mesure de la couverture et analyse du code
   * - Sentry
     - Suivi des exceptions et des journaux
   * - Docker et Docker Compose
     - Construction de l’image et exécution locale
   * - GitHub Actions et Docker Hub
     - Automatisation du pipeline et stockage des images
   * - Render
     - Hébergement de l’application et du disque persistant
   * - Sphinx et Read the Docs
     - Génération et hébergement de la documentation

Architecture Django
-------------------

Django suit le modèle MVT (*Model, View, Template*). Le modèle définit
les données, la vue traite la requête et le gabarit produit le HTML.

Pour afficher une location, Django suit ce parcours.

#. Le routeur associe l’URL à la vue ``letting_detail``.
#. La vue recherche la location par son identifiant via le modèle ``Letting``.
#. Elle transmet le titre et l’adresse au gabarit ``lettings/letting.html``.
#. Django renvoie la page au navigateur ou une erreur 404 si le bien est absent.

Structure du projet
-------------------

Les trois premiers répertoires correspondent aux applications Django.

.. code-block:: text

   Python-OC-Lettings-FR/
   ├── oc_lettings_site/     Configuration, routage principal et accueil
   ├── lettings/             Locations et adresses
   ├── profiles/             Profils des utilisateurs
   ├── templates/            Gabarits partagés et pages d’erreur
   ├── static/               Fichiers statiques
   ├── .github/workflows/    Pipeline CI/CD
   ├── doc/                  Documentation Sphinx
   ├── manage.py             Commandes Django
   ├── requirements.txt      Dépendances Python
   ├── Dockerfile            Construction de l’image
   ├── compose.yaml          Exécution locale avec Docker
   └── entrypoint.sh         Initialisation du conteneur
