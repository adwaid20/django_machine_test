from django.db import models
from django.contrib.auth.models import AbstractUser



# Create your models here.

class User(AbstractUser):
    
    email=models.EmailField(max_length=254, unique=True)

    def save(self,*args, **kwargs):
        self.email=self.email.lower().strip()
        super().save(*args, **kwargs)


    def __str__(self):
        return super().__str__()
    
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=["username"]
