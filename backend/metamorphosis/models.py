from django.db import models
from django.contrib.auth import get_user_model
import uuid
import os

User = get_user_model()


def image_file_path(instance, filename):
    """Generate file path for new image"""
    ext = filename.split('.')[-1]
    filename = f'{uuid.uuid4()}.{ext}'
    
    if hasattr(instance, 'image_type'):
        return os.path.join('images', instance.image_type, filename)
    return os.path.join('images', 'general', filename)


class ImageCategory(models.Model):
    """Category for organizing images"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Image Categories"
    
    def __str__(self):
        return self.name


class Image(models.Model):
    """Model for storing images"""
    IMAGE_TYPES = [
        ('profile', 'Profile Picture'),
        ('exercise', 'Exercise Image'),
        ('progress', 'Progress Photo'),
        ('general', 'General Image'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to=image_file_path)
    image_type = models.CharField(max_length=20, choices=IMAGE_TYPES, default='general')
    category = models.ForeignKey(
        ImageCategory, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='images'
    )
    uploaded_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='uploaded_images'
    )
    is_public = models.BooleanField(default=False)
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    file_size = models.PositiveIntegerField(null=True, blank=True)
    width = models.PositiveIntegerField(null=True, blank=True)
    height = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # Auto-populate file size and dimensions if image exists
        if self.image:
            from PIL import Image as PILImage
            try:
                self.file_size = self.image.size
                with PILImage.open(self.image.path) as img:
                    self.width, self.height = img.size
            except (AttributeError, FileNotFoundError):
                # Handle cases where image might not be saved yet
                pass
        super().save(*args, **kwargs)


class ImageTag(models.Model):
    """Tags for images"""
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name


class ImageLike(models.Model):
    """Likes for images"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ForeignKey(Image, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'image')
