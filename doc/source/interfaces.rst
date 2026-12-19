Interfaces de programmation
===========================

Les routes publiques renvoient des pages HTML. L’application ne propose
pas d’API REST. Django appelle les fonctions Python ci-dessous pour
traiter les requêtes.

Routes publiques
----------------

.. list-table::
   :header-rows: 1
   :widths: 42 32 26

   * - Chemin HTTP (GET)
     - Nom Django
     - Résultat
   * - ``/``
     - ``index``
     - Accueil
   * - ``/lettings/``
     - ``lettings:index``
     - Liste des biens
   * - ``/lettings/<letting_id>/``
     - ``lettings:letting``
     - Fiche du bien
   * - ``/profiles/``
     - ``profiles:index``
     - Liste des profils
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - Fiche du profil

Le paramètre ``letting_id`` est un identifiant entier. Le paramètre
``username`` est le nom d’utilisateur associé au profil.

Administration et réponses HTTP
-------------------------------

L’administration Django sous ``/admin/`` utilise notamment ``GET`` pour
afficher les pages et ``POST`` pour soumettre les formulaires.

* **200** — Requête réussie.
* **302** — Redirection, par exemple vers le formulaire de connexion.
* **403** — Action interdite ou échec du contrôle CSRF.
* **404** — Adresse, location ou profil introuvable.
* **500** — Erreur interne du serveur.

Lorsque ``DEBUG=False``, Django utilise les pages personnalisées
``404.html`` et ``500.html``.

Référence des vues Python
-------------------------

Sphinx extrait les signatures et les descriptions suivantes du code source.

Accueil
~~~~~~~

.. autofunction:: oc_lettings_site.views.index

Locations
~~~~~~~~~

.. autofunction:: lettings.views.index

.. autofunction:: lettings.views.letting_detail

Profils
~~~~~~~

.. autofunction:: profiles.views.index

.. autofunction:: profiles.views.profile_detail
