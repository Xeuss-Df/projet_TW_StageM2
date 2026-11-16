"""
Formulaires de l'application utilisateurs.
"""

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import ProfilUtilisateur


class InscriptionForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=ProfilUtilisateur.ROLES
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'placeholder': 'Choisissez un identifiant'
        })

        self.fields['email'].widget.attrs.update({
            'placeholder': 'exemple@email.com'
        })

        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Mot de passe'
        })

        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Confirmer le mot de passe'
        })