from django.urls import path
from . import views

# URL-lərin siyahısı
urlpatterns = [
    # Əsas səhifə üçün URL
    path('', views.index, name='index'),
]
