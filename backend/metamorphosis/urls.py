from django.urls import path
from .views import (
    ImageListCreateView, ImageDetailView, ImageCategoryListCreateView,
    ImageCategoryDetailView, UserImagesView, PublicImagesView,
    toggle_image_like, ImageTagListView, image_statistics
)

app_name = 'metamorphosis'

urlpatterns = [
    # Image URLs
    path('images/', ImageListCreateView.as_view(), name='image-list-create'),
    path('images/<int:pk>/', ImageDetailView.as_view(), name='image-detail'),
    path('images/my/', UserImagesView.as_view(), name='user-images'),
    path('images/public/', PublicImagesView.as_view(), name='public-images'),
    path('images/<int:image_id>/like/', toggle_image_like, name='toggle-image-like'),
    path('images/statistics/', image_statistics, name='image-statistics'),
    
    # Category URLs
    path('categories/', ImageCategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', ImageCategoryDetailView.as_view(), name='category-detail'),
    
    # Tag URLs
    path('tags/', ImageTagListView.as_view(), name='tag-list-create'),
]