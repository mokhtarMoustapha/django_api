from django.urls import path
from .views import *


urlpatterns = [
   path('register',register , name='register'),
   path('login',connexion , name='connexion'),
   path('deconnexion',deconnexion , name='deconnexion'),
   
]