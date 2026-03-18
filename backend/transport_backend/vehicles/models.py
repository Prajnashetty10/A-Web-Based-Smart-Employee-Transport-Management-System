from django.db import models

class Vehicle(models.Model):

 vehicle_number = models.CharField(max_length=20)
 vehicle_type = models.CharField(max_length=50)

vendor = models.ForeignKey("vendors.Vendor", on_delete=models.CASCADE)
assigned_driver = models.ForeignKey("drivers.Driver", on_delete=models.SET_NULL, null=True)
