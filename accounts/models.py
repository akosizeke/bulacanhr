from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('applicant', 'Applicant'),
        ('employer', 'Employer'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='applicant')
    phone = models.CharField(max_length=30, blank=True)
    address = models.TextField(blank=True)
    organization = models.CharField(max_length=200, blank=True)  # for employer
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"
