from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import User


class Offre(models.Model):
    """
    Représente une offre de stage.
    """

    EN_ATTENTE = "en_attente"
    VALIDEE = "validee"
    REFUSEE = "refusee"

    PARTENAIRE = "partenaire"
    EXTERNE = "externe"

    STATUTS = [
        (EN_ATTENTE, "En attente"),
        (VALIDEE, "Validée"),
        (REFUSEE, "Refusée"),
    ]

    ORIGINES = [
        (PARTENAIRE, "Offre partenaire"),
        (EXTERNE, "Offre externe"),
    ]

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    origine = models.CharField(
        max_length=20,
        choices=ORIGINES,
        default=PARTENAIRE,
    )

    titre = models.CharField(max_length=200)

    entreprise = models.CharField(max_length=200)

    ville = models.CharField(max_length=100)

    description = models.TextField()

    email_contact = models.EmailField(blank=True)

    source = models.CharField(
        max_length=100,
        default="Partenaire"
    )

    lien_source = models.URLField(
        blank=True
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUTS,
        default=EN_ATTENTE
    )

    date_publication = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):
        super().clean()
        if self.origine == self.EXTERNE and not self.lien_source:
            raise ValidationError({
                "lien_source": "Le lien de l'annonce d'origine est obligatoire pour une offre externe."
            })

    def __str__(self):
        return self.titre