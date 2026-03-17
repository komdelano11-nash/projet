from django.contrib import admin
from .models import Administrateur, Produit, Employer, Client, Commande, Facture


# Register your models here.
admin.site.register(Administrateur)
admin.site.register(Produit)
admin.site.register(Employer)
admin.site.register(Client)
admin.site.register(Commande)
admin.site.register(Facture)