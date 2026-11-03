# Journal de bord

## Sprint 1

### Réalisations

- Installation de Django
- Création du projet
- Création de l'application offres
- Configuration des routes
- Mise en place des templates
- Mise en place du CSS
- Création du modèle Offre
- Interface d'administration

### Difficultés rencontrées

#### include non défini

Erreur :

NameError: include is not defined

Solution :

Ajout de :

from django.urls import include

#### CSS non chargé

Cause :

STATICFILES_DIRS non configuré.

Solution :

Ajout du dossier static dans settings.py