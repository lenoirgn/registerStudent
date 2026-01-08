from rest_framework import serializers
from .models import Etudiants

class EtudiantsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiants
        fields = ('id', 'nom', 'prenom','nationale','departement')
