from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Bookstore
from .serializers import BookstoreSerializer
import logging

logger = logging.getLogger('lab1_app')

class BookstoreViewSet(viewsets.ModelViewSet):
    queryset = Bookstore.objects.all()
    serializer_class = BookstoreSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        Bookstore = serializer.save()
        logger.info(f"API: User={self.request.user} created Bookstore={Bookstore.name}")

    def perform_update(self, serializer):
        Bookstore = serializer.save()
        logger.info(f"API: User={self.request.user} updated Bookstore={Bookstore.name}")

    def perform_destroy(self, instance):
        logger.warning(f"API: User={self.request.user} deleted Bookstore={instance.name}")
        instance.delete()
