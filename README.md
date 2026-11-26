# StageMaster2

StageMaster2 est une plateforme de veille qui rassemble des offres de stage en
bioinformatique pour les étudiants de Master 2. Le projet met l'accent sur une
interface HTML/CSS responsive, accessible et cohérente, soutenue par Django.

## Fonctionnalités

- Accueil présentant la mission de la plateforme et les offres récentes.
- Liste centralisée des offres validées, avec recherche par mot-clé et filtres
  par ville et par source.
- Deux origines d'offres : soumission par un partenaire ou ajout éditorial d'une
  offre repérée sur une source publique.
- Conservation de la source et du lien original pour les offres externes.
- Validation des offres avant leur publication publique.
- Inscription, connexion, profils étudiant et partenaire.
- Espace partenaire pour suivre le statut de ses offres.
- Interface d'administration pour rechercher, filtrer et modérer les offres.

Les offres externes sont ajoutées par l'administration Django avec leur source
et leur lien d'origine. Le projet ne récupère pas automatiquement les données
des sites tiers.

## Technologies

- HTML5 et CSS3
- Python et Django
- SQLite en développement

## Lancer le projet

```bash
python manage.py migrate
python manage.py runserver
```

La page d'accueil est disponible à `http://127.0.0.1:8000/`. L'administration
Django est accessible à `/admin/` après création d'un compte administrateur
avec `python manage.py createsuperuser`.

## Organisation

- `templates/` : pages HTML et gabarits partagés.
- `static/css/style.css` : styles et mise en page responsive.
- `offres/` : offres, recherche, soumission et modération.
- `utilisateurs/` : inscription, authentification et profils.
- `docs/` : cahier des charges et documents de conception.