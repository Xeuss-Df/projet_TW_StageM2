from django.urls import path
from . import views

urlpatterns = [

    # Liste des offres
    path(
        '',
        views.liste_offres,
        name='liste_offres'
    ),

    # Fiche détaillée d'une offre publiée
    path(
        '<int:pk>/',
        views.detail_offre,
        name='detail_offre'
    ),

    # Création d'une offre
    path(
        'ajouter/',
        views.ajouter_offre,
        name='ajouter_offre'
    ),

]