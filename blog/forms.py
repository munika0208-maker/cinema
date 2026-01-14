
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from .models import *


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title',
                  'text',
                  'rating',
                  'video',
                  'image',
                  'category',]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Title'}),
            'text': forms.Textarea(attrs={'class': 'form-control','placeholder':'Text'}),
            'rating': forms.NumberInput(attrs={'class': 'form-control','placeholder':'Rating'}),
            'video': forms.TextInput(attrs={'class': 'form-control','placeholder':'Video'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }


class LoginForm(AuthenticationForm):
      username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Username'}))
      password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Password'}))


class RegisterForm(UserCreationForm):
      username =forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'username'}))
      email =forms.EmailField( widget=forms.EmailInput(attrs={'class':'form-control','placeholder':'Email'}))
      password1 =forms.CharField( widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Password'}))
      password2 =forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Confirm Password'}))



      class Meta:
          model = User
          fields = ['username',  'email', 'password1', 'password2']
