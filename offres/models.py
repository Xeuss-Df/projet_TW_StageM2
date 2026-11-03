from django.db import models

# Create your models here.
from django.db import models

class Offre(models.Model):
    titre = models.CharField(max_length=200)
    entreprise = models.CharField(max_length=200)
    ville = models.CharField(max_length=100)

    description = models.TextField()

    email_contact = models.EmailField()

    date_publication = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.titre