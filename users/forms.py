from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.forms import fields
UserCreationForm
from .models import User

class CustomuserForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']

