from rest_framework import serializers
from .models import Annonce,Categorie


class AnnonceSerializers(serializers.ModelSerializer):
    class Meta:
        model=Annonce
        fields=['titre','description','prix','status','categorie']

class   ModifierAnnonceSerializers(serializers.ModelSerializer):
    class Meta:
        model=Annonce
        fields=['titre','description','prix']


class CategorieSerializers(serializers.ModelSerializer):
    class Meta:
        model=Categorie
        fields=['nom','id']



class statusSerializers(serializers.ModelSerializer):
    class Meta:
        model=Annonce
        fields=['status']



