from django.shortcuts import get_object_or_404

from .serializers import EtudiantsSerializer
from django.http import JsonResponse
from .models import Etudiants
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.
# def etudiant_list(request):
#     etudiant=Etudiants.objects.all()
#     serializer = EtudiantsSerializer(etudiant, many=True)
#     return JsonResponse( serializer.data,safe=False)

@api_view(["GET"])
def etudiant_list(request):
    etudiant=Etudiants.objects.all()
    serializer = EtudiantsSerializer(etudiant, many=True)
    return Response( serializer.data)
@api_view(["GET"])
def etudiant_detail(request,pk):
    etudiant=get_object_or_404(Etudiants, pk=pk)
    serializer = EtudiantsSerializer(etudiant)
    return Response( serializer.data)

