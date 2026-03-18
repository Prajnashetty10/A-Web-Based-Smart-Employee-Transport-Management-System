from django.shortcuts import render

# Create your views here.


from rest_framework.viewsets import ModelViewSet
from rest_framework.exceptions import PermissionDenied
from .models import Vehicle
from .serializers import VehicleSerializer

class VehicleViewSet(ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer

    def perform_create(self, serializer):
        if self.request.user.role != "vendor":
            raise PermissionDenied("Only vendors can create vehicles")
        serializer.save()
