from django.urls import path
from .views import RegisterAPIView, AccountAPIView, AccountPostAPIView

urlpatterns = [
    path('', AccountAPIView.as_view(), name='account'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('<int:pk>/posts/', AccountPostAPIView.as_view(), name='account-posts'),
]