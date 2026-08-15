from django.db import models

class Gates(models.Model):
    id_gates = models.CharField(max_length=120, unique=True)
    code = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    terminal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.code

class Flights(models.Model):
    id_flights = models.CharField(max_length=120, unique=True)
    gate_id = models.ForeignKey(Gates, on_delete=models.PROTECT, related_name="flights")
    flight_number = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Scheduled"
        BOARDING = "boarding", "Boarding"
        DEPARTED = "departed", "Departed"
        DELAYED = "delayed", "Delayed"
        CANCELLED = "cancelled", "Cancelled"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BOARDING
    )
    departure_time = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.gate_id.code} {self.flight_number} ({self.status})"