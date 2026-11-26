from django.contrib import admin
from .models import Offre


@admin.register(Offre)
class OffreAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "entreprise",
        "ville",
        "source",
        "statut",
        "date_publication",
    )
    list_filter = ("statut", "source", "date_publication")
    search_fields = ("titre", "entreprise", "ville", "description")
    readonly_fields = ("date_publication",)