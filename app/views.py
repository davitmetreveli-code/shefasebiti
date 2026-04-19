from rest_framework import generics, permissions, filters
from .models import Post, Profile
from .serializers import PostSerializer, ProfileSerializer
from .permissions import IsOwnerOrReadOnly
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle, ScopedRateThrottle

class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content']
    throttle_classes = [UserRateThrottle, AnonRateThrottle]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly]


class ProfileListView(generics.ListAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['user__username', 'skills']


class CreatePostLimitedView(generics.CreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    throttle_scope = 'post_create'
    throttle_classes = [ScopedRateThrottle]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)