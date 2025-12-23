from django.db import models

# Create your models here.
class Staff(models.Model):
    sname=models.CharField(max_length=100)
    sage=models.IntegerField()
    semail=models.EmailField()