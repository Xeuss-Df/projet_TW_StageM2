from django.urls import path
from . import views

urlpatterns = [

    # Liste des offres
    path(
        '',
        views.liste_offres,
        name='liste_offres'
    ),

    # Création d'une offre
    path(
        'ajouter/',
        views.ajouter_offre,
        name='ajouter_offre'
    ),

]