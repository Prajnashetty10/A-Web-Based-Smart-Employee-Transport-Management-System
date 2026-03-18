from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from employees.views import EmployeeViewSet
from drivers.views import DriverViewSet
from vendors.views import VendorViewSet
from vehicles.views import VehicleViewSet
from trips.views import TripViewSet
from notifications.views import NotificationViewSet
from SOS_Alerts.views import SOSAlertViewSet
from Ratings.views import DriverRatingViewSet

router = DefaultRouter()

router.register(r'employees', EmployeeViewSet)
router.register(r'drivers', DriverViewSet)
router.register(r'vendors', VendorViewSet)
router.register(r'vehicles', VehicleViewSet)
router.register(r'trips', TripViewSet)
router.register(r'notifications', NotificationViewSet)
router.register(r'sos', SOSAlertViewSet)
router.register(r'ratings', DriverRatingViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]