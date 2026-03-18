from django.db import models
class Employee(models.Model):

    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE)

    employee_id = models.CharField(max_length=50)

    name = models.CharField(max_length=100)   # Employee name
    phone = models.CharField(max_length=15)   # Employee contact number
    email = models.EmailField()                 # Employee email
    department = models.CharField(max_length=100)
    shift = models.CharField(max_length=50)
    emergency_contact = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} ({self.employee_id})"
