from pathlib import Path

content = '''from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Brand
from .serializers import ProductSerializer, BrandSerializer
from api.pagination import SimplePagePagination
from api.permissions import IsSuperUser


class ProductViewSet(ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.select_related("brand").all()
    pagination_class = SimplePagePagination
    permission_classes = [permissions.AllowAny]
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ("name", "description", "price", "size", "category", "brand")
    ordering_fields = ("name", "price", "size", "category")
    search_fields = ("name", "description", "brand__name")

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "delete"]:
            return [permissions.IsAdminUser()]
        elif self.action == "delete":
            return [IsSuperUser()]
        return super().get_permissions()

    def get_queryset(self):
        qs = super().get_queryset()
        brand_name = self.request.GET.get("brand__name")
        if brand_name:
            qs = qs.filter(brand__name__icontains=brand_name)
        return qs


class BrandViewSet(ModelViewSet):
    serializer_class = BrandSerializer
    queryset = Brand.objects.all()
    pagination_class = SimplePagePagination
    permission_classes = [permissions.AllowAny]
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ("name", "description")
    ordering_fields = ("name",)
    search_fields = ("name", "description")

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "delete"]:
            return [permissions.IsAdminUser()]
        elif self.action == "delete":
            return [IsSuperUser()]
        return super().get_permissions()

    def get_queryset(self):
        qs = super().get_queryset()
        name = self.request.GET.get("name")
        if name:
            qs = qs.filter(name__icontains=name)
        return qs
'''

path = Path(r"c:\Users\playc\Desktop\shop\shop\apps\shop\viewsets.py")
path.write_text(content, encoding="utf-8")
