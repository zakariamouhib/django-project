from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Pages principale
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('club/', views.club_view, name='club'),
    path('offres/', views.offres_view, name='offres'),
    path('evenements/', views.evenements_view, name='evenements'),
    path('apropos/', views.apropos_view, name='apropos'),
    path('contact/', views.contact_view, name='contact'),
    path('courts/', views.courts_view, name='courts'),
    
    #reservation
    path('create-reservation/', views.create_reservation, name='create_reservation'),
    
    #mes reservation
    path('mes-reservations/', views.mes_reservations_view, name='mes_reservations'),
    
    #anuler reservation
    path('cancel-reservation/<int:reservation_id>/', views.cancel_reservation, name='cancel_reservation'),

    path('profile/', views.profile_view, name='profile'),   
]