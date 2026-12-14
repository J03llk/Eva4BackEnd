from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from .models import InfoRestaurante, CategoriaMenu, Plato
from .serializers import (
    InfoRestauranteSerializer,
    CategoriaMenuSerializer,
    PlatoSerializer,
)

class InfoRestauranteViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InfoRestaurante.objects.all()
    serializer_class = InfoRestauranteSerializer
    permission_classes = [AllowAny]


class CategoriaMenuViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True)
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]