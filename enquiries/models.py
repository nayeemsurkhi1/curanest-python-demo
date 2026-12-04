from django.db import models

class ConsultationEnquiry(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    city = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    message = models.TextField(max_length=1000)
    preference = models.CharField(max_length=30, default="Online")
    consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d}"
