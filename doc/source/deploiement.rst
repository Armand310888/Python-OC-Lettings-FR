Déploiement et maintenance
==========================

Infrastructure et pipeline CI/CD
--------------------------------

GitHub héberge le code. GitHub Actions exécute les tâches suivantes dans
l’ordre. Un échec bloque les tâches suivantes.

#. **test** — Sur chaque envoi, exécuter Flake8 et pytest et vérifier
   que la couverture dépasse 80 %.
#. **build** — Sur ``master`` uniquement, construire l’image et la publier
   sur Docker Hub avec le SHA du commit et l’étiquette ``latest``.
#. **deploy** — Demander à Render de déployer l’image identifiée par ce SHA.

Configuration
-------------

La `section Déploiement du README <https://github.com/Armand310888/Python-OC-Lettings-FR#déploiement>`_
détaille les variables GitHub et Render, les secrets et la configuration du service.
Ne jamais versionner les secrets.

Déployer une nouvelle version
-----------------------------

1. Vérifier la qualité du code, les tests et la couverture en local.
2. Enregistrer les modifications dans Git sur ``master``.
3. Exécuter ``git push origin master``.
4. Vérifier le succès des trois tâches dans GitHub Actions (``test``, ``build``, ``deploy``).
5. Attendre le statut **Live** sur Render pour le commit concerné.
6. Contrôler le `site <https://oc-lettings-y58n.onrender.com/>`_, la connexion à
   l’`administration <https://oc-lettings-y58n.onrender.com/admin/>`_ et les styles des pages.

Le succès de ``deploy`` confirme que Render a accepté la demande.
Le remplacement du conteneur peut entraîner une brève interruption.

Gestion des données
-------------------

Render conserve SQLite sur un disque persistant monté dans ``/app/data``.
Au premier démarrage, ``entrypoint.sh`` copie la base initiale, définit
le mot de passe administrateur et supprime les anciennes sessions.
À chaque démarrage, il applique les migrations en attente avant de lancer Gunicorn.

.. _mot-de-passe-docker:

Changer le mot de passe administrateur en local
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modifier ``.env`` ne change pas le mot de passe enregistré dans le volume.
Avec Docker Compose en cours d’exécution, ouvrir un second terminal à la
racine du dépôt et saisir le nouveau mot de passe à l’invite.

.. code-block:: bash

   docker compose exec web python manage.py changepassword admin

Surveillance
------------

* **GitHub Actions** — Identifier la tâche et la commande en échec.
* **Render Logs** — Vérifier les migrations et le démarrage de Gunicorn.
* **Sentry Issues** — Examiner les exceptions non gérées.
* **Sentry Logs** — Filtrer les journaux par environnement et niveau de gravité.

Contrôles de maintenance
------------------------

Depuis la racine du dépôt, activer l’environnement virtuel puis exécuter
les contrôles Django, l’analyse du code et les tests avec couverture.

.. code-block:: bash

   python manage.py check
   flake8
   coverage run -m pytest
   coverage report

Pour exécuter les tests seuls, utiliser ``pytest``. Pour faire évoluer
le schéma SQLite, suivre la procédure de :doc:`donnees`.
