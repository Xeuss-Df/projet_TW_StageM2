"""
Formulaires liés aux offres.
"""

from django import forms
from .models import Offre


class OffreForm(forms.ModelForm):
    email_contact = forms.EmailField(
        required=True,
        label="Email de contact",
    )

    class Meta:

        model = Offre

        fields = [
            "titre",
            "entreprise",
            "ville",
            "description",
            "email_contact"
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["titre"].widget.attrs.update({
            "placeholder": "Titre de l'offre"
        })

        self.fields["entreprise"].widget.attrs.update({
            "placeholder": "Nom de l'entreprise ou du laboratoire"
        })

        self.fields["ville"].widget.attrs.update({
            "placeholder": "Ville"
        })

        self.fields["description"].widget.attrs.update({
            "placeholder": "Décrivez le stage proposé"
        })

        self.fields["email_contact"].widget.attrs.update({
            "placeholder": "contact@entreprise.fr"
        })