from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import ParkingLot, ParkingSlot, Booking
from .forms import BookingForm
from django.db.models import Sum


@login_required
def dashboard(request):
    from django.db.models import Sum

    total_lots = ParkingLot.objects.count()

    total_slots = ParkingLot.objects.aggregate(
        total=Sum("total_slots")
    )["total"] or 0

    available_slots = ParkingLot.objects.aggregate(
        total=Sum("available_slots")
    )["total"] or 0

    occupied_slots = total_slots - available_slots

    my_bookings = Booking.objects.filter(
        user=request.user,
        status="booked"
    ).count()

    active_bookings = my_bookings

    context = {
        "total_lots": total_lots,
        "total_slots": total_slots,
        "available_slots": available_slots,
        "occupied_slots": occupied_slots,
        "my_bookings": my_bookings,
        "active_bookings": active_bookings,
    }

    return render(request, "parking/dashboard.html", context)

def home(request):
    return render(request, "parking/home.html")





def parking_list(request):
    parking_lots = ParkingLot.objects.all()

    city = request.GET.get("city")
    parking_type = request.GET.get("type")

    if city:
        parking_lots = parking_lots.filter(city__icontains=city)

    if parking_type:
        parking_lots = parking_lots.filter(parking_type=parking_type)

    return render(request, "parking/parking_list.html", {
        "parking_lots": parking_lots,
        "city": city,
        "parking_type": parking_type,
    })


def parking_detail(request, lot_id):
    parking_lot = get_object_or_404(ParkingLot, id=lot_id)

    slots = ParkingSlot.objects.filter(
        parking_lot=parking_lot,
        status="available"
    )

    return render(
        request,
        "parking/parking_detail.html",
        {
            "parking_lot": parking_lot,
            "slots": slots,
        },
    )


@login_required
def book_slot(request, slot_id):
    slot = get_object_or_404(ParkingSlot, id=slot_id)
    if slot.status == "occupied":
        messages.error(request, "This parking slot is already booked.")
        return redirect("parking_detail", lot_id=slot.parking_lot.id)

    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():

            booking = form.save(commit=False)

            booking.user = request.user
            booking.parking_slot = slot

            booking.save()
            slot.status = "occupied"
            slot.save()

            lot = slot.parking_lot
            lot.available_slots = ParkingSlot.objects.filter(
                parking_lot=lot,
                status="available"
            ).count()

            lot.save()

            messages.success(request, "Parking Slot Booked Successfully!")

            return redirect("my_bookings")

    else:
        form = BookingForm()

    return render(
        request,
        "parking/book_slot.html",
        {
            "slot": slot,
            "form": form,
        },
    )


@login_required
def my_bookings(request):

    bookings = Booking.objects.filter(
        user=request.user
    )

    return render(
        request,
        "parking/my_bookings.html",
        {
            "bookings": bookings
        },
    )

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user
    )

    if booking.status == "booked":
        booking.status = "cancelled"
        booking.save()

        slot = booking.parking_slot
        slot.status = "available"
        slot.save()

        lot = slot.parking_lot
        lot.available_slots = ParkingSlot.objects.filter(
        parking_lot=lot,
        status="available"
       ).count()

        lot.save()
 
        messages.success(request, "Booking cancelled successfully.")

    return redirect("my_bookings")