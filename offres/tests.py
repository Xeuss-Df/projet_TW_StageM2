from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from utilisateurs.models import ProfilUtilisateur
from .models import Offre


class ListeOffresTests(TestCase):
    def setUp(self):
        Offre.objects.create(
            titre="Stage génomique",
            entreprise="Institut A",
            ville="Paris",
            description="Analyse de données génomiques",
            email_contact="contact@example.com",
            source="SFBI",
            lien_source="https://example.com/offre",
            statut=Offre.VALIDEE,
        )
        Offre.objects.create(
            titre="Offre en attente",
            entreprise="Institut B",
            ville="Lyon",
            description="Offre non publiée",
            email_contact="contact@example.com",
            statut=Offre.EN_ATTENTE,
        )

    def test_only_validated_offers_are_public(self):
        response = self.client.get(reverse("liste_offres"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Stage génomique")
        self.assertContains(response, "SFBI")
        self.assertContains(response, "https://example.com/offre")
        self.assertNotContains(response, "Offre en attente")

    def test_search_filters_by_keyword_and_source(self):
        response = self.client.get(
            reverse("liste_offres"),
            {"q": "génomique", "source": "SFBI"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Stage génomique")
        self.assertNotContains(response, "Offre en attente")


class SoumissionOffreTests(TestCase):
    def setUp(self):
        self.partenaire = User.objects.create_user(
            username="partenaire",
            password="test-password-123",
        )
        ProfilUtilisateur.objects.create(
            utilisateur=self.partenaire,
            role=ProfilUtilisateur.PARTENAIRE,
        )
        self.etudiant = User.objects.create_user(
            username="etudiant",
            password="test-password-123",
        )
        ProfilUtilisateur.objects.create(
            utilisateur=self.etudiant,
            role=ProfilUtilisateur.ETUDIANT,
        )

    def test_student_cannot_submit_an_offer(self):
        self.client.force_login(self.etudiant)

        response = self.client.get(reverse("ajouter_offre"))

        self.assertEqual(response.status_code, 403)

    def test_partner_submission_is_pending_and_owned_by_partner(self):
        self.client.force_login(self.partenaire)

        response = self.client.post(
            reverse("ajouter_offre"),
            {
                "titre": "Stage transcriptomique",
                "entreprise": "Laboratoire C",
                "ville": "Lille",
                "description": "Analyse de données transcriptomiques",
                "email_contact": "contact@example.com",
            },
        )

        offre = Offre.objects.get(titre="Stage transcriptomique")
        self.assertRedirects(response, reverse("liste_offres"))
        self.assertEqual(offre.statut, Offre.EN_ATTENTE)
        self.assertEqual(offre.auteur, self.partenaire)

    def test_partner_profile_shows_submitted_offer_status(self):
        Offre.objects.create(
            titre="Stage en attente",
            entreprise="Institut D",
            ville="Rennes",
            description="Analyse de données",
            email_contact="contact@example.com",
            auteur=self.partenaire,
            statut=Offre.EN_ATTENTE,
        )
        self.client.force_login(self.partenaire)

        response = self.client.get(reverse("profil"))

        self.assertContains(response, "Stage en attente")
        self.assertContains(response, "En attente")
