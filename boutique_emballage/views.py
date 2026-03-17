
from django.shortcuts import render
from django.shortcuts import get_object_or_404,render


from .models import Administrateur, Produit, Employer, Client, Commande

# Create your views here.

def index(request):
    return render(request, 'boutique_emballage/index.html')

def home(request):

    produits = Produit.objects.all()
    return render(request, 'boutique_emballage/index.html', {"produits":produits})

def store_boite(request, produit_id, produit_type, context):

    produits = get_object_or_404(Produit, pk=produit_id)
    produit_type = Produit.objects.filter(produit_id=produit_type )
    context = {"produit_id":produit_id, "produit_type":produit_type}
    return render(request, 'produit.html', context)


def panier(request, article):

    article = get_object_or_404(Produit, pk=article)
    return render(request, 'panier.html', {"article":article})

def paiement(request, somme):

    if request.method == 'POST':
        prix_U = request.POST.get('prix_U')
        quantite = request.POST.get('quantite')
        total = int(prix_U) * int(quantite)

        
def produits(request):
    produits = Produit.objects.all()
    return render(request, "boutique_emballage/produit.html", {"produits": produits})
