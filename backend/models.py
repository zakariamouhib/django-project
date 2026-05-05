from django.db import models
from django.utils.timezone import now

class TypeSurface(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    frequence_entretien_jours = models.PositiveIntegerField(default=30)
    couleur_badge = models.CharField(max_length=20, default='secondary')

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Type de Surface"
        verbose_name_plural = "Types de Surface"


class Court(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    surface = models.ForeignKey(TypeSurface, on_delete=models.CASCADE, related_name='courts')
    est_couvert = models.BooleanField(default=False)
    eclairage = models.BooleanField(default=True)
    est_disponible = models.BooleanField(default=True)
    dernier_entretien = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Court {self.numero} - {self.surface.nom}"

    class Meta:
        verbose_name = "Court"
        verbose_name_plural = "Courts"


class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée'),
    ]

    court = models.ForeignKey(Court, on_delete=models.CASCADE, related_name='reservations')
    joueur_nom = models.CharField(max_length=100)
    date = models.DateField()
    heure_debut = models.TimeField()
    duree = models.PositiveIntegerField(default=60)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='confirmee')
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('court', 'date', 'heure_debut')
        verbose_name = "Réservation"
        verbose_name_plural = "Réservations"

    def __str__(self):
        return f"{self.joueur_nom} - Court {self.court.numero}"