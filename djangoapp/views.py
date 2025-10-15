from django.shortcuts import render,redirect
from .models import Student

# Create your views here.

def home_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        address = request.POST.get('address')
        contact = request.POST.get('contact')
        
        obj = Student()
        obj.name = name
        obj.email = email
        obj.age = age
        obj.address = address
        obj.contact = contact
        obj.save()
        
    datas = Student.objects.all()
    return render(request,"home.html",{'Datas':datas})

def update_page(request,id):
    datas = Student.objects.get(id=id)
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        address = request.POST.get('address')
        contact = request.POST.get('contact')
        
        datas.name = name
        datas.email = email
        datas.age = age
        datas.address = address
        datas.contact = contact
        
        datas.save()
        return redirect('home')
    return render(request,"update.html",{'datas':datas})

def delete_page(request,id):
    datas = Student.objects.get(id=id)
    datas.delete()
    return redirect('home')
        
   
    
