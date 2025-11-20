from django.db import models
from django.contrib.auth.models import User

class MedicalReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    file = models.FileField(upload_to='reports/')
    analysis = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)