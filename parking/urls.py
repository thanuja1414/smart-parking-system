from django.urls import path
from . import views

urlpatterns = [
   path("dashboard/", views.dashboard, name="dashboard"),
    path("", views.parking_list, name="parking_list"),
    path("<int:lot_id>/", views.parking_detail, name="parking_detail"),
    path("book/<int:slot_id>/", views.book_slot, name="book_slot"),
    path("my-bookings/", views.my_bookings, name="my_bookings"),
    path("cancel/<int:booking_id>/", views.cancel_booking, name="cancel_booking"),
]