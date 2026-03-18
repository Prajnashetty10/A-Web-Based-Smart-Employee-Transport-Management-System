from django.db import models


class Trip(models.Model):

    STATUS = (
        ("assigned", "Assigned"),
        ("accepted", "Accepted"),
        ("arriving", "Arriving"),
        ("picked_up", "Picked Up"),
        ("in_transit", "In Transit"),
        ("completed", "Completed"),
    )

    employee = models.ForeignKey("employees.Employee", on_delete=models.CASCADE)
    driver = models.ForeignKey("drivers.Driver", on_delete=models.SET_NULL, null=True)
    vehicle = models.ForeignKey("vehicles.Vehicle", on_delete=models.SET_NULL, null=True)

    pickup_location = models.CharField(max_length=200)
    drop_location = models.CharField(max_length=200)
    trip_status = models.CharField(max_length=20, choices=STATUS)
    otp = models.IntegerField()

    latitude = models.FloatField(null=True)
    longitude = models.FloatField(null=True)

    def __str__(self):
        return f"Trip {self.id} - {self.trip_status}"