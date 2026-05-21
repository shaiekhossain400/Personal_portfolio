from django.shortcuts import render,redirect
from .models import *
from .forms import *
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def registerPage(request):

    if request.method == 'POST':
        form = UserForm( request.POST)
        if form.is_valid():
            form.save()     
            messages.success(request,"User Created Successfully")
            return redirect('login')

    form = UserForm()
    context={
        'form':form,
        'form_title':"Create User",
        'btn':"Register",
    }
    return render(request,"authBaseForm.html",context)

def loginPage(request):

    if request.method == 'POST':
        form = AuthForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,"Logged in Successfully")
            return redirect('personalInfo')

    form = AuthForm()
    context={
        'form':form,
        'form_title':"Login User",
        'btn':"Login",
    }
    return render(request,"authBaseForm.html",context)

def logoutPage(request):
    logout(request)
    return redirect('login')

@login_required
def personalInfoPage(request):
    try:
        rel = PersonalInfoModel.objects.get(rel = request.user)
    except PersonalInfoModel.DoesNotExist:
        rel = PersonalInfoModel.objects.create(rel = request.user)
        
    if request.method == 'POST':
        form = PersonalInfoForm(request.POST,request.FILES,instance = rel)
        if form.is_valid():
            form.save()
            messages.success(request,"Data in Successfully")
            return redirect('dashboard')

    form = PersonalInfoForm(instance = rel)
    context={
        'form':form,
        'form_title':"Update Info",
        'btn':"update",
    }
    return render(request,"baseForm.html",context)


@login_required
def projectPage(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Data in Successfully")
            return redirect('dashboard')

    form = ProjectForm()
    context={
        'form': form,
        'form_title': "Add Project",
        'btn': "Add",
    }
    return render(request,"baseForm.html",context)


@login_required
def skillPage(request):
    if request.method == 'POST':
        form = SkillForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Data in Successfully")
            return redirect('dashboard')

    form = SkillForm()
    context={
        'form':form,
        'form_title':"Add Skill",
        'btn':"Add",
    }
    return render(request,"baseForm.html",context)
@login_required
def workExPage(request):
    if request.method == 'POST':
        form = WorkExperienceForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Data in Successfully")
            return redirect('dashboard')

    form = WorkExperienceForm()
    context={
        'form': form,
        'form_title': "Add Experience",
        'btn': "Add",
    }
    return render(request,"baseForm.html",context)
@login_required
def educationPage(request):
    if request.method == 'POST':
        form = EducationForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Data in Successfully")
            return redirect('dashboard')

    form = EducationForm()
    context={
        'form': form,
        'form_title': "Add Education",
        'btn': "Add",
    }
    return render(request,"baseForm.html",context)


def dashboardPage(request):   

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        from django.core.mail import send_mail
        
        from django.core.mail import send_mail

        from django.template.loader import render_to_string

        html_message = render_to_string('email_template.html', {'name': name,'email':email,'messages':message})
        send_mail(
            'Someone wants to contact',
            'Plain Text',
            'mehediarrahman.nsda@gmail.com',
            ['mehediarrahman.nsda@gmail.com'],
            html_message=html_message,
        )


    try:
        info = PersonalInfoModel.objects.get(id=1)
    except PersonalInfoModel.DoesNotExist:
        from django.http import HttpResponse
        return  HttpResponse("Data Is not Updated Yet")
    
    

       
    project = ProjectModel.objects.all()
    experinece = WorkExperienceModel.objects.all()
    edu = EducationModel.objects.all()
    skill = SkillModel.objects.all()

    context = {
        'info':info,
        'projects':project,
        'experinece':experinece,
        'edu':edu,
        'skills':skill,
    }
    return render(request,'dashboard.html',context)


def ProjectPage(request):

    con = {
        'project':ProjectModel.objects.all()
    }
    return render(request,'Project.html',con)