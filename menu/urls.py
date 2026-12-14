from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import InfoRestauranteViewSet, CategoriaMenuViewSet, PlatoViewSet

router = DefaultRouter()
router.register(r'restaurante', InfoRestauranteViewSet, basename='restaurante')
router.register(r'categorias', CategoriaMenuViewSet, basename='categorias')
router.register(r'platos', PlatoViewSet, basename='platos')

urlpatterns = [
    path('', include(router.urls)),
]