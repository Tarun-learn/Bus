from django.db import models

# Create your models here.


class BusModelClass(models.Model):
    driver = models.CharField(max_length=100)
    city= models.CharField(max_length=100)
    busroute = models.CharField(max_length=100)

    
