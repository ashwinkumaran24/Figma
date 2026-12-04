from django.db import models

class EventRegistration(models.Model):
    EVENT_CHOICES = [
        ("Workshop", "Workshop"),
        ("Hackathon", "Hackathon"),
        ("Technical Symposium", "Technical Symposium"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    event = models.CharField(max_length=30, choices=EVENT_CHOICES)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.event}"
