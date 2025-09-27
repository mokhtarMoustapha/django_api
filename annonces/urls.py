from django.urls import path
from .views import *


urlpatterns = [
   path('annonce', liste_annonces, name='liste_annonces'),
   path('annonce/<int:pk>/', detail_annonce, name='detail_annonce'),
   path('modifier/status/<int:pk>', modifier_status, name='modifier_status'),
   path('categorie', liste_categories, name='liste_categories'),
]