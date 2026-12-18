from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import MyProfileView


urlpatterns = [
    path(
        'login/',
        TokenObtainPairView.as_view(),
        name='login'
    ),

    path(
        'refresh/',
        TokenRefreshView.as_view(),
        name='token-refresh'
    ),

    path(
        'profile/',
        MyProfileView.as_view(),
        name='my-profile'
    ),
]