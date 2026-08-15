from django.urls import path, include
from .views import product_create, brands_create, products_list, brands_list
from . import views
from .import viewsets
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register("products", viewsets.ProductViewSet, basename='products'),
router.register("brands", viewsets.BrandViewSet, basename='brands'),





urlpatterns = [



    path('', include(router.urls)),



    # path('products/', views.products_list,),
    # path('products/create/', product_create, name='products_create'),
    # path('products/<int:pk>/', views.product_detail,),
    # path("products/put/<int:pk>/", views.product_put,),
    # path("products/delete/<int:pk>/", views.product_delete,),


    # path('brands/', views.brands_list,),
    # path('brands/<int:pk>/', views.brands_detail,),
    # path("brands/put/<int:pk>/", views.brands_put,),
    # path("brands/delete/<int:pk>/", views.brands_delete,),
    # path('brands/create/', brands_create, name='brands_create'),
]
