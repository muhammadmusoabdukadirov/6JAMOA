from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User
import re


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')
    
    def clean_password1(self):
        password = self.cleaned_data.get('password1')

        # 1️⃣ Minimal uzunlik 8 belgidan kam bo`lmasligi
        if len(password) < 8:
            raise forms.ValidationError("Parol kamida 8 belgidan iborat bo`lishi kerak.")

        # 2️⃣ Harflar bo`lishi kerak
        if not re.search(r'[A-Za-z]', password):
            raise forms.ValidationError("Parolda kamida bitta harf bo`lishi kerak.")

        # 3️⃣ Sonlar bo`lishi kerak
        if not re.search(r'\d', password):
            raise forms.ValidationError("Parolda kamida bitta raqam bo`lishi kerak.")

        return password

class CustomAuthenticationForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ('username', 'password')


class AdminUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'password1', 'password2')
