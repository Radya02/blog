from django.urls import path
from .views import LikeListAPIView, LikeRetrieveAPIView

urlpatterns = [
    path('', LikeListAPIView.as_view(), name='like-list'),
    path('<int:pk>/', LikeRetrieveAPIView.as_view(), name='like-detail'),
]