"""
Modèles liés aux utilisateurs.
"""

from django.db import models
from django.contrib.auth.models import User


class ProfilUtilisateur(models.Model):
    """
    Informations complémentaires
    associées à un utilisateur.
    """

    ETUDIANT = "etudiant"
    PARTENAIRE = "partenaire"

    ROLES = [
        (ETUDIANT, "Étudiant"),
        (PARTENAIRE, "Partenaire"),
    ]

    utilisateur = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLES,
        default=ETUDIANT
    )

    def __str__(self):
        return (
            f"{self.utilisateur.username} "
            f"({self.role})"
        )