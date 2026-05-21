from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .models import *

class UserForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ["username","email","password1","password2"]

    
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'


class AuthForm(AuthenticationForm):
    class Meta:
        model = UserModel
        fields = ["username","password2"]


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = PersonalInfoModel
        fields = "__all__"
        exclude = ["rel"]

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

    
class ProjectForm(forms.ModelForm):
    class Meta:
        model = ProjectModel
        fields = "__all__"

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'


class SkillForm(forms.ModelForm):
    class Meta:
        model = SkillModel
        fields = "__all__"

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class WorkExperienceForm(forms.ModelForm):
    class Meta:
        model = WorkExperienceModel
        fields = "__all__"

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'
    
class EducationForm(forms.ModelForm):
    class Meta:
        model = EducationModel
        fields = "__all__"

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'
    