from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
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
            origine=Offre.EXTERNE,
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
        offre = Offre.objects.get(titre="Stage génomique")
        response = self.client.get(reverse("liste_offres"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Stage génomique")
        self.assertContains(
            response,
            reverse("detail_offre", args=[offre.pk]),
        )
        self.assertContains(response, "Offre externe")
        self.assertContains(response, "SFBI")
        self.assertNotContains(response, "Offre en attente")

    def test_search_filters_by_keyword_and_source(self):
        response = self.client.get(
            reverse("liste_offres"),
            {"q": "génomique", "source": "SFBI"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Stage génomique")
        self.assertNotContains(response, "Offre en attente")

    def test_published_offer_has_a_detailed_page(self):
        offre = Offre.objects.get(titre="Stage génomique")

        response = self.client.get(
            reverse("detail_offre", args=[offre.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Stage génomique")
        self.assertContains(response, "Analyse de données génomiques")
        self.assertContains(response, "mailto:contact@example.com")
        self.assertContains(response, "https://example.com/offre")

    def test_pending_offer_does_not_have_a_public_detail_page(self):
        offre = Offre.objects.get(titre="Offre en attente")

        response = self.client.get(
            reverse("detail_offre", args=[offre.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_external_offer_requires_original_link(self):
        offre = Offre(
            titre="Stage externe",
            entreprise="Institut E",
            ville="Lyon",
            description="Analyse de données",
            email_contact="contact@example.com",
            origine=Offre.EXTERNE,
            source="SFBI",
        )

        with self.assertRaises(ValidationError) as error:
            offre.full_clean()

        self.assertIn("lien_source", error.exception.message_dict)

    def test_external_offer_can_rely_on_original_link_without_contact_email(self):
        offre = Offre(
            titre="Stage externe",
            entreprise="Institut E",
            ville="Lyon",
            description="Analyse de données",
            origine=Offre.EXTERNE,
            source="SFBI",
            lien_source="https://www.sfbi.fr/emplois/offres-en-cours",
            statut=Offre.VALIDEE,
        )

        offre.full_clean()
        offre.save()

        response = self.client.get(
            reverse("detail_offre", args=[offre.pk])
        )
        self.assertContains(response, "Description de l’offre")
        self.assertContains(response, "annonce d’origine")
        self.assertContains(response, "https://www.sfbi.fr/emplois/offres-en-cours")
        self.assertNotContains(response, "mailto:")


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

    def test_partner_submission_still_requires_contact_email(self):
        self.client.force_login(self.partenaire)

        response = self.client.post(
            reverse("ajouter_offre"),
            {
                "titre": "Stage sans email",
                "entreprise": "Laboratoire",
                "ville": "Lille",
                "description": "Description du stage",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Offre.objects.filter(titre="Stage sans email").exists())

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


class AdministrationOffresTests(TestCase):
    def setUp(self):
        self.administrateur = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="test-password-123",
        )
        self.client.force_login(self.administrateur)
        self.url_ajout = reverse("admin:offres_offre_add")

    def donnees_offre_externe(self, **modifications):
        donnees = {
            "titre": "Stage SFBI",
            "entreprise": "Institut F",
            "ville": "Toulouse",
            "description": "Analyse bioinformatique",
            "email_contact": "contact@example.com",
            "origine": Offre.EXTERNE,
            "source": "SFBI",
            "lien_source": "https://www.sfbi.fr/emplois/offres-en-cours",
            "statut": Offre.EN_ATTENTE,
        }
        donnees.update(modifications)
        return donnees

    def test_external_offer_without_source_link_is_rejected(self):
        response = self.client.post(
            self.url_ajout,
            self.donnees_offre_externe(lien_source=""),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Offre.objects.count(), 0)
        self.assertContains(response, "obligatoire pour une offre externe")

    def test_external_offer_is_added_pending_review(self):
        response = self.client.post(
            self.url_ajout,
            self.donnees_offre_externe(),
        )

        offre = Offre.objects.get(titre="Stage SFBI")
        self.assertRedirects(response, reverse("admin:offres_offre_changelist"))
        self.assertEqual(offre.statut, Offre.EN_ATTENTE)
        self.assertEqual(offre.origine, Offre.EXTERNE)
        self.assertEqual(offre.source, "SFBI")

    def test_admin_can_validate_pending_offer_from_list(self):
        from django.contrib.admin.models import CHANGE, LogEntry

        offre = Offre.objects.create(
            titre="Stage à valider",
            entreprise="Institut G",
            ville="Nice",
            description="Analyse bioinformatique",
            email_contact="contact@example.com",
            origine=Offre.EXTERNE,
            source="SFBI",
            lien_source="https://www.sfbi.fr/emplois/offres-en-cours",
        )
        offre_deja_validee = Offre.objects.create(
            titre="Stage déjà validé",
            entreprise="Institut H",
            ville="Lille",
            description="Analyse bioinformatique",
            email_contact="contact@example.com",
            statut=Offre.VALIDEE,
        )

        response = self.client.post(
            reverse("admin:offres_offre_changelist"),
            {
                "action": "valider_offres_selectionnees",
                "_selected_action": [offre.pk, offre_deja_validee.pk],
            },
        )

        offre.refresh_from_db()
        offre_deja_validee.refresh_from_db()
        self.assertRedirects(response, reverse("admin:offres_offre_changelist"))
        self.assertEqual(offre.statut, Offre.VALIDEE)
        self.assertEqual(offre_deja_validee.statut, Offre.VALIDEE)
        entree_historique = LogEntry.objects.get(
            object_id=str(offre.pk),
            user=self.administrateur,
            action_flag=CHANGE,
        )
        self.assertEqual(entree_historique.user, self.administrateur)
        self.assertEqual(entree_historique.action_flag, CHANGE)
        self.assertEqual(
            entree_historique.change_message,
            "Offre validée depuis l'action groupée.",
        )
        self.assertFalse(
            LogEntry.objects.filter(
                object_id=str(offre_deja_validee.pk),
                user=self.administrateur,
                action_flag=CHANGE,
            ).exists()
        )
