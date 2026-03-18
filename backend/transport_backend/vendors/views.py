from django.shortcuts import render

# Create your views here.

from rest_framework.permissions import IsAdminUser
from rest_framework.viewsets import ModelViewSet
from .models import Vendor
from .serializers import VendorSerializer

class VendorViewSet(ModelViewSet):

    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    permission_classes = [IsAdminUser]
