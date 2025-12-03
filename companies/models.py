from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=20)
    industry = models.CharField(max_length=15)
