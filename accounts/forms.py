from django import forms
from django.contrib.auth.models import User
from .models import Profile
from django.contrib.auth.forms import AuthenticationForm

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
    confirm = forms.CharField(label='Confirm password', widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def clean_confirm(self):
        cd = self.cleaned_data
        if cd.get('password') != cd.get('confirm'):
            raise forms.ValidationError('Passwords don\'t match.')
        return cd.get('confirm')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('role', 'phone', 'address', 'organization', 'bio')

class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length=254)
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
