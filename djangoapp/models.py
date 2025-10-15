from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    age = models.IntegerField()
    address = models.CharField(max_length=50)
    contact = models.CharField(max_length=15)  # assuming phone number
    

