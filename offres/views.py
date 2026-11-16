from django.shortcuts import render
from .models import Offre

# Create your views here.
def accueil(request):
    return render(request, 'accueil.html')

def liste_offres(request):

    # On récupère toutes les offres afin de les afficher
    # sur la page principale des annonces.
    offres = Offre.objects.all()

    return render(
        request,
        'offres.html',
        {
            'offres': offres
        }
    )