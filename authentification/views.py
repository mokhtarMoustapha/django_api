from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from .serializers import RegisterSerializers,ConnexionSerializer
from rest_framework.authentication import authenticate
from django.contrib.auth import logout
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def connexion(request):
    serializer=ConnexionSerializer(data=request.data)
    if serializer.is_valid():
        telephone = serializer.validated_data['telephone']
        password = serializer.validated_data['password']
        user = authenticate(request, telephone=telephone, password=password)
        if user is not None:
              refresh = RefreshToken.for_user(user)
              return Response({
                "message": "Connexion réussie",
                "access": str(refresh.access_token),
                "refresh": str(refresh)
               }, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Téléphone ou mot de passe incorrect"}, status=status.HTTP_401_UNAUTHORIZED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def deconnexion(request):
    try:
        refresh_token = request.data.get("refresh")
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({"message": "Déconnexion réussie"}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": "Token invalide ou déjà révoqué"}, status=status.HTTP_400_BAD_REQUEST)

