from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','email','phone','course']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder':'Full name','required':True}),
            'email': forms.EmailInput(attrs={'placeholder':'name@example.com','required':True}),
            'phone': forms.TextInput(attrs={'placeholder':'+8801XXXXXXXXX','required':True}),
            'course': forms.TextInput(attrs={'placeholder':'e.g., Django Basics','required':True}),
        }
