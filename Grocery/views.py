from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, 'Grocery/home.html')

def shop(request):
    return render(request, 'Grocery/shop.html')

def offers(request):
    return render(request, 'Grocery/offers.html')

def milk(request):
    return render(request, 'Grocery/milk.html')

def dryfruit(request):
    return render(request, 'Grocery/dryfruits.html')

def toys(request):
    return render(request, 'Grocery/toys.html')

def bevrages(request):
    return render(request, 'Grocery/beverages.html')

def categories(request):
    return render(request, 'Grocery/categories.html')