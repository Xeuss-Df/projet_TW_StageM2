# Architecture Métier

## Présentation

StageMaster2 est une plateforme collaborative dédiée aux étudiants de Master 2 Bioinformatique.

L'objectif est de centraliser les offres de stage proposées par :

- des entreprises ;
- des laboratoires ;
- des centres hospitaliers ;
- des startups ;
- des anciens étudiants.

Toutes les offres sont soumises à validation avant publication.

---

# Acteurs

## Étudiant

### Description

Utilisateur recherchant un stage.

### Permissions

- consulter les offres validées ;
- rechercher des offres ;
- gérer son profil.

### Restrictions

- ne peut pas publier d'offres.

---

## Partenaire

### Description

Structure proposant des stages.

### Exemples

- entreprise ;
- laboratoire ;
- startup ;
- CHU ;
- ancien étudiant.

### Permissions

- créer un compte ;
- soumettre une offre ;
- consulter ses offres ;
- consulter le statut de ses offres.

### Restrictions

- ne publie pas directement.

---

## Administrateur

### Description

Responsable de la modération.

### Permissions

- consulter toutes les offres ;
- valider une offre ;
- refuser une offre ;
- gérer les utilisateurs.

---

# Cycle de vie d'une offre

Nouvelle offre
      |
      V
EN_ATTENTE
      |
      V
Administrateur
      |
+-----+-----+
|           |
V           V

VALIDEE   REFUSEE

|
V

Publiée sur la plateforme

---

# États possibles

## EN_ATTENTE

Offre soumise par un partenaire.

Visible uniquement par les administrateurs.

## VALIDEE

Offre validée.

Visible à tous les étudiants.

## REFUSEE

Offre refusée.

Invisible sur le site public.

---

# Règles métier

## Règle 1

Une offre ne peut être publiée que par un partenaire authentifié.

## Règle 2

Une offre doit être validée avant apparition publique.

## Règle 3

Les étudiants ne peuvent pas publier d'offres.

## Règle 4

Un administrateur peut modifier le statut d'une offre.

## Règle 5

Seules les offres liées à la bioinformatique sont acceptées.