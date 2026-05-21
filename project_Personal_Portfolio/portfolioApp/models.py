from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    def __str__(self):
        return self.username

class PersonalInfoModel(models.Model):
    rel = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, null=True)
    address = models.TextField(null=True)
    phone = models.CharField(max_length=50, null=True)
    profession = models.CharField(max_length=50, null=True)
    short_bio = models.CharField(max_length=150,null=True)
    about = models.TextField(null=True)
    additionalink = models.CharField(max_length=150,null=True)
    image = models.ImageField(upload_to="media/profile", null=True)

    def __str__(self):
        return self.name or "none"

class ProjectModel(models.Model):
    title = models.CharField(max_length=200,null=True)
    description = models.TextField(null=True)
    image = models.ImageField(upload_to="media/project",null=True)
    technologies_used = models.CharField(max_length=200,null=True)
    github_link = models.CharField(max_length=200,null=True)
    live_demo_link = models.CharField(max_length=200,null=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
    

class SkillModel(models.Model):
    skill_name= models.CharField(null=True, max_length=50)    
    description = models.TextField(null=True)
    level = models.FloatField(null=True)
    icon = models.ImageField(upload_to="media/skill",null=True)

    def __str__(self):
        return self.skill_name
    
class WorkExperienceModel(models.Model):
    
    company_name =models.CharField(null=True, max_length=50)
    job_title =models.CharField(null=True, max_length=50)
    job_position =models.CharField(null=True, max_length=50)
    started_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(auto_now_add=True,null=True)
    achivements = models.TextField(null=True)

    def __str__(self):
        return self.job_title
    
class EducationModel(models.Model):
    degree = models.CharField(null=True, max_length=50)
    institute = models.CharField(null=True, max_length=50)
    passing_year = models.DateField(auto_now_add=False)
    result = models.FloatField(null=True)

    def __str__(self):
        return self.degree