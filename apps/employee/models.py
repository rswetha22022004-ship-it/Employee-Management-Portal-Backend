from django.db import models

class Department(models.TextChoices):
    MANAGER = 'Manager', 'Manager'
    SUPERVISER = 'Superviser', 'Superviser'
    JUNIOR_MANAGER = 'Junior Manager', 'Junior Manager'
    VOLUNDARY_STAFF = 'volundary staff', 'volundary staff'
    FULL_TIME_STAFF = 'full time staff', 'full time staff'
    SENIOR_DEVOLPER = 'Senior Devolper', 'Senior Devolper'
    JUNIOR_DEVELOPER = 'Junior Developer', 'Junior Developer'

class Employee(models.Model):
    employee_id   = models.CharField(max_length=20, unique=True)
    first_name    = models.CharField(max_length=100)
    last_name     = models.CharField(max_length=100)
    email         = models.EmailField(unique=True)
    phone         = models.CharField(max_length=20)
    department    = models.CharField(max_length=50, choices=Department.choices)
    designation   = models.CharField(max_length=100)
    date_of_join  = models.DateField()
    date_of_birth = models.DateField()
    address       = models.TextField(blank=True)
    qr_code       = models.ImageField(upload_to='qrcodes/', blank=True, null=True)
    created_at    = models.DateTimeField(auto_now_add=True)
    updated_at    = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_id})"
