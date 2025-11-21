# from django.db import models

# Create your models here.
from django.db import models

class Clinic(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    contact_number = models.CharField(max_length=20)
    # Add more relevant fields

class BloodDonor(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    contact_number = models.CharField(max_length=20)
    available = models.BooleanField(default=True)

class Pharmacy(models.Model):
    name = models.CharField(max_length=200)
    location = models.TextField()
    contact_number = models.CharField(max_length=20)

class AmbulanceService(models.Model):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    emergency = models.BooleanField(default=True)
