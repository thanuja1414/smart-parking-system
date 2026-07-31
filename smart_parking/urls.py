from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from parking import views as parking_views

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home Page
    path("", parking_views.home, name="home"),

    # Authentication
    path("accounts/", include("accounts.urls")),

    # Parking App
    path("parking/", include("parking.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)