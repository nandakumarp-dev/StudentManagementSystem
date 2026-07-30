from django import forms
from django.core.exceptions import ValidationError
from .models import Student
import re

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'course']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter 10-digit phone number',
                'maxlength': '10'
            }),
            'course': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or name.strip() == '':
            raise ValidationError('Name cannot be empty.')
        return name.strip()

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone:
            raise ValidationError('Phone number is required.')
        
        # Remove any non-digit characters
        phone = re.sub(r'\D', '', phone)
        
        if len(phone) != 10:
            raise ValidationError('Phone number must be exactly 10 digits.')
        
        return phone

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise ValidationError('Email is required.')
        
        # Check for unique email
        student_id = self.instance.id if self.instance else None
        if Student.objects.filter(email=email).exclude(id=student_id).exists():
            raise ValidationError('A student with this email already exists.')
        
        return email