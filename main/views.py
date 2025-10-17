from django.shortcuts import render, get_object_or_404
from main.models import *
from transfers.models import *


def home(request):
    return render(request, "index.html")


def clubs_view(request):
    clubs = Club.objects.all()
    country_query = request.GET.get('country')
    if country_query:
        clubs = clubs.filter(country__id=country_query)

    context = {
        'clubs': clubs,
    }

    return render(request, "clubs.html", context=context)


def latest_view(request):
    last_season = Season.objects.order_by('name').last()
    if last_season is None:
        transfers = Transfer.objects.none()
    else:
        transfers = (Transfer.objects.filter(season=last_season).order_by('-price'))[:3]
    context = {
        'last_season': last_season,
        'transfers': transfers,
    }
    return render(request, 'latest-transfers.html', context=context)


def players_view(request):
    players = Player.objects.all()

    context = {
        'players': players,
    }

    return render(request, "players.html", context=context)


def players_20_view(request):
    players = Player.objects.filter(age__lte=20)

    context = {
        'players': players,
    }

    return render(request, "U-20 players.html", context=context)

def stat_view(request):
    return render(request,'stats.html')

def tryouts_view(request):
    return render(request, 'tryouts.html')

def about_view(request):
    return render(request, 'about.html')

def country_view(request, pk):
    countrylar = Country.objects.all()

    context = {
        'countrylar':countrylar,

    }

    return render(request, "base.html", context=context)