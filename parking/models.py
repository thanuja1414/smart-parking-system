from django.db import models
from django.contrib.auth.models import User


class ParkingLot(models.Model):
    PARKING_TYPES = [
        ('mall', 'Mall'),
        ('hospital', 'Hospital'),
        ('airport', 'Airport'),
        ('railway', 'Railway Station'),
        ('college', 'College'),
        ('office', 'Office'),
        ('public', 'Public Parking'),
    ]

    manager = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    parking_type = models.CharField(max_length=20, choices=PARKING_TYPES)
    address = models.TextField()
    city = models.CharField(max_length=100)
    total_slots = models.PositiveIntegerField()
    available_slots = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ParkingSlot(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Maintenance'),
    ]

    VEHICLE_TYPES = [
        ('bike', 'Bike'),
        ('car', 'Car'),
    ]

    parking_lot = models.ForeignKey(
        ParkingLot,
        on_delete=models.CASCADE,
        related_name='slots'
    )

    slot_number = models.CharField(max_length=20)
    floor = models.CharField(max_length=20, blank=True)
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_TYPES)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available'
    )

    def __str__(self):
        return f"{self.parking_lot.name} - {self.slot_number}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('booked', 'Booked'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    parking_slot = models.ForeignKey(ParkingSlot, on_delete=models.CASCADE)

    booking_time = models.DateTimeField(auto_now_add=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='booked'
    )

    def __str__(self):
        return f"{self.user.username} - {self.parking_slot.slot_number}"