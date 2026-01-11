from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.generics import RetrieveAPIView, ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView, \
    GenericAPIView
from rest_framework import viewsets
from .serializers import EtudiantsSerializer
from django.http import JsonResponse
from .models import Etudiants
from rest_framework.mixins import ListModelMixin,RetrieveModelMixin,CreateModelMixin,UpdateModelMixin,DestroyModelMixin
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.
# Function-Based Views (FBV)

def etudiant_list1(request):
    etudiant=Etudiants.objects.all()
    serializer = EtudiantsSerializer(etudiant, many=True)
    return JsonResponse( serializer.data,safe=False)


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


@api_view(["PUT"])
def etudiant_update(request,pk):
    etudiant=get_object_or_404(Etudiants, pk=pk)
    serializer = EtudiantsSerializer(etudiant,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def etudiant_create(request):
    serializer = EtudiantsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
def etudiant_delete(request,pk):
    etudiant=get_object_or_404(Etudiants, pk=pk)
    etudiant.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# Class Based Views (CBV)

class EtudiantsList(ListAPIView):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer

class EtudiantsDetail(RetrieveAPIView):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer
    lookup_field = 'pk'

class EtudiantsCreat(CreateAPIView):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer

class EtudiantsUpdate(UpdateAPIView):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer
    lookup_field = 'pk'

class EtudiantsDelete(DestroyAPIView):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer
    lookup_field = 'pk'



# CBV Mixins

class EtudiantModelMixin(
    GenericAPIView,
    ListModelMixin,
    RetrieveModelMixin,
    CreateModelMixin,
    UpdateModelMixin,
    DestroyModelMixin):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer
    lookup_field = 'pk'


    def get(self,request,*args,**kwargs):
        pk=kwargs.get('pk')
        if pk is not None:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)

    def post(self,request,*args,**kwargs):
        return self.create(request,*args,**kwargs)

    def put(self,request,*args,**kwargs):
        return self.update(request,*args,**kwargs)

    def delete(self,request,*args,**kwargs):
        return self.destroy(request,*args,**kwargs)

class EtudiantsViewset(viewsets.ModelViewSet):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer

class EtudiantsOnlyget(
    viewsets.GenericViewSet,
    ListModelMixin,
    RetrieveModelMixin):
    queryset = Etudiants.objects.all()
    serializer_class = EtudiantsSerializer