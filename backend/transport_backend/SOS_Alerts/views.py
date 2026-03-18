from rest_framework.viewsets import ModelViewSet
from .models import SOSAlert
from .serializers import SOSAlertSerializer

class SOSAlertViewSet(ModelViewSet):
    queryset = SOSAlert.objects.all()
    serializer_class = SOSAlertSerializer