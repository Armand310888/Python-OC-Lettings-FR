Démarrage rapide
================

Choisir un seul mode à la fois. Les deux utilisent le port local 8000.

Développer avec Django
----------------------

Après l’:doc:`installation`, garder l’environnement virtuel actif et lancer
le serveur depuis la racine du dépôt.

.. code-block:: bash

   python manage.py runserver

Arrêter le serveur avec **Ctrl+C**.

.. _lancement-docker:

Lancer l’image publiée avec Docker Compose
------------------------------------------

Installer Docker avec Docker Compose et démarrer Docker. À la racine du dépôt,
copier ``.env.example`` dans ``.env`` si nécessaire. Définir une clé locale
``SECRET_KEY`` et un mot de passe ``DJANGO_SUPERUSER_PASSWORD``.

.. code-block:: bash

   docker compose up

Cette commande récupère l’image ``armand310888/oc-lettings:latest`` sur
Docker Hub. Les modifications locales du code ne sont pas incluses.

Pour arrêter et supprimer le conteneur tout en conservant les données,
exécuter dans un second terminal à la racine du dépôt.

.. code-block:: bash

   docker compose down

Accéder au site
---------------

* `Accueil <http://localhost:8000/>`_
* `Locations <http://localhost:8000/lettings/>`_
* `Profils <http://localhost:8000/profiles/>`_
* `Administration <http://localhost:8000/admin/>`_

Se connecter à l’administration
-------------------------------

* **Django** — Utiliser les identifiants de développement du
  `README <https://github.com/Armand310888/Python-OC-Lettings-FR#interface-dadministration>`_.
* **Docker Compose** — Utiliser ``admin`` et le mot de passe défini lors
  de la première initialisation du volume. Pour le changer, consulter
  :ref:`mot-de-passe-docker`.

La base du dépôt, le volume Docker local et le disque de production sont indépendants.
