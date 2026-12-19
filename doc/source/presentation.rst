Présentation du projet
======================

Orange County Lettings est une société de location de biens immobiliers de vacances.
Son site permet de consulter les locations et les profils des utilisateurs.
Les administrateurs gèrent ces données depuis l’interface Django.

Objectifs
---------

La modernisation de l’application Django vise à réduire la dette technique et
à faciliter la maintenance tout en préservant les données et les fonctionnalités.

* Répartir le code entre trois applications Django.
* Corriger les erreurs et contrôler la qualité du code avec des tests automatisés.
* Surveiller les erreurs et les journaux avec Sentry.
* Distribuer l’application dans une image Docker.
* Automatiser les tests et le déploiement avec GitHub Actions.

Fonctionnalités
---------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Rubrique
     - Actions
   * - Locations
     - Parcourir les biens et consulter leur adresse.
   * - Profils
     - Consulter les coordonnées et la ville préférée d’un utilisateur.
   * - Administration
     - Créer, modifier ou supprimer des données selon ses droits.

Accès
-----

* `Site en production <https://oc-lettings-y58n.onrender.com/>`_
* `Dépôt GitHub <https://github.com/Armand310888/Python-OC-Lettings-FR>`_
* :doc:`utilisation`
