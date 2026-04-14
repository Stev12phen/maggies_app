from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# Conflict of Interest Class (e.g., Banking, Telecom)
class ConflictClass(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Client (Company or Person)
class Client(models.Model):
    name = models.CharField(max_length=100)
    conflict_class = models.ForeignKey(ConflictClass, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# Case with Plaintiff and Defendant
class Case(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    plaintiff = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='plaintiff_cases')
    defendant = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='defendant_cases')

    def __str__(self):
        return self.title


# Track Lawyer Access
class LawyerAccess(models.Model):
    ROLE_CHOICES = [
        ('PLAINTIFF', 'Plaintiff'),
        ('DEFENDANT', 'Defendant'),
    ]

    lawyer = models.ForeignKey(User, on_delete=models.CASCADE)
    case = models.ForeignKey(Case, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    access_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.lawyer.username} - {self.role} - {self.client.name}"