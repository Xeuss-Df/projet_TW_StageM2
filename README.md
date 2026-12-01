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
- Distinction visible entre les offres partenaires et les offres externes.
- Conservation de la source et du lien original pour les offres externes.
- Validation des offres avant leur publication publique.
- Inscription, connexion, profils étudiant et partenaire.
- Espace partenaire pour suivre le statut de ses offres.
- Interface d'administration pour rechercher, filtrer et modérer les offres.
- Fiche détaillée pour chaque offre publiée, avec description complète et accès à la source ou au contact.

Les offres externes sont ajoutées par l'administration Django avec leur source
et leur lien d'origine. Le lien est obligatoire pour cette catégorie. Elles
restent en attente avant validation et publication. Le projet ne récupère pas
automatiquement les données des sites tiers.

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

Pour charger le lot initial de 30 annonces SFBI (snapshot du 1 décembre 2026),
appliquer d'abord les migrations puis lancer :

```bash
python manage.py loaddata offres_sfbi_2026
```

Les annonces sont importées en attente et ne sont donc pas visibles du public
avant validation dans l'administration. Les dates limites et les détails complets
restent consultables sur chaque annonce source ; aucun email n'est inventé.

Pour valider le lot dans l'administration, filtrez les offres sur « En attente »,
« Offre externe » et « SFBI », sélectionnez les annonces, puis choisissez
« Valider les offres sélectionnées ». Chaque offre conserve sa source et son lien
d'origine. L'historique de l'administration enregistre également l'administrateur
et la date de chaque validation groupée.

## Organisation

- `templates/base.html` : structure HTML commune, navigation, pied de page et chargement CSS.
- `templates/includes/` : en-tête et pied de page extraits du gabarit commun.
- `templates/accueil.html`, `templates/offres.html` : contenu des pages principales.
- `templates/utilisateurs/` : pages de connexion, inscription et profil.
- `templates/partials/` : fragments HTML réutilisés, comme la provenance d'une offre.
- `static/css/base.css` : palette, règles globales et navigation.
- `static/css/home.css` : accueil et composants de présentation.
- `static/css/offers.css` : catalogue et formulaire de recherche.
- `static/css/forms-profile.css` : formulaires et espace utilisateur.
- `static/css/footer.css` : pied de page.
- `static/css/responsive.css` : adaptations tablette, mobile et réduction des animations.
- `offres/` : offres, recherche, soumission et modération.
- `utilisateurs/` : inscription, authentification et profils.
- `docs/` : cahier des charges et documents de conception.

### Comment lire le HTML et le CSS

1. Commencer par `templates/base.html` pour voir la structure commune des pages.
2. Le gabarit inclut `templates/includes/site_header.html` et
   `templates/includes/site_footer.html`. On modifie ces fragments une seule
   fois pour mettre à jour toutes les pages.
3. Ouvrir le gabarit de la page étudiée. `{% extends "base.html" %}` signifie
   qu'il réutilise la structure de base ; `{% block content %}` remplit la zone
   réservée à son contenu.
4. Repérer une classe HTML, par exemple `filter-panel`, puis chercher cette
   classe dans `offers.css`. `responsive.css` contient les règles adaptées aux
   écrans plus petits.

### Le parcours d'une requête dans Django

1. **URL** — `stage_master2/urls.py` associe une adresse, telle que `/offres/`,
   au fichier d'URL de l'application `offres/urls.py`.
2. **Vue** — `offres/views.py` reçoit la requête, demande les données utiles à
   la base via le modèle `Offre`, puis prépare un contexte.
3. **Gabarit** — Django envoie le contexte à `templates/offres.html`. Les
   expressions `{{ variable }}` affichent les données, et les balises `{% for %}`
   parcourent les offres.
4. **Structure commune** — `{% extends "base.html" %}` ajoute le contenu de la
   page à la structure partagée. Les balises `{% include %}` insèrent un
   fragment HTML réutilisable.
5. **CSS** — `{% load static %}` et `{% static "css/..." %}` produisent les
   adresses des feuilles de style servies par Django.

Pour t'exercer, change d'abord un texte dans un gabarit, puis sa classe CSS.
La vue Django n'a besoin d'être modifiée que si le contenu ou les données
transmises à la page doivent changer.