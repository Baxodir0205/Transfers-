from django.db.models import ExpressionWrapper, F, FloatField, Sum
from django.db.models.functions import Round, Abs
from django.shortcuts import render, get_object_or_404
from django.views import View
from django.views.generic import DetailView

from main.models import Club, Player, Transfer, Season


def home_view(request):
    return render(request, 'index.html')


def clubs(request):
    clubs_list = Club.objects.all()
    country_query = request.GET.get('country')

    if country_query:
        clubs_list = clubs_list.filter(country__name=country_query)

    context = {
        'clubs': clubs_list,
    }
    return render(request, 'clubs.html', context)


def latest_transfers(request):
    last_season = Season.objects.last()

    if last_season:
        transfers = Transfer.objects.filter(season=last_season).order_by('-price')
    else:
        transfers = []

    context = {
        'transfers': transfers
    }
    return render(request, 'latest-transfers.html', context)


def players_view(request):
    players = Player.objects.all().order_by('-price')

    context = {
        'players': players
    }
    return render(request, 'players.html', context)


def tryouts_view(request):
    return render(request, 'tryouts.html')


def u20_players_view(request, pk=None):
    if pk:
        club = get_object_or_404(Club, id=pk)
        players = Player.objects.filter(club=club, age__lte=20).order_by('-price')
    else:
        players = Player.objects.filter(age__lte=20).order_by('-price')

    context = {
        'players': players
    }
    return render(request, 'u20.html', context)


class ClubDetailView(DetailView):
    model = Club
    template_name = 'club_detail.html'
    context_object_name = 'club'


class StatisticsView(View):
    def get(self, request):
        return render(request, 'stats.html')


class Top150AccuratePredictionsView(View):
    def get(self, request):
        transfers = Transfer.objects.filter(
            price__isnull=False,
            price_tft__isnull=False,
            price__gt=0,
            price_tft__gt=0
        ).annotate(
            percent_of_accurate=Round(
                ExpressionWrapper(
                    Abs((F('price') - F('price_tft')) / F('price') * 100),
                    output_field=FloatField()
                ),
                precision=2
            )
        ).order_by('percent_of_accurate')[:150]

        context = {
            'transfers': transfers
        }
        return render(request, 'stats/150-accurate-predictions.html', context)


class TransfersRecordsView(View):
    def get(self, request):
        transfers = Transfer.objects.filter(
            price__isnull=False
        ).order_by('-price')[:50]

        context = {
            'transfers': transfers
        }
        return render(request, 'stats/transfers-records.html', context)


class Top50ClubByExpenditureView(View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_expenditure=Sum('import_transfers__price')
        ).filter(total_expenditure__gt=0).order_by('-total_expenditure')[:50]

        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-expenditure.html', context)


class Top50ClubByIncomeView(View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_income=Sum('transfer__price')
        ).filter(total_income__gt=0).order_by('-total_income')[:50]

        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-income-in-2021.html', context)