from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Car, Inquiry

INPUT_STYLE = "w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            'make', 'model', 'year', 'price', 'mileage',
            'transmission', 'fuel_type', 'color', 'description', 'image', 'is_sold'
        ]
        widgets = {
            'make': forms.TextInput(attrs={'class': INPUT_STYLE, 'placeholder': 'e.g. BMW'}),
            'model': forms.TextInput(attrs={'class': INPUT_STYLE, 'placeholder': 'e.g. M5'}),
            'year': forms.NumberInput(attrs={'class': INPUT_STYLE, 'placeholder': '2022'}),
            'price': forms.NumberInput(attrs={'class': INPUT_STYLE, 'placeholder': '45000'}),
            'mileage': forms.NumberInput(attrs={'class': INPUT_STYLE, 'placeholder': '32000'}),
            'transmission': forms.Select(attrs={'class': INPUT_STYLE}),
            'fuel_type': forms.Select(attrs={'class': INPUT_STYLE}),
            'color': forms.TextInput(attrs={'class': INPUT_STYLE, 'placeholder': 'Black'}),
            'description': forms.Textarea(attrs={'class': INPUT_STYLE, 'rows': 4}),
            'image': forms.FileInput(attrs={'class': INPUT_STYLE}),
            'is_sold': forms.CheckboxInput(attrs={'class': 'h-4 w-4 text-blue-600 rounded'}),
        }


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['buyer_name', 'buyer_email', 'buyer_phone', 'message']
        widgets = {
            'buyer_name': forms.TextInput(attrs={'class': INPUT_STYLE, 'placeholder': 'Your Name'}),
            'buyer_email': forms.EmailInput(attrs={'class': INPUT_STYLE, 'placeholder': 'you@example.com'}),
            'buyer_phone': forms.TextInput(attrs={'class': INPUT_STYLE, 'placeholder': '+1 234 567 890'}),
            'message': forms.Textarea(attrs={'class': INPUT_STYLE, 'rows': 3, 'placeholder': 'I am interested in this car...'}),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email']