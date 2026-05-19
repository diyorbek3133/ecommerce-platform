from django.shortcuts import render

def login(request):
    return render(request,"login.html")
def register(request):
    return render(request,"register.html")

def admin(request):
    return render(request,"admin.html")

def seller(request):
    return render(request,"seller.html")

def customer(request):
    return render(request,"customer.html")
