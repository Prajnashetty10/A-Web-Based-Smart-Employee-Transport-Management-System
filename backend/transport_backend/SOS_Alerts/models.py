from django.db import models

# Create your models here.
from django.db import models

class SOSAlert(models.Model):
    employee = models.ForeignKey("employees.Employee", on_delete=models.CASCADE)
    trip = models.ForeignKey("trips.Trip", on_delete=models.CASCADE, null=True, blank=True)

    message = models.TextField(default="Emergency Alert")
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SOS Alert - {self.employee}"