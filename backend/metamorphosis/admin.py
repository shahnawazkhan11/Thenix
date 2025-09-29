from django.contrib import admin
from .models import Image, ImageCategory, ImageTag, ImageLike


@admin.register(ImageCategory)
class ImageCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'image_type', 'category', 'uploaded_by', 'is_public', 'created_at']
    list_filter = ['image_type', 'category', 'is_public', 'created_at']
    search_fields = ['title', 'description', 'tags']
    readonly_fields = ['file_size', 'width', 'height', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'image', 'image_type')
        }),
        ('Organization', {
            'fields': ('category', 'tags', 'is_public')
        }),
        ('Metadata', {
            'fields': ('uploaded_by', 'file_size', 'width', 'height'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ImageTag)
class ImageTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(ImageLike)
class ImageLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'image', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'image__title']
