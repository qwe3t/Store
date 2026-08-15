from django.urls import path, include


urlpatterns = [
    path('', include("apps.shop.urls")),
    path('', include("apps.accounts.urls")),
    path('', include("api.yasg")),
]
