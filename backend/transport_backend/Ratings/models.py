from django.db import models

# Create your models here.
from django.db import models

class DriverRating(models.Model):
    driver = models.ForeignKey("drivers.Driver", on_delete=models.CASCADE)
    employee = models.ForeignKey("employees.Employee", on_delete=models.CASCADE)

    rating = models.IntegerField()  # 1 to 5
    feedback = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rating {self.rating} for {self.driver}"
