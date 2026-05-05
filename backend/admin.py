from django.contrib import admin
from django.db.models import Count
from django.utils import timezone
from .models import TypeSurface, Court, Reservation

@admin.register(TypeSurface)
class TypeSurfaceAdmin(admin.ModelAdmin):
    list_display = ('nom', 'frequence_entretien_jours', 'couleur_badge')
    search_fields = ('nom',)

@admin.register(Court)
class CourtAdmin(admin.ModelAdmin):
    list_display = ('numero', 'surface', 'est_couvert', 'eclairage', 'est_disponible', 'dernier_entretien')
    list_filter = ('surface', 'est_couvert', 'eclairage', 'est_disponible')
    search_fields = ('numero',)
    list_editable = ('est_disponible', 'dernier_entretien')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('court', 'joueur_nom', 'date', 'heure_debut', 'duree', 'statut', 'cree_le')
    list_filter = ('statut', 'date', 'court__surface')
    search_fields = ('joueur_nom', 'court__numero')
    date_hierarchy = 'date'
    list_editable = ('statut',)

# dashboard statisticque
class CustomAdminSite(admin.AdminSite):
    site_header = "Zaak Tennis Academy - Administration"
    site_title = "Gestion du Club"
    index_title = "Tableau de bord"

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}

        total_reservations = Reservation.objects.count()
        reservations_this_month = Reservation.objects.filter(date__month=timezone.now().month).count()
        occupied_courts = Court.objects.filter(est_disponible=False).count()
        total_courts = Court.objects.count()
        occupation_rate = round((occupied_courts / total_courts * 100), 1) if total_courts > 0 else 0

        extra_context.update({
            'total_reservations': total_reservations,
            'reservations_this_month': reservations_this_month,
            'occupied_courts': occupied_courts,
            'total_courts': total_courts,
            'occupation_rate': occupation_rate,
        })

        return super().index(request, extra_context)

# Remplacer l’admin par défaut
admin.site = CustomAdminSite()
admin.site.register(TypeSurface, TypeSurfaceAdmin)
admin.site.register(Court, CourtAdmin)
admin.site.register(Reservation, ReservationAdmin)