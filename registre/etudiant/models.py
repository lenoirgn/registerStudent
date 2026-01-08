from django.db import models

# Create your models here.
class Etudiants(models.Model):
    nom = models.CharField(max_length=200)
    prenom = models.CharField(max_length=200)
    INE = models.CharField(max_length=200)
    mail = models.EmailField(max_length=200)
    phone = models.CharField(max_length=200)
    nationale = models.CharField(max_length=200)
    date_de_naissance = models.DateField()
    date_debut = models.DateField()
    departement = models.CharField(max_length=200)
    moyenne = models.FloatField()
    photo = models.ImageField(upload_to='etudiants_photos/',blank=True,null=True)

    def __str__(self):
        return self.nom