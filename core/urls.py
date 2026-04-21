from django.contrib import admin
from django.urls import path
from main import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home_view, name='home'),
    path('clubs/', views.clubs, name='clubs'),
    path('club/<int:pk>/', views.ClubDetailView.as_view(), name='club_details'),

    path('latest-transfers/', views.latest_transfers, name='latest-transfers'),
    path('players/', views.players_view, name='players'),
    path('tryouts/', views.tryouts_view, name='tryouts'),
    path('u20/', views.u20_players_view, name='u20'),

    path('statistics/', views.StatisticsView.as_view(), name='stats'),

    path(
        'statistics/150-accurate-predictions/',
        views.Top150AccuratePredictionsView.as_view(),
        name='150-accurate-predictions'
    ),

    path(
        'statistics/transfers-records/',
        views.TransfersRecordsView.as_view(),
        name='transfers-records'
    ),

    path(
        'statistics/top-50-clubs-by-expenditure/',
        views.Top50ClubByExpenditureView.as_view(),
        name='top-50-clubs-by-expenditure'
    ),

    path(
        'statistics/top-50-clubs-by-income/',
        views.Top50ClubByIncomeView.as_view(),
        name='top-50-clubs-by-income'
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)