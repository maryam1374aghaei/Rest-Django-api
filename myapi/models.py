from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    name = models.CharField(max_length=50)
    family = models.CharField(max_length=50)
    code = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    

class Author(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    mobile=models.CharField(max_length=100)

    def __str__(self) -> str:
        return super().__str__()

class Book(models.Model):
    author=models.ForeignKey(Author,on_delete=models.PROTECT)
    Name=models.CharField(max_length=100)
    Category=models.CharField(max_length=100)

    def __str__(self) -> str:
        return super().__str__()
