from django.db import models

class StudentProfile(models.Model):
    full_name = models.CharField(max_length=200)
    university_id = models.CharField(max_length=50, unique=True)
    age = models.PositiveIntegerField()
    date_of_birth = models.DateField()
    address = models.TextField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to="photos/", blank=True, null=True)

    def __str__(self):
        return f"{self.full_name} ({self.university_id})"
