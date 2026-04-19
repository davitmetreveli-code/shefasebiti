from django.urls import path
from .views import *

urlpatterns = [
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:pk>/', PostDetailView.as_view()),
    path('profiles/', ProfileListView.as_view()),
    path('posts/create/', CreatePostLimitedView.as_view()),
]