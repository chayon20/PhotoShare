from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll = models.IntegerField(unique=True)
    email = models.EmailField()
    joined_date = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name}, Roll: {self.roll}"







class Department(models.Model):
    name = models.CharField(max_length=50)



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()


class Course(models.Model):
    name = models.CharField(max_length=100)




