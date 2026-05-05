from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Court, Reservation
from datetime import datetime

#pages statique 
def home(request):
    return render(request, 'pages/index.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f' Bienvenue {user.username}!')
            return redirect('home')
        else:
            messages.error(request, ' Nom d\'utilisateur ou mot de passe incorrect')
    return render(request, 'pages/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email', '')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Ce nom d\'utilisateur existe déjà')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Compte créé avec succès ! Connectez-vous.')
            return redirect('login')
    return render(request, 'pages/register.html')

def club_view(request):
    return render(request, 'pages/club.html')

def offres_view(request):
    return render(request, 'pages/offres.html')

def evenements_view(request):
    return render(request, 'pages/evenements.html')

def apropos_view(request):
    return render(request, 'pages/apropos.html')

def contact_view(request):
    return render(request, 'pages/contact.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Vous êtes déconnecté')
    return redirect('home')

# ====================== COURTS ======================
def courts_view(request):
    courts = Court.objects.select_related('surface').all().order_by('numero')
    context = {'courts': courts}
    return render(request, 'pages/courts.html', context)

# ====================== RÉSERVATION ======================
@login_required(login_url='/login/')
def create_reservation(request):
    if request.method == 'POST':
        court_id = request.POST.get('court_id')
        date_str = request.POST.get('date')
        heure_debut_str = request.POST.get('heure_debut')
        duree = int(request.POST.get('duree', 60))
        court = get_object_or_404(Court, id=court_id)
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date()
            heure_debut = datetime.strptime(heure_debut_str, '%H:%M').time()
            Reservation.objects.create(
                court=court,
                joueur_nom=request.user.username,
                date=date,
                heure_debut=heure_debut,
                duree=duree,
                statut='confirmee'
            )
            messages.success(request, f' Réservation pour Court {court.numero} créée avec succès !')
        except Exception as e:
            messages.error(request, f' Erreur lors de la réservation: {str(e)}')
    return redirect('courts')

#mes reservation + recherches
@login_required(login_url='/login/')
def mes_reservations_view(request):
    reservations = Reservation.objects.filter(
        joueur_nom=request.user.username
    ).select_related('court__surface').order_by('-date', '-heure_debut')
    
    search_query = request.GET.get('search', '').strip()
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if search_query:
        reservations = reservations.filter(
            Q(joueur_nom__icontains=search_query) |
            Q(court__numero__icontains=search_query)
        )
    if date_from:
        reservations = reservations.filter(date__gte=date_from)
    if date_to:
        reservations = reservations.filter(date__lte=date_to)
    
    context = {
        'reservations': reservations,
        'search_query': search_query,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'pages/mes_reservations.html', context)

#annuler reservation
@login_required(login_url='/login/')
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, joueur_nom=request.user.username)
    reservation.delete()
    messages.success(request, ' Réservation annulée avec succès !')
    return redirect('mes_reservations')

#page de profile
@login_required(login_url='/login/')
def profile_view(request):
    context = {
        'user': request.user,
    }
    return render(request, 'pages/profile.html', context)