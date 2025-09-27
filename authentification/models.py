from django.db import models
from django.contrib.auth.models import AbstractUser

class Utilisateur(AbstractUser):
    username = models.CharField(max_length=150, unique=False, blank=True, null=True)
    ROLE_CHOICES =[
        ('ADMIN','Admin'),
        ('CLIENT','Client')
    ]

    role=models.CharField(max_length=50,choices=ROLE_CHOICES,default='CLIENT')
    telephone=models.IntegerField(unique=True)
    USERNAME_FIELD = 'telephone'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return f"{self.telephone}"
        # return f"{self.telephone}({self.get_role_display()})"





