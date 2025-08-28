from django.db import models
from django.core.validators import RegexValidator

class Student(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(
        max_length=20,
        validators=[RegexValidator(r'^[0-9+\-\s]+$', 'Only digits, spaces, +, - are allowed.')],
        help_text='e.g., +8801XXXXXXXXX'
    )
    course = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"
