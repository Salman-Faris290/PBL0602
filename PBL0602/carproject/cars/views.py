from django.shortcuts import render, redirect, get_object_or_404
from .models import TBCarsWeb

APP_TYPE = 'Web Service - Django'

# ── INDEX ─────────────────────────────────────────────────────────────────────
def index(request):
    return render(request, 'cars/index.html', {'appType': APP_TYPE})

# ── CREATE ────────────────────────────────────────────────────────────────────
def createcar(request):
    if request.method == 'POST':
        TBCarsWeb.objects.create(
            carname  = request.POST.get('carName'),
            carbrand = request.POST.get('carBrand'),
            carmodel = request.POST.get('carModel'),
            carprice = request.POST.get('carPrice'),
        )
        return redirect('readcar')
    return render(request, 'cars/createcar.html', {'appType': APP_TYPE})

# ── READ ──────────────────────────────────────────────────────────────────────
def readcar(request):
    rows = TBCarsWeb.objects.all()
    return render(request, 'cars/readcar.html', {'rows': rows, 'appType': APP_TYPE})

# ── UPDATE ────────────────────────────────────────────────────────────────────
def updatecar(request):
    rows = TBCarsWeb.objects.all()
    return render(request, 'cars/updatecar.html', {'rows': rows, 'appType': APP_TYPE})

def updatecarsave(request):
    if request.method == 'POST':
        car = get_object_or_404(TBCarsWeb, id=request.POST.get('carId'))
        car.carname  = request.POST.get('carName')
        car.carbrand = request.POST.get('carBrand')
        car.carmodel = request.POST.get('carModel')
        car.carprice = request.POST.get('carPrice')
        car.save()
    return redirect('readcar')

# ── DELETE ────────────────────────────────────────────────────────────────────
def deletecar(request):
    return render(request, 'cars/deletecar.html', {'appType': APP_TYPE})

def deletecarsave(request):
    if request.method == 'POST':
        TBCarsWeb.objects.filter(carname=request.POST.get('carName')).delete()
    return redirect('readcar')

# ── SEARCH ────────────────────────────────────────────────────────────────────
def searchcar(request):
    rows    = []
    keyword = ''
    if request.method == 'POST':
        keyword = request.POST.get('keyword', '')
        rows = TBCarsWeb.objects.filter(
            carname__icontains  = keyword
        ) | TBCarsWeb.objects.filter(
            carbrand__icontains = keyword
        ) | TBCarsWeb.objects.filter(
            carmodel__icontains = keyword
        )
    return render(request, 'cars/searchcar.html', {
        'rows': rows, 'keyword': keyword, 'appType': APP_TYPE
    })
