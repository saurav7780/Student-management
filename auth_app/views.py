from django.shortcuts import render,HttpResponse, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.

def register_form(request):
    form = UserCreationForm()
    
    if request.method=="POST":
        form =UserCreationForm(request.POST)
        if form.is_valid:


            form.save()
            return HttpResponse('Usercreation done')
    template_name="auth_app/register.html"
    context={'form':form}
    return render(request,template_name,context)

def login_v(request):
    if request.method=="POST":
        user1=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=user1, password=password)
        if user:
            login(request, user)
            return redirect('show_student_url')
    template_name="auth_app/login.html"
    return render(request,template_name)

def logout_v(request):
    logout(request)
    return redirect('login_v_url')






        




   

