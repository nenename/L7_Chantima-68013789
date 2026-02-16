from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Django Lab7")

def contact(request):
    return HttpResponse("หน้าติดต่อ")

def form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        return HttpResponse(f"รับข้อมูลแล้ว: {name} {email}")

    return render(request, 'form.html')
