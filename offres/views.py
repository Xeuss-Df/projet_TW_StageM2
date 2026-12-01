from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect

from .models import Offre
from .forms import OffreForm
from utilisateurs.models import ProfilUtilisateur


def accueil(request):
    offres_recentes = Offre.objects.filter(
        statut=Offre.VALIDEE
    ).order_by("-date_publication")[:3]

    return render(
        request,
        "accueil.html",
        {
            "nombre_offres": Offre.objects.filter(
                statut=Offre.VALIDEE
            ).count(),
            "nombre_sources": Offre.objects.filter(
                statut=Offre.VALIDEE
            ).values("source").distinct().count(),
            "offres_recentes": offres_recentes,
        },
    )

def liste_offres(request):
    offres = Offre.objects.filter(
        statut=Offre.VALIDEE
    ).order_by("-date_publication")

    recherche = request.GET.get("q", "").strip()
    ville = request.GET.get("ville", "").strip()
    source = request.GET.get("source", "").strip()

    if recherche:
        offres = offres.filter(
            Q(titre__icontains=recherche)
            | Q(entreprise__icontains=recherche)
            | Q(description__icontains=recherche)
            | Q(ville__icontains=recherche)
        )
    if ville:
        offres = offres.filter(ville__icontains=ville)
    if source:
        offres = offres.filter(source=source)

    return render(
        request,
        "offres.html",
        {
            "offres": offres,
            "recherche": recherche,
            "ville": ville,
            "source_selectionnee": source,
            "sources": Offre.objects.filter(
                statut=Offre.VALIDEE
            ).values_list("source", flat=True).distinct().order_by("source"),
        },
    )


def detail_offre(request, pk):
    offre = get_object_or_404(
        Offre,
        pk=pk,
        statut=Offre.VALIDEE,
    )
    return render(
        request,
        "offres/detail.html",
        {"offre": offre},
    )


@login_required
def ajouter_offre(request):
    profil = getattr(request.user, "profilutilisateur", None)
    if profil is None or profil.role != ProfilUtilisateur.PARTENAIRE:
        raise PermissionDenied

    if request.method == "POST":
        formulaire = OffreForm(request.POST)
        if formulaire.is_valid():
            offre = formulaire.save(commit=False)
            offre.statut = Offre.EN_ATTENTE
            offre.source = "Partenaire"
            offre.auteur = request.user
            offre.save()
            return redirect("liste_offres")
    else:
        formulaire = OffreForm()

    return render(
        request,
        "offres/ajouter_offre.html",
        {"formulaire": formulaire},
    )