from django.contrib import admin
from django.contrib.admin.models import CHANGE, LogEntry
from django.contrib import messages
from django.utils.translation import ngettext
from .models import Offre


@admin.register(Offre)
class OffreAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "entreprise",
        "ville",
        "origine",
        "source",
        "statut",
        "date_publication",
    )
    list_filter = ("statut", "origine", "source", "date_publication")
    search_fields = ("titre", "entreprise", "ville", "description")
    readonly_fields = ("date_publication",)
    fieldsets = (
        ("Informations sur l'offre", {
            "fields": ("titre", "entreprise", "ville", "description", "email_contact")
        }),
        ("Provenance et modération", {
            "fields": ("origine", "source", "lien_source", "statut", "auteur"),
            "description": (
                "Pour une offre externe, indiquez la source (par exemple SFBI) "
                "et le lien exact de l'annonce. Toute offre reste en attente "
                "jusqu'à sa validation."
            ),
        }),
        ("Publication", {
            "fields": ("date_publication",)
        }),
    )
    actions = ("valider_offres_selectionnees",)

    @admin.action(description="Valider les offres sélectionnées")
    def valider_offres_selectionnees(self, request, queryset):
        offres_en_attente = queryset.filter(statut=Offre.EN_ATTENTE)
        offres_a_valider = list(offres_en_attente)
        nombre = offres_en_attente.update(statut=Offre.VALIDEE)
        if nombre:
            LogEntry.objects.log_actions(
                user_id=request.user.pk,
                queryset=offres_a_valider,
                action_flag=CHANGE,
                change_message="Offre validée depuis l'action groupée.",
            )
        self.message_user(
            request,
            ngettext(
                "%d offre a été validée.",
                "%d offres ont été validées.",
                nombre,
            ) % nombre,
            messages.SUCCESS,
        )