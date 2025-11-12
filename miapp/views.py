from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def primeravista(request):
    return render(request, "principal.html")

def saludo(request):
    return render("primera vista")
