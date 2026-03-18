from rest_framework.viewsets import ModelViewSet
from .models import DriverRating
from .serializers import DriverRatingSerializer

class DriverRatingViewSet(ModelViewSet):
    queryset = DriverRating.objects.all()
    serializer_class = DriverRatingSerializer