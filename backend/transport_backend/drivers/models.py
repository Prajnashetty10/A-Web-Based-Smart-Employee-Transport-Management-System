from django.db import models

# Create your models here.
class Driver(models.Model):

    STATUS = (
    ("available","Available"),
    ("on_trip","On Trip"),
    ("offline","Offline")
    )

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    license_number = models.CharField(max_length=100)
    photo = models.ImageField(upload_to="drivers/")
    status = models.CharField(max_length=20, choices=STATUS)
    vendor = models.ForeignKey("vendors.Vendor", on_delete=models.CASCADE)