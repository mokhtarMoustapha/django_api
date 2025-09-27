from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from .models import Annonce,Categorie
from rest_framework.permissions import IsAuthenticated,AllowAny
from .permissions import IsAdmin
from .pagination import AnnonceLimitOffsetPagination,AnnoncePageNumberPagination
from .serializers import AnnonceSerializers,CategorieSerializers,statusSerializers,ModifierAnnonceSerializers
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from rest_framework.decorators import api_view

def est_admin(user):
    return user.IsAuthenticated and user.role == 'ADMIN'
def user_proprietaire(request, annonce):
    return annonce.vendeur == request.user

#Ajouter des Annonces et voir listes des Annonces//////////////////////////////////////////////////////////////////////////// 
# # @swagger_auto_schema(
# #     method='get',  # the HTTP method
# #     operation_id="ajouter et afficher annonce"
# #     operation_description="Say hello",
# #     responses={200: "A hello message"}
# )
@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def liste_annonces(request):
    if request.method=='GET':
           annonces=Annonce.objects.filter(vendeur=request.user).order_by("id")
           paginator=AnnoncePageNumberPagination()
           result_page=paginator.paginate_queryset(annonces,request)
           serializer=AnnonceSerializers(result_page,many=True)
           return paginator.get_paginated_response(serializer.data)
    elif request.method=='POST':
        serializer=AnnonceSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
# Ajouter des Categorie et voir les listes des Categories/////////////////////////////////////////////////////////////////////
@api_view(['POST','GET'])
@permission_classes([IsAuthenticated])
def liste_categories(request):
    if request.method=='GET':
        annonces=Categorie.objects.all().order_by('pk')
        serializers=CategorieSerializers(annonces,many=True)
        return Response(serializers.data)
    if request.method=='POST':
        serializers=CategorieSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data,status=status.HTTP_201_CREATED)
        return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
# les operations sur Annonce /////////////////////////////////////////////////////////////////////////////////////////////////////////
@api_view(['GET','PUT','DELETE'])
@permission_classes([IsAuthenticated])
def detail_annonce(request, pk):
    try:
        annonce = Annonce.objects.get(pk=pk)
    except Annonce.DoesNotExist:
        return Response({'error': 'Annonce non trouvée'}, status=404)
    if request.method=='GET':
        if not user_proprietaire(request,annonce):
          return Response("Accès non autorisé. Seulement leur proprietaire peuvent voir leur detail",status=status.HTTP_400_BAD_REQUEST)
        serializers=AnnonceSerializers(annonce)
        return Response(serializers.data)
    elif request.method == 'PUT':
        if not user_proprietaire(request,annonce):
          return Response("Accès non autorisé. Seulement leur proprietaire peuvent modifier",status=status.HTTP_400_BAD_REQUEST)
        serializer = ModifierAnnonceSerializers(annonce, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    if request.method=="DELETE":
        if not user_proprietaire(request,annonce):
           return Response("Accès non autorisé. Seulement leur proprietaire peuvent supprimer",status=status.HTTP_400_BAD_REQUEST)
        annonce.delete()
        return Response("supprimer avec success",status=status.HTTP_201_CREATED)


# Modification de status dAnnonce//////////////////////////////////////////////////////////////////////////////////////////////////////
@api_view(['PUT'])
@permission_classes([IsAuthenticated,IsAdmin])
def modifier_status(request, pk):
    try:
     annonce = Annonce.objects.get(id=pk)
    except Annonce.DoesNotExist:
        return Response({"error": "Annonce introuvable"}, status=status.HTTP_404_NOT_FOUND)
    nouveau_statut = request.data.get("status")
    if nouveau_statut not in ["en attente", "actif", "rejete"]:
        return Response({"error": "Statut invalide"}, status=status.HTTP_400_BAD_REQUEST)
    serializer = statusSerializers(instance=annonce, data={"status": nouveau_statut}, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Statut modifié avec succès"}, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)





   



  
    










    


