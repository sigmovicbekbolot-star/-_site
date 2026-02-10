from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/<str:city>/', views.weather_api, name='weather_api'), # Жаңы API жолу
]