import datetime


from django.db import models  
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.



class Administrateur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=200)
    
class Produit(models.Model):
    code = models.CharField(max_length=100, unique=True)
    nom = models.CharField(max_length=200)
    prix = models.IntegerField()
    description = models.CharField(max_length=300, default="produit")
    categorie = models.CharField(max_length=100)
    statut = models.CharField(max_length=100, default="disponible")

class Employer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=200)
    
class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=200)

class Facture(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    date_facture = models.DateTimeField(default=timezone.now)
    montant_total = models.IntegerField()

    

class Commande(models.Model):
    quantite = models.IntegerField()
    date_commande = models.DateTimeField(default=timezone.now)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    facture = models.ForeignKey(Facture, on_delete=models.CASCADE)





    
