from django.urls import path
from . import views

urlpatterns = [
    path('noticias/', views.obtener_noticias, name='noticias'),
]