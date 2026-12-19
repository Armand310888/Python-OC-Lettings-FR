Installation
============

Pour développer en local, installer Git, Python 3.12 et pip.
Pour utiliser uniquement Docker Compose, cloner le dépôt puis passer au
:ref:`lancement-docker`.

Cloner le dépôt
---------------

.. code-block:: console

   $ git clone https://github.com/Armand310888/Python-OC-Lettings-FR.git
   $ cd Python-OC-Lettings-FR

Créer et activer l’environnement virtuel
----------------------------------------

**Linux, macOS et WSL (Ubuntu)**

.. code-block:: bash

   python3.12 -m venv .venv
   source .venv/bin/activate

**Windows (PowerShell)**

.. code-block:: powershell

   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1

Installer les dépendances
-------------------------

Depuis le répertoire contenant ``manage.py``, exécuter la commande suivante.

.. code-block:: bash

   python -m pip install -r requirements.txt

Configurer les variables d’environnement
----------------------------------------

Copier ``.env.example`` dans ``.env`` à la racine du dépôt si ce fichier
n’existe pas encore. Générer une clé locale avec la commande suivante.

.. code-block:: bash

   python -c "import secrets; print(secrets.token_urlsafe(64))"

Reporter la valeur obtenue dans ``SECRET_KEY``. Conserver les autres valeurs
par défaut et laisser ``SENTRY_DSN`` vide pour désactiver Sentry.

.. warning::

   Le fichier ``.env`` contient des secrets. Ne jamais le versionner.

Préparer la base et vérifier l’installation
-------------------------------------------

Le dépôt fournit une base SQLite préremplie. Appliquer les migrations en
attente, puis vérifier la configuration Django.

.. code-block:: bash

   python manage.py migrate
   python manage.py check

Le message ``System check identified no issues (0 silenced).`` confirme
la réussite du contrôle. Passer au :doc:`demarrage`.
