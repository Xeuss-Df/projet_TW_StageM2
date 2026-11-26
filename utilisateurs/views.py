"""
Vues liées aux utilisateurs.
"""

from django.shortcuts import render, redirect

from .forms import InscriptionForm
from .models import ProfilUtilisateur
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import ProfilUtilisateur


def inscription(request):

    if request.method == 'POST':

        formulaire = InscriptionForm(request.POST)

        if formulaire.is_valid():

            print("FORMULAIRE VALIDE")

            utilisateur = formulaire.save()

            print("UTILISATEUR :", utilisateur.username)

            ProfilUtilisateur.objects.create(
                utilisateur=utilisateur,
                role=formulaire.cleaned_data["role"]
            )

            return redirect('/')

        else:

            print("ERREURS :")
            print(formulaire.errors)

    else:
        formulaire = InscriptionForm()

    return render(
        request,
        'utilisateurs/inscription.html',
        {
            'formulaire': formulaire
        }
    )
def connexion(request):
    """
    Permet à un utilisateur de se connecter.
    """

    erreur = None

    if request.method == "POST":

        username = request.POST.get("username")

        password = request.POST.get("password")

        utilisateur = authenticate(
            request,
            username=username,
            password=password
        )

        if utilisateur:

            login(request, utilisateur)

            return redirect("/")

        erreur = "Identifiants invalides."

    return render(
        request,
        'utilisateurs/connexion.html',
        {
            "erreur": erreur
        }
    )

def deconnexion(request):
    """
    Déconnecte l'utilisateur.
    """

    logout(request)
    

    return redirect("/")

@login_required
def profil(request):
    """
    Affiche le profil utilisateur.
    """

    profil, created = ProfilUtilisateur.objects.get_or_create(
        utilisateur=request.user,
        defaults={
            "role": "etudiant"
        }
    )

    offres = []
    if profil.role == ProfilUtilisateur.PARTENAIRE:
        from offres.models import Offre

        offres = Offre.objects.filter(
            auteur=request.user
        ).order_by("-date_publication")

    return render(
        request,
        "utilisateurs/profil.html",
        {
            "profil": profil,
            "offres": offres,
        }
    )