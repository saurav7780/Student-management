from django.shortcuts import render,HttpResponse, get_object_or_404
from .forms import StudentForm 
from .models import Student



# Create your views here.

def create_student(request):
    form = StudentForm()
    if request.method=="POST":
        form = StudentForm(request.POST,request.FILES)
        if form.is_valid:
            form.save()
            return HttpResponse('done')
            
    template_name="app1/form.html"
    context={'form':form}
    return render(request,template_name,context)

def show_student(request):
    form = Student.objects.all()
    template_name='app1/show.html'
    context={'form':form}
    return render(request,template_name,context)

def update_student(request,pk):
    modelx = get_object_or_404(Student,id=pk)
    form = StudentForm(instance=modelx)
    
    if request.method=="POST":
        form = StudentForm(request.POST,request.FILES,instance=modelx)
        if form.is_valid:
            form.save()
            return HttpResponse('update done')
    template_name="app1/form.html"
    context={'form':form}
    return render(request,template_name,context)

def delete(request,pk):
    form = get_object_or_404(Student,id=pk)
    form.delete()
    return HttpResponse('delete done')

def show_info(request):
    info=Student.objects.all()
    name=request.GET.get('first_name')
    
    









