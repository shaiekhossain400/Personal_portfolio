from django.urls import path
from .views import *

urlpatterns = [
    path('register/',registerPage,name='register'),
    path('login/',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('personalInfo/',personalInfoPage,name='personalInfo'),
    path('project/',projectPage,name='project'),
    path('skill/',skillPage,name='skill'),
    path('workEx/',workExPage,name='workEx'),
    path('education/',educationPage,name='education'),
    path('',dashboardPage,name='dashboard'),
    path('Project/',ProjectPage,name='Project'),



]
