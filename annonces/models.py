from django.db import models
from django.db import models
from authentification.models import Utilisateur

class Categorie(models.Model):
    nom=models.CharField(max_length=50)
    
    def __str__(self):
        return self.nom
    

class Annonce(models.Model):
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.IntegerField()
    image = models.ImageField()
    status = models.CharField(max_length=20, default="en attente")
    vendeur=models.ForeignKey(Utilisateur, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre

