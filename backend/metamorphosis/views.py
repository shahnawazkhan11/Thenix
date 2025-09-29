from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import get_object_or_404
from django.db import models
from .models import Image, ImageCategory, ImageTag, ImageLike
from .serializers import (
    ImageSerializer, ImageCategorySerializer, 
    ImageTagSerializer, ImageLikeSerializer, ImageUploadSerializer
)
from .filters import ImageFilter


class ImageCategoryListCreateView(generics.ListCreateAPIView):
    """List all categories or create a new category"""
    queryset = ImageCategory.objects.all()
    serializer_class = ImageCategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class ImageCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a category"""
    queryset = ImageCategory.objects.all()
    serializer_class = ImageCategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class ImageListCreateView(generics.ListCreateAPIView):
    """List all images or upload a new image"""
    serializer_class = ImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ImageFilter
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'title', 'like_count']
    ordering = ['-created_at']
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Image.objects.all()
        # Users can see their own images and public images
        return Image.objects.filter(
            models.Q(uploaded_by=user) | models.Q(is_public=True)
        ).distinct()
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ImageUploadSerializer
        return ImageSerializer


class ImageDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete an image"""
    serializer_class = ImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Image.objects.all()
        # Users can only access their own images or public images
        return Image.objects.filter(
            models.Q(uploaded_by=user) | models.Q(is_public=True)
        ).distinct()
    
    def get_object(self):
        obj = super().get_object()
        # Users can only edit/delete their own images
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            if obj.uploaded_by != self.request.user and not self.request.user.is_staff:
                self.permission_denied(
                    self.request, 
                    message="You can only modify your own images."
                )
        return obj


class UserImagesView(generics.ListAPIView):
    """List images uploaded by the current user"""
    serializer_class = ImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ImageFilter
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Image.objects.filter(uploaded_by=self.request.user)


class PublicImagesView(generics.ListAPIView):
    """List all public images"""
    queryset = Image.objects.filter(is_public=True)
    serializer_class = ImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ImageFilter
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'title', 'like_count']
    ordering = ['-created_at']


@api_view(['POST', 'DELETE'])
@permission_classes([permissions.IsAuthenticated])
def toggle_image_like(request, image_id):
    """Toggle like/unlike for an image"""
    image = get_object_or_404(Image, id=image_id)
    
    # Check if user can access this image
    if not image.is_public and image.uploaded_by != request.user:
        return Response(
            {'error': 'You do not have permission to like this image.'}, 
            status=status.HTTP_403_FORBIDDEN
        )
    
    like, created = ImageLike.objects.get_or_create(
        user=request.user, 
        image=image
    )
    
    if request.method == 'DELETE' or not created:
        like.delete()
        return Response(
            {'message': 'Image unliked', 'liked': False}, 
            status=status.HTTP_200_OK
        )
    
    return Response(
        {'message': 'Image liked', 'liked': True}, 
        status=status.HTTP_201_CREATED
    )


class ImageTagListView(generics.ListCreateAPIView):
    """List all tags or create a new tag"""
    queryset = ImageTag.objects.all()
    serializer_class = ImageTagSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def image_statistics(request):
    """Get image statistics for the current user"""
    user = request.user
    total_images = Image.objects.filter(uploaded_by=user).count()
    public_images = Image.objects.filter(uploaded_by=user, is_public=True).count()
    private_images = total_images - public_images
    total_likes = ImageLike.objects.filter(image__uploaded_by=user).count()
    
    stats = {
        'total_images': total_images,
        'public_images': public_images,
        'private_images': private_images,
        'total_likes_received': total_likes,
        'images_by_type': {}
    }
    
    # Get count by image type
    for choice in Image.IMAGE_TYPES:
        type_key = choice[0]
        count = Image.objects.filter(uploaded_by=user, image_type=type_key).count()
        stats['images_by_type'][type_key] = count
    
    return Response(stats)
