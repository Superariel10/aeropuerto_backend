from rest_framework import serializers

class airlinesSerializer(serializers.Serializer):
    airlines_id = serializers.IntegerField() 
    name = serializers.CharField(max_length=120)
    code = serializers.CharField(max_length=120)
    country = serializers.CharField(max_length=120)
    is_active = serializers.BooleanField(default=True)
    created_at = serializers.DateTimeField(required=False)

class flight_eventsSerializer(serializers.Serializer):
    flight_events_id = serializers.IntegerField()        
    flight_id = serializers.CharField()   
    class Event_type:
        CREATED = "created"
        BOARDING_STARTED = "boarding_started"
        DEPARTED = "departed"
        DELAYED = "delayed"
        CANCELLED = "cancelled"

        CHOICES = [
            (CREATED, "Created"),
            (BOARDING_STARTED, "Boarding_started"),
            (DEPARTED, "Departed"),
            (DELAYED, "Delayed"),
            (CANCELLED, "Cancelled"),
        ]

    event_type = serializers.ChoiceField(
        choices=Event_type.CHOICES,
        default=Event_type.BOARDING_STARTED
    )    
    class Source:
        WEB = "web"
        MOBILE = "mobile"
        SYSTEM = "system"

        CHOICES = [
            (WEB, "Web"),
            (MOBILE, "Mobile"),
            (SYSTEM, "System"),
        ]

    source = serializers.ChoiceField(
        choices=Source.CHOICES,
        default=Source.WEB
    )
    note = serializers.CharField(required=False, allow_blank=True)   
    created_at = serializers.DateTimeField(required=False)