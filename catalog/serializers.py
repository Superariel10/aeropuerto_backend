from rest_framework import serializers
from .models import Gates, Flights

class GatesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gates
        fields = ["id_gates", "code", "terminal", "is_available", "created_at"]

class FlightsSerializer(serializers.ModelSerializer):
    gates_nombre = serializers.CharField(source="gates.nombre", read_only=True)

    class Meta:
        model = Flights
        fields = ["id_flights", "gate_id", "gates_nombre", "flight_number", "destination", "status", "departure_time", "created_at"]