from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse


def home(request):
    return render(request, template_name="home.html")

def orders(request):
     return render(request, template_name="orders.html")


def items(request):
     return render(request, template_name="items.html")

def payment(request):
     return render(request, template_name="payment.html")


def account(request):
     return render(request, template_name="account.html")