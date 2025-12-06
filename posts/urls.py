from django.urls import path
from .views import (
    PostListview, PostDetailview, PostCreateView, PostupdateView, PostDeleteView
)

urlpatterns = [
    path('', PostListview.as_view(), name='home'),
    path('posts/<int:pk>/', PostDetailview.as_view(), name='post-detail'),
    path('create/', PostCreateView.as_view(), name='create-post'),
    path('posts/<int:pk>/update/', PostupdateView.as_view(), name='update-post'),
    path('posts/<int:pk>/delete', PostDeleteView.as_view(), name='delete-post')
]