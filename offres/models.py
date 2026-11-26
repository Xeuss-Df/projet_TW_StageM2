from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Offre(models.Model):
    """
    Représente une offre de stage.
    """

    EN_ATTENTE = "en_attente"
    VALIDEE = "validee"
    REFUSEE = "refusee"

    STATUTS = [
        (EN_ATTENTE, "En attente"),
        (VALIDEE, "Validée"),
        (REFUSEE, "Refusée"),
    ]

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    titre = models.CharField(max_length=200)

    entreprise = models.CharField(max_length=200)

    ville = models.CharField(max_length=100)

    description = models.TextField()

    email_contact = models.EmailField()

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

    def __str__(self):
        return self.titre