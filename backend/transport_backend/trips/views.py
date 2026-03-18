import random
from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Trip
from .serializers import TripSerializer


class TripViewSet(ModelViewSet):

    queryset = Trip.objects.all()
    serializer_class = TripSerializer
class TripViewSet(ModelViewSet):

   
   def perform_create(self, serializer):
        otp = random.randint(1000, 9999)   # generate 4 digit OTP
        serializer.save(otp=otp)

    