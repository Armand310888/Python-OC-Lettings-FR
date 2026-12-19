Base de données et modèles
==========================

L’application utilise l’ORM de Django pour lire et écrire les données dans
SQLite. Chaque modèle possède une clé primaire entière ``id``.

Schéma relationnel
------------------

.. figure:: _static/modeles.svg
   :alt: Une adresse peut avoir une location et un utilisateur peut avoir un profil. Chaque location exige une adresse et chaque profil un utilisateur.
   :width: 100%

   Relations entre les modèles métier et le modèle utilisateur de Django.
   Seuls les principaux champs de l’utilisateur sont représentés.

Modèles et contraintes
----------------------

Les contraintes ci-dessous incluent les validations effectuées par Django.

.. list-table::
   :header-rows: 1
   :widths: 22 35 43

   * - Modèle
     - Champ
     - Type et validation
   * - Address
     - ``number``
     - Entier de 0 à 9 999
   * - Address
     - ``street``, ``city``
     - Texte, 64 caractères maximum par champ
   * - Address
     - ``state``
     - Texte, 2 caractères
   * - Address
     - ``zip_code``
     - Entier de 0 à 99 999
   * - Address
     - ``country_iso_code``
     - Texte, 3 caractères
   * - Letting
     - ``title``
     - Texte, 256 caractères maximum
   * - Letting
     - ``address``
     - Adresse obligatoire et unique
   * - Profile
     - ``user``
     - Utilisateur obligatoire et unique
   * - Profile
     - ``favorite_city``
     - Texte facultatif, 64 caractères maximum

Le modèle natif ``User`` de Django gère l’identité, l’authentification
et les droits d’accès. Son champ ``username`` est unique.

Relations et suppressions
-------------------------

Les deux relations utilisent ``OneToOneField`` avec ``on_delete=models.CASCADE``.

* Chaque location exige une adresse. Une adresse peut être libre ou associée
  à une seule location. Supprimer l’adresse via Django supprime aussi la location.
* Chaque profil exige un utilisateur. Un utilisateur peut avoir au plus un
  profil. Supprimer l’utilisateur via Django supprime aussi son profil.

La suppression d’une location conserve son adresse. Celle d’un profil conserve
le compte utilisateur.

Migrations
----------

Après une modification des modèles, générer les migrations, les examiner puis
les appliquer. Versionner les fichiers de migration avec le code concerné.

.. code-block:: bash

   python manage.py makemigrations
   python manage.py migrate
   python manage.py showmigrations

La dernière commande indique les migrations appliquées par une croix ``[X]``.
