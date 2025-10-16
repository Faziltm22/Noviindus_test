from django.db import models

class AirportRoute(models.Model):
    airport_code = models.CharField(max_length=5)
    position = models.CharField(max_length=10, choices=[('left', 'Left'), ('right', 'Right')])
    connected_to = models.CharField(max_length=5)
    distance = models.FloatField()
    duration = models.FloatField(help_text="Duration in minutes or hours")

    def __str__(self):
        return f"{self.airport_code} -> {self.connected_to} ({self.position})"
