from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Player
from.serializers import PlayerSerializer

# Create your views here.
@api_view(['GET'])
def get_all_players_api(request):
    players = Player.objects.all()
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data,"hell, vasu! This is anu.")

    
@api_view(['POST'])
def insert_player_api(request):
    serializer = PlayerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)     
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def insert_team_api(request):
    serializer = PlayerSerializer(data=request.data,many=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)     
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_player_api(request, pk):
    
    obj = Player.objects.get(pk=pk)  
    serializer = PlayerSerializer(obj, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)      


@api_view(['PATCH'])
def update_partial_player_api(request, pk):
    
    obj = Player.objects.get(pk=pk)  
    serializer = PlayerSerializer(obj, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_player_api(request, pk):
    try:
        obj = Player.objects.get(pk=pk) 
    except Player.DoesNotExist:
        return Response({"error": "Player not found"}, status=status.HTTP_404_NOT_FOUND )                                                                                                                                                                                                                                                                                                                                                                                                                                                               
    obj.delete()
    return Response({"message": "Player deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

        
    

@api_view(['GET'])
def get_player_api(request, pk):

    try:
        obj = Player.objects.get(pk=pk) 
    except Player.DoesNotExist:
     return Response({"error": "Player not found"}, status=status.HTTP_404_NOT_FOUND )                                                                                                                                                                                                                                                                                                                                                                                                                                                               
        
        
    serializer = PlayerSerializer(obj)
    return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['GET'])
def get_players_by_runs(request,runs):
    players = Player.objects.filter(runs__gt=runs)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['GET'])
def  search_players_by_name(request, name):
    players = Player.objects.filter(name__icontains=name)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)








   


    