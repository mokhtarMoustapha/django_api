from rest_framework import serializers
from .models import Utilisateur




class RegisterSerializers(serializers.ModelSerializer):
    class Meta:
        model=Utilisateur
        fields=['role','telephone','username','password']
    def create(self,validated_data):
        user=Utilisateur.objects.create_user(
            telephone=validated_data['telephone'],
            password=validated_data['password'],
            username=validated_data['username'],
        )
        return user



class ConnexionSerializer(serializers.Serializer):
    telephone = serializers.CharField()
    password = serializers.CharField(write_only=True)