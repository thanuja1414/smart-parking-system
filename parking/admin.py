from django.contrib import admin
from .models import ParkingLot, ParkingSlot, Booking


@admin.register(ParkingLot)
class ParkingLotAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "parking_type",
        "city",
        "total_slots",
        "available_slots",
        "manager",
    )
    search_fields = ("name", "city")
    list_filter = ("parking_type", "city")


@admin.register(ParkingSlot)
class ParkingSlotAdmin(admin.ModelAdmin):
    list_display = (
        "parking_lot",
        "slot_number",
        "vehicle_type",
        "status",
    )
    list_filter = ("status",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "parking_slot",
        "status",
        "booking_time",
    )