from django.shortcuts import render, get_object_or_404
from django import views

from .models import *


class HomeView(views.View):
    def get(self, request):
        return render(request, 'index.html')


class ClubsView(views.View):
    def get(self, request):
        clubs = Club.objects.all()

        country = request.GET.get('country')
        if country:
            clubs = clubs.filter(country__name=country)

        context = {
            'clubs': clubs
        }
        return render(request, 'clubs.html', context)


class ClubView(views.View):
    def get(self, request, pk):
        club = get_object_or_404(Club, id=pk)
        players = club.player_set.order_by('-price')
        context = {
            'club': club,
            'players': players
        }
        return render(request, 'club-details.html', context)


class LatestTransfersView(views.View):
    def get(self, request):
        transfers = Transfer.objects.filter(season=Season.objects.last())
        context = {
            'transfers': transfers
        }
        return render(request, 'latest-transfers.html', context)


class PlayersView(views.View):
    def get(self, request):
        players = Player.objects.order_by('-price')
        context = {
            'players': players
        }
        return render(request, 'players.html', context)


class StatsView(views.View):
    def get(self, request):
        return render(request, 'stats.html')
