from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, Job, Application

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    class Meta:
        model = User
        fields = ("username","first_name","last_name","email","role","password1","password2")
    def save(self, commit=True):
        user = super().save(commit)
        if commit:
            Profile.objects.create(user=user, role=self.cleaned_data["role"])
        return user

class SeekerProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("phone","city","headline","skills","resume")
        widgets = {"headline": forms.TextInput(attrs={"placeholder":"e.g. Entry-level Python developer"}),
                   "skills": forms.TextInput(attrs={"placeholder":"Python, HTML, communication"})}

class EmployerProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("phone","company_name","company_website","company_description")

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ("title","company","category","location","job_type","work_mode","experience",
                  "salary_min","salary_max","description","responsibilities","requirements",
                  "skills","application_url","deadline")
        widgets = {"description": forms.Textarea(attrs={"rows":5}),
                   "responsibilities": forms.Textarea(attrs={"rows":3}),
                   "requirements": forms.Textarea(attrs={"rows":3}),
                   "deadline": forms.DateInput(attrs={"type":"date"})}

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("cover_note",)
        widgets = {"cover_note": forms.Textarea(attrs={"rows":4,"placeholder":"Briefly introduce yourself (optional)."})}
